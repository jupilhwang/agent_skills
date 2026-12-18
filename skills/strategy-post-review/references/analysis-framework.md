# 12Q + Q2-B + Adjustment Analysis Framework — 장 마감 후 전략 분석

> **DB**: PostgreSQL `trading` database (모든 테이블 통합) in Docker container `auto-trading-postgres`
> Access: `ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'"`
> Report destination: `analysis_reports` table in `trading` database

---

## Dimension 1: Screening (스크리닝)

---

### Q1. Screener Quality (스크리닝 정확도)

**Dimension**: Screening
**Purpose**: 스크리너가 실제 수익 기회를 얼마나 정확하게 포착하는지 평가
**Data Sources**: `screener_runs`, `trades`, `signals`, `watchlist`

**Analysis Steps**:
1. 당일 `screener_runs.tickers_found[]` 추출 (전략별)
2. 당일 `trades` 에서 실제 거래된 종목 추출
3. Hit Rate = (스크리닝 & 거래) / 스크리닝 전체
4. `signals` 에서 `route_action` 별 분포 확인 (execute/dry_run/reject/watchlist_update)
5. Screened & NOT Traded 종목의 rejection 사유 분석

**Output Format**:
```markdown
#### Q1. Screener Quality

| Strategy | Screened | Traded | Hit Rate | Rejected | Dry-Run |
|----------|----------|--------|----------|----------|---------|
| oneil    | 12       | 3      | 25.0%    | 5        | 4       |
| intraday | 28       | 8      | 28.6%    | 12       | 8       |

**Signal Rejection Breakdown**:
| Reason           | Count | % of Rejected |
|------------------|-------|---------------|
| liquidity        | 8     | 47.1%         |
| daily_loss_limit | 5     | 29.4%         |
| duplicate_signal | 4     | 23.5%         |
```

**Action Threshold**:
- Hit Rate < 15% → 스크리너 조건 완화 검토 (strategies.yaml)
- Rejection Rate > 60% → 리스크 게이트 과도 여부 확인 (Q7 연계)

**Limitations**:
- 스크리너 실행 시점과 실제 거래 시점 사이 시장 변동 미반영
- `screener_runs.tickers_found`는 JSON 배열 — PostgreSQL `jsonb_array_elements_text()` 함수 사용

---

#### Q1-B. Watchlist Quality Verification (워치리스트 품질 검증)

**Purpose**: 워치리스트에 선정된 종목이 가격·거래량 추이 기준으로 전략 아키타입에 적합한지 검증
**Data Sources**: `watchlist`, `daily_bars` (최근 5일)

**Analysis Steps**:
1. 현재 active 워치리스트 종목 추출
2. 각 종목의 최근 5일 `daily_bars`로 가격 추이 분류:
   - **상승 추세**: 5일 중 3일+ 상승 & close > SMA_5
   - **하락 추세**: 5일 중 3일+ 하락 & close < SMA_5
   - **횡보**: 5일 변동폭 < 3%
3. 각 종목의 최근 5일 거래량 추이 분류:
   - **증가**: 최근 3일 평균 > 이전 2일 평균
   - **감소**: 최근 3일 평균 < 이전 2일 평균 × 0.7
   - **급증**: 당일 거래량 > 20일 평균의 2배
4. 전략 아키타입별 적합성 판정:

| Archetype | 적합한 가격 추이 | 적합한 거래량 추이 |
|-----------|----------------|------------------|
| Trend Following | 상승 추세 | 증가 또는 급증 |
| Breakout | 횡보 → 상승 전환 | 급증 |
| Mean Reversion | 하락 후 반등 | 감소 → 증가 전환 |
| Intraday Momentum | 상승 추세 | 급증 |
| VWAP Bounce | 하락 후 지지 | 증가 |

5. Watchlist Quality Rate = 적합 종목 / 전체 워치리스트 × 100

**Output Format**:
```markdown
#### Q1-B. Watchlist Quality

| 종목 | Strategy | 5D Price Trend | 5D Vol Trend | Today Chg% | Archetype Match | Verdict |
|------|----------|---------------|-------------|-----------|-----------------|---------|
| [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | oneil | 상승 (+3.2%) | 급증 (×2.1) | +1.5% | ✅ Breakout-적합 | 적절 |
| [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | vwap_reversal | 하락 (-2.1%) | 감소 (×0.6) | -0.8% | ⚠️ 추세 불일치 | 의문 |

**Watchlist Quality Rate**: 72% (18/25 적합)
**부적절 선정 사유**:
- 하락 추세 종목 3개가 모멘텀 전략에 선정 (archetype mismatch)
- 거래량 감소 종목 2개가 브레이크아웃 전략에 선정
```

**Action Threshold**:
- Quality Rate < 50% → 스크리너 조건에 가격 추세/거래량 추세 필터 추가 검토
- 특정 전략의 Quality Rate < 30% → 해당 전략 스크리너 전면 재검토
- Archetype Mismatch > 5건 → 스크리너-아키타입 정합성 점검

**Limitations**:
- 5일은 단기 추세만 반영 — 중기 추세(20일)와 괴리 가능
- 거래량 기준은 일반 종목 기준 — 대형주/소형주 차이 미반영

---

### Q2. Missed Opportunity (놓친 기회) — Approach A

**Dimension**: Screening
**Purpose**: 당일 큰 폭 상승했으나 스크리너에 포착되지 않은 종목 식별 및 원인 분석
**Data Sources**: `daily_bars`, `screener_runs`, `config/strategies.yaml`

**Analysis Steps**:

#### Step 1: Top-N Winners 추출
```python
# daily_bars에서 당일 상승률 상위 종목 추출
top_winners = db.execute("""
    SELECT symbol, open, close, high, low, volume,
           ((close - open) / open * 100) as change_pct
    FROM daily_bars
    WHERE date = :target_date AND open > 0
    ORDER BY change_pct DESC
    LIMIT :top_n
""", {"target_date": target_date, "top_n": 30})
```

#### Step 2: 스크리너 결과와 비교
```python
# screener_runs에서 당일 스크리닝된 종목 추출
screened_tickers = set()
for run in screener_runs:
    screened_tickers.update(json.loads(run["tickers_found"]))

# 미스크리닝 종목 = Top Winners - Screened
missed = [w for w in top_winners if w["symbol"] not in screened_tickers]
```

#### Step 3: strategies.yaml 조건 Python 재평가

각 미스크리닝 종목에 대해 전략별 스크리너 조건을 재평가한다.

```python
import yaml
from pathlib import Path

# strategies.yaml 로드
config = yaml.safe_load(Path("config/strategies.yaml").read_text())

for strategy_name, strategy_cfg in config["strategies"].items():
    if not strategy_cfg.get("enabled", False):
        continue
    screener_conditions = strategy_cfg.get("screener", {}).get("conditions", [])

    for ticker_data in missed_tickers:
        symbol = ticker_data["symbol"]
        # daily_bars에서 해당 종목의 최근 210일 히스토리 로드
        bars = load_daily_bars(db, symbol, days=210)
        if len(bars) < 30:
            continue

        results = []
        for cond in screener_conditions:
            indicator = cond["indicator"]
            op = cond["op"]
            value = cond["value"]

            # 인디케이터 계산
            actual = compute_indicator(bars, indicator)
            # value가 인디케이터 참조인 경우 (예: SMA_20)
            if isinstance(value, str):
                threshold = compute_indicator(bars, value)
            else:
                threshold = value

            # 연산자 평가
            passed = evaluate_op(actual, op, threshold, cond)
            gap = actual - threshold if threshold is not None else None

            results.append({
                "condition": f"{indicator} {op} {value}",
                "actual": actual,
                "threshold": threshold,
                "passed": passed,
                "gap": gap,  # 양수=통과 방향, 음수=미달
            })

        ticker_data["condition_results"] = results
        ticker_data["failed_conditions"] = [r for r in results if not r["passed"]]
```

#### Step 4: 인디케이터 계산 함수

```python
def compute_indicator(bars: list[dict], indicator: str) -> float | None:
    """daily_bars 히스토리에서 인디케이터 값 계산.

    bars: [{date, open, high, low, close, volume}, ...] 날짜 오름차순
    indicator: strategies.yaml의 indicator 이름
    """
    closes = [b["close"] for b in bars]
    highs = [b["high"] for b in bars]
    lows = [b["low"] for b in bars]
    volumes = [b["volume"] for b in bars]

    if indicator == "close":
        return closes[-1]
    elif indicator == "volume":
        return volumes[-1]
    elif indicator == "bar_count":
        return len(bars)
    elif indicator.startswith("SMA_"):
        period = int(indicator.split("_")[1])
        if len(closes) < period:
            return None
        return sum(closes[-period:]) / period
    elif indicator.startswith("EMA_"):
        period = int(indicator.split("_")[1])
        return _ema(closes, period)
    elif indicator.startswith("VOL_SMA_"):
        period = int(indicator.split("_")[2])
        if len(volumes) < period:
            return None
        return sum(volumes[-period:]) / period
    elif indicator.startswith("RSI_"):
        period = int(indicator.split("_")[1])
        return _rsi(closes, period)
    elif indicator.startswith("ATR_"):
        period = int(indicator.split("_")[1])
        return _atr(highs, lows, closes, period)
    elif indicator == "ATR_14_PCT":
        atr = _atr(highs, lows, closes, 14)
        return (atr / closes[-1] * 100) if atr and closes[-1] > 0 else None
    elif indicator.startswith("HIGHEST_HIGH_"):
        parts = indicator.split("_")
        period = int(parts[2])
        is_prev = "PREV" in indicator
        if is_prev:
            return max(highs[-(period + 1):-1]) if len(highs) > period else None
        return max(highs[-period:]) if len(highs) >= period else None
    elif indicator.startswith("CHANGE_"):
        # CHANGE_5D, CHANGE_20D
        days = int(indicator.split("_")[1].replace("D", ""))
        if len(closes) <= days:
            return None
        return (closes[-1] - closes[-(days + 1)]) / closes[-(days + 1)] * 100
    elif indicator.startswith("VOL_RATIO_"):
        period = int(indicator.split("_")[2])
        vol_sma = sum(volumes[-period:]) / period if len(volumes) >= period else None
        if vol_sma and vol_sma > 0:
            return volumes[-1] / vol_sma
        return None
    else:
        return None  # 미지원 인디케이터


def _rsi(closes: list[float], period: int) -> float | None:
    """Wilder's RSI 계산."""
    if len(closes) < period + 1:
        return None
    deltas = [closes[i] - closes[i - 1] for i in range(1, len(closes))]
    gains = [d if d > 0 else 0 for d in deltas]
    losses = [-d if d < 0 else 0 for d in deltas]

    avg_gain = sum(gains[:period]) / period
    avg_loss = sum(losses[:period]) / period

    for i in range(period, len(gains)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period

    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def _atr(highs, lows, closes, period):
    """Average True Range 계산."""
    if len(closes) < period + 1:
        return None
    trs = []
    for i in range(1, len(closes)):
        tr = max(highs[i] - lows[i],
                 abs(highs[i] - closes[i - 1]),
                 abs(lows[i] - closes[i - 1]))
        trs.append(tr)
    if len(trs) < period:
        return None
    return sum(trs[-period:]) / period


def _ema(values, period):
    """Exponential Moving Average 계산."""
    if len(values) < period:
        return None
    k = 2 / (period + 1)
    ema = sum(values[:period]) / period
    for v in values[period:]:
        ema = v * k + ema * (1 - k)
    return ema
```

#### Step 5: 연산자 평가 함수

```python
def evaluate_op(actual, op: str, threshold, cond: dict) -> bool:
    """strategies.yaml 연산자 평가."""
    if actual is None or threshold is None:
        return False

    if op == "gt":
        return actual > threshold
    elif op == "gte":
        return actual >= threshold
    elif op == "lt":
        return actual < threshold
    elif op == "lte":
        return actual <= threshold
    elif op == "eq":
        return actual == threshold
    elif op == "in_range":
        # value: [min, max]
        return threshold[0] <= actual <= threshold[1]
    elif op == "not_in_range":
        return actual < threshold[0] or actual > threshold[1]
    elif op == "gte_pct_of":
        pct = cond.get("pct", 100)
        return actual >= threshold * (pct / 100)
    elif op == "gte_mult":
        mult = cond.get("mult", 1.0)
        return actual >= threshold * mult
    else:
        return False  # 미지원 연산자
```

**Output Format**:
```markdown
#### Q2. Missed Opportunities

| Rank | 종목 | Change% | Screened? | Failed Conditions | Closest Miss |
|------|------|---------|-----------|-------------------|--------------|
| 1 | [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | +5.2% | No | RSI_14 in_range [35,80] (actual: 82.3) | RSI 2.3 초과 |
| 2 | [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | +4.8% | No | volume gt VOL_SMA_50 (actual: 45K, need: 52K) | 거래량 13.5% 부족 |

**Opportunity Cost**: 상위 10개 미스크리닝 종목 평균 상승률 4.1%
**Condition Fail Frequency**:
| Condition | Fail Count | % |
|-----------|-----------|---|
| RSI_14 in_range | 5 | 33.3% |
| volume gt VOL_SMA_50 | 4 | 26.7% |
| close gt SMA_200 | 3 | 20.0% |
```

**Action Threshold**:
- Opportunity Cost > 15% → 스크리너 조건 완화 우선순위 높음
- 특정 조건 Fail > 40% → 해당 조건 임계값 조정 검토
- Closest Miss < 5% 차이 → 경계값 미세 조정 고려

**Limitations**:
- daily_bars에 210일 이상 히스토리 필요 (SMA_200 계산)
- 인트라데이 전략(kis_ranking 기반)은 daily_bars로 재평가 불가 — 스윙 전략만 대상
- `include_only_top`, `exclude_top_market_cap` 등 시가총액 필터는 별도 데이터 필요

---

#### Q2 Enhancement: 미선정 종목 심층 원인 분석

**추가 분석 단계**:

##### Step 6: 탈락 갭 분석 (Closest Miss)

각 미스크리닝 종목의 탈락 조건에서 실제값과 임계값의 갭을 계산하여, 아슬아슬하게 놓친 종목을 식별:

```python
for ticker_data in missed_tickers:
    for result in ticker_data["failed_conditions"]:
        if result["gap"] is not None:
            # 갭 = 실제값 - 임계값 (음수 = 미달)
            gap_pct = abs(result["gap"]) / abs(result["threshold"]) * 100 if result["threshold"] else None
            result["gap_pct"] = gap_pct
            result["is_close_miss"] = gap_pct is not None and gap_pct < 10  # 10% 이내 근소 차이
```

##### Step 7: 일시적 vs 구조적 탈락 분류

최근 5일간 해당 조건의 충족 여부를 확인하여 탈락 유형 분류:

```python
for ticker_data in missed_tickers:
    symbol = ticker_data["symbol"]
    bars_5d = load_daily_bars(db, symbol, days=5)

    for result in ticker_data["failed_conditions"]:
        # 최근 5일 각각에 대해 조건 재평가
        days_passed = 0
        for day_bars in sliding_window(all_bars, end_offset=0, count=5):
            actual = compute_indicator(day_bars, result["indicator"])
            if evaluate_op(actual, result["op"], result["threshold_value"], result["cond"]):
                days_passed += 1

        result["days_passed_5d"] = days_passed
        result["fail_type"] = "일시적" if days_passed >= 3 else "구조적"
```

##### Step 8: 구체적 조건 완화 시뮬레이션

가장 빈번한 탈락 조건에 대해 임계값을 단계적으로 완화했을 때 추가 포착 종목 수 추정:

```python
# 예: RSI_14 in_range [35, 80] → [30, 85]로 확대 시
relaxation_scenarios = [
    {"condition": "RSI_14", "current": [35, 80], "proposed": [30, 85]},
    {"condition": "VOL_SMA_50", "current": 50000, "proposed": 30000},
]

for scenario in relaxation_scenarios:
    additional_catches = count_additional_catches(missed_tickers, scenario)
    scenario["additional_count"] = additional_catches
    scenario["false_positive_estimate"] = estimate_false_positives(all_bars, scenario)
```

**Enhanced Output Format**:
```markdown
#### Q2. Missed Opportunities (Enhanced)

##### 탈락 갭 분석 (Closest Miss)
| Rank | 종목 | Change% | 탈락 조건 | 실제값 | 임계값 | 갭 | 갭(%) | 근소차이? |
|------|------|---------|----------|--------|--------|-----|-------|----------|
| 1 | [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | +5.2% | RSI_14 ≤ 80 | 82.3 | 80 | +2.3 | 2.9% | ✅ 근소 |
| 2 | [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | +4.8% | VOL > VOL_SMA_50 | 45K | 52K | -7K | 13.5% | |

##### 일시적 vs 구조적 탈락
| 종목 | 탈락 조건 | 최근5일 충족 | 분류 | 시사점 |
|------|----------|-------------|------|--------|
| [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | RSI_14 ≤ 80 | 4/5일 충족 | 일시적 | 당일만 과열 → 조건 소폭 완화 고려 |
| [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | VOL > VOL_SMA_50 | 1/5일 충족 | 구조적 | 저거래량 종목 → 다른 필터 필요 |

##### 조건 완화 시뮬레이션
| 조건 | 현재 | 제안 | 추가 포착 | 예상 False Positive | 순효과 |
|------|------|------|----------|-------------------|--------|
| RSI_14 in_range | [35, 80] | [30, 85] | +5종목 | +2종목 (추정) | 순 +3 |
| VOL > VOL_SMA_50 | 50,000 | 30,000 | +8종목 | +5종목 (추정) | 순 +3 |
```

---

### Q2-B. Strategy Condition Realism (전략 조건 현실성 평가)

**Dimension**: Screening
**Purpose**: 전략의 스크리너/진입/청산 조건이 현실적으로 달성 가능한지, 과도하게 까다롭지는 않은지 평가
**Data Sources**: `config/strategies.yaml`, `screener_runs`, `signals`, `daily_bars`

**Analysis Steps**:

#### Step 1: 개별 조건 충족률 측정

최근 20일간 스크리너 대상 전종목 중 각 개별 조건을 충족하는 종목의 비율 측정:

```python
import yaml
from pathlib import Path

config = yaml.safe_load(Path("config/strategies.yaml").read_text())

for strategy_name, strategy_cfg in config["strategies"].items():
    if not strategy_cfg.get("enabled", False):
        continue

    conditions = strategy_cfg.get("screener", {}).get("conditions", [])

    # 최근 20일 전종목 대상 (daily_bars 기준)
    all_tickers = get_all_traded_tickers(db, target_date, min_days=30)

    condition_stats = []
    for cond in conditions:
        pass_count = 0
        for ticker in all_tickers:
            bars = load_daily_bars(db, ticker, days=210)
            actual = compute_indicator(bars, cond["indicator"])
            threshold = cond["value"] if not isinstance(cond["value"], str) else compute_indicator(bars, cond["value"])
            if evaluate_op(actual, cond["op"], threshold, cond):
                pass_count += 1

        pass_rate = pass_count / len(all_tickers) * 100
        condition_stats.append({
            "condition": f"{cond['indicator']} {cond['op']} {cond['value']}",
            "individual_pass_rate": pass_rate,
            "pass_count": pass_count,
            "total": len(all_tickers),
        })
```

#### Step 2: 동시 충족률 측정

모든 조건을 동시에 충족하는 종목의 비율 (= 실제 스크리너 통과율):

```python
    # 전체 동시 충족 (AND)
    all_pass_count = 0
    for ticker in all_tickers:
        bars = load_daily_bars(db, ticker, days=210)
        all_passed = True
        for cond in conditions:
            actual = compute_indicator(bars, cond["indicator"])
            threshold = ...
            if not evaluate_op(actual, cond["op"], threshold, cond):
                all_passed = False
                break
        if all_passed:
            all_pass_count += 1

    combined_pass_rate = all_pass_count / len(all_tickers) * 100
```

#### Step 3: 비현실적 조건 식별

| 유형 | 판별 기준 | 개선 방안 |
|------|----------|----------|
| 과도한 조건 수 | 조건 ≥ 8개 & 동시충족률 < 3% | 핵심 3-5개로 축소, 보조 조건은 점수화 |
| 극단적 임계값 | 개별 충족률 < 5% | 임계값 완화 (상위 10-20% 수준으로) |
| 지표 불일치 | lookback 기간 > 전략 보유 기간 × 5 | lookback 단축 또는 제거 |
| 상호 모순 | 두 조건이 거의 동시 충족 불가 | 하나 제거 또는 OR 전환 |
| 시장 괴리 | KRX 특성과 맞지 않는 조건 | KRX에 맞게 조정 |

#### Step 4: 진입/청산 조건 동일 분석

스크리너 뿐만 아니라 `entry.conditions`와 `exit.conditions`도 동일하게 분석:
- 진입 시간 윈도우 대비 lookback 기간 적정성
- 청산 조건이 너무 타이트 (TP 너무 낮음) 또는 너무 느슨 (SL 너무 넓음)
- eod_exit과 max_hold 설정의 적정성

**Output Format**:
```markdown
#### Q2-B. Strategy Condition Realism

##### 개별 조건 충족률
| Strategy | Condition | Individual Pass Rate | Pass Count / Total | Verdict |
|----------|-----------|---------------------|-------------------|---------|
| oneil | close > SMA_200 | 42.3% | 1,058 / 2,500 | ✅ 적절 |
| oneil | RSI_14 in_range [35, 80] | 68.1% | 1,702 / 2,500 | ✅ 적절 |
| oneil | VOL > VOL_SMA_50 × 1.5 | 8.2% | 205 / 2,500 | ⚠️ 낮음 |
| oneil | CHANGE_5D > 3% | 12.5% | 312 / 2,500 | ⚠️ 낮음 |

##### 동시 충족률
| Strategy | Conditions | Combined Pass Rate | Screener Found | Verdict |
|----------|-----------|-------------------|----------------|---------|
| oneil | 7개 | 2.1% (53/2,500) | 12 | ⚠️ 까다로움 |
| intraday | 4개 | 8.5% (212/2,500) | 28 | ✅ 적절 |
| dbb_vp | 5개 | 1.2% (30/2,500) | 8 | ❌ 비현실적 |

##### 비현실적 조건 식별
| Strategy | 문제 유형 | 조건 | 사유 | 개선 방안 |
|----------|----------|------|------|----------|
| oneil | 극단적 임계값 | VOL > VOL_SMA_50 × 1.5 | 충족률 8.2% | 배수를 1.2로 하향 |
| dbb_vp | 과도한 조건 수 | 5개 AND 조건 | 동시충족 1.2% | RSI 조건을 점수화로 전환 |
| oneil | 지표 불일치 | SMA_200 in 인트라데이 | lookback 200 > hold 1일 | SMA_50으로 단축 또는 제거 |

##### 진입/청산 조건 적정성
| Strategy | 영역 | 조건 | 현재값 | 적정 범위 | 판정 |
|----------|------|------|--------|---------|------|
| oneil | 진입 | entry window | 30분 | 15-60분 | ✅ |
| dbb_vp | 청산 | TP | 1.5% | 2-4% | ⚠️ 너무 타이트 |
| intraday | 청산 | SL | 2.0% | 1.5-3% | ✅ |
```

**Action Threshold**:
- Combined Pass Rate < 3% → 조건 수 감소 (최대 5개) 또는 가장 까다로운 조건 완화
- Combined Pass Rate < 1% → 전략 비현실적, 조건 전면 재설계
- 개별 조건 충족률 < 5% → 해당 조건 임계값 완화 또는 제거
- 지표 불일치 발견 → 즉시 수정 (lookback 단축)

**Limitations**:
- 전종목 대상 재평가는 계산 비용이 높음 (2,500 종목 × 210일)
- 인트라데이 전략은 KIS 랭킹 API 기반이므로 daily_bars 재평가 불가
- 동시충족률은 당일 기준 — 일별 변동 있음

---

## Dimension 2: Execution (집행)

---

### Q3. Entry Timing (진입 타이밍)

**Dimension**: Execution
**Purpose**: 진입 가격이 당일 가격 범위 내에서 얼마나 유리한 위치인지 평가
**Data Sources**: `trades`, `minute_bars`

**Analysis Steps**:
1. 당일 거래된 종목별로 `minute_bars`에서 당일 OHLC 추출
2. Entry Score 계산: `(day_high - entry_price) / (day_high - day_low) * 100`
   - 100 = 최저가 진입 (최적), 0 = 최고가 진입 (최악)
3. MAE 계산: 진입 후 `minute_bars`에서 최대 하락폭
   - `MAE = (entry_price - min(low after entry)) / entry_price * 100`
4. MFE 계산: 진입 후 `minute_bars`에서 최대 상승폭
   - `MFE = (max(high after entry) - entry_price) / entry_price * 100`

**Output Format**:
```markdown
#### Q3. Entry Timing

| 종목 | Entry Price | Day Low | Day High | Entry Score | MAE | MFE |
|------|-------------|---------|----------|-------------|-----|-----|
| [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | 72,500      | 71,800  | 73,200   | 50.0        | 0.97% | 0.97% |
| [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | 55,200      | 54,500  | 56,800   | 69.6        | 1.27% | 2.90% |

**Average Entry Score**: 59.8 / 100
**Average MAE**: 1.12% | **Average MFE**: 1.94%
```

**Action Threshold**:
- Avg Entry Score < 40 → 주문 타입 변경 검토 (market → limit), 진입 시점 지연
- Avg MAE > stop_loss_pct * 0.5 → 손절 너무 타이트하거나 진입 타이밍 불량

**Limitations**:
- minute_bars 수집 시작 시점 이전 데이터 없음
- 스윙 전략은 시초가 진입이므로 당일 minute_bars 전체가 분석 대상

---

#### Q3 Enhancement: 진입 타이밍 적정성 심층 분석

**추가 분석**: 신호 발생 시점 vs 실제 체결 시점의 지연 분석

```python
# signals.received_at vs trades.entered_at 비교
entry_delays = []
for trade in trades:
    signal = find_matching_signal(signals, trade)
    if signal:
        delay_minutes = (trade.entered_at - signal.received_at).total_seconds() / 60
        entry_delays.append({
            "ticker": trade.ticker,
            "strategy": trade.strategy,
            "signal_time": signal.received_at,
            "fill_time": trade.entered_at,
            "delay_min": delay_minutes,
        })

avg_delay = sum(d["delay_min"] for d in entry_delays) / len(entry_delays)
```

**판정 기준**:
| 지연 | 판정 | 조치 |
|------|------|------|
| ≤ 5분 | ✅ 적시 진입 | 유지 |
| 5-15분 | ⚠️ 소폭 지연 | 주문 파이프라인 점검 |
| 15-30분 | 🟠 지연 | signal pipeline latency 개선, limit → market 전환 검토 |
| > 30분 | ❌ 과도 지연 | 시스템 이슈 — 즉시 조사 |

**추가**: 전략 조건이 너무 까다로워서 진입 자체가 늦어지는 경우도 분석:
- 진입 조건 충족까지 평균 대기 시간
- 진입 조건 중 마지막에 충족되는 조건 (병목 조건)

---

### Q4. Better Entry (더 좋은 진입)

**Dimension**: Execution
**Purpose**: 진입 후 더 좋은 가격이 존재했는지, 지연 진입 시 개선 가능성 분석
**Data Sources**: `trades`, `minute_bars`

**Analysis Steps**:
1. 진입~청산 구간 내 `minute_bars` 최저가 추출
2. Entry Improvement = `(entry_price - best_price) / entry_price * 100`
3. Delay Analysis: 진입 후 5분/15분/30분 지연 시 가격 비교

**Output Format**:
```markdown
#### Q4. Better Entry Analysis

| 종목 | Entry | Best Price | Improvement | 5min Delay | 15min Delay |
|------|-------|------------|-------------|------------|-------------|
| [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | 72,500 | 71,800 | 0.97% | 72,300 (+0.28%) | 71,900 (+0.83%) |

**Avg Entry Improvement**: 0.85%
**Optimal Delay**: 15분 지연 시 평균 0.6% 개선
```

**Action Threshold**:
- Avg Improvement > 1.0% → limit 주문 가격 조정 또는 진입 지연 로직 검토
- 특정 시간대에 개선폭 집중 → 해당 시간대 진입 전략 수정

**Limitations**:
- 사후 분석이므로 실시간 적용 시 미체결 리스크 존재
- 지연 진입 시 신호 자체가 무효화될 수 있음

---

### Q5. Exit Quality (청산 품질)

**Dimension**: Execution
**Purpose**: 청산 사유별 수익률 분포 및 조기 청산 비율 분석
**Data Sources**: `trades`, `minute_bars`

**Analysis Steps**:
1. `trades.exit_reason` 별 그룹핑
2. 사유별 평균 PnL%, 건수, 승률 계산
3. Premature Exit Rate: 청산 후 30분 내 더 좋은 가격 발생 비율

**Output Format**:
```markdown
#### Q5. Exit Quality

| Exit Reason | Count | Avg PnL% | Win Rate | Premature Exit Rate |
|-------------|-------|----------|----------|---------------------|
| tp_exit     | 5     | +3.2%    | 100%     | 40% (2/5 더 갈 수 있었음) |
| sl_exit     | 3     | -2.1%    | 0%       | 33% (1/3 반등) |
| trail_exit  | 4     | +1.5%    | 75%      | 25% |
| eod_exit    | 2     | +0.3%    | 50%      | 50% |
```

**Action Threshold**:
- Premature Exit Rate > 50% (tp_exit) → take_profit_pct 상향 검토
- sl_exit 반등률 > 30% → stop_loss_pct 완화 또는 trailing_stop 전환 검토
- eod_exit 평균 PnL > 0 → 오버나이트 보유 검토 (인트라데이 → 스윙 전환)

**Limitations**:
- 청산 후 가격 변동은 포지션 없는 상태이므로 실현 불가능한 수익
- exit_reason이 NULL인 거래는 분류 불가

---

### Q6. Better Exit (더 좋은 청산)

**Dimension**: Execution
**Purpose**: 보유 기간 중 최적 청산 시점 대비 실제 청산의 효율성 평가
**Data Sources**: `trades`, `minute_bars`

**Analysis Steps**:
1. 보유 구간 내 `minute_bars` 최고가 (MFE 가격) 추출
2. Exit Efficiency = `realized_pnl / MFE * 100`
   - 100% = MFE 시점에 정확히 청산 (이론적 최적)
3. Left on Table = `(best_exit - actual_exit) / entry_price * 100`

**Output Format**:
```markdown
#### Q6. Better Exit Analysis

| 종목 | Entry | Exit | Best Exit | Exit Eff. | Left on Table |
|------|-------|------|-----------|-----------|---------------|
| [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | 72,500 | 73,100 | 73,800 | 46.2% | 0.97% |
| [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | 55,200 | 56,500 | 57,400 | 59.1% | 1.63% |

**Avg Exit Efficiency**: 52.7%
**Avg Left on Table**: 1.30%
```

**Action Threshold**:
- Avg Exit Efficiency < 50% → trailing_stop 파라미터 조정 (더 타이트하게)
- Avg Left on Table > 2% → take_profit 상향 또는 partial_exit 도입 검토

**Limitations**:
- MFE는 사후 최적값이므로 실시간 달성 불가능
- 손실 거래의 경우 Exit Efficiency가 음수 또는 무의미

---

#### Q5-Q6 Enhancement: 청산 조건 적정성 평가

**추가 분석**: 청산 조건이 너무 타이트하거나 너무 느슨한지 정량 평가

| 평가 항목 | 지표 | 너무 타이트 | 적정 | 너무 느슨 |
|----------|------|-----------|------|----------|
| 손절 | SL 청산 후 30분 내 반등률 | > 50% | 20-50% | < 20% |
| 익절 | TP 도달 빈도 | > 80% (너무 낮게 설정) | 40-70% | < 30% |
| 트레일링 | Left on Table 평균 | — | < 1.5% | > 3% |
| 시간 제한 | EOD exit 시 평균 PnL | — | ≈ 0% | 양수 → 보유 연장 검토 |

**조건 조정 추천 우선순위**:
1. SL 반등률 > 50%이면 → SL 확대 (가장 시급)
2. TP 도달률 > 80%이면 → TP 상향 (수익 누락)
3. Left on Table > 3%이면 → trailing_stop 타이트하게
4. EOD exit PnL > 0이면 → max_hold 연장 또는 오버나이트 검토

---

## Dimension 3: Risk (리스크)

---

### Q7. Risk Gate Effectiveness (리스크 게이트 효과)

**Dimension**: Risk
**Purpose**: 리스크 게이트가 거절한 신호의 실제 성과를 추적하여 과잉/과소 거절 판별
**Data Sources**: `signals`, `daily_bars`

**Analysis Steps**:
1. `signals.route_action = 'reject'` 인 신호 추출
2. 해당 종목의 당일 `daily_bars` 실제 변동률 계산
3. False Rejection Rate = 거절 종목 중 실제 수익 발생 비율
4. Gate별 거절 빈도 분석 (`signals.route_reason`, `signals.validation_errors`)
5. Rejected Alpha = 거절된 신호의 이론 수익률 합계

**Output Format**:
```markdown
#### Q7. Risk Gate Effectiveness

| 종목 | Strategy | Reject Reason | Actual Change% | Would-Be PnL |
|------|----------|---------------|----------------|---------------|
| [삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)) | oneil    | liquidity     | +3.2%          | +3.2% (missed) |
| [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)) | intraday | daily_loss    | -1.5%          | -1.5% (correct) |

**False Rejection Rate**: 35% (7/20 거절 종목이 수익)
**Rejected Alpha**: +8.5% (놓친 이론 수익 합계)

**Gate Kill Ratio**:
| Gate | Rejections | False Rej. | Correct Rej. |
|------|-----------|------------|--------------|
| liquidity | 8 | 3 (37.5%) | 5 (62.5%) |
| daily_loss_limit | 5 | 2 (40.0%) | 3 (60.0%) |
```

**Action Threshold**:
- False Rejection Rate > 40% → 해당 게이트 임계값 완화
- 특정 게이트 False Rej. > 50% → 게이트 비활성화 검토 (`disabled_gates`에 추가)
- Rejected Alpha > 당일 실현 수익 → 게이트가 수익보다 기회비용이 큼

**Limitations**:
- 거절 신호의 "이론 수익"은 실제 진입/청산 시뮬레이션 없이 당일 변동률로 추정
- `validation_errors`가 JSON 배열 — 파싱 필요

---

### Q8. Market Regime Correlation (시장 환경 상관관계)

**Dimension**: Risk
**Purpose**: 시장 전체 환경(추세/횡보)과 전략 성과의 상관관계 분석
**Data Sources**: `daily_bars` (KOSPI ETF: 069500, KOSDAQ ETF: 229200), `trades`

**Analysis Steps**:
1. KOSPI/KOSDAQ ETF 당일 변동률 계산
2. Regime 판별:
   - **Trending Up**: 변동률 > +1%
   - **Trending Down**: 변동률 < -1%
   - **Ranging**: -0.5% ~ +0.5%
   - **Mild**: 나머지
3. 전략별 해당 regime에서의 승률/PnL 집계
4. Regime Alignment = 전략이 유리한 regime에서의 거래 비율

**Output Format**:
```markdown
#### Q8. Market Regime

**Today's Regime**: Trending Up (KOSPI +1.3%, KOSDAQ +0.8%)

| Strategy | Regime | Trades | Win Rate | Avg PnL% |
|----------|--------|--------|----------|----------|
| oneil    | Trending Up | 3 | 66.7% | +1.8% |
| intraday | Trending Up | 5 | 60.0% | +0.9% |

**Historical Regime Performance (20d)**:
| Strategy | Best Regime | Worst Regime |
|----------|-------------|--------------|
| oneil    | Trending Up (+2.1%) | Trending Down (-1.5%) |
| intraday | Ranging (+1.2%) | Trending Down (-0.8%) |
```

**Action Threshold**:
- 전략이 불리한 regime에서 거래 비율 > 50% → regime 필터 추가 검토
- Trending Down에서 손실 집중 → 시장 하락 시 포지션 축소 규칙 추가

**Limitations**:
- ETF 변동률만으로 regime 판별은 단순화된 접근
- 섹터별 regime 차이 미반영

---

### Q9. Portfolio Concentration (포트폴리오 집중도)

**Dimension**: Risk
**Purpose**: 동시 포지션 수, 전략 간 종목 중복, 자본 사용률 분석
**Data Sources**: `positions`, `trades`, `config/strategies.yaml`

**Analysis Steps**:
1. Peak Concurrent Positions: 당일 시간대별 동시 보유 포지션 최대값
2. Cross-Strategy Overlap: 같은 종목을 다른 전략에서 동시 보유한 경우
3. 전략별 자본 사용률: 실제 투입 자본 / 전략별 capital 설정 배분

**Output Format**:
```markdown
#### Q9. Portfolio Concentration

**Peak Concurrent Positions**: 8 (11:30 KST)
**Cross-Strategy Overlap**: 2 종목 ([삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order)): oneil+intraday, [카카오](https://www.tossinvest.com/stocks/A035720/order) ([035720](https://www.tossinvest.com/stocks/A035720/order)): vwap_reversal+dbb_vp)

| Strategy | Allocated | Used | Utilization |
|----------|-----------|------|-------------|
| leader | 20% | 15% | 75.0% |
| oneil | 20% | 18% | 90.0% |
| intraday | 15% | 12% | 80.0% |
```

> **Note**: `Allocated` is sourced from the strategy capital configuration; `Used` from Q9-3's `estimated_capital_used`; `Utilization` is computed as `Used / Allocated`.

**Action Threshold**:
- Peak Positions > max_positions 설정의 80% → 포지션 한도 상향 또는 진입 제한
- Cross-Strategy Overlap > 3 종목 → 전략 간 종목 필터 추가
- Utilization < 30% → 자본 미활용, 스크리너 조건 완화 검토

**Limitations**:
- 정확한 자본 사용률은 실제 투입 금액 데이터 필요 (현재 수량 기반 추정)

---

### Q10. Execution Quality (주문 집행 품질)

**Dimension**: Risk
**Purpose**: 신호 가격 대비 실제 체결 가격의 슬리피지, 주문 체결률, 대기 주문 분석
**Data Sources**: `trades`, `pending_orders`, `signals`

**Analysis Steps**:
1. Slippage = `(entry_price - signal_price) / signal_price * 100`
2. Pending order fill rate = 체결 / 전체 pending orders
3. Total Slippage Cost = 슬리피지 합계 (전체 거래 기준)
4. Pending order status analysis: stale cleanup, broker reconciliation, sell execution

**Output Format**:
```markdown
#### Q10. Execution Quality

| Strategy | Trades | Avg Slippage | Max Slippage | Fill Rate |
|----------|--------|-------------|-------------|-----------|
| oneil    | 3      | 0.15%       | 0.32%       | 85.7%     |
| intraday | 8      | 0.28%       | 0.65%       | 92.3%     |

**Total Slippage Cost**: -0.42% (전체 PnL 대비)
**Unfilled Orders**: 3건 (cancel_reason: price_moved 2, expired 1)
```

**Action Threshold**:
- Avg Slippage > 0.5% → 주문 타입 변경 (market → limit), `price_buffer_pct` 조정
- Fill Rate < 70% → limit 가격 버퍼 확대 또는 market 주문 전환
- Slippage Cost > 당일 PnL의 30% → 슬리피지가 수익을 잠식

**Limitations**:
- `signal_price`가 0이거나 NULL인 경우 슬리피지 계산 불가
- 시장가 주문은 슬리피지가 구조적으로 발생

---

## Dimension 4: Health (건강도)

---

### Q11. Time Pattern (시간대별 패턴)

**Dimension**: Health
**Purpose**: 시간대/요일별 성과 패턴 식별 및 최적 거래 시간대 도출
**Data Sources**: `trades`

**Analysis Steps**:

#### 인트라데이 시간대별:
| Slot | 시간 범위 |
|------|-----------|
| 1 | 09:11~10:00 (장 초반) |
| 2 | 10:00~11:30 (오전) |
| 3 | 11:30~13:00 (점심) |
| 4 | 13:00~14:30 (오후) |
| 5 | 14:30~15:10 (장 마감) |

#### 스윙 요일별:
- 월~금 요일별 진입 건수, 승률, 평균 PnL

#### 연속 패턴:
- Current Streak: 현재 연속 수익/손실 횟수
- Max Win Streak / Max Loss Streak (최근 20일)

**Output Format**:
```markdown
#### Q11. Time Patterns

**Intraday Time Slots**:
| Slot | Trades | Win Rate | Avg PnL% | Best |
|------|--------|----------|----------|------|
| 09:11-10:00 | 12 | 58.3% | +0.8% | ⭐ |
| 10:00-11:30 | 8 | 50.0% | +0.3% | |
| 11:30-13:00 | 3 | 33.3% | -0.5% | |
| 13:00-14:30 | 5 | 40.0% | -0.2% | |
| 14:30-15:10 | 2 | 50.0% | +0.1% | |

**Swing Day-of-Week**:
| Day | Trades | Win Rate | Avg PnL% |
|-----|--------|----------|----------|
| Mon | 4 | 50.0% | +0.5% |
| Tue | 6 | 66.7% | +1.2% |
| ... | ... | ... | ... |

**Streaks**: Current: 3 wins | Max Win: 5 | Max Loss: 3
```

**Action Threshold**:
- 특정 시간대 Win Rate < 30% (10건 이상) → 해당 시간대 진입 제한 검토
- Max Loss Streak > 5 → 전략 일시 중단 및 파라미터 리뷰
- 요일별 편차 > 20%p → 요일 필터 추가 검토

**Limitations**:
- 충분한 샘플 필요 (시간대별 최소 10건 이상)
- 시장 이벤트(실적 발표, 옵션 만기 등) 미반영

---

### Q12. Strategy Health Score (전략 건강도 종합)

**Dimension**: Health
**Purpose**: 4개 차원을 종합한 단일 건강도 점수로 전략 상태 진단
**Data Sources**: `trades` (최근 20 거래일)

**Scoring System** (총 100점):

#### Profitability (수익성) — 30점
| Metric | Weight | Scoring |
|--------|--------|---------|
| Win Rate | 15 | 60%+ → 15, 50-59% → 12, 40-49% → 8, 30-39% → 4, <30% → 0 |
| Avg PnL% | 15 | >1% → 15, 0.5-1% → 12, 0-0.5% → 8, -0.5-0% → 4, <-0.5% → 0 |

#### Consistency (일관성) — 30점
| Metric | Weight | Scoring |
|--------|--------|---------|
| Profit Factor | 15 | >2.0 → 15, 1.5-2.0 → 12, 1.0-1.5 → 8, 0.5-1.0 → 4, <0.5 → 0 |
| Max Drawdown | 15 | <5% → 15, 5-10% → 12, 10-15% → 8, 15-20% → 4, >20% → 0 |

#### Risk (리스크) — 20점
| Metric | Weight | Scoring |
|--------|--------|---------|
| Sharpe Ratio | 10 | >2.0 → 10, 1.0-2.0 → 8, 0.5-1.0 → 5, 0-0.5 → 2, <0 → 0 |
| Avg Slippage | 10 | <0.1% → 10, 0.1-0.3% → 8, 0.3-0.5% → 5, 0.5-1% → 2, >1% → 0 |

#### Efficiency (효율성) — 20점
| Metric | Weight | Scoring |
|--------|--------|---------|
| Entry Score | 10 | >70 → 10, 50-70 → 8, 30-50 → 5, <30 → 2 |
| Exit Efficiency | 10 | >70% → 10, 50-70% → 8, 30-50% → 5, <30% → 2 |

**Health Grade**:
| Score | Grade | Status | Action |
|-------|-------|--------|--------|
| 80-100 | 🟢 | Healthy | 유지, 포지션 사이즈 확대 가능 |
| 60-79 | 🟡 | Watch | 모니터링 강화, 파라미터 미세 조정 |
| 40-59 | 🟠 | Warn | 포지션 축소, 파라미터 전면 리뷰 |
| 0-39 | 🔴 | Sick | 전략 비활성화, 근본 원인 분석 |

**Output Format**:
```markdown
#### Q12. Strategy Health Score

| Strategy | Profit(30) | Consist(30) | Risk(20) | Effic(20) | Total | Grade |
|----------|-----------|-------------|----------|-----------|-------|-------|
| oneil    | 24        | 20          | 15       | 16        | 75    | 🟡 Watch |
| intraday | 19        | 23          | 13       | 14        | 69    | 🟡 Watch |
| dbb_vp   | 27        | 27          | 18       | 16        | 88    | 🟢 Healthy |
```

**Action Threshold**:
- 🔴 Sick → `enabled: false` 설정, 전략 재설계 필요
- 🟠 Warn → `risk_pct_per_trade` 50% 감소, 2주 모니터링
- 🟡 Watch → 주간 리뷰 주기 단축 (주 2회)
- 🟢 Healthy → 현행 유지, 포지션 사이즈 점진적 확대 가능

**Limitations**:
- 20 거래일 데이터 기준이므로 신규 전략은 점수 불안정
- Entry Score / Exit Efficiency는 minute_bars 의존 — 데이터 누락 시 해당 차원 0점 처리

---

## Dimension 5: Adjustment (조정 제안)

---

### Q13. Strategy Adjustment Recommendations (전략 파라미터 조정 제안)

**Dimension**: Adjustment
**Purpose**: Q1-Q12 분석 결과를 종합하여 전략별 구체적 파라미터 변경을 제안하고, strategy-composer 가드레일로 검증
**Data Sources**: Q1-Q12 결과, `config/strategies.yaml`, strategy-composer 가드레일

**Analysis Steps**:

#### Step 1: 활성 전략 로드 및 아키타입 추론
```python
# strategies.yaml에서 enabled: true 전략 로드
# 전략 이름으로 아키타입 패밀리 추론
# (trend_following, breakout, mean_reversion, intraday_momentum 등)
```

#### Step 2: Q1-Q12 결과에서 메트릭 추출
각 Q 결과에서 핵심 메트릭을 추출하여 조정 트리거 판별:

| Q | 추출 메트릭 | 트리거 조건 | 제안 방향 |
|---|------------|------------|----------|
| Q2 | 조건별 탈락 빈도 | 단일 조건 탈락 > 30% | 스크리너 조건 완화 |
| Q3 | 평균 Entry Score | < 40 | 주문 방식 변경 (limit), 진입 지연 |
| Q4 | 평균 Entry Improvement | > 2% | cooldown_bars 추가 |
| Q5 | SL 청산 건수/평균 PnL | SL 청산 ≥ 2건 & 평균 < -2% | stop_loss_pct 확대 |
| Q6 | 평균 Exit Efficiency | < 50% | trailing 파라미터 조정 |
| Q7 | False Rejection Rate | > 30% | 게이트 임계값 완화 |
| Q12 | Health Score | < 40 (Sick) | 전략 비활성화 |
| Q12 | Health Score | 40-59 (Warn) | 포지션 축소 |

#### Step 3: 가드레일 검증

각 제안을 strategy-composer의 HARD BLOCK 및 아키타입별 범위로 검증:

```python
# HARD BLOCKS (절대 금지 — 제안 불가)
- direction: both on KRX (리테일 숏 불가)
- kill_switch in disabled_gates
- 스윙 SL < 5% (whipsaw trap)
- 인트라데이 SL > 5% (과도한 손실)
- 인트라데이 max_hold/eod_exit 없음
- 스윙 + trailing_stop (trailing_ma 권장)

# 아키타입별 범위 검증
- trend_following: SL 8-15%, max_hold 60-120
- breakout: SL 5-10%, max_hold 30-90
- mean_reversion: SL 5-8%, max_hold 10-30
- intraday_momentum: SL 1.5-3%, max_hold eod
- intraday_reversion: SL 2-3%, max_hold 1-5
```

#### Step 4: 제안 분류

| 분류 | 기준 | 표시 |
|------|------|------|
| 즉시 변경 권장 | Health Score < 40 또는 강한 근거 | ✅ |
| 백테스트 후 변경 | 중간 수준 근거 | ✅ |
| 변경 보류 | 가드레일 위반 또는 근거 부족 | ❌ |

**Output Format**:
```markdown
## 📐 전략 파라미터 조정 제안

> strategy-composer 가드레일 검증 완료. ❌ = HARD BLOCK 위반으로 제안 불가.

### oneil (Breakout · swing · 🟢 Healthy)

| 파라미터 | 현재값 | 제안값 | 근거 | 검증 |
|----------|--------|--------|------|------|
| screener: VOL_SMA_50 | ≥ 50,000 | ≥ 30,000 | Q2: 8/20 놓친 종목이 이 조건에서 탈락 | ✅ 범위 내 |
| risk: stop_loss_pct | 8.0% | 10.0% | Q5: SL 청산 후 반등 비율 45% | ✅ breakout 범위 [5-10%] |

### dbb_vp (Intraday Momentum · intraday · 🟠 Warn)

| 파라미터 | 현재값 | 제안값 | 근거 | 검증 |
|----------|--------|--------|------|------|
| risk: stop_loss_pct | 2.5% | 3.0% | Q5: Premature SL Exit 52% | ✅ intraday 범위 [1.5-3%] |
| ❌ risk: direction | long | both | (제안 불가) | ❌ KRX 리테일 숏 불가 |

### ⚠️ 변경 전 확인사항
1. strategy-composer 스킬의 호환성 매트릭스 확인
2. 백테스트 후 적용 권장
3. 한 번에 1-2개 파라미터만 변경 (A/B 테스트)

### 파라미터 조정 제안 요약
- **즉시 변경 권장**: [파라미터 with strong evidence]
- **백테스트 후 변경**: [파라미터 with moderate evidence]
- **변경 보류**: [파라미터 that hit guardrail or insufficient evidence]
```

**Action Threshold**:
- 즉시 변경: Health Score < 40 (Sick) → `enabled: false`
- 백테스트 후 변경: 2개 이상 Q에서 동일 방향 제안
- 변경 보류: HARD BLOCK 위반 또는 단일 Q 근거만 존재

**Limitations**:
- 아키타입 추론은 전략 이름 기반 휴리스틱 — 수동 매핑이 더 정확
- Q1-Q12 결과가 단일 날짜 기준이므로 장기 추세 미반영
- 스크리너 조건 완화 제안은 구체적 수치 없이 방향만 제시 (조건별 최적값은 백테스트 필요)
- 전략 간 상호작용 (포트폴리오 레벨 최적화) 미반영

---

### Q13-B. Strategy-Level Improvement Recommendations (전략 수준 개선 추천)

**Purpose**: 파라미터 미세조정을 넘어 전략 구조 자체의 개선 방향 추천
**Data Sources**: Q1-Q12 + Q2-B 결과 종합

#### Step 1: 개선 추천 유형

| Type | 설명 | 트리거 조건 |
|------|------|-----------|
| 🔧 조건 완화/강화 | 스크리너 또는 진입/청산 조건 임계값 조정 | Q2 Condition Fail Freq > 30%, Q2-B Combined Pass < 5% |
| 📊 새 지표 추가 | 기존 조건에 보완 지표 추가 | Q1 Hit Rate < 20% & 특정 패턴 미포착 반복 |
| 🔄 조건 구조 변경 | AND → OR 전환, 조건 수 조정, 점수화 | Q2-B 과도한 조건 수 또는 상호 모순 |
| 📡 스크리너 소스 확장 | pykrx 외 KIS 랭킹 API, 외부 데이터 병용 | Q2 놓친 종목이 다른 소스에서 포착 가능 |
| 🏗️ 아키타입 재검토 | 현 시장 환경에 맞는 아키타입인지 평가 | Q8 Regime Alignment < 40% & Q12 Health < 50 |
| ⏱️ 진입/청산 로직 변경 | 주문 타입, 타이밍, cooldown 조정 | Q3 Entry Score < 40, Q6 Exit Eff < 50% |

#### Step 2: 개선 추천 생성

Q1-Q12 + Q2-B 결과를 종합하여 전략별 추천 생성:

```python
recommendations = []

for strategy in strategies:
    # 스크리닝 개선
    if strategy.q1_hit_rate < 20:
        if strategy.q2_top_fail_condition:
            recommendations.append({
                "strategy": strategy.name,
                "type": "🔧 조건 완화",
                "content": f"{strategy.q2_top_fail_condition} 임계값 완화",
                "rationale": f"Q2: 놓친 종목의 {strategy.q2_top_fail_pct}%가 이 조건에서 탈락",
                "expected": f"추가 {strategy.q2_additional_catches}종목 포착 추정",
                "difficulty": "낮음",
            })

    # 조건 현실성
    if strategy.q2b_combined_pass_rate < 5:
        recommendations.append({
            "strategy": strategy.name,
            "type": "🔄 조건 구조 변경",
            "content": f"조건 {strategy.q2b_condition_count}개 → 핵심 {min(5, strategy.q2b_condition_count)}개로 축소",
            "rationale": f"Q2-B: 동시충족률 {strategy.q2b_combined_pass_rate}% (비현실적)",
            "expected": "동시충족률 10%+ 달성, 스크리너 통과 종목 수 3-5배 증가",
            "difficulty": "중간",
        })

    # 아키타입 재검토
    if strategy.q8_regime_alignment < 40 and strategy.q12_health < 50:
        recommendations.append({
            "strategy": strategy.name,
            "type": "🏗️ 아키타입 재검토",
            "content": f"현재 {strategy.archetype} → 시장 환경에 맞는 대안 검토",
            "rationale": f"Q8: Regime Alignment {strategy.q8_regime_alignment}%, Q12: Health {strategy.q12_health}",
            "expected": "시장 적합 아키타입 전환 시 Health +20 기대",
            "difficulty": "높음",
        })

    # 진입/청산 개선
    if strategy.q3_entry_score < 40:
        recommendations.append({
            "strategy": strategy.name,
            "type": "⏱️ 진입 로직 변경",
            "content": "limit 주문 + 5분 지연 진입 또는 market 주문 전환",
            "rationale": f"Q3: Entry Score {strategy.q3_entry_score} (불리한 가격 진입)",
            "expected": "Entry Score +15 개선, 슬리피지 50% 감소",
            "difficulty": "낮음",
        })
```

#### Step 3: 우선순위 매트릭스

| 효과 크기 \ 구현 난이도 | 낮음 | 중간 | 높음 |
|----------------------|------|------|------|
| **큼** (Health +20 이상) | 🔴 즉시 실행 | 🟡 이번 주 | 🟢 백테스트 후 |
| **중간** (Health +10-20) | 🟡 이번 주 | 🟢 백테스트 후 | ⚪ 대기 |
| **작음** (Health +10 미만) | 🟢 백테스트 후 | ⚪ 대기 | ⚪ 대기 |

**Output Format**:
```markdown
### Q13-B. 전략 수준 개선 추천

#### oneil (Breakout · swing · 🟡 Watch)

| 추천 유형 | 내용 | 근거 | 기대 효과 | 난이도 | 우선순위 |
|----------|------|------|----------|--------|---------|
| 🔧 조건 완화 | VOL_SMA_50 배수 1.5→1.2 | Q2: 8/20 탈락 | +5 종목 포착 | 낮음 | 🔴 즉시 |
| 📊 새 지표 | VWAP 확인 추가 | Q1: VWAP 종목 Hit Rate +15% | Hit Rate 30%→45% | 중간 | 🟡 이번 주 |
| 🔄 구조 변경 | 7조건→5조건 (점수화) | Q2-B: 동시충족 2.1% | 충족률 8%+ | 중간 | 🟡 이번 주 |

#### 전체 우선순위 요약
| Priority | Strategy | Type | 내용 |
|----------|----------|------|------|
| 🔴 즉시 | oneil | 🔧 | VOL_SMA_50 배수 하향 |
| 🔴 즉시 | dbb_vp | 🔄 | 조건 수 5→3개 축소 |
| 🟡 이번 주 | oneil | 📊 | VWAP 확인 지표 추가 |
| 🟢 백테스트 후 | vwap_reversal | 🏗️ | Mean Reversion 아키타입 재검토 |
```

---

## Strategy Redesign Notes

### dbb_vp → Momentum Goldilocks
- **이전**: BB(20,2) 하단 터치 + RSI<30 과매도 (순수 평균회귀)
- **현재**: RSI 40-70 (Goldilocks zone) + VWAP 확인 (모멘텀 기반)
- **사유**: 모멘텀 스크리너(거래량 급증 + 등락률 상위)로 선별된 종목에 과매도 진입은 모순. 적정 모멘텀 구간에서 진입하도록 재설계.
- **분석 시 주의**: 이전 dbb_vp 거래 이력과 현재 로직이 다르므로 성과 비교 시 전환 시점 구분 필요.

### vwap_intraday → VWAP Bounce
- **이전**: VWAP 하단 밴드(-2σ) + RSI<30 과매도 (인트라데이 평균회귀)
- **현재**: close≥VWAP + low≤VWAP + RSI 35-65 (VWAP 바운스)
- **사유**: VWAP 터치 후 반등하는 패턴을 포착. 과매도 조건 대신 VWAP 지지 확인.
- **분석 시 주의**: 동일하게 전환 시점 이전/이후 성과 분리 필요.
