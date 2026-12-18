# Metrics Glossary — 전략 분석 메트릭 정의

> 30+ 메트릭 정의, 공식, 임계값, 조치 가이드

---

## Quick Reference Table

| # | Metric | Formula | Good | Warning | Q | Dimension |
|---|--------|---------|------|---------|---|-----------|
| 1 | Hit Rate | screened∩traded / screened | >30% | <15% | Q1 | Screening |
| 2 | Precision | profitable_trades / traded_from_screen | >50% | <30% | Q1 | Screening |
| 3 | Recall | traded_winners / all_winners | >20% | <10% | Q1 | Screening |
| 4 | Opportunity Cost | avg_change% of missed_winners | <5% | >15% | Q2 | Screening |
| 5 | Condition Fail Frequency | fail_count / total_missed per condition | — | >40% | Q2 | Screening |
| 6 | Entry Score | (day_high - entry) / (day_high - day_low) × 100 | >60 | <40 | Q3 | Execution |
| 7 | MAE | (entry - min_low_after) / entry × 100 | <1% | >SL×0.5 | Q3 | Execution |
| 8 | MFE | (max_high_after - entry) / entry × 100 | >TP | <SL | Q3 | Execution |
| 9 | Entry Improvement | (entry - best_price) / entry × 100 | <0.5% | >1.0% | Q4 | Execution |
| 10 | Delay Impact | (entry - delayed_price) / entry × 100 | — | — | Q4 | Execution |
| 11 | Exit Efficiency | realized_pnl / MFE × 100 | >70% | <50% | Q6 | Execution |
| 12 | Left on Table | (best_exit - actual_exit) / entry × 100 | <1% | >2% | Q6 | Execution |
| 13 | Premature Exit Rate | premature_exits / total_exits × 100 | <30% | >50% | Q5 | Execution |
| 14 | Exit Reason Distribution | count per exit_reason / total | — | — | Q5 | Execution |
| 15 | False Rejection Rate | false_rejects / total_rejects × 100 | <20% | >40% | Q7 | Risk |
| 16 | False Acceptance Rate | losing_trades / total_accepted × 100 | <40% | >60% | Q7 | Risk |
| 17 | Gate Kill Ratio | rejections_per_gate / total_signals | — | >50% | Q7 | Risk |
| 18 | Rejected Alpha | sum(change% of false_rejects) | <daily_pnl | >daily_pnl | Q7 | Risk |
| 19 | Regime Alignment | trades_in_favorable_regime / total × 100 | >60% | <40% | Q8 | Risk |
| 20 | Concentration Score | peak_positions / max_allowed | <80% | >100% | Q9 | Risk |
| 21 | Capital Utilization | used_capital / allocated_capital × 100 | 50-80% | <30% or >95% | Q9 | Risk |
| 22 | Cross-Strategy Overlap | overlapping_tickers count | 0-1 | >3 | Q9 | Risk |
| 23 | Avg Slippage | avg(abs(entry - signal) / signal × 100) | <0.3% | >0.5% | Q10 | Risk |
| 24 | Fill Rate | filled_orders / total_orders × 100 | >90% | <70% | Q10 | Risk |
| 25 | Slippage Drag | total_slippage_cost / total_pnl × 100 | <10% | >30% | Q10 | Risk |
| 26 | Slippage-Adjusted PnL | raw_pnl + slippage_correction | — | — | Q10 | Risk |
| 27 | Profitability Score | weighted(win_rate, avg_pnl) | >24/30 | <16/30 | Q12 | Health |
| 28 | Consistency Score | weighted(profit_factor, max_dd) | >24/30 | <16/30 | Q12 | Health |
| 29 | Risk Score | weighted(sharpe, slippage) | >16/20 | <10/20 | Q12 | Health |
| 30 | Efficiency Score | weighted(entry_score, exit_eff) | >16/20 | <10/20 | Q12 | Health |
| 31 | Health Score | sum(Profit+Consist+Risk+Effic) | >80 | <60 | Q12 | Health |
| 32 | Current Streak | consecutive W or L count | — | Loss >5 | Q11 | Health |
| 33 | Best Time Slot | slot with highest avg_pnl | — | — | Q11 | Health |
| 34 | Worst Time Slot | slot with lowest avg_pnl | — | — | Q11 | Health |
| 35 | Day-of-Week Edge | max(day_pnl) - min(day_pnl) | <1%p | >3%p | Q11 | Health |

---

## Expanded Definitions

### Screening Metrics

---

#### Hit Rate
- **Formula**: `count(screened ∩ traded) / count(screened) × 100`
- **Data Source**: `screener_runs.tickers_found`, `trades.ticker`
- **Good Value**: >30% — 스크리너가 실제 거래 기회를 잘 포착
- **Warning Value**: <15% — 스크리너 조건이 너무 넓거나 리스크 게이트가 과도
- **Action**: 15% 미만 시 스크리너 조건 강화 또는 리스크 게이트 완화 검토

#### Precision
- **Formula**: `count(profitable_trades from screened) / count(traded from screened) × 100`
- **Data Source**: `screener_runs.tickers_found`, `trades.ticker`, `trades.pnl`
- **Good Value**: >50% — 스크리닝된 종목의 절반 이상이 수익
- **Warning Value**: <30% — 스크리너가 수익 종목을 잘 구분하지 못함
- **Action**: 30% 미만 시 스크리너에 추가 필터 (모멘텀, 거래량 등) 검토

#### Recall
- **Formula**: `count(traded_winners) / count(all_daily_winners above threshold) × 100`
- **Data Source**: `trades.ticker`, `trades.pnl`, `daily_bars`
- **Good Value**: >20% — 당일 상승 종목의 20% 이상 포착
- **Warning Value**: <10% — 대부분의 기회를 놓침
- **Action**: 10% 미만 시 스크리너 조건 완화 (Q2 Missed Opportunity와 연계)

#### Opportunity Cost
- **Formula**: `avg(change_pct of missed_winners)` — 미스크리닝 상위 종목의 평균 상승률
- **Data Source**: `daily_bars`, `screener_runs`
- **Good Value**: <5% — 놓친 기회의 평균 상승폭이 작음
- **Warning Value**: >15% — 큰 상승 종목을 체계적으로 놓침
- **Action**: 15% 초과 시 Q2 조건별 탈락 분석 후 가장 빈번한 탈락 조건 완화

#### Condition Fail Frequency
- **Formula**: `count(fail for condition_i) / count(total_missed) × 100` — 조건별
- **Data Source**: `daily_bars` (Python 재평가), `config/strategies.yaml`
- **Good Value**: 특정 조건에 집중되지 않음 (균등 분포)
- **Warning Value**: 단일 조건 >40% — 해당 조건이 병목
- **Action**: 40% 초과 조건의 임계값 미세 조정 (예: RSI 범위 확대, 거래량 기준 하향)

---

### Execution Metrics

---

#### Entry Score
- **Formula**: `(day_high - entry_price) / (day_high - day_low) × 100`
- **Data Source**: `trades.entry_price`, `minute_bars` (당일 OHLC)
- **Good Value**: >60 — 당일 범위의 하위 40%에서 진입 (유리)
- **Warning Value**: <40 — 당일 범위의 상위 60%에서 진입 (불리)
- **Action**: 40 미만 시 limit 주문 가격 조정, 진입 시점 지연 검토
- **Note**: 100 = 최저가 진입 (이론적 최적), 0 = 최고가 진입 (최악)

#### MAE (Maximum Adverse Excursion)
- **Formula**: `(entry_price - min(low after entry)) / entry_price × 100`
- **Data Source**: `trades.entry_price`, `minute_bars.low`
- **Good Value**: <1% — 진입 후 하락폭이 작음
- **Warning Value**: >stop_loss_pct × 0.5 — 손절에 근접하는 하락 빈번
- **Action**: MAE가 SL의 50% 이상이면 진입 타이밍 개선 또는 SL 확대 검토

#### MFE (Maximum Favorable Excursion)
- **Formula**: `(max(high after entry) - entry_price) / entry_price × 100`
- **Data Source**: `trades.entry_price`, `minute_bars.high`
- **Good Value**: >take_profit_pct — TP 도달 가능한 상승폭 존재
- **Warning Value**: <stop_loss_pct — 상승폭이 SL보다 작음 (R:R 불리)
- **Action**: MFE < SL이 빈번하면 전략의 방향성 자체 재검토

#### Entry Improvement
- **Formula**: `(entry_price - best_price_during_hold) / entry_price × 100`
- **Data Source**: `trades.entry_price`, `minute_bars.low`
- **Good Value**: <0.5% — 진입가가 거의 최적
- **Warning Value**: >1.0% — 더 좋은 가격이 1% 이상 존재
- **Action**: 1% 초과 시 limit 주문 가격을 signal_price 대비 하향 조정

#### Delay Impact
- **Formula**: `(entry_price - price_after_N_minutes) / entry_price × 100`
- **Data Source**: `trades.entry_price`, `minute_bars.close` (N분 후)
- **Good Value**: 양수 = 지연 시 더 좋은 가격 (개선)
- **Warning Value**: 음수 = 지연 시 더 나쁜 가격 (악화)
- **Action**: 일관되게 양수면 진입 지연 로직 도입 검토

#### Exit Efficiency
- **Formula**: `(exit_price - entry_price) / (MFE_price - entry_price) × 100`
- **Data Source**: `trades.entry_price`, `trades.exit_price`, `minute_bars.high`
- **Good Value**: >70% — MFE의 70% 이상 실현
- **Warning Value**: <50% — 수익의 절반 이상을 놓침
- **Action**: 50% 미만 시 trailing_stop 파라미터 타이트하게 조정
- **Note**: 수익 거래만 대상 (손실 거래는 의미 없음)

#### Left on Table
- **Formula**: `(best_exit_price - actual_exit_price) / entry_price × 100`
- **Data Source**: `trades.exit_price`, `minute_bars.high`
- **Good Value**: <1% — 최적 대비 1% 미만 차이
- **Warning Value**: >2% — 2% 이상의 수익을 테이블에 남김
- **Action**: 2% 초과 시 take_profit 상향 또는 partial_exit 도입

#### Premature Exit Rate
- **Formula**: `count(exits where post_exit_high > exit_price) / total_exits × 100`
- **Data Source**: `trades.exit_price`, `minute_bars.high` (청산 후 30분)
- **Good Value**: <30% — 대부분의 청산이 적절
- **Warning Value**: >50% — 절반 이상이 조기 청산
- **Action**: 50% 초과 시 청산 조건 완화 (SL 확대, trailing 완화)

#### Exit Reason Distribution
- **Formula**: `count(exit_reason_i) / total_exits × 100` — 사유별
- **Data Source**: `trades.exit_reason`
- **Good Value**: tp_exit > sl_exit (수익 청산이 손절보다 많음)
- **Warning Value**: sl_exit > 60% — 대부분 손절로 청산
- **Action**: sl_exit 비율 높으면 진입 조건 강화 또는 SL 확대

---

### Risk Metrics

---

#### False Rejection Rate
- **Formula**: `count(rejected signals where actual_change > 0) / total_rejected × 100`
- **Data Source**: `signals.route_action`, `daily_bars`
- **Good Value**: <20% — 거절의 80% 이상이 정확
- **Warning Value**: >40% — 수익 기회를 과도하게 거절
- **Action**: 40% 초과 시 해당 게이트 임계값 완화

#### False Acceptance Rate
- **Formula**: `count(accepted signals that lost) / total_accepted × 100`
- **Data Source**: `signals.route_action`, `trades.pnl`
- **Good Value**: <40% — 수용 신호의 60% 이상이 수익
- **Warning Value**: >60% — 수용 신호의 대부분이 손실
- **Action**: 60% 초과 시 리스크 게이트 강화 또는 스크리너 조건 강화

#### Gate Kill Ratio
- **Formula**: `rejections_by_gate / total_signals × 100` — 게이트별
- **Data Source**: `signals.route_reason`
- **Good Value**: 각 게이트 <30% — 적절한 필터링
- **Warning Value**: 단일 게이트 >50% — 해당 게이트가 과도하게 차단
- **Action**: 50% 초과 게이트의 임계값 조정 또는 `disabled_gates`에 추가 검토

#### Rejected Alpha
- **Formula**: `sum(actual_change_pct for false_rejected signals)`
- **Data Source**: `signals`, `daily_bars`
- **Good Value**: < 당일 실현 PnL — 게이트가 보호하는 가치가 더 큼
- **Warning Value**: > 당일 실현 PnL — 게이트가 수익보다 기회비용이 큼
- **Action**: Rejected Alpha > 실현 PnL이면 게이트 전면 재검토

#### Regime Alignment
- **Formula**: `trades_in_favorable_regime / total_trades × 100`
- **Data Source**: `trades`, `daily_bars` (069500, 229200)
- **Good Value**: >60% — 유리한 시장 환경에서 주로 거래
- **Warning Value**: <40% — 불리한 환경에서 거래 비율 높음
- **Action**: 40% 미만 시 regime 필터 추가 (trending_down 시 진입 제한)

#### Concentration Score
- **Formula**: `peak_concurrent_positions / max_allowed_positions × 100`
- **Data Source**: `positions`
- **Good Value**: <80% — 포지션 한도 내 여유
- **Warning Value**: >100% — 한도 초과 (시스템 오류 가능)
- **Action**: 100% 초과 시 포지션 한도 로직 점검

#### Capital Utilization
- **Formula**: `used_capital / allocated_capital × 100` — 전략별
- **Data Source**: `positions`, `config/strategies.yaml` (전략별 capital 설정)
- **Good Value**: 50-80% — 적절한 자본 활용
- **Warning Value**: <30% (미활용) 또는 >95% (과도)
- **Action**: <30% 시 스크리너 조건 완화, >95% 시 포지션 사이즈 축소

#### Cross-Strategy Overlap
- **Formula**: 동일 종목을 2개 이상 전략에서 동시 보유한 건수
- **Data Source**: `positions`
- **Good Value**: 0-1건 — 전략 간 독립성 유지
- **Warning Value**: >3건 — 종목 집중 리스크
- **Action**: 3건 초과 시 전략 간 종목 중복 필터 추가

#### Avg Slippage
- **Formula**: `avg(abs(entry_price - signal_price) / signal_price × 100)`
- **Data Source**: `trades.entry_price`, `trades.signal_price`
- **Good Value**: <0.3% — 신호 대비 체결 차이 미미
- **Warning Value**: >0.5% — 슬리피지가 수익을 잠식
- **Action**: 0.5% 초과 시 `price_buffer_pct` 조정 또는 주문 타입 변경

#### Fill Rate
- **Formula**: `filled_orders / total_pending_orders × 100`
- **Data Source**: `pending_orders.status`
- **Good Value**: >90% — 대부분의 주문이 체결
- **Warning Value**: <70% — 30% 이상 미체결
- **Action**: 70% 미만 시 limit 가격 버퍼 확대 또는 market 주문 전환

#### Slippage Drag
- **Formula**: `total_slippage_cost / total_pnl × 100`
- **Data Source**: `trades`
- **Good Value**: <10% — PnL 대비 슬리피지 비용 미미
- **Warning Value**: >30% — PnL의 30% 이상이 슬리피지로 소실
- **Action**: 30% 초과 시 주문 집행 전략 전면 재검토

#### Slippage-Adjusted PnL
- **Formula**: `raw_pnl + (signal_price - entry_price) / signal_price × 100` (합계)
- **Data Source**: `trades`
- **Good Value**: raw_pnl과 유사 — 슬리피지 영향 미미
- **Warning Value**: raw_pnl과 큰 차이 — 슬리피지가 성과를 왜곡
- **Action**: 차이가 크면 실제 성과는 Adjusted PnL 기준으로 판단

---

### Health Metrics

---

#### Profitability Score
- **Formula**: `win_rate_score(15) + avg_pnl_score(15)` — 총 30점
- **Data Source**: `trades` (최근 20 거래일)
- **Scoring**:
  - Win Rate: 60%+ → 15, 50-59% → 12, 40-49% → 8, 30-39% → 4, <30% → 0
  - Avg PnL%: >1% → 15, 0.5-1% → 12, 0-0.5% → 8, -0.5-0% → 4, <-0.5% → 0
- **Good Value**: >24/30
- **Warning Value**: <16/30
- **Action**: 16 미만 시 진입 조건 강화 또는 전략 비활성화 검토

#### Consistency Score
- **Formula**: `profit_factor_score(15) + max_dd_score(15)` — 총 30점
- **Data Source**: `trades` (최근 20 거래일)
- **Scoring**:
  - Profit Factor: >2.0 → 15, 1.5-2.0 → 12, 1.0-1.5 → 8, 0.5-1.0 → 4, <0.5 → 0
  - Max Drawdown: <5% → 15, 5-10% → 12, 10-15% → 8, 15-20% → 4, >20% → 0
- **Good Value**: >24/30
- **Warning Value**: <16/30
- **Action**: 16 미만 시 포지션 사이즈 축소, SL 타이트하게

#### Risk Score
- **Formula**: `sharpe_score(10) + slippage_score(10)` — 총 20점
- **Data Source**: `trades` (최근 20 거래일)
- **Scoring**:
  - Sharpe Ratio: >2.0 → 10, 1.0-2.0 → 8, 0.5-1.0 → 5, 0-0.5 → 2, <0 → 0
  - Avg Slippage: <0.1% → 10, 0.1-0.3% → 8, 0.3-0.5% → 5, 0.5-1% → 2, >1% → 0
- **Good Value**: >16/20
- **Warning Value**: <10/20
- **Action**: 10 미만 시 주문 집행 개선 및 변동성 대비 포지션 조정

#### Efficiency Score
- **Formula**: `entry_score_score(10) + exit_eff_score(10)` — 총 20점
- **Data Source**: `trades`, `minute_bars` (최근 20 거래일)
- **Scoring**:
  - Entry Score: >70 → 10, 50-70 → 8, 30-50 → 5, <30 → 2
  - Exit Efficiency: >70% → 10, 50-70% → 8, 30-50% → 5, <30% → 2
- **Good Value**: >16/20
- **Warning Value**: <10/20
- **Action**: 10 미만 시 진입/청산 파라미터 전면 리뷰

#### Health Score (Composite)
- **Formula**: `Profitability(30) + Consistency(30) + Risk(20) + Efficiency(20)`
- **Data Source**: 위 4개 차원 점수 합산
- **Grades**:
  - 🟢 80-100: Healthy — 유지, 포지션 확대 가능
  - 🟡 60-79: Watch — 모니터링 강화
  - 🟠 40-59: Warn — 포지션 축소, 파라미터 리뷰
  - 🔴 0-39: Sick — 전략 비활성화
- **Good Value**: >80
- **Warning Value**: <60
- **Action**: Grade별 조치는 위 표 참조

#### Current Streak
- **Formula**: 최근 거래부터 역순으로 연속 W 또는 L 카운트
- **Data Source**: `trades.pnl` (최근 20 거래일)
- **Good Value**: Win streak — 추세 지속
- **Warning Value**: Loss streak > 5 — 전략 일시 중단 검토
- **Action**: Loss streak 5 초과 시 전략 파라미터 리뷰 및 regime 확인

#### Best/Worst Time Slot
- **Formula**: 시간대별 avg_pnl_pct 최대/최소
- **Data Source**: `trades.entered_at`, `trades.pnl_pct`
- **Good Value**: Best slot에서 거래 집중
- **Warning Value**: Worst slot에서 거래 비율 높음
- **Action**: Worst slot Win Rate < 30% (10건+) 시 해당 시간대 진입 제한

#### Day-of-Week Edge
- **Formula**: `max(day_avg_pnl) - min(day_avg_pnl)` — 요일별 평균 PnL 차이
- **Data Source**: `trades.entered_at`, `trades.pnl_pct`
- **Good Value**: <1%p — 요일 간 편차 작음
- **Warning Value**: >3%p — 특정 요일에 성과 편중
- **Action**: 3%p 초과 시 요일별 포지션 사이즈 차등 적용 검토
