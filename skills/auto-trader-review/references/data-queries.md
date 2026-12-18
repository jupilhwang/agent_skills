# Data Queries — Auto Trader Review (통합)

> **DB**: PostgreSQL `trading` database (모든 테이블 통합) — EC2 Docker container `auto-trading-postgres`.
> **⚠️ PostgreSQL only** — SQLite 백엔드는 제거됨. `sqlite3`, `trading.db`, `market.db`, `DB_BACKEND` 참조 금지.

> SSH: `ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209`
> DB: PostgreSQL `trading` database (모든 테이블 통합) in Docker container `auto-trading-postgres`
> Access: `ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'"` 
> Multi-line: `ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec -i auto-trading-postgres psql -U postgres -d trading" <<'EOSQL'`
> Tables: signals, positions, trades, screener_runs, activity_log, watchlist, pending_orders, analysis_reports, daily_bars, minute_bars, tickers
> 모든 `$1`은 target_date (YYYY-MM-DD) unless noted otherwise. PostgreSQL positional parameters (`$1`, `$2`, …) used throughout.

---

## Phase 1: Raw Data Gathering (기초 데이터 수집)

> 당일 전체 현황 파악을 위한 기초 쿼리.

### 1-1. 당일 신호 요약

> Same as **Q1-2**. See [Phase 2 > Q1-2](#q1-2-signal-execution-status-distribution-primary) for the canonical version.

### 1-2. 당일 거래 내역

```sql
-- trades: 당일 진입/청산 전체
SELECT
    t.trade_id,
    t.strategy,
    t.ticker,
    t.ticker_name,
    t.side,
    t.entry_price,
    t.exit_price,
    t.pnl,
    t.pnl_pct,
    t.exit_reason,
    t.entered_at,
    t.exited_at,
    t.signal_price,
    t.slippage,
    t.is_dry_run
FROM trades t
WHERE t.entered_at::date = $1 OR t.exited_at::date = $1
ORDER BY t.entered_at ASC;
```
**Columns**: trade_id, strategy, ticker, ticker_name, side, entry_price, exit_price, pnl, pnl_pct, exit_reason, entered_at, exited_at, signal_price, slippage, is_dry_run

### 1-3. 현재 포지션

> Same as **U-2**. See [Utility > U-2](#u-2-open-positions) for the canonical version.

### 1-4. 스크리너 실행 결과

> Same as **Q2-4**. See [Phase 2 > Q2-4](#q2-4-screener-results-for-date) for the canonical version.

### 1-5. 워치리스트 현황

> Same as **U-3**. See [Utility > U-3](#u-3-watchlist-status) for the canonical version.

### 1-6. 활동 로그

> Same as **U-1**. See [Utility > U-1](#u-1-activity-log-for-date) for the canonical version.

### 1-7. 대기 주문

> Same as **U-4**. See [Utility > U-4](#u-4-pending-orders) for the canonical version.

### 1-8. 대기 주문 체결률

> Same as **U-5**. See [Utility > U-5](#u-5-pending-order-fill-rate) for the canonical version.

### 1-9. 시장 개요 (KOSPI/KOSDAQ)

```sql
-- daily_bars: 당일 시장 지수
SELECT
    symbol,
    date,
    open,
    close,
    high,
    low,
    volume,
    ROUND((close - open) * 100.0 / open, 2) AS change_pct,
    CASE
        WHEN (close - open) * 100.0 / open > 1.0 THEN 'trending_up'
        WHEN (close - open) * 100.0 / open < -1.0 THEN 'trending_down'
        WHEN ABS((close - open) * 100.0 / open) < 0.5 THEN 'ranging'
        ELSE 'mild'
    END AS regime
FROM daily_bars
WHERE symbol IN ('069500', '229200')
    AND date = $1;
```
**Columns**: symbol, date, open, close, high, low, volume, change_pct, regime
**Note**: Also covers Q8-1 (Q8-1 lacks high/low/volume).

### 1-10. 당일 상승률 상위 종목

> Same as **Q2-1**. See [Phase 2 > Q2-1](#q2-1-top-n-daily-winners) for the canonical version.

### 1-11. 이전 리포트 조회 (비교용)

> Same as **U-6**. See [Utility > U-6](#u-6-analysis-reports-historical-comparison) for the canonical version.

---

## Phase 2: Screening Analysis (스크리닝 분석)

> Q1: 스크리닝 정확도 | Q1-B: 워치리스트 품질 | Q2: 놓친 기회 | Q2-B: 전략 조건 현실성

### Q1. Screener Quality (스크리닝 정확도)

#### Q1-1. Screener Hit Rate

```sql
-- 스크리너 적중률: 스크리닝된 종목 중 실제 거래된 비율
SELECT
    sr.screener_name AS strategy,
    sr.total_found AS screened_count,
    COUNT(DISTINCT t.ticker) AS traded_count,
    ROUND(COUNT(DISTINCT t.ticker) * 100.0 / GREATEST(sr.total_found, 1), 1) AS hit_rate_pct
FROM screener_runs sr
LEFT JOIN trades t
    ON t.strategy = sr.screener_name
    AND t.entered_at::date = sr.ran_at::date
    AND t.ticker IN (
        SELECT jsonb_array_elements_text(sr.tickers_found::jsonb)
    )
WHERE sr.ran_at::date = $1
GROUP BY sr.screener_name, sr.ran_at, sr.total_found
```
**Columns**: strategy, screened_count, traded_count, hit_rate_pct

#### Q1-2. Signal Execution Status Distribution (Primary)

```sql
-- signals.execution_status: 실행 상태별 분포 (canonical)
SELECT
    strategy,
    execution_status,
    COUNT(*) AS count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY strategy), 1) AS pct
FROM signals
WHERE received_at::date = $1
    AND type = 'trade'
GROUP BY strategy, execution_status
ORDER BY strategy, count DESC
```
**Columns**: strategy, execution_status, count, pct
**Statuses**: `executed`, `queued`, `risk_rejected`, `qty_zero`, `no_position`, `error`

#### Q1-2b. Signal Route Distribution (Legacy cross-check)

```sql
-- 신호 라우팅 분포: execute/dry_run/reject/watchlist_update (secondary/legacy cross-check)
SELECT
    strategy,
    route_action,
    COUNT(*) AS count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY strategy), 1) AS pct
FROM signals
WHERE received_at::date = $1
    AND type = 'trade'
GROUP BY strategy, route_action
ORDER BY strategy, count DESC
```
**Columns**: strategy, route_action, count, pct
**Note**: Also covers Phase 1 "당일 신호 요약" (daily-post-review equivalent). Use Q1-2 (execution_status) as primary analysis; this query is retained for backward compatibility cross-check.

#### Q1-3. Rejection Reason Breakdown

```sql
-- 거절 사유별 분포
SELECT
    strategy,
    route_reason,
    COUNT(*) AS reject_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY strategy), 1) AS pct
FROM signals
WHERE received_at::date = $1
    AND route_action = 'reject'
GROUP BY strategy, route_reason
ORDER BY strategy, reject_count DESC
```
**Columns**: strategy, route_reason, reject_count, pct
**Note**: Also covers daily-post-review "리스크 게이트 거절 분석".

#### Q1-4. Screened but Not Traded

```sql
-- 스크리닝되었으나 거래되지 않은 종목
SELECT
    sr.screener_name AS strategy,
    jt.value AS ticker,
    s.route_action,
    s.route_reason,
    s.validation_errors
FROM screener_runs sr
CROSS JOIN LATERAL jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
LEFT JOIN signals s
    ON s.ticker = jt.value
    AND s.strategy = sr.screener_name
    AND s.received_at::date = sr.ran_at::date
LEFT JOIN trades t
    ON t.ticker = jt.value
    AND t.strategy = sr.screener_name
    AND t.entered_at::date = sr.ran_at::date
WHERE sr.ran_at::date = $1
    AND t.trade_id IS NULL
ORDER BY sr.screener_name, jt.value
```
**Columns**: strategy, ticker, route_action, route_reason, validation_errors

---

### Q1-B. Watchlist Quality Verification (워치리스트 품질 검증)

#### Q1B-1. Watchlist Stocks 5-Day Price Trend

```sql
-- 워치리스트 종목의 최근 5일 가격 추이
SELECT
    w.ticker,
    w.name,
    w.strategy,
    w.score,
    db.date,
    db.open,
    db.close,
    db.high,
    db.low,
    db.volume,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS change_pct
FROM watchlist w
JOIN daily_bars db
    ON db.symbol = w.ticker
    AND db.date >= $1::date - interval '5 days'
    AND db.date <= $1
WHERE w.status = 'active'
ORDER BY w.strategy, w.ticker, db.date ASC;
```
**Columns**: ticker, name, strategy, score, date, open, close, high, low, volume, change_pct
**Note**: 5일 추이를 Python에서 상승/하락/횡보로 분류.

#### Q1B-2. Watchlist Stocks Today Performance vs Score

```sql
-- 워치리스트 종목 당일 등락률 & 거래량 비율
SELECT
    w.ticker,
    w.name,
    w.strategy,
    w.score,
    w.qualified_at,
    db.open,
    db.close,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS today_change_pct,
    db.volume AS today_volume,
    (SELECT ROUND(AVG(db2.volume), 0)
     FROM daily_bars db2
     WHERE db2.symbol = w.ticker
       AND db2.date >= $1::date - interval '20 days'
       AND db2.date < $1) AS avg_volume_20d,
    CASE
        WHEN db.volume > 0 AND (SELECT AVG(db2.volume)
            FROM daily_bars db2
            WHERE db2.symbol = w.ticker
              AND db2.date >= $1::date - interval '20 days'
              AND db2.date < $1) > 0
        THEN ROUND(db.volume * 1.0 / (SELECT AVG(db2.volume)
            FROM daily_bars db2
            WHERE db2.symbol = w.ticker
              AND db2.date >= $1::date - interval '20 days'
              AND db2.date < $1), 2)
        ELSE NULL
    END AS volume_ratio
FROM watchlist w
LEFT JOIN daily_bars db
    ON db.symbol = w.ticker
    AND db.date = $1
WHERE w.status = 'active'
ORDER BY w.strategy, today_change_pct DESC;
```
**Columns**: ticker, name, strategy, score, qualified_at, open, close, today_change_pct, today_volume, avg_volume_20d, volume_ratio

#### Q1B-3. Watchlist Quality Summary by Strategy

```sql
-- 전략별 워치리스트 품질 요약
SELECT
    w.strategy,
    COUNT(*) AS total_watchlist,
    SUM(CASE WHEN (db.close - db.open) * 100.0 / db.open > 0 THEN 1 ELSE 0 END) AS positive_count,
    ROUND(SUM(CASE WHEN (db.close - db.open) * 100.0 / db.open > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS positive_rate,
    ROUND(AVG((db.close - db.open) * 100.0 / db.open), 2) AS avg_change_pct,
    ROUND(AVG(w.score), 1) AS avg_score
FROM watchlist w
LEFT JOIN daily_bars db
    ON db.symbol = w.ticker
    AND db.date = $1
WHERE w.status = 'active'
    AND db.open > 0
GROUP BY w.strategy;
```
**Columns**: strategy, total_watchlist, positive_count, positive_rate, avg_change_pct, avg_score

---

### Q2. Missed Opportunity (놓친 기회)

#### Q2-1. Top-N Daily Winners

```sql
-- 당일 상승률 상위 종목
SELECT
    db.symbol,
    db.open,
    db.close,
    db.high,
    db.low,
    db.volume,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS change_pct
FROM daily_bars db
WHERE db.date = $1
    AND db.open > 0
ORDER BY change_pct DESC
LIMIT $2
```
**Columns**: symbol, open, close, high, low, volume, change_pct
**Note**: `$1` = target_date, `$2` = top_n (기본 30). Also covers Phase 1 "당일 상승률 상위 종목".

#### Q2-2. Missed Winners (Not in Screener)

```sql
-- 상승 종목 중 스크리너에 미포착된 종목
SELECT
    db.symbol,
    db.open,
    db.close,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS change_pct,
    db.volume
FROM daily_bars db
WHERE db.date = $1
    AND db.open > 0
    AND (db.close - db.open) * 100.0 / db.open > 3.0
    AND db.symbol NOT IN (
        SELECT jt.value
        FROM screener_runs sr
        CROSS JOIN LATERAL jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
        WHERE sr.ran_at::date = $1
    )
ORDER BY change_pct DESC
LIMIT 20
```
**Columns**: symbol, open, close, change_pct, volume

#### Q2-3. Daily Bar History for Indicator Calculation

```sql
-- 특정 종목의 최근 N일 일봉 (인디케이터 계산용)
SELECT
    date, open, high, low, close, volume
FROM daily_bars
WHERE symbol = $2
    AND date <= $1
ORDER BY date ASC
LIMIT 250
```
**Columns**: date, open, high, low, close, volume
**Note**: SMA_200 계산에 최소 210일 필요. `$1` = target_date, `$2` = ticker.

#### Q2-4. Screener Results for Date

```sql
-- 당일 스크리너 실행 결과
SELECT
    screener_name,
    ran_at,
    tickers_found,
    new_qualifications,
    disqualifications,
    total_found
FROM screener_runs
WHERE ran_at::date = $1
ORDER BY screener_name
```
**Columns**: screener_name, ran_at, tickers_found, new_qualifications, disqualifications, total_found
**Note**: Also covers Phase 1 "스크리너 실행 결과" (daily-post-review equivalent).

---

### Q2-B. Strategy Condition Realism (전략 조건 현실성)

#### Q2B-1. Screener Pass Rate Over Time

```sql
-- 최근 10일간 스크리너 발견 종목 수 추이
SELECT
    ran_at::date AS run_date,
    screener_name AS strategy,
    total_found,
    new_qualifications,
    disqualifications
FROM screener_runs
WHERE ran_at::date >= $1::date - interval '10 days'
ORDER BY screener_name, run_date ASC;
```
**Columns**: run_date, strategy, total_found, new_qualifications, disqualifications
**Note**: total_found 추이로 조건 까다로움 정도 파악 (급감 시 조건 강화 영향)

#### Q2B-2. Signal Generation Rate

```sql
-- 전략별 스크리닝 대비 신호 생성률
SELECT
    sr.screener_name AS strategy,
    sr.total_found AS screened,
    COUNT(DISTINCT s.ticker) AS signals_generated,
    ROUND(COUNT(DISTINCT s.ticker) * 100.0 / GREATEST(sr.total_found, 1), 1) AS signal_rate
FROM screener_runs sr
LEFT JOIN signals s
    ON s.strategy = sr.screener_name
    AND s.received_at::date = sr.ran_at::date
    AND s.type = 'trade'
WHERE sr.ran_at::date = $1
GROUP BY sr.screener_name, sr.total_found;
```
**Columns**: strategy, screened, signals_generated, signal_rate

#### Q2B-3. Missed Winners 5-Day Indicator History

```sql
-- 미선정 상승 종목의 최근 5일 일봉 (조건 추이 분석용)
SELECT
    db.symbol,
    db.date,
    db.open,
    db.high,
    db.low,
    db.close,
    db.volume,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS change_pct
FROM daily_bars db
WHERE db.symbol IN (
    SELECT db2.symbol
    FROM daily_bars db2
    WHERE db2.date = $1
      AND db2.open > 0
      AND (db2.close - db2.open) * 100.0 / db2.open > 3.0
      AND db2.symbol NOT IN (
          SELECT jt.value
          FROM screener_runs sr
          CROSS JOIN LATERAL jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
          WHERE sr.ran_at::date = $1
      )
    ORDER BY (db2.close - db2.open) * 100.0 / db2.open DESC
    LIMIT 10
)
AND db.date >= $1::date - interval '5 days'
AND db.date <= $1
ORDER BY db.symbol, db.date ASC;
```
**Columns**: symbol, date, open, high, low, close, volume, change_pct
**Note**: 미선정 상위 10종목의 최근 5일 데이터. Python에서 조건별 충족 여부 재평가.

#### Q2B-4. Strategy Condition Frequency

```sql
-- 워치리스트 활성 종목 수 vs 스크리너 발견 종목 수 (전략별)
SELECT
    sr.screener_name AS strategy,
    sr.total_found AS screener_found,
    (SELECT COUNT(*) FROM watchlist w2
     WHERE w2.strategy = sr.screener_name
       AND w2.status = 'active') AS watchlist_active,
    sr.new_qualifications,
    sr.disqualifications
FROM screener_runs sr
WHERE sr.ran_at::date = $1
ORDER BY sr.screener_name;
```
**Columns**: strategy, screener_found, watchlist_active, new_qualifications, disqualifications
**Note**: From daily-post-review "전략 조건 충족 빈도 분석". 스크리너 발견 수 vs 워치리스트 활성 수 비교.

---

## Phase 3: Execution Analysis (실행 분석)

> Q3: 진입 타이밍 | Q3-B: 진입 지연 | Q4: 더 좋은 진입 | Q5: 청산 품질 | Q6: 더 좋은 청산

### Q3. Entry Timing (진입 타이밍)

#### Q3-1. Entry vs Intraday Range

```sql
-- 진입가 vs 당일 분봉 범위
SELECT
    t.trade_id,
    t.ticker,
    t.ticker_name,
    t.strategy,
    t.entry_price,
    t.entered_at,
    MIN(mb.low) AS day_low,
    MAX(mb.high) AS day_high,
    ROUND((MAX(mb.high) - t.entry_price) * 100.0 /
        NULLIF(MAX(mb.high) - MIN(mb.low), 0), 1) AS entry_score
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime::date = t.entered_at::date
WHERE t.entered_at::date = $1
    AND t.entry_price > 0
GROUP BY t.trade_id, t.ticker, t.ticker_name, t.strategy, t.entry_price, t.entered_at
```
**Columns**: trade_id, ticker, ticker_name, strategy, entry_price, entered_at, day_low, day_high, entry_score
**Note**: Also covers daily-post-review "Entry Score 계산용" (identical query).

#### Q3-2. MAE (Maximum Adverse Excursion)

```sql
-- 진입 후 최대 하락폭
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.entry_price,
    MIN(mb.low) AS min_low_after_entry,
    ROUND((t.entry_price - MIN(mb.low)) * 100.0 / t.entry_price, 2) AS mae_pct
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime >= t.entered_at
    AND (t.exited_at IS NULL OR mb.datetime <= t.exited_at)
WHERE t.entered_at::date = $1
    AND t.entry_price > 0
GROUP BY t.trade_id, t.ticker, t.strategy, t.entry_price
```
**Columns**: trade_id, ticker, strategy, entry_price, min_low_after_entry, mae_pct

#### Q3-3. MFE (Maximum Favorable Excursion)

```sql
-- 진입 후 최대 상승폭
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.entry_price,
    MAX(mb.high) AS max_high_after_entry,
    ROUND((MAX(mb.high) - t.entry_price) * 100.0 / t.entry_price, 2) AS mfe_pct
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime >= t.entered_at
    AND (t.exited_at IS NULL OR mb.datetime <= t.exited_at)
WHERE t.entered_at::date = $1
    AND t.entry_price > 0
GROUP BY t.trade_id, t.ticker, t.strategy, t.entry_price
```
**Columns**: trade_id, ticker, strategy, entry_price, max_high_after_entry, mfe_pct

---

### Q3-B. Entry Delay Analysis

```sql
-- 신호 발생 시점 vs 실제 체결 시점 지연 분석
SELECT
    t.trade_id,
    t.ticker,
    t.ticker_name,
    t.strategy,
    s.received_at AS signal_time,
    t.entered_at AS fill_time,
    ROUND(EXTRACT(EPOCH FROM (t.entered_at::timestamp - s.received_at::timestamp)) / 60.0, 1) AS delay_minutes,
    t.entry_price,
    s.price AS signal_price,
    ROUND((t.entry_price - s.price) * 100.0 / s.price, 3) AS price_impact_pct
FROM trades t
JOIN signals s
    ON s.ticker = t.ticker
    AND s.strategy = t.strategy
    AND s.type = 'trade'
    AND s.route_action IN ('execute', 'dry_run')
    AND ABS(EXTRACT(EPOCH FROM (t.entered_at::timestamp - s.received_at::timestamp)) / 86400.0) < 0.5
WHERE t.entered_at::date = $1
    AND s.price > 0
ORDER BY delay_minutes DESC;
```
**Columns**: trade_id, ticker, ticker_name, strategy, signal_time, fill_time, delay_minutes, entry_price, signal_price, price_impact_pct
**Note**: 동일 종목+전략의 가장 가까운 신호와 매칭. 지연 > 0.5일 제외.

---

### Q4. Better Entry (더 좋은 진입)

#### Q4-1. Best Price During Holding Period

```sql
-- 보유 기간 중 최저가 (더 좋은 진입 가격)
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.entry_price,
    MIN(mb.low) AS best_entry_price,
    ROUND((t.entry_price - MIN(mb.low)) * 100.0 / t.entry_price, 2) AS improvement_pct
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime >= t.entered_at
    AND (t.exited_at IS NULL OR mb.datetime <= t.exited_at)
WHERE t.entered_at::date = $1
    AND t.entry_price > 0
GROUP BY t.trade_id, t.ticker, t.strategy, t.entry_price
```
**Columns**: trade_id, ticker, strategy, entry_price, best_entry_price, improvement_pct

#### Q4-2. Delay Analysis (5min/15min/30min)

```sql
-- 진입 후 N분 지연 시 가격 비교
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.entry_price,
    t.entered_at,
    -- 5분 후 가격
    (SELECT mb5.close FROM minute_bars mb5
     WHERE mb5.symbol = t.ticker
       AND mb5.datetime > t.entered_at
     ORDER BY mb5.datetime ASC LIMIT 1 OFFSET 0) AS price_5min,
    -- 15분 후 가격 (5분봉 3개)
    (SELECT mb15.close FROM minute_bars mb15
     WHERE mb15.symbol = t.ticker
       AND mb15.datetime > t.entered_at
     ORDER BY mb15.datetime ASC LIMIT 1 OFFSET 2) AS price_15min,
    -- 30분 후 가격 (5분봉 6개)
    (SELECT mb30.close FROM minute_bars mb30
     WHERE mb30.symbol = t.ticker
       AND mb30.datetime > t.entered_at
     ORDER BY mb30.datetime ASC LIMIT 1 OFFSET 5) AS price_30min
FROM trades t
WHERE t.entered_at::date = $1
    AND t.entry_price > 0
```
**Columns**: trade_id, ticker, strategy, entry_price, entered_at, price_5min, price_15min, price_30min

#### Q4-3. Delay Improvement Summary

```sql
-- 지연 진입 시 평균 개선폭
SELECT
    t.strategy,
    COUNT(*) AS trades,
    ROUND(AVG(
        (t.entry_price - (SELECT mb5.close FROM minute_bars mb5
         WHERE mb5.symbol = t.ticker AND mb5.datetime > t.entered_at
         ORDER BY mb5.datetime ASC LIMIT 1 OFFSET 0))
        * 100.0 / t.entry_price
    ), 2) AS avg_5min_improvement,
    ROUND(AVG(
        (t.entry_price - (SELECT mb15.close FROM minute_bars mb15
         WHERE mb15.symbol = t.ticker AND mb15.datetime > t.entered_at
         ORDER BY mb15.datetime ASC LIMIT 1 OFFSET 2))
        * 100.0 / t.entry_price
    ), 2) AS avg_15min_improvement
FROM trades t
WHERE t.entered_at::date = $1
    AND t.entry_price > 0
GROUP BY t.strategy
```
**Columns**: strategy, trades, avg_5min_improvement, avg_15min_improvement

---

### Q5. Exit Quality (청산 품질)

#### Q5-1. Exit Reason Distribution

```sql
-- 청산 사유별 성과
SELECT
    t.strategy,
    t.exit_reason,
    COUNT(*) AS count,
    ROUND(AVG(t.pnl_pct), 2) AS avg_pnl_pct,
    ROUND(SUM(CASE WHEN t.pnl > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS win_rate
FROM trades t
WHERE t.exited_at::date = $1
    AND t.exit_reason IS NOT NULL
GROUP BY t.strategy, t.exit_reason
ORDER BY t.strategy, count DESC
```
**Columns**: strategy, exit_reason, count, avg_pnl_pct, win_rate

#### Q5-2. Premature Exit Detection

```sql
-- 조기 청산 감지: 청산 후 30분 내 더 좋은 가격 발생
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.exit_price,
    t.exit_reason,
    t.pnl_pct,
    MAX(mb.high) AS post_exit_high,
    ROUND((MAX(mb.high) - t.exit_price) * 100.0 / t.exit_price, 2) AS missed_upside_pct,
    CASE WHEN MAX(mb.high) > t.exit_price THEN 1 ELSE 0 END AS is_premature
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime > t.exited_at
    AND mb.datetime <= t.exited_at + interval '30 minutes'
WHERE t.exited_at::date = $1
    AND t.exit_price > 0
    AND t.side = 'BUY'
GROUP BY t.trade_id, t.ticker, t.strategy, t.exit_price, t.exit_reason, t.pnl_pct
```
**Columns**: trade_id, ticker, strategy, exit_price, exit_reason, pnl_pct, post_exit_high, missed_upside_pct, is_premature

#### Q5-3. Premature Exit Rate by Reason

```sql
-- 청산 사유별 조기 청산 비율
SELECT
    sub.strategy,
    sub.exit_reason,
    COUNT(*) AS total,
    SUM(sub.is_premature) AS premature_count,
    ROUND(SUM(sub.is_premature) * 100.0 / COUNT(*), 1) AS premature_rate
FROM (
    SELECT
        t.trade_id,
        t.strategy,
        t.exit_reason,
        CASE WHEN MAX(mb.high) > t.exit_price THEN 1 ELSE 0 END AS is_premature
    FROM trades t
    JOIN minute_bars mb
        ON mb.symbol = t.ticker
        AND mb.datetime > t.exited_at
        AND mb.datetime <= t.exited_at + interval '30 minutes'
    WHERE t.exited_at::date = $1
        AND t.exit_price > 0
        AND t.side = 'BUY'
    GROUP BY t.trade_id, t.strategy, t.exit_reason, t.exit_price
) sub
GROUP BY sub.strategy, sub.exit_reason
ORDER BY sub.strategy, premature_rate DESC
```
**Columns**: strategy, exit_reason, total, premature_count, premature_rate

---

### Q6. Better Exit (더 좋은 청산)

#### Q6-1. Exit Efficiency

```sql
-- 청산 효율성: 실현 수익 / MFE
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.entry_price,
    t.exit_price,
    t.pnl_pct,
    MAX(mb.high) AS best_exit_price,
    ROUND((t.exit_price - t.entry_price) * 100.0 /
        NULLIF(MAX(mb.high) - t.entry_price, 0), 1) AS exit_efficiency,
    ROUND((MAX(mb.high) - t.exit_price) * 100.0 / t.entry_price, 2) AS left_on_table_pct
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime >= t.entered_at
    AND mb.datetime <= t.exited_at
WHERE t.exited_at::date = $1
    AND t.entry_price > 0
    AND t.exit_price > 0
GROUP BY t.trade_id, t.ticker, t.strategy, t.entry_price, t.exit_price, t.pnl_pct
```
**Columns**: trade_id, ticker, strategy, entry_price, exit_price, pnl_pct, best_exit_price, exit_efficiency, left_on_table_pct
**Note**: Also covers daily-post-review "Exit Efficiency 계산용" (identical query).

#### Q6-2. Average Exit Efficiency by Strategy

```sql
-- 전략별 평균 청산 효율성
SELECT
    t.strategy,
    COUNT(*) AS trades,
    ROUND(AVG(
        (t.exit_price - t.entry_price) * 100.0 /
        NULLIF(MAX(mb.high) - t.entry_price, 0)
    ), 1) AS avg_exit_efficiency,
    ROUND(AVG(
        (MAX(mb.high) - t.exit_price) * 100.0 / t.entry_price
    ), 2) AS avg_left_on_table
FROM trades t
JOIN minute_bars mb
    ON mb.symbol = t.ticker
    AND mb.datetime >= t.entered_at
    AND mb.datetime <= t.exited_at
WHERE t.exited_at::date = $1
    AND t.entry_price > 0
    AND t.exit_price > 0
    AND t.pnl > 0
GROUP BY t.strategy
```
**Columns**: strategy, trades, avg_exit_efficiency, avg_left_on_table
**Note**: 수익 거래만 대상 (`pnl > 0`)

#### Q6-3. MFE Timing (Best Exit Time)

```sql
-- MFE 발생 시점 (최적 청산 시간)
SELECT
    t.trade_id,
    t.ticker,
    t.strategy,
    t.entered_at,
    t.exited_at,
    mb_best.datetime AS best_exit_time,
    mb_best.high AS best_exit_price,
    ROUND(EXTRACT(EPOCH FROM (mb_best.datetime::timestamp - t.entered_at::timestamp)) / 60.0, 0) AS minutes_to_mfe
FROM trades t
JOIN minute_bars mb_best
    ON mb_best.symbol = t.ticker
    AND mb_best.datetime >= t.entered_at
    AND mb_best.datetime <= t.exited_at
    AND mb_best.high = (
        SELECT MAX(mb2.high)
        FROM minute_bars mb2
        WHERE mb2.symbol = t.ticker
          AND mb2.datetime >= t.entered_at
          AND mb2.datetime <= t.exited_at
    )
WHERE t.exited_at::date = $1
    AND t.entry_price > 0
GROUP BY t.trade_id, t.ticker, t.strategy, t.entered_at, t.exited_at, mb_best.datetime, mb_best.high
```
**Columns**: trade_id, ticker, strategy, entered_at, exited_at, best_exit_time, best_exit_price, minutes_to_mfe

---

## Phase 4: Risk Analysis (리스크 분석)

> Q7: 리스크 게이트 | Q8: 시장 환경 | Q9: 포트폴리오 집중도 | Q10: 주문 집행 품질

### Q7. Risk Gate Effectiveness (리스크 게이트)

#### Q7-1. Rejected Signals vs Actual Performance

```sql
-- 거절된 신호의 실제 당일 성과
SELECT
    s.ticker,
    s.ticker_name,
    s.strategy,
    s.route_action,
    s.route_reason,
    s.validation_errors,
    s.price AS signal_price,
    db.open,
    db.close,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS actual_change_pct,
    CASE WHEN (db.close - db.open) * 100.0 / db.open > 0 THEN 'false_reject' ELSE 'correct_reject' END AS verdict
FROM signals s
LEFT JOIN daily_bars db
    ON db.symbol = s.ticker
    AND db.date = s.received_at::date
WHERE s.route_action = 'reject'
    AND s.received_at::date = $1
    AND db.open > 0
ORDER BY actual_change_pct DESC
```
**Columns**: ticker, ticker_name, strategy, route_action, route_reason, validation_errors, signal_price, open, close, actual_change_pct, verdict
**Note**: Also covers daily-post-review "거절 신호 vs 실제 성과" (this version has more columns: route_action, validation_errors).

#### Q7-2. Gate Kill Ratio

```sql
-- 게이트별 거절 빈도 및 정확도
SELECT
    s.route_reason AS gate,
    COUNT(*) AS total_rejections,
    SUM(CASE WHEN (db.close - db.open) * 100.0 / db.open > 0 THEN 1 ELSE 0 END) AS false_rejections,
    SUM(CASE WHEN (db.close - db.open) * 100.0 / db.open <= 0 THEN 1 ELSE 0 END) AS correct_rejections,
    ROUND(SUM(CASE WHEN (db.close - db.open) * 100.0 / db.open > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS false_reject_rate
FROM signals s
LEFT JOIN daily_bars db
    ON db.symbol = s.ticker
    AND db.date = s.received_at::date
WHERE s.route_action = 'reject'
    AND s.received_at::date = $1
    AND db.open > 0
GROUP BY s.route_reason
ORDER BY total_rejections DESC
```
**Columns**: gate, total_rejections, false_rejections, correct_rejections, false_reject_rate

#### Q7-3. Rejected Alpha

```sql
-- 거절된 신호의 이론 수익률 합계
SELECT
    s.strategy,
    COUNT(*) AS rejected_count,
    ROUND(SUM(CASE WHEN (db.close - db.open) * 100.0 / db.open > 0
        THEN (db.close - db.open) * 100.0 / db.open ELSE 0 END), 2) AS rejected_alpha_pct,
    ROUND(AVG((db.close - db.open) * 100.0 / db.open), 2) AS avg_rejected_change
FROM signals s
LEFT JOIN daily_bars db
    ON db.symbol = s.ticker
    AND db.date = s.received_at::date
WHERE s.route_action = 'reject'
    AND s.received_at::date = $1
    AND db.open > 0
GROUP BY s.strategy
```
**Columns**: strategy, rejected_count, rejected_alpha_pct, avg_rejected_change

---

### Q8. Market Regime (시장 환경)

#### Q8-1. Today's Market Regime

> See **1-9** for the full version with high/low/volume columns. The Q8-1 version below is a simplified alternative:

```sql
-- 당일 시장 환경 (KOSPI/KOSDAQ ETF)
SELECT
    symbol,
    date,
    open,
    close,
    ROUND((close - open) * 100.0 / open, 2) AS change_pct,
    CASE
        WHEN (close - open) * 100.0 / open > 1.0 THEN 'trending_up'
        WHEN (close - open) * 100.0 / open < -1.0 THEN 'trending_down'
        WHEN ABS((close - open) * 100.0 / open) < 0.5 THEN 'ranging'
        ELSE 'mild'
    END AS regime
FROM daily_bars
WHERE symbol IN ('069500', '229200')
    AND date = $1
```
**Columns**: symbol, date, open, close, change_pct, regime
**Note**: 전체 컬럼 필요 시 1-9 사용.

#### Q8-2. Strategy Performance by Regime (20-day)

```sql
-- 최근 20일 regime별 전략 성과
SELECT
    t.strategy,
    mkt.regime,
    COUNT(*) AS trades,
    ROUND(AVG(t.pnl_pct), 2) AS avg_pnl_pct,
    ROUND(SUM(CASE WHEN t.pnl > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS win_rate
FROM trades t
JOIN (
    SELECT
        date,
        CASE
            WHEN (close - open) * 100.0 / open > 1.0 THEN 'trending_up'
            WHEN (close - open) * 100.0 / open < -1.0 THEN 'trending_down'
            WHEN ABS((close - open) * 100.0 / open) < 0.5 THEN 'ranging'
            ELSE 'mild'
        END AS regime
    FROM daily_bars
    WHERE symbol = '069500'
        AND date >= $1::date - interval '20 days'
) mkt ON t.entered_at::date = mkt.date
WHERE t.entered_at::date >= $1::date - interval '20 days'
GROUP BY t.strategy, mkt.regime
ORDER BY t.strategy, trades DESC
```
**Columns**: strategy, regime, trades, avg_pnl_pct, win_rate
**Note**: `$1`은 모두 동일한 target_date.

#### Q8-3. Regime Alignment Score

```sql
-- 전략별 유리한 regime에서의 거래 비율
SELECT
    t.strategy,
    COUNT(*) AS total_trades,
    SUM(CASE
        WHEN t.pnl > 0 AND mkt.regime IN ('trending_up', 'mild') THEN 1
        ELSE 0
    END) AS aligned_wins,
    ROUND(SUM(CASE
        WHEN mkt.regime IN ('trending_up', 'mild') THEN 1
        ELSE 0
    END) * 100.0 / COUNT(*), 1) AS alignment_pct
FROM trades t
JOIN (
    SELECT date,
        CASE
            WHEN (close - open) * 100.0 / open > 1.0 THEN 'trending_up'
            WHEN (close - open) * 100.0 / open < -1.0 THEN 'trending_down'
            WHEN ABS((close - open) * 100.0 / open) < 0.5 THEN 'ranging'
            ELSE 'mild'
        END AS regime
    FROM daily_bars WHERE symbol = '069500'
) mkt ON t.entered_at::date = mkt.date
WHERE t.entered_at::date >= $1::date - interval '20 days'
GROUP BY t.strategy
```
**Columns**: strategy, total_trades, aligned_wins, alignment_pct

---

### Q9. Portfolio Concentration (포트폴리오 집중도)

#### Q9-1. Concurrent Positions (Peak)

```sql
-- 당일 동시 보유 포지션 (시간대별)
SELECT
    p.strategy,
    p.ticker,
    p.ticker_name,
    p.entered_at,
    p.closed_at
FROM positions p
WHERE p.entered_at::date <= $1
    AND (p.closed_at IS NULL OR p.closed_at::date >= $1)
ORDER BY p.entered_at
```
**Columns**: strategy, ticker, ticker_name, entered_at, closed_at
**Note**: Peak 계산은 Python에서 시간대별 겹침 카운트

#### Q9-2. Cross-Strategy Overlap

```sql
-- 전략 간 동일 종목 동시 보유
SELECT
    p1.ticker,
    p1.ticker_name,
    p1.strategy AS strategy_1,
    p2.strategy AS strategy_2,
    p1.entered_at AS entered_1,
    p2.entered_at AS entered_2
FROM positions p1
JOIN positions p2
    ON p1.ticker = p2.ticker
    AND p1.strategy != p2.strategy
    AND p1.entered_at <= COALESCE(p2.closed_at, NOW())
    AND p2.entered_at <= COALESCE(p1.closed_at, NOW())
WHERE p1.entered_at::date <= $1
    AND (p1.closed_at IS NULL OR p1.closed_at::date >= $1)
```
**Columns**: ticker, ticker_name, strategy_1, strategy_2, entered_1, entered_2

#### Q9-3. Strategy Capital Utilization

```sql
-- 전략별 포지션 수 및 추정 자본 사용
SELECT
    p.strategy,
    COUNT(*) AS position_count,
    SUM(p.entry_price * p.quantity) AS estimated_capital_used
FROM positions p
WHERE p.is_open = true
    AND p.entered_at::date <= $1
GROUP BY p.strategy
```
**Columns**: strategy, position_count, estimated_capital_used

---

### Q10. Execution Quality (주문 집행 품질)

#### Q10-1. Slippage Analysis

```sql
-- 슬리피지 분석 (개별 거래)
SELECT
    t.strategy,
    t.ticker,
    t.ticker_name,
    t.signal_price,
    t.entry_price,
    t.slippage,
    ROUND((t.entry_price - t.signal_price) * 100.0 / t.signal_price, 3) AS slippage_pct
FROM trades t
WHERE t.entered_at::date = $1
    AND t.signal_price > 0
ORDER BY ABS(t.slippage) DESC
```
**Columns**: strategy, ticker, ticker_name, signal_price, entry_price, slippage, slippage_pct

#### Q10-2. Slippage Summary by Strategy

```sql
-- 전략별 슬리피지 요약
SELECT
    t.strategy,
    COUNT(*) AS trades,
    ROUND(AVG(ABS((t.entry_price - t.signal_price) * 100.0 / t.signal_price)), 3) AS avg_slippage_pct,
    ROUND(MAX(ABS((t.entry_price - t.signal_price) * 100.0 / t.signal_price)), 3) AS max_slippage_pct,
    ROUND(SUM((t.entry_price - t.signal_price) * t.quantity), 0) AS total_slippage_cost
FROM trades t
WHERE t.entered_at::date = $1
    AND t.signal_price > 0
GROUP BY t.strategy
```
**Columns**: strategy, trades, avg_slippage_pct, max_slippage_pct, total_slippage_cost
**Note**: Also covers daily-post-review "슬리피지 분석" (this version adds total_slippage_cost).

#### Q10-3. Pending Order Fill Rate

```sql
-- 대기 주문 체결률
SELECT
    po.strategy,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN po.status = 'executed' THEN 1 ELSE 0 END) AS filled,
    SUM(CASE WHEN po.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
    SUM(CASE WHEN po.status = 'expired' THEN 1 ELSE 0 END) AS expired,
    ROUND(SUM(CASE WHEN po.status = 'executed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS fill_rate
FROM pending_orders po
WHERE po.executed_at::date = $1 OR po.cancel_reason IS NOT NULL
GROUP BY po.strategy
```
**Columns**: strategy, total_orders, filled, cancelled, expired, fill_rate

#### Q10-4. Slippage-Adjusted PnL

```sql
-- 슬리피지 조정 PnL
SELECT
    t.strategy,
    ROUND(SUM(t.pnl_pct), 2) AS raw_pnl_pct,
    ROUND(SUM((t.entry_price - t.signal_price) * 100.0 / t.signal_price), 2) AS total_slippage_pct,
    ROUND(SUM(t.pnl_pct) + SUM((t.signal_price - t.entry_price) * 100.0 / t.signal_price), 2) AS adjusted_pnl_pct
FROM trades t
WHERE t.entered_at::date = $1
    AND t.signal_price > 0
GROUP BY t.strategy
```
**Columns**: strategy, raw_pnl_pct, total_slippage_pct, adjusted_pnl_pct

---

## Phase 5: Health Analysis (전략 건강도)

> Q11: 시간대별 패턴 | Q12: 전략 건강도 점수

### Q11. Time Pattern (시간대별 패턴)

#### Q11-1. Time Slot Performance (per Strategy)

```sql
-- 전략별 시간대별 성과
SELECT
    t.strategy,
    CASE
        WHEN TO_CHAR(t.entered_at, 'HH24:MI') < '10:00' THEN '09:11-10:00'
        WHEN TO_CHAR(t.entered_at, 'HH24:MI') < '11:30' THEN '10:00-11:30'
        WHEN TO_CHAR(t.entered_at, 'HH24:MI') < '13:00' THEN '11:30-13:00'
        WHEN TO_CHAR(t.entered_at, 'HH24:MI') < '14:30' THEN '13:00-14:30'
        ELSE '14:30-15:10'
    END AS time_slot,
    COUNT(*) AS trades,
    ROUND(AVG(t.pnl_pct), 2) AS avg_pnl_pct,
    ROUND(SUM(CASE WHEN t.pnl > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS win_rate,
    ROUND(SUM(t.pnl_pct), 2) AS total_pnl_pct
FROM trades t
WHERE t.entered_at::date = $1
GROUP BY t.strategy, time_slot
ORDER BY t.strategy, time_slot
```
**Columns**: strategy, time_slot, trades, avg_pnl_pct, win_rate, total_pnl_pct

#### Q11-2. Day-of-Week Performance per Strategy (20-day)

```sql
-- 전략별 요일별 성과 (최근 20일)
SELECT
    t.strategy,
    EXTRACT(DOW FROM t.entered_at::timestamp)::integer AS dow_num,
    CASE EXTRACT(DOW FROM t.entered_at::timestamp)::integer
        WHEN 0 THEN 'Sun'
        WHEN 1 THEN 'Mon'
        WHEN 2 THEN 'Tue'
        WHEN 3 THEN 'Wed'
        WHEN 4 THEN 'Thu'
        WHEN 5 THEN 'Fri'
        WHEN 6 THEN 'Sat'
    END AS day_of_week,
    COUNT(*) AS trades,
    ROUND(AVG(t.pnl_pct), 2) AS avg_pnl_pct,
    ROUND(SUM(CASE WHEN t.pnl > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS win_rate
FROM trades t
WHERE t.entered_at::date >= $1::date - interval '20 days'
GROUP BY t.strategy, dow_num, day_of_week
ORDER BY t.strategy, dow_num
```
**Columns**: strategy, dow_num, day_of_week, trades, avg_pnl_pct, win_rate

#### Q11-3. Win/Loss Streak

```sql
-- 연속 수익/손실 streak (최근 20일)
SELECT
    t.strategy,
    t.trade_id,
    t.entered_at,
    t.pnl_pct,
    CASE WHEN t.pnl > 0 THEN 'W' ELSE 'L' END AS result
FROM trades t
WHERE t.entered_at::date >= $1::date - interval '20 days'
ORDER BY t.strategy, t.entered_at ASC
```
**Columns**: strategy, trade_id, entered_at, pnl_pct, result
**Note**: Streak 계산은 Python에서 연속 W/L 카운트

---

### Q12. Strategy Health Score (전략 건강도)

#### Q12-1. Recent Performance Summary (20-day)

```sql
-- 최근 20일 전략별 성과 요약
SELECT
    t.strategy,
    COUNT(*) AS total_trades,
    SUM(CASE WHEN t.pnl > 0 THEN 1 ELSE 0 END) AS wins,
    SUM(CASE WHEN t.pnl <= 0 THEN 1 ELSE 0 END) AS losses,
    ROUND(SUM(CASE WHEN t.pnl > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS win_rate,
    ROUND(AVG(t.pnl_pct), 2) AS avg_pnl_pct,
    ROUND(SUM(t.pnl_pct), 2) AS total_pnl_pct,
    ROUND(SUM(CASE WHEN t.pnl > 0 THEN t.pnl_pct ELSE 0 END), 2) AS gross_profit,
    ROUND(ABS(SUM(CASE WHEN t.pnl <= 0 THEN t.pnl_pct ELSE 0 END)), 2) AS gross_loss
FROM trades t
WHERE t.entered_at::date >= $1::date - interval '20 days'
GROUP BY t.strategy
```
**Columns**: strategy, total_trades, wins, losses, win_rate, avg_pnl_pct, total_pnl_pct, gross_profit, gross_loss
**Note**: Also covers daily-post-review "전략별 성과 요약 (20일)" (this version adds losses, gross_profit, gross_loss).

#### Q12-2. Profit Factor

```sql
-- Profit Factor = Gross Profit / Gross Loss
SELECT
    t.strategy,
    ROUND(
        SUM(CASE WHEN t.pnl_pct > 0 THEN t.pnl_pct ELSE 0 END) /
        NULLIF(ABS(SUM(CASE WHEN t.pnl_pct <= 0 THEN t.pnl_pct ELSE 0 END)), 0),
    2) AS profit_factor
FROM trades t
WHERE t.entered_at::date >= $1::date - interval '20 days'
GROUP BY t.strategy
```
**Columns**: strategy, profit_factor

#### Q12-3. Max Drawdown (20-day)

```sql
-- 최근 20일 거래 순서대로 PnL (drawdown 계산용)
SELECT
    t.strategy,
    t.trade_id,
    t.entered_at,
    t.pnl_pct
FROM trades t
WHERE t.entered_at::date >= $1::date - interval '20 days'
ORDER BY t.strategy, t.entered_at ASC
```
**Columns**: strategy, trade_id, entered_at, pnl_pct
**Note**: Max Drawdown은 Python에서 누적 equity curve로 계산

#### Q12-4. Average Slippage (20-day)

```sql
-- 최근 20일 평균 슬리피지
SELECT
    t.strategy,
    ROUND(AVG(ABS((t.entry_price - t.signal_price) * 100.0 / t.signal_price)), 3) AS avg_slippage_pct
FROM trades t
WHERE t.entered_at::date >= $1::date - interval '20 days'
    AND t.signal_price > 0
GROUP BY t.strategy
```
**Columns**: strategy, avg_slippage_pct

---

## Phase 6: Additional Queries

> daily-post-review 고유 쿼리 중 Q-번호에 매핑되지 않는 보조 쿼리.

### 6-1. Screened Stock Daily Performance

```sql
-- 스크리닝 종목 당일 성과
SELECT
    jt.value AS ticker,
    sr.screener_name AS strategy,
    db.open,
    db.close,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS change_pct
FROM screener_runs sr
CROSS JOIN LATERAL jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
LEFT JOIN daily_bars db
    ON db.symbol = jt.value
    AND db.date = sr.ran_at::date
WHERE sr.ran_at::date = $1
ORDER BY change_pct DESC;
```
**Columns**: ticker, strategy, open, close, change_pct

### 6-2. Minute Bars for Specific Ticker

```sql
-- 특정 종목의 당일 분봉
SELECT
    datetime,
    open,
    high,
    low,
    close,
    volume
FROM minute_bars
WHERE symbol = $2
    AND datetime::date = $1
ORDER BY datetime ASC;
```
**Columns**: datetime, open, high, low, close, volume
**Note**: `$1` = target_date, `$2` = ticker (6자리).

### 6-3. PostgreSQL Execution Helper

모든 쿼리는 하나의 `trading` DB에서 실행:

```bash
# 단일 쿼리
ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'"

# 멀티라인 쿼리 (heredoc)
ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec -i auto-trading-postgres psql -U postgres -d trading" <<'EOSQL'
-- 여기에 쿼리
EOSQL
```

---

## Utility Queries

> 범용 조회 쿼리. Phase 1 참조 쿼리의 정규 버전.

### U-1. Activity Log for Date

```sql
-- 당일 활동 로그
SELECT
    event_type,
    strategy,
    ticker,
    summary,
    created_at
FROM activity_log
WHERE created_at::date = $1
ORDER BY created_at ASC
```
**Columns**: event_type, strategy, ticker, summary, created_at

### U-2. Open Positions

```sql
-- 현재 미청산 포지션
SELECT
    strategy,
    ticker,
    ticker_name,
    side,
    entry_price,
    quantity,
    stop_price,
    target_price,
    entered_at,
    is_dry_run
FROM positions
WHERE is_open = true
ORDER BY strategy, entered_at
```
**Columns**: strategy, ticker, ticker_name, side, entry_price, quantity, stop_price, target_price, entered_at, is_dry_run

### U-3. Watchlist Status

```sql
-- 현재 워치리스트 상태
SELECT
    w.ticker,
    w.name,
    w.strategy,
    w.score,
    w.status,
    w.qualified_at,
    w.source
FROM watchlist w
WHERE w.status = 'active'
ORDER BY w.strategy, w.score DESC
```
**Columns**: ticker, name, strategy, score, status, qualified_at, source

### U-4. Pending Orders

```sql
-- 당일 대기 주문 상태
SELECT
    id,
    strategy,
    ticker,
    ticker_name,
    side,
    order_type,
    price,
    quantity,
    status,
    created_at,
    executed_at,
    cancel_reason
FROM pending_orders
WHERE created_at::date = $1 OR executed_at::date = $1
ORDER BY created_at ASC
```
**Columns**: id, strategy, ticker, ticker_name, side, order_type, price, quantity, status, created_at, executed_at, cancel_reason

### U-5. Pending Order Fill Rate

```sql
-- 전략별 대기 주문 체결률
SELECT
    strategy,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN status = 'executed' THEN 1 ELSE 0 END) AS filled,
    SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
    SUM(CASE WHEN status = 'expired' THEN 1 ELSE 0 END) AS expired,
    SUM(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending,
    ROUND(SUM(CASE WHEN status = 'executed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS fill_rate
FROM pending_orders
WHERE created_at::date = $1
GROUP BY strategy
```
**Columns**: strategy, total_orders, filled, cancelled, expired, pending, fill_rate

### U-6. Analysis Reports (Historical Comparison)

```sql
-- 최근 리포트 조회 (비교용)
SELECT
    id,
    report_date,
    title,
    report_type,
    created_at,
    LENGTH(content) AS content_length
FROM analysis_reports
ORDER BY report_date DESC, id DESC
LIMIT 10
```
**Columns**: id, report_date, title, report_type, created_at, content_length

---

## KIS API Queries (로컬 Python)

> 로컬 개발 머신에서 실행 (EC2가 아닌). KIS API 토큰 만료 시 자동 갱신.
> `.env`에 `KIS_APP_KEY`, `KIS_APP_SECRET`, `KIS_ACCOUNT_NO` 필요.

### KIS-1. 계좌 잔고 조회

```python
# 로컬에서 실행 (EC2가 아닌 개발 머신)
import asyncio
from src.infra.adapters.kis_broker_adapter import KisBrokerAdapter
from src.infra.config.kis_config import KisConfig

async def get_balance():
    config = KisConfig.from_env()
    broker = KisBrokerAdapter(config)
    balance = await broker.get_balance()
    print(f"총 평가금액: {balance.total_value:,}")
    print(f"예수금: {balance.cash:,}")
    for pos in balance.positions:
        print(f"  {pos.ticker} {pos.name}: {pos.qty}주 @ {pos.avg_price:,}")
    return balance

asyncio.run(get_balance())
```

### KIS-2. 당일 체결 내역 조회

```python
import asyncio
from src.infra.adapters.kis_broker_adapter import KisBrokerAdapter
from src.infra.config.kis_config import KisConfig

async def get_orders(date: str):
    config = KisConfig.from_env()
    broker = KisBrokerAdapter(config)
    orders = await broker.get_order_history(date=date)
    for order in orders:
        print(f"  {order.ticker} {order.side} {order.qty}주 @ {order.price:,} ({order.status})")
    return orders

asyncio.run(get_orders("2026-04-16"))
```

> **Note**: KIS API는 토큰 만료 시 자동 갱신. `.env`에 `KIS_APP_KEY`, `KIS_APP_SECRET`, `KIS_ACCOUNT_NO` 필요.
