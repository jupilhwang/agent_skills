# Schema Reference — strategies.yaml

> `config/strategies.yaml`의 전체 YAML 스키마 레퍼런스.
> 도메인 모델: `src/domain/strategy/strategy_config.py`

---

## 1. Top-Level Structure

```yaml
portfolio:
  # (Optional) Per-strategy capital allocation: each strategy YAML may set `capital_pct: <float>`
  # Validator checks sum of enabled strategies' capital_pct ≤ 100
  # Missing capital_pct is allowed (treated as WARNING, no allocation enforced)

strategies:
  strategy_key:      # 전략 식별자 (snake_case)
    name: "..."
    timeframe: "D" | "5" | "3"
    data_source: pykrx | kis_websocket | kis_rest | kis_ranking
    enabled: true | false
    description: "..."  # 선택
    indicators: { ... }  # 선택 — 전략별 인디케이터 파라미터
    screener: { ... }
    signal: { entry: { ... }, exit: { ... } }
    risk: { ... }
```

---

## 2. Strategy Fields

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| `name` | string | ✅ | 표시 이름 |
| `timeframe` | string | ✅ | `"D"` (일봉), `"5"` (5분봉), `"3"` (3분봉) |
| `data_source` | string | ✅ | 데이터 소스 (아래 참조) |
| `enabled` | bool | ✅ | 활성화 여부 |
| `description` | string | — | 전략 설명 |
| `indicators` | object | — | 전략별 인디케이터 파라미터 오버라이드 |
| `screener` | object | ✅ | 스크리너 설정 |
| `signal` | object | ✅ | 진입/청산 신호 |
| `risk` | object | ✅ | 리스크 파라미터 |
| `capital_pct` | float | — | 선택 — 전략별 자본 배분 % (sum ≤ 100) |

### Data Sources

| 소스 | 설명 | 용도 |
|------|------|------|
| `pykrx` | KRX 전종목 일봉 OHLCV (장 마감 후) | 스윙 전략 스크리닝 |
| `kis_rest` | KIS API REST 분봉 OHLCV (폴링) | 인트라데이 분봉 조회 |
| `kis_ranking` | KIS API 실시간 랭킹 (거래량/등락률/거래대금) | 인트라데이 초기 스크리닝 |
| `kis_websocket` | KIS WebSocket 실시간 체결 tick → Python 분봉 집계 | 인트라데이 신호 감지 (최대 40종목) |

### Indicators Block (선택)

```yaml
indicators:
  vwap:
    source: hlc3
    anchor_type: rolling    # rolling | session
    rolling_period: 20
  vwap_bands:
    std_dev_1: 2.0          # ±2σ 밴드
    std_dev_2: 3.0          # ±3σ 밴드
  bb1:
    period: 20
    stdev: 2.0
    source: close
  rsi:
    period: 14
    overbought: 70
    oversold: 30
  sma:
    periods: [20, 50, 200]
```

---

## 3. Screener Block

```yaml
screener:
  schedule: "07:30"          # 실행 시각 (HH:MM KST)
  max_results: 30            # 최대 결과 수
  data_source: pykrx         # 선택 — 전략 data_source 오버라이드
  max_scan: 0                # 0 = 전종목, >0 = 신규 종목 cap
  exclude_top_market_cap: 100  # 시총 상위 N개 제외 (선택)
  include_only_top: 100        # 시총 상위 N개만 포함 (선택)
  conditions:
    - { indicator: ..., op: ..., value: ... }
```

| 필드 | 타입 | 기본값 | 설명 |
|------|------|--------|------|
| `schedule` | string | — | 실행 시각 (KST) |
| `max_results` | int | 40 | 최대 watchlist 편입 수 |
| `data_source` | string | 전략 data_source | 스크리너 전용 데이터 소스 |
| `max_scan` | int | 0 | 0 = 전종목 스캔 |
| `exclude_top_market_cap` | int | — | 시총 상위 N개 제외 |
| `include_only_top` | int | — | 시총 상위 N개만 포함 |
| `conditions` | list | — | AND 조건 목록 |

---

## 4. Signal Block

### Entry

```yaml
signal:
  entry:
    # 일반 AND 조건
    conditions:
      - { indicator: close, op: gt, value: SMA_50 }
    
    # 또는 scoring 방식
    type: scoring
    threshold: 4
    buy_conditions:
      - { indicator: low, op: lte, value: VWAP_LOWER_2, score: 2 }
    sell_conditions: []    # 롱 전용이면 빈 배열
    
    order_type: limit | market
    risk_pct: 2.0
    time_start: "09:11"   # 선택 (인트라데이)
    time_end: "15:10"      # 선택 (인트라데이)
    once_per_day: true     # 선택
    cooldown_bars: 5       # 선택 — 청산 후 N봉 재진입 금지
```

| 필드 | 타입 | 기본값 | 설명 |
|------|------|--------|------|
| `conditions` | list | — | AND 조건 (일반 방식) |
| `type` | string | — | `scoring` (점수 합산 방식) |
| `threshold` | int | 0 | scoring 최소 점수 |
| `buy_conditions` | list | — | scoring 매수 조건 (각 `score` 포함) |
| `sell_conditions` | list | — | scoring 매도 조건 (롱 전용이면 `[]`) |
| `order_type` | string | `limit` | 주문 유형 |
| `risk_pct` | float | 2.0 | 1회 매매 리스크 비율 (%) |
| `time_start` | string | — | 진입 시작 시각 (인트라데이) |
| `time_end` | string | — | 진입 종료 시각 (인트라데이) |
| `once_per_day` | bool | false | 1일 1회 진입 제한 |
| `cooldown_bars` | int | — | 청산 후 재진입 대기 봉 수 |

### Exit

```yaml
exit:
  any_of:   # OR 조건 — 하나라도 해당 시 청산
    - type: stop_loss
      pct: 8.0
      order_type: market
      tag: sl_exit
    - { indicator: close, op: crosses_below, value: SMA_50,
        order_type: market, tag: sma50_exit }
```

각 exit 항목에 `tag`를 부여하면 Supabase 기록에 청산 사유가 저장됩니다.

---

## 5. Condition Syntax

### Standard Form

```yaml
{ indicator: <indicator>, op: <operator>, value: <value> }
```

추가 필드: `pct` (gte_pct_of), `mult` (gte_mult), `score` (scoring), `order_type`, `tag`

### Special Type Forms

```yaml
# 특수 조건은 type 필드로 구분
- type: pullback_breakout
  min_up_bars: 2
  min_pullback_pct: 0.3
  max_pullback_pct: 3.0
  breakout_ref: swing_high
  once_per_day: true

- type: candle_pattern
  pattern: any_bullish    # hammer | shooting_star | bullish_engulfing | bearish_engulfing | any_bullish | any_bearish
  score: 1                # scoring 방식에서 사용

- type: market_structure
  mode: trending          # trending | ranging
  direction: bullish      # bullish | bearish
  slope_bars: 5
```

---

## 6. All Indicators

### ✅ 구현 완료

| 인디케이터 | 설명 | 용도 |
|-----------|------|------|
| `SMA_N` | 종가 단순이동평균 N기간 | 추세 판단, 정배열 |
| `EMA_N` | 종가 지수이동평균 N기간 | 단기 추세 |
| `VOL_SMA_N` | 거래량 단순이동평균 N기간 | 거래량 기준선 |
| `RSI_N` | RSI N기간 | 과매수/과매도 |
| `ATR_N` | ATR N기간 | 변동성 |
| `ATR_N_PCT` | ATR_N / close × 100 | 변동성 비율 (%) |
| `BB_UPPER_N_M` | 볼린저 밴드 상단 (종가, N기간, M×stdev) | 밴드 상단 |
| `BB_LOWER_N_M` | 볼린저 밴드 하단 (종가, N기간, M×stdev) | 밴드 하단 |
| `BB_UPPER_OPEN_N_M` | 볼린저 밴드 상단 (시가 기반) | 시가 기반 밴드 |
| `BB_LOWER_OPEN_N_M` | 볼린저 밴드 하단 (시가 기반) | 시가 기반 밴드 |
| `HIGHEST_HIGH_N` | N기간 최고가 | 신고가 판단 |
| `HIGHEST_HIGH_N_PREV` | N기간 최고가 [1봉 전] | 전일 기준 신고가 |
| `LOWEST_LOW_N` | N기간 최저가 | 신저가 판단 |
| `VOL_RATIO_N` | 현재 거래량 / VOL_SMA_N | 거래량 배수 |
| `VWAP` | VWAP (hlc3 기반) | 가격 기준선 |
| `VWAP_UPPER_N` | VWAP + N×stdev | VWAP 상단 밴드 |
| `VWAP_LOWER_N` | VWAP - N×stdev | VWAP 하단 밴드 |
| `VWAP_SLOPE` | VWAP 기울기 (현재 - N봉 전) | 추세 방향 |
| `CHANGE_ND` | N일 수익률 (%) | 모멘텀 (예: CHANGE_5D, CHANGE_20D) |
| `bar_count` | 종목 데이터 봉 수 | 최소 이력 필터 |
| `close`, `open`, `high`, `low`, `volume` | OHLCV 기본 필드 | 가격/거래량 |
| `change_rate` | 등락률 (%) | KIS 랭킹 필터 |
| `current_price` | 현재가 | KIS 랭킹 필터 |
| `vol_increase_rate` | 거래량증가율 (%) | KIS 랭킹 필터 |
| `traded_value` | 거래대금 (원) | KIS 랭킹 필터 |
| `abs_change_rate` | 등락률 절대값 (%) | 변동성 필터 |

### 🔮 Future (미구현)

| 인디케이터 | 설명 | 아키타입 |
|-----------|------|---------|
| `MACD_LINE_F_S` | MACD 라인 (Fast-Slow) | MACD Crossover |
| `MACD_SIGNAL_N` | MACD 시그널 라인 (N기간 EMA) | MACD Crossover |
| `MACD_HIST` | MACD 히스토그램 (LINE - SIGNAL) | MACD Crossover |
| `STOCH_K_N_M` | Stochastic %K (N기간, M smoothing) | Stochastic Oscillator |
| `STOCH_D_N_M` | Stochastic %D (N기간, M smoothing) | Stochastic Oscillator |
| `ADX_N` | ADX (N기간) | ADX Trend Filter |
| `DI_PLUS_N` | +DI (N기간) | ADX Trend Filter |
| `DI_MINUS_N` | -DI (N기간) | ADX Trend Filter |
| `PSAR` | Parabolic SAR | Parabolic SAR |
| `ICHI_TENKAN_N` | 일목균형표 전환선 | Ichimoku Cloud |
| `ICHI_KIJUN_N` | 일목균형표 기준선 | Ichimoku Cloud |
| `ICHI_SENKOU_A` | 일목균형표 선행스팬 A | Ichimoku Cloud |
| `ICHI_SENKOU_B` | 일목균형표 선행스팬 B | Ichimoku Cloud |
| `ICHI_CHIKOU` | 일목균형표 후행스팬 | Ichimoku Cloud |
| `DONCHIAN_HIGH_N` | 돈치안 채널 상단 (N기간) | Donchian Channel |
| `DONCHIAN_LOW_N` | 돈치안 채널 하단 (N기간) | Donchian Channel |
| `HA_OPEN` | Heikin-Ashi 시가 | HA Reversal |
| `HA_CLOSE` | Heikin-Ashi 종가 | HA Reversal |
| `HA_HIGH` | Heikin-Ashi 고가 | HA Reversal |
| `HA_LOW` | Heikin-Ashi 저가 | HA Reversal |
| `FIB_LEVEL` | 피보나치 되돌림 (swing H/L 기반) | 피보나치 전략 |

---

## 7. All Operators

| 연산자 | 문법 | 예시 |
|--------|------|------|
| `gt` | `{indicator, op: gt, value}` | `{indicator: close, op: gt, value: SMA_50}` |
| `gte` | `{indicator, op: gte, value}` | `{indicator: RSI_14, op: gte, value: 35}` |
| `lt` | `{indicator, op: lt, value}` | `{indicator: RSI_14, op: lt, value: 30}` |
| `lte` | `{indicator, op: lte, value}` | `{indicator: low, op: lte, value: BB_LOWER_20_2}` |
| `eq` | `{indicator, op: eq, value}` | `{indicator: direction, op: eq, value: "long"}` |
| `in_range` | `{indicator, op: in_range, value: [min, max]}` | `{indicator: RSI_14, op: in_range, value: [35, 80]}` |
| `not_in_range` | `{indicator, op: not_in_range, value: [min, max]}` | `{indicator: RSI_14, op: not_in_range, value: [35, 65]}` |
| `gte_pct_of` | `{indicator, op: gte_pct_of, value, pct}` | `{indicator: close, op: gte_pct_of, value: HIGHEST_HIGH_20, pct: 95.0}` |
| `gte_mult` | `{indicator, op: gte_mult, value, mult}` | `{indicator: volume, op: gte_mult, value: VOL_SMA_50, mult: 1.2}` |
| `crosses_above` | `{indicator, op: crosses_above, value}` | `{indicator: close, op: crosses_above, value: SMA_50}` |
| `crosses_below` | `{indicator, op: crosses_below, value}` | `{indicator: close, op: crosses_below, value: SMA_50}` |
| `consecutive_below` | trailing_ma exit에서 사용 | `consecutive_bars: 2` (trailing_ma 블록 내) |

---

## 8. All Special Types

### trendmeter

TrendMeter 6점 합산 (leader 전략 전용). 현재 S3 정배열이 5/6점을 검증하므로 제거됨.

```yaml
- type: trendmeter
  threshold: 5
  # 점수: close>SMA20 + close>SMA50 + close>SMA200 + SMA20>SMA50 + SMA50>SMA200 + close>close[20]
```

### orb (Opening Range Breakout)

```yaml
- type: orb
  capture_minutes: 10    # 09:00~09:10 첫 N분봉
  # 결과: ORB 고점/저점 기준선 설정
```

### pullback_breakout

```yaml
- type: pullback_breakout
  min_up_bars: 2           # 스윙고점 형성 최소 상승봉
  min_pullback_pct: 0.3    # 최소 눌림 깊이 (%)
  max_pullback_pct: 3.0    # 최대 눌림 깊이 (%)
  breakout_ref: swing_high # swing_high | orb_high
  once_per_day: true
```

### scoring

```yaml
type: scoring
threshold: 4
buy_conditions:
  - { indicator: low, op: lte, value: VWAP_LOWER_2, score: 2 }
  - { indicator: RSI_14, op: lte, value: 35, score: 1 }
  - { type: candle_pattern, pattern: any_bullish, score: 1 }
sell_conditions: []  # 롱 전용
```

### rsi_triple_peak

```yaml
- type: rsi_triple_peak
  direction: overbought    # overbought | oversold
  threshold: 70            # RSI 피크 기준
  # RSI가 반대 방향(50 교차)으로 넘어가면 카운트 리셋
```

### disparity_divergence

```yaml
- type: disparity_divergence
  direction: bullish       # bullish: 가격 신저가 + 이격도 상승
  sma_period: 20           # 이격도 = (close / SMA_N - 1) × 100
```

### vwap_zone

```yaml
- type: vwap_zone
  zone: near_hvn           # near_hvn | near_lvn
  near_mult: 1.0           # VWAP ± ATR × near_mult
  far_mult: 2.0            # VWAP ± ATR × far_mult
```

### candle_pattern

```yaml
- type: candle_pattern
  pattern: any_bullish     # hammer | shooting_star | bullish_engulfing | bearish_engulfing | any_bullish | any_bearish
  direction: bullish       # bullish | bearish
  score: 1                 # scoring 방식에서 사용
```

### market_structure

```yaml
- type: market_structure
  mode: trending           # trending | ranging
  direction: bullish       # bullish | bearish
  slope_bars: 5            # 기울기 계산 기간
```

---

## 9. Exit Types

| 타입 | 필드 | 설명 |
|------|------|------|
| `stop_loss` | `pct`, `order_type`, `tag` | 진입가 대비 N% 손절 |
| `take_profit` | `pct`, `order_type`, `tag` | 진입가 대비 N% 익절 |
| `take_profit_band` | `indicator`, `order_type`, `tag` | 인디케이터 값 기반 익절 |
| `trailing_ma` | `indicator`, `consecutive_bars`, `tag` | MA N봉 연속 이탈 시 청산 |
| `trailing_stop` | `pct`, `order_type`, `tag` | 고점 대비 N% 트레일링 스탑 |
| `eod_exit` | `time`, `order_type`, `tag` | 장마감 강제 청산 |
| `max_hold` | `bars` 또는 `days`, `order_type`, `tag` | 최대 보유 기간 |
| `opposite_signal` | `threshold`, `tag` | 반대 방향 점수 ≥ threshold 시 청산 |

### Exit Examples

```yaml
exit:
  any_of:
    - type: stop_loss
      pct: 8.0
      order_type: market
      tag: sl_exit

    - type: trailing_ma
      indicator: SMA_50
      consecutive_bars: 2
      order_type: market
      tag: trail_exit

    - { indicator: close, op: lt, value: SMA_200,
        order_type: market, tag: filter_exit }

    - type: eod_exit
      time: "15:10"
      order_type: market
      tag: eod_exit

    - type: max_hold
      bars: 60
      order_type: market
      tag: max_hold_exit
```

---

## 10. Risk Block

```yaml
risk:
  stop_loss_pct: 8.0           # 손절 % (❌ exit.stop_loss.pct와 일치 필수)
  risk_pct_per_trade: 2.0      # 1회 매매 계좌 리스크 (%)
  trailing_ma_period: 50       # 트레일링 MA 기간
  trailing_bars: 2             # 트레일링 이탈 확인 봉 수
  take_profit_pct: 5.0         # 익절 % (선택)
  trailing_pct: 1.5            # 트레일링 스탑 % (선택)
  eod_exit_time: "15:10"       # EOD 청산 시각 (선택)
  once_per_day: true           # 1일 1회 제한 (선택)
  direction: "long"            # "long" | "both" (❌ KRX에서 both 금지)
  price_buffer_pct: 0.1        # 지정가 슬리피지 버퍼 (%)
  disabled_gates:              # 비활성화할 리스크 게이트
    - daily_loss_limit
    - position_limit
    - duplicate_signal
    - trading_hours
    - liquidity
    # ❌ kill_switch, position_exists는 절대 비활성화 금지
  min_cnqn_rate: 70            # 체결강도 최소 기준
  min_volume: 10000            # 최소 거래량 (0 = 비활성)
  max_spread_bps: 100          # 최대 스프레드 bps (0 = 비활성)
```

| 필드 | 타입 | 기본값 | 유효 범위 |
|------|------|--------|----------|
| `stop_loss_pct` | Decimal | 8.0 | 1.0~20.0 |
| `risk_pct_per_trade` | Decimal | 2.0 | 0.5~5.0 |
| `trailing_ma_period` | int | — | 5~200 |
| `trailing_bars` | int | 2 | 1~10 |
| `take_profit_pct` | Decimal | — | 1.0~50.0 |
| `trailing_pct` | Decimal | — | 0.5~10.0 |
| `eod_exit_time` | string | — | "HH:MM" (KST) |
| `once_per_day` | bool | false | — |
| `direction` | string | "long" | "long", "both" |
| `price_buffer_pct` | Decimal | 0.1 | 0.0~1.0 |
| `min_cnqn_rate` | Decimal | 70 | 0~100 |
| `min_volume` | int | 0 | 0 = 비활성 |
| `max_spread_bps` | Decimal | 0 | 0 = 비활성 |

---

## 11. Partial Exit (⚠️ 현재 미구현)

> 모든 청산은 전량 청산으로 처리됩니다. 아래는 향후 구현 예정 스키마입니다.

```yaml
risk:
  partial_exit:
    tp1_close_pct: 50        # TP 도달 시 포지션의 N% 청산
    tp2_trigger: trailing    # 나머지 물량 2차 청산 트리거
                             # trailing | eod | vwap_reversal | opposite_signal
    sl_full_close: true      # 손절은 항상 전량 청산 (기본값)
```

| 필드 | 타입 | 설명 |
|------|------|------|
| `tp1_close_pct` | int | TP1 도달 시 청산 비율 (%) |
| `tp2_trigger` | string | 나머지 물량 청산 트리거 |
| `sl_full_close` | bool | 손절 시 전량 청산 여부 |
