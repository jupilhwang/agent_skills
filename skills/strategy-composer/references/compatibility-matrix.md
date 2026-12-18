# Compatibility Matrix — 아키타입 호환성

> 전략 구성 시 아키타입, 진입/청산, 스크리너/진입 간 호환성을 확인하는 매트릭스.
> ✅ 호환 | ⚠️ 주의 | ❌ 비호환

---

## 1. Archetype × Archetype Matrix

주 아키타입(행) + 보조 필터(열) 조합의 호환성.

| | MA Align | MACD | Ichimoku | ADX | PSAR | New High | Donchian | BB Squeeze | VWAP Rev | BB Rev | RSI Div | Stoch | Pullback | VWAP Intra | HA Rev | ORB Pure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MA Align** | — | ✅ | ⚠️ | ✅ | ⚠️ | ✅ | ⚠️ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **MACD** | ✅ | — | ⚠️ | ✅ | ⚠️ | ✅ | ⚠️ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **Ichimoku** | ⚠️ | ⚠️ | — | ✅ | ⚠️ | ⚠️ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ⚠️ | ❌ |
| **ADX** | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **PSAR** | ⚠️ | ⚠️ | ⚠️ | ✅ | — | ⚠️ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ⚠️ | ❌ |
| **New High** | ✅ | ✅ | ⚠️ | ✅ | ⚠️ | — | ⚠️ | ⚠️ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **Donchian** | ⚠️ | ⚠️ | ⚠️ | ✅ | ⚠️ | ⚠️ | — | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ⚠️ | ❌ |
| **BB Squeeze** | ⚠️ | ⚠️ | ❌ | ⚠️ | ❌ | ⚠️ | ❌ | — | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ⚠️ | ❌ |
| **VWAP Rev** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | — | ✅ | ✅ | ✅ | ❌ | ✅ | ⚠️ | ❌ |
| **BB Rev** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | — | ✅ | ✅ | ❌ | ✅ | ⚠️ | ❌ |
| **RSI Div** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | — | ✅ | ❌ | ⚠️ | ⚠️ | ❌ |
| **Stoch** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | — | ❌ | ⚠️ | ⚠️ | ❌ |
| **Pullback** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | — | ❌ | ⚠️ | ⚠️ |
| **VWAP Intra** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | ⚠️ | ⚠️ | ❌ | — | ⚠️ | ❌ |
| **HA Rev** | ✅ | ✅ | ⚠️ | ✅ | ⚠️ | ✅ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | ⚠️ | — | ⚠️ |
| **ORB Pure** | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ⚠️ | ❌ | ⚠️ | — |

**읽는 법**: 행 = 주 아키타입, 열 = 보조 필터. HA Rev는 거의 모든 아키타입의 확인 필터로 사용 가능 (⚠️~✅).

---

## 2. Entry × Exit Compatibility

| Entry 타입 | Compatible Exits | Incompatible Exits |
|-----------|-----------------|-------------------|
| **Trend Following** (MA, MACD, Ichimoku, ADX, PSAR) | `trailing_ma`, `trailing_stop`, structure break (`close < SMA_200`), `max_hold` (60~120봉) | ❌ `eod_exit` (추세를 죽임), ❌ tight `take_profit` (추세 수익 제한) |
| **Breakout** (New High, Donchian, BB Squeeze) | `trailing_stop`, `crosses_below` MA, `max_hold` (30~90봉), `stop_loss` | ❌ `eod_exit` (스윙 돌파에 부적합), ❌ BB upper `take_profit_band` (돌파 수익 제한) |
| **Mean Reversion** (VWAP Rev, BB Rev, RSI Div, Stoch) | `take_profit` (고정 %), `take_profit_band` (밴드 상단), `max_hold` (10~30봉), `trailing_ma` (단기) | ❌ `trailing_stop` (빠른 회귀를 기대하는데 추세 이탈로 나감) |
| **Intraday Momentum** (Pullback, ORB Pure) | `eod_exit`, `trailing_stop`, `take_profit`, `max_hold` (당일) | ❌ `trailing_ma` 장기 (인트라데이에 부적합) |
| **Intraday Reversion** (VWAP Intra, BB Rev intraday) | `take_profit_band`, `trailing_ma` (단기), `max_hold` (1~5일) | ❌ `trailing_stop` (빠른 회귀 기대) |

---

## 3. Screener ↔ Entry Coherence Rules

| 규칙 | 설명 | 예시 |
|------|------|------|
| **스크리너 ⊇ 진입** | 스크리너는 진입의 superset (더 느슨) | 스크리너: `RSI < 40`, 진입: `RSI < 30` ✅ |
| **방향 일치** | 스크리너와 진입의 추세 방향이 같아야 함 | 스크리너: MA 정배열, 진입: MA 정배열 ✅ |
| ❌ **아키타입 패밀리 충돌** | 스크리너와 진입이 **서로 다른 패밀리 논리**를 사용 | ❌ 스크리너: RSI 과매도 (mean reversion), 진입: 신고가 돌파 (breakout) — 회귀 후보에서 돌파를 찾는 모순 |
| ❌ **모멘텀 스크리너 + 평균회귀 진입** | 모멘텀으로 선별(거래량 급증, 등락률 상위)한 종목에 과매도 진입(RSI<30) = 모순 | ❌ 스크리너: `change_rate ≥ 3%` + `vol_increase_rate ≥ 30%` → 진입: `RSI < 30` — 모멘텀 종목에서 과매도를 찾는 모순. ✅ 대안: RSI 40-70 (Goldilocks) 또는 VWAP 바운스 |
| ✅ **추세 내 눌림목 (정상)** | Mean Reversion은 상승 추세 필터 + 과매도 진입이 **의도된 패턴** | 스크리너: `SMA_50 > SMA_200` (정배열 확인) → 진입: `RSI < 30` (과매도 반전) ✅ — 추세 내 눌림목 매수 |
| **유동성 필터** | 스크리너에서 유동성 확보 (진입에서 반복 불필요) | 스크리너: `VOL_SMA_50 ≥ 50000` ✅ |
| ⚠️ **스크리너 > 진입** | 스크리너가 진입보다 엄격하면 후보가 부족 | 스크리너: `RSI < 25`, 진입: `RSI < 35` ⚠️ |

### Family별 스크리너 패턴

| Family | 스크리너 핵심 조건 | 진입 핵심 조건 |
|--------|-------------------|---------------|
| Trend Following | MA 정배열 + 유동성 + 모멘텀 | 정배열 재확인 + 거래량 서지 |
| Breakout | MA 위 + 신고가 근접 + 유동성 | 신고가 돌파 + 거래량 서지 |
| Mean Reversion | 유동성 + 변동성 + 정배열(상승 추세 내 pullback) | 과매도 지표 + 반전 패턴 |
| Intraday | 등락률 + 거래량증가율 + 최소 가격 | 상태 머신 / 밴드 터치 + RSI |

---

## 4. Risk Parameter Guidelines by Archetype

| 아키타입 | SL 범위 | TP 범위 | Trailing | Max Hold | 비고 |
|---------|---------|---------|----------|----------|------|
| **Trend Following (swing)** | 8~15% | None (추세 유지) | `trailing_ma` SMA_50, 2봉 | 60~120봉 | 추세를 살려야 하므로 SL 넓게 |
| **MACD Crossover (swing)** | 8~12% | None | `trailing_ma` SMA_50, 2봉 | 60~90봉 | MACD 역전환이 주 청산 |
| **Ichimoku (swing)** | 10~15% | None | 기준선 이탈 | 90~120봉 | 구름 이탈이 주 청산 |
| **ADX Trend (swing)** | 8~12% | None | `trailing_ma` + DI 역전 | 60~90봉 | ADX 하락이 추세 약화 신호 |
| **Parabolic SAR (swing)** | 8~12% | None | PSAR 반전 | 60봉 | PSAR 자체가 trailing |
| **Breakout (swing)** | 5~10% | Optional | `crosses_below` MA | 30~90봉 | 돌파 실패 시 빠른 손절 |
| **Donchian (swing)** | 5~10% | None | 10일 채널 하단 | 60봉 | 터틀 규칙 |
| **BB Squeeze (swing)** | 5~10% | Optional | `trailing_ma` SMA_50 | 60봉 | 변동성 확장 추종 |
| **Mean Reversion (swing)** | 5~8% | 3~10% | `trailing_ma` SMA_20, 3봉 | 10~30봉 | 빠른 회귀 기대 |
| **Mean Reversion (intraday)** | 2~3% | Band target | None | eod 또는 1~5일 | 밴드 상단이 TP |
| **Intraday Pullback** | 1.5~3% | 3~7% | `trailing_stop` 1~2% | eod | 모멘텀 재개 추종 |
| **VWAP Intraday** | 2~3% | Band target | `trailing_ma` SMA_20 | eod 또는 1~5일 | VWAP 상단이 TP |
| **HA Reversal (intraday)** | 2~3% | Band target | HA 약세 전환 | eod | 확인 필터 전용 |
| **ORB Pure (intraday)** | 1.5~2.5% | 3~5% | `trailing_stop` 1% | eod | 오전 한정 |

---

## 5. Forbidden Combinations (HARD BLOCKS)

| ❌ 금지 조합 | 이유 |
|-------------|------|
| Trend Following 진입 + Mean Reversion 청산 | "추세를 믿고 들어갔는데 반대로 나간다" — 추세 수익을 밴드 상단에서 잘라버림 |
| Mean Reversion 진입 + Trailing stop 청산 | "평균 회귀를 기대하는데 추세 이탈로 나간다" — 회귀 전 noise에 청산됨 |
| Breakout 진입 + BB upper take_profit | "돌파를 기대하는데 밴드가 막는다" — 돌파 모멘텀을 밴드 상단에서 차단 |
| Intraday timeframe (5/15/30/60) + 시간 경계 없음 | "당일 전략인데 무한 보유" — `eod_exit` 또는 `max_hold` 필수 |
| HA 단독 진입 신호 | "HA는 필터용이지 단독 신호가 아님" — V5 교훈: 횡보장 false signal 과다 |
| 복수 scoring 시스템 | "점수 체계가 꼬인다" — 하나의 전략에 하나의 scoring만 |
| ADX 단독 진입 (방향 필터 없음) | "ADX는 추세 강도이지 방향이 아님" — DI+/DI- 또는 MA로 방향 확인 필수 |
| `direction: both` on KRX | "KRX 리테일은 숏 불가" — 항상 `direction: "long"` |
| `risk.stop_loss_pct ≠ exit.stop_loss.pct` | "리스크 계산과 실제 청산 기준 불일치" — 양쪽 동일 값 유지 |
| `disabled_gates`에 `kill_switch` | "긴급 정지 비활성화 = 시스템 안전장치 제거" — 절대 금지 |
| `disabled_gates`에 `position_exists` | "포지션 검증 비활성화 = 중복 매수 위험" — 절대 금지 |
| 스윙 `stop_loss_pct < 5%` | "스윙 전략에 너무 타이트한 SL = whipsaw trap" — 최소 5% |
| 인트라데이 `stop_loss_pct > 5%` | "인트라데이에 너무 넓은 SL = 과도한 손실" — 최대 5% |
| 전략별 `capital_pct` 합계 > 100% | "자본 배분 초과 = 레버리지" — 합계 ≤ 100% |
| `type: scoring` + 일반 AND 조건 혼합 | "scoring과 AND 조건이 같은 entry에 공존" — scoring이면 `buy_conditions`만 사용 |
| **모멘텀 스크리너 + 평균회귀 진입** | "거래량 급증/등락률 상위로 선별한 종목에 RSI<30 과매도 진입 = 모순" — 스크리너 논리와 진입 논리의 아키타입이 일치해야 함. 모멘텀 스크리너 → 모멘텀 진입 (RSI 40-70, VWAP 확인 등) |
