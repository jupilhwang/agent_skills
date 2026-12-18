# Data Queries — Daily Post-Review

> **DB**: PostgreSQL `trading` database (모든 테이블 통합) — EC2 Docker container `auto-trading-postgres`.
> **⚠️ PostgreSQL only** — SQLite 백엔드는 제거됨. `sqlite3`, `trading.db`, `market.db`, `DB_BACKEND` 참조 금지.

> SSH: `ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209`
> Access: `docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'`
> All tables in single `trading` DB (PostgreSQL)
> **Binding convention**: `$1` = target_date (YYYY-MM-DD) unless noted otherwise. PostgreSQL positional parameters (`$1`, `$2`, …) used throughout.

---

## EC2 PostgreSQL — Trading Queries

### 당일 신호 요약

#### 신호 실행 상태 분포 (Primary — execution_status)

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
ORDER BY strategy, count DESC;
```
**Columns**: strategy, execution_status, count, pct
**Statuses**: `executed`, `queued`, `risk_rejected`, `qty_zero`, `no_position`, `error`

#### 신호 라우팅 분포 (Legacy cross-check — route_action)

```sql
-- signals: 전략별 신호 분포 (route_action — secondary/legacy cross-check)
SELECT
    strategy,
    route_action,
    COUNT(*) AS count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY strategy), 1) AS pct
FROM signals
WHERE received_at::date = $1
    AND type = 'trade'
GROUP BY strategy, route_action
ORDER BY strategy, count DESC;
```

### 당일 거래 내역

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

### 현재 포지션

```sql
-- positions: 미청산 포지션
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
ORDER BY strategy, entered_at;
```

### 스크리너 실행 결과

```sql
-- screener_runs: 당일 스크리너 결과
SELECT
    screener_name,
    ran_at,
    tickers_found,
    new_qualifications,
    disqualifications,
    total_found
FROM screener_runs
WHERE ran_at::date = $1
ORDER BY screener_name;
```

### 활동 로그

```sql
-- activity_log: 당일 시스템 활동
SELECT
    event_type,
    strategy,
    ticker,
    summary,
    created_at
FROM activity_log
WHERE created_at::date = $1
ORDER BY created_at ASC;
```

### 워치리스트 현황

```sql
-- watchlist: 현재 활성 워치리스트
SELECT
    ticker,
    name,
    strategy,
    score,
    status,
    qualified_at,
    source
FROM watchlist
WHERE status = 'active'
ORDER BY strategy, score DESC;
```

### 대기 주문

```sql
-- pending_orders: 당일 대기 주문 상태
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
ORDER BY created_at ASC;
```

### 대기 주문 체결률

```sql
-- pending_orders: 전략별 체결률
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
GROUP BY strategy;
```

### 이전 리포트 조회 (비교용)

```sql
-- analysis_reports: 최근 리포트
SELECT
    id,
    report_date,
    title,
    report_type,
    created_at,
    LENGTH(content) AS content_length
FROM analysis_reports
ORDER BY report_date DESC, id DESC
LIMIT 10;
```

### 리스크 게이트 거절 분석

```sql
-- signals: 거절 사유별 분포
SELECT
    strategy,
    route_reason,
    COUNT(*) AS reject_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY strategy), 1) AS pct
FROM signals
WHERE received_at::date = $1
    AND route_action = 'reject'
GROUP BY strategy, route_reason
ORDER BY strategy, reject_count DESC;
```

### 슬리피지 분석

```sql
-- trades: 전략별 슬리피지 요약
SELECT
    strategy,
    COUNT(*) AS trades,
    ROUND(AVG(ABS((entry_price - signal_price) * 100.0 / signal_price)), 3) AS avg_slippage_pct,
    ROUND(MAX(ABS((entry_price - signal_price) * 100.0 / signal_price)), 3) AS max_slippage_pct
FROM trades
WHERE entered_at::date = $1
    AND signal_price > 0
GROUP BY strategy;
```

### 전략별 성과 요약 (20일)

```sql
-- trades: 최근 20일 전략별 성과
SELECT
    strategy,
    COUNT(*) AS total_trades,
    SUM(CASE WHEN pnl > 0 THEN 1 ELSE 0 END) AS wins,
    ROUND(SUM(CASE WHEN pnl > 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS win_rate,
    ROUND(AVG(pnl_pct), 2) AS avg_pnl_pct,
    ROUND(SUM(pnl_pct), 2) AS total_pnl_pct,
    ROUND(
        SUM(CASE WHEN pnl_pct > 0 THEN pnl_pct ELSE 0 END) /
        NULLIF(ABS(SUM(CASE WHEN pnl_pct <= 0 THEN pnl_pct ELSE 0 END)), 0),
    2) AS profit_factor
FROM trades
WHERE entered_at::date >= $1::date - interval '20 days'
GROUP BY strategy;
```

---

## EC2 PostgreSQL — Market Queries

### 시장 개요 (KOSPI/KOSDAQ)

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

### 당일 상승률 상위 종목

```sql
-- daily_bars: Top-N winners
SELECT
    symbol,
    open,
    close,
    high,
    low,
    volume,
    ROUND((close - open) * 100.0 / open, 2) AS change_pct
FROM daily_bars
WHERE date = $1
    AND open > 0
ORDER BY change_pct DESC
LIMIT 30;
```

### 스크리닝 종목 당일 성과

```sql
-- 스크리닝 종목의 당일 시장 성과
SELECT
    jt.value AS ticker,
    sr.screener_name AS strategy,
    db.open,
    db.close,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS change_pct
FROM screener_runs sr,
    jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
LEFT JOIN daily_bars db
    ON db.symbol = jt.value
    AND db.date = sr.ran_at::date
WHERE sr.ran_at::date = $1
ORDER BY change_pct DESC;
```

### 진입/청산 분봉 분석

```sql
-- minute_bars: 특정 종목의 당일 분봉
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

### Entry Score 계산용

```sql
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
GROUP BY t.trade_id, t.ticker, t.ticker_name, t.strategy, t.entry_price, t.entered_at;
```

### Exit Efficiency 계산용

```sql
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
GROUP BY t.trade_id, t.ticker, t.strategy, t.entry_price, t.exit_price, t.pnl_pct;
```

---

## Cross-Table Queries (Trading + Market)

All tables are in the same `trading` DB — direct JOINs, no ATTACH needed:

```bash
ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec -i auto-trading-postgres psql -U postgres -d trading" <<'EOSQL'
-- 여기에 cross-table 쿼리
EOSQL
```

### 거절 신호 vs 실제 성과

```sql
SELECT
    s.ticker,
    s.ticker_name,
    s.strategy,
    s.route_reason,
    s.price AS signal_price,
    db.open,
    db.close,
    ROUND((db.close - db.open) * 100.0 / db.open, 2) AS actual_change_pct,
    CASE WHEN (db.close - db.open) * 100.0 / db.open > 0
        THEN 'false_reject' ELSE 'correct_reject' END AS verdict
FROM signals s
LEFT JOIN daily_bars db
    ON db.symbol = s.ticker
    AND db.date = s.received_at::date
WHERE s.route_action = 'reject'
    AND s.received_at::date = $1
    AND db.open > 0
ORDER BY actual_change_pct DESC;
```

### 놓친 기회 (미스크리닝 상승 종목)

```sql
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
        FROM screener_runs sr,
            jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
        WHERE sr.ran_at::date = $1
    )
ORDER BY change_pct DESC
LIMIT 20;
```

---

## 워치리스트 품질 검증 Queries

### 선정 종목 최근 5일 가격 추이

```sql
-- 워치리스트 종목의 최근 5일 일봉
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

### 선정 종목 당일 성과 vs 스크리너 점수

```sql
-- 워치리스트 종목의 당일 등락률과 스크리너 점수 비교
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

### 미선정 수익 종목 최근 5일 지표 추이

```sql
-- 미선정 상승 종목의 최근 5일 일봉 (전략 조건 추이 분석용)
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
    -- 당일 3% 이상 상승 & 미스크리닝 종목
    SELECT db2.symbol
    FROM daily_bars db2
    WHERE db2.date = $1
      AND db2.open > 0
      AND (db2.close - db2.open) * 100.0 / db2.open > 3.0
      AND db2.symbol NOT IN (
          SELECT jt.value
          FROM screener_runs sr,
              jsonb_array_elements_text(sr.tickers_found::jsonb) AS jt(value)
          WHERE sr.ran_at::date = $1
      )
    ORDER BY (db2.close - db2.open) * 100.0 / db2.open DESC
    LIMIT 10
)
AND db.date >= $1::date - interval '5 days'
AND db.date <= $1
ORDER BY db.symbol, db.date ASC;
```

### 전략 조건 충족 빈도 분석 (보조)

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

---

## KIS API Queries (로컬 Python)

### 계좌 잔고 조회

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

### 당일 체결 내역 조회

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
