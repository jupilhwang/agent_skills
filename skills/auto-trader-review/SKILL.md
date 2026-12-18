---
name: auto-trader-review
description: "장 마감 후 매매분석과 전략분석을 통합해 일일 리뷰를 만든다. PostgreSQL에서 데이터를 수집하고 12Q+Q2-B 분석을 거쳐 매매·전략 리포트를 생성한 뒤 DB에 업로드한다. 장 마감 후 일일 리뷰, 매매분석, 전략분석 리포트가 필요할 때 사용하며, daily-post-review와 strategy-post-review를 하나의 워크플로로 통합한 스킬이다."
---

# Auto Trader Review — 일일 매매·전략 통합 분석

장 마감 후 **매매분석 + 전략분석** 리포트를 하나의 워크플로로 생성하여 대시보드 DB에 등록.

## Contents

- When to Use — 사용 시점
- Report Display Rules — 리포트 표시 규칙
- One-Shot Workflow — 데이터 수집부터 분석, 리포트 생성, DB 업로드까지의 단일 워크플로
- Strategy Registry — 전략 목록과 관리 방식
- Data Sources — 사용하는 데이터 소스
- analysis_reports Table Schema — 업로드 대상 테이블 스키마
- Common Mistakes — 자주 발생하는 실수
- References — 참고 문서
- 부속 파일: `references/` (분석 프레임워크, 데이터 쿼리, 지표 용어집, 리포트 템플릿)

## When to Use

- 장 마감 후 (15:35+ KST) 일일 리뷰
- 사용자가 "매매분석", "전략분석", "일일 리뷰", "오늘 분석", "daily review", "post-market" 요청 시
- 하루 마감 시 통합 분석이 필요할 때

## Report Display Rules

### 종목 표기 규칙 (Ticker Display — Toss Invest 링크)

리포트에 표시되는 모든 종목/ETF는 **종목명과 티커를 모두 Toss Invest 주문 페이지로 링크**한 마크다운 형식을 사용합니다.

**Markdown 템플릿:**

```md
[{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order))
```

**`{{toss_stock_code}}` 정규화 규칙 (A-prefix):**
- 6자리 숫자 → `A` 접두사 추가: `005930` → `A005930`
- 대문자 `A` 접두사 → 그대로 유지: `A005930` → `A005930`
- 소문자 `a` 접두사 → 대문자로 정규화: `a005930` → `A005930`
- ❌ 이중 접두사 금지: `AA005930` 절대 생성 금지 (이미 `A`/`a`가 있으면 추가하지 않음)

**예시:**
- ✅ 올바른 표기: `[삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order))`
- ✅ ETF: `[KODEX 200](https://www.tossinvest.com/stocks/A069500/order) ([069500](https://www.tossinvest.com/stocks/A069500/order))`
- ⚠️ 평문 `삼성전자(005930)` — 렌더러가 마크다운을 지원하지 않는 환경에서만 허용 (renderer-stripped fallback). 마크다운 지원 환경에서는 Toss 링크 형식 사용 필수.
- ❌ 티커만 표시: `005930` 또는 `[005930](...)` 단독
- ❌ 티커-이름 순서: `[005930](...) [삼성전자](...)`
- ❌ 한쪽만 링크: `[삼성전자](...) (005930)`

**Fallback 규칙:**
- 티커 코드는 항상 6자리 문자열로 유지 (선행 0 보존: `005930`, `069500`); `{{toss_stock_code}}`는 위 정규화 규칙 적용 후 사용
- 이름+티커 모두 가용 → `[name](toss_url) ([ticker](toss_url))` (기본, 두 링크 모두 동일 URL)
- 이름 없이 티커만 가용 → `([005930](https://www.tossinvest.com/stocks/A005930/order))` — 경고 로그 권장
- 티커 없이 이름만 가용 → `삼성전자` (링크 없음) — 경고 로그 권장 (Toss URL 생성 불가)
- 둘 다 없음 → `(unknown)` — 경고 필수

테이블에서 종목과 종목명이 별도 컬럼으로 분리된 경우, 리포트 렌더링 시 단일 `종목` 컬럼으로 통합하여 위 마크다운 템플릿 형식으로 표시합니다. 이 "컬럼 분리 금지" 규칙은 렌더된 리포트/출력에만 적용됩니다 — SQL 쿼리나 내부 데이터 처리에서는 별도 컬럼 사용이 자유롭습니다.

### 시장 분석 데이터 소스 (Naver Finance — 보조 참조)

시장 분석/전략 분석 리포트에서 시장 맥락이 필요한 경우, DB ETF 데이터(정량 분석)에 더해 네이버 금융을 **보조적으로** 참조하여 정성적 시장 내러티브를 보강합니다. 네이버 금융은 non-blocking 보조 소스이며, DB 데이터가 정량 메트릭의 권위 있는 소스입니다.

| 데이터 | URL |
|--------|-----|
| KOSPI 지수 | https://finance.naver.com/sise/sise_index.naver?code=KOSPI |
| KOSDAQ 지수 | https://finance.naver.com/sise/sise_index.naver?code=KOSDAQ |
| 업종별 등락 | https://finance.naver.com/sise/sise_group.naver?type=upjong |
| 투자자별 매매동향 | https://finance.naver.com/sise/investorDealTrendDay.naver |
| 주요 뉴스 | https://finance.naver.com/news/mainnews.naver |

- **DB 데이터 (권위 소스)**: KODEX 200(069500), KODEX 코스닥150(229200) ETF 데이터로 정량적 regime/수익률 계산
- **네이버 금융 (보조 소스, non-blocking)**: 지수 종가/등락, 업종별 동향, 투자자 수급, 주요 뉴스/이벤트로 정성적 내러티브 보강
- 네이버 금융 일부 페이지 접근 불가 또는 인코딩 깨짐 시, 접근 가능한 페이지만 활용하고 DB 데이터로 진행. 리포트에 `> ⚠️ 네이버 금융 일부 참조 불가 — DB 데이터 기반 분석` 명시

## One-Shot Workflow

> 한 번의 요청으로 데이터 수집 → 분석 → 리포트 2건 생성 → DB 등록까지 완료

### DB Connection

**PostgreSQL only** — 모든 데이터는 EC2 PostgreSQL `trading` DB에 통합.

**Read queries** (SSH):
```bash
SSH="ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209"
$SSH "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'"
```

**Read queries** (engine_factory — 로컬 Python):
```python
import sys, os, pathlib; sys.path.insert(0, '.')
# ⚠️ load_dotenv() 사용 금지 — Python 3.14+ assertion 오류 위험 (scheduled job 환경)
# 대신 수동 .env 파싱 또는 직접 DATABASE_URL 전달
for line in pathlib.Path('.env').read_text().splitlines():
    if line.strip() and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1)
        os.environ.setdefault(k.strip(), v.strip())
import asyncio
from sqlalchemy import text
from src.infra.db.engine_factory import create_engine_from_url

async def query_db():
    engine = create_engine_from_url()
    async with engine.connect() as conn:
        rows = (await conn.execute(text("YOUR SQL HERE"))).mappings().all()
        for r in rows:
            print(dict(r))
    await engine.dispose()

asyncio.run(query_db())
```

> **⚠️ Anti-pattern**: `asyncpg.connect(host='...', ...)` 직접 사용 금지 — 항상 `engine_factory` 사용.
> **⚠️ Anti-pattern**: `sqlite3`, `trading.db`, `market.db`, `DB_BACKEND` 참조 금지 — SQLite 백엔드는 제거됨.

### Step 1. 데이터 수집

> 아래 쿼리는 PostgreSQL (EC2) 기준입니다.

```bash
SSH="ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209"
DATE="YYYY-MM-DD"  # 오늘 날짜 (KST)
```

**PostgreSQL** (모든 테이블이 하나의 `trading` DB에 통합):
```bash
$SSH "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'"
```

**Multi-line queries** (heredoc 사용):
```bash
$SSH "docker exec -i auto-trading-postgres psql -U postgres -d trading" <<'EOSQL'
<query>
EOSQL
```

#### 필수 수집 데이터

| # | 데이터 | DB | 용도 |
|---|--------|-----|------|
| 1 | 당일 신호 분포 (signals) | trading | Q1 스크리닝 분석, 리스크 게이트 |
| 2 | 당일 거래 내역 (trades) | trading | 진입/청산 분석, 성과 계산 |
| 3 | 현재 포지션 (positions) | trading | 포트폴리오, KIS 정합성 |
| 4 | 스크리너 결과 (screener_runs) | trading | Q1-Q2 스크리닝 분석 |
| 5 | 워치리스트 (watchlist) | trading | Q1-B 워치리스트 품질 |
| 6 | 활동 로그 (activity_log) | trading | 시스템 이벤트 추적 |
| 7 | 대기 주문 (pending_orders) | trading | Q10 체결률 분석 |
| 8 | 시장 지수 (daily_bars: 069500, 229200) | trading | Q8 시장 환경 |
| 9 | 당일 상승률 상위 (daily_bars) | trading | Q2 놓친 기회 |
| 10 | 워치리스트 종목 5일 추이 (daily_bars) | trading | Q1-B 품질 검증 |
| 11 | 분봉 데이터 (minute_bars) | trading | Q3-Q6 진입/청산 분석 |
| 12 | 최근 20일 성과 (trades) | trading | Q12 Health Score |

> 상세 쿼리: `references/data-queries.md`

### Step 2. KIS 계좌 데이터 수집 (로컬)

```python
# 로컬에서 실행 — fresh token 필요
uv run python -c "
import asyncio
from src.infra.adapters.kis_broker_adapter import KisBrokerAdapter
from src.infra.config.kis_config import KisConfig

async def main():
    config = KisConfig.from_env()
    broker = KisBrokerAdapter(config)
    balance = await broker.get_balance()
    orders = await broker.get_order_history(date='$DATE')
    print('=== Balance ===')
    print(f'Cash: {balance.cash:,}')
    print(f'Total: {balance.total_value:,}')
    for pos in balance.positions:
        print(f'  {pos.ticker} {pos.name}: {pos.qty}주 @ {pos.avg_price:,}')
    print('=== Orders ===')
    for o in orders:
        print(f'  {o.ticker} {o.side} {o.qty}주 @ {o.price:,} ({o.status})')

asyncio.run(main())
"
```

### Step 3. 분석 실행

**12Q + Q2-B + Adjustment (Q13/Q13-B)** 프레임워크:

| Dimension | Questions | 핵심 분석 |
|-----------|-----------|----------|
| **Screening** | Q1, Q1-B, Q2, Q2-B | 스크리너 적중률, 워치리스트 품질(가격·거래량 추이), 놓친 기회(갭·일시적/구조적), 조건 현실성(동시충족률) |
| **Execution** | Q3, Q3-B, Q4-Q6 | 진입 타이밍(Entry Score, MAE/MFE), 진입 지연, 청산 효율(Exit Efficiency), 조기 청산, 조건 적정성 |
| **Risk** | Q7-Q10 | 리스크 게이트 효과(False Rejection), 시장 환경(Regime), 포트폴리오 집중도, 슬리피지, 체결률 |
| **Health** | Q11-Q12 | 시간대별 패턴, Health Score (Profitability 30 + Consistency 30 + Risk 20 + Efficiency 20 = 100) |
| **Adjustment** | Q13, Q13-B | 파라미터 조정(가드레일 검증), 전략 수준 개선 추천(새 지표, 소스 변경, 아키타입 재검토, 우선순위 매트릭스) |

> 상세 프레임워크: `references/analysis-framework.md`
> 메트릭 정의: `references/metrics-glossary.md`

#### Key Metrics Quick Reference

| Metric | Good | Warning | Q |
|--------|------|---------|---|
| Screener Hit Rate | >30% | <15% | Q1 |
| Watchlist Quality Rate | >70% | <50% | Q1-B |
| Opportunity Cost | <5% | >15% | Q2 |
| Condition Combined Pass Rate | >10% | <5% | Q2-B |
| Entry Score | >60 | <40 | Q3 |
| Entry Delay | <5min | >15min | Q3-B |
| Exit Efficiency | >70% | <50% | Q6 |
| False Rejection Rate | <20% | >40% | Q7 |
| Regime Alignment | >60% | <40% | Q8 |
| Avg Slippage | <0.3% | >0.5% | Q10 |
| Fill Rate | >90% | <70% | Q10 |
| Health Score | >80 | <60 | Q12 |

#### Action Item Decision Tree

- **Health Score < 40** (Sick) → 전략 비활성화, 전면 리뷰
- **Health Score 40-59** (Warn) → 포지션 축소, 파라미터 리뷰
- **Watchlist Quality Rate < 50%** → 스크리너-아키타입 정합성 점검
- **Condition Combined Pass Rate < 5%** → 조건 수 감소 또는 임계값 완화
- **False Rejection Rate > 40%** → 리스크 게이트 완화
- **Entry Score < 40** → 주문 타입/타이밍 변경
- **Entry Delay > 15min** → signal pipeline 점검, limit→market 전환
- **Exit Efficiency < 50%** → trailing stop / take-profit 조정
- **Screener Hit Rate < 15%** → strategies.yaml 스크리너 조건 리뷰
- **Q13-B 전략 수준 추천** → 백테스트 후 구조적 변경 적용

### Step 4. 리포트 생성

2개 리포트를 마크다운으로 생성:

| # | 리포트 | 제목 형식 | 섹션 수 |
|---|--------|-----------|---------|
| 1 | 매매분석 | `[매매분석] YYYY-MM-DD 일일 매매 리뷰` | 6개 (시장, 스크리닝, 진입/청산, 리스크, KIS계좌, 종합) |
| 2 | 전략분석 | `[전략분석] YYYY-MM-DD 전략 운영 리뷰` | 6개 (운영현황, 상세진단, 조건현실성, 시스템수정, Q13제안, 내일확인) |

#### [매매분석] — 일일 매매 리뷰

1. **시장 분석** — KOSPI/KOSDAQ 등락, 시장 regime, 섹터 동향
2. **스크리닝 분석** — 전략별 스크리너 결과, 장단점, 놓친 기회
   - 워치리스트 품질 검증 (선정 종목 가격·거래량 추이 기반 적절성 평가)
   - 미선정 수익종목 원인 분석 (탈락 조건, 갭 분석, 일시적/구조적 탈락 구분)
   - 스크리닝 개선 추천 (조건 완화, 새 지표 추가, 소스 변경, 조건 단순화)
3. **진입/청산 내역** — 타임라인, 개별 거래 장단점, Entry Score, Exit Efficiency
   - 타이밍 적정성 분석 (최적 시점 대비 진입/청산 지연 정량 분석)
   - 전략 조건 현실성 평가 (조건 충족 빈도, 비현실적 조합 식별)
   - 진입/청산 개선 추천 (타이밍·조건 개선 방향 + 근거)
4. **리스크 & 포트폴리오** — 게이트 효과, 포지션 집중도, 슬리피지
5. **KIS 계좌 & 정합성** — 실계좌 잔고, 포지션 불일치, 종합 평가
6. **종합 평가** — 영역별 등급 + 자유 메모

#### [전략분석] — 전략 운영 리뷰

1. **전략별 운영현황** — 테이블 (전략, 모드, 거래수, 승률, PnL, Health)
2. **전략별 상세진단** — 각 전략의 스크리너/진입/청산/리스크/조건현실성 진단
3. **전략 조건 현실성 평가** — 조건 충족 빈도, 비현실적 조합, 개선 방안
4. **시스템 수정현황** — 당일 코드/설정 변경 사항
5. **Q13 파라미터 조정 제안** — 12Q 기반 제안 + 전략 수준 개선 추천 (우선순위 매트릭스)
6. **내일 확인사항** — 모니터링 포인트, 예정 변경

> 상세 템플릿: `references/report-templates.md`

### Step 5. DB INSERT (AsyncAnalysisReportStore — MANDATORY)

**Primary method** — `engine_factory` + `AsyncAnalysisReportStore.save_report()`:

```python
import sys, os, pathlib; sys.path.insert(0, '.')
# ⚠️ load_dotenv() 사용 금지 — Python 3.14+ assertion 오류 위험 (scheduled job 환경)
for line in pathlib.Path('.env').read_text().splitlines():
    if line.strip() and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1)
        os.environ.setdefault(k.strip(), v.strip())
import asyncio
from datetime import datetime
from src.domain.common.timezone import KST
from src.infra.db.engine_factory import create_engine_from_url
from src.infra.db.async_analysis_report_store import AsyncAnalysisReportStore

async def insert_reports():
    engine = create_engine_from_url()
    store = AsyncAnalysisReportStore(engine)
    await store.init_db()

    report_date = datetime.now(KST).date()  # 또는 PRE-CHECK에서 결정한 날짜

    # 매매분석
    id1 = await store.save_report(
        report_date=report_date,
        strategy='',
        title=f'[매매분석] {report_date} 일일 매매 리뷰',
        content=REPORT1_MARKDOWN,
        report_type='daily',
    )
    print(f'매매분석 inserted: id={id1}')

    # 전략분석
    id2 = await store.save_report(
        report_date=report_date,
        strategy='',
        title=f'[전략분석] {report_date} 전략 운영 리뷰',
        content=REPORT2_MARKDOWN,
        report_type='daily',
    )
    print(f'전략분석 inserted: id={id2}')
    await engine.dispose()

asyncio.run(insert_reports())
```

> **⚠️ NEVER** use raw SQL `INSERT INTO analysis_reports` — `created_at` has NO DEFAULT; raw SQL will FAIL with IntegrityError.
> **⚠️ NEVER** use `asyncpg.connect()` directly — always `engine_factory`.
> **⚠️** `report_date` is `DATE` type — use Python `datetime.date` object (not string).
> **⚠️** Always write scripts to a temp `.py` file, then run with `uv run python <file>`. Inline `-c` breaks with long content.

### Step 6. 등록 확인

```bash
$SSH "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c \"
SELECT id, report_date, title, report_type, created_at
FROM analysis_reports
WHERE report_date = '$DATE'
ORDER BY id DESC;
\""
```

## Strategy Registry

> **⚠️ Do NOT rely on this static table.** Derive enabled/regime-active strategies from `config/strategies.yaml` at runtime. The table below is a reference example only.

| Name | Mode | Archetype |
|------|------|-----------|
| sector_leader | live | Sector Leader Momentum |
| leader | dry-run | MA Alignment (Trend Following) |
| oneil | dry-run | New High Breakout |
| vwap_reversal | dry-run | VWAP Band Reversion |
| intraday | dry-run | Pullback Breakout |
| dbb_vp | dry-run | Momentum Goldilocks (RSI 40-70 + VWAP) |
| vwap_intraday | dry-run | VWAP Bounce (close≥VWAP + low≤VWAP + RSI 35-65) |

**Strategy derivation**: Always check `config/strategies.yaml` for the current list of enabled strategies and their regime settings. Example:
```bash
grep -E "^\\s*(name|enabled|book|regime):" config/strategies.yaml
```

## Data Sources

| Source | Location | Tables |
|--------|----------|--------|
| EC2 PostgreSQL | `auto-trading-postgres` → `trading` | 모든 테이블 (단일 DB) |
| KIS API (로컬) | — | account balance, order history |

## analysis_reports Table Schema

```sql
CREATE TABLE IF NOT EXISTS analysis_reports (
    id BIGSERIAL PRIMARY KEY,
    report_date DATE NOT NULL,
    strategy TEXT NOT NULL DEFAULT '',   -- 전략명 (빈 문자열 = 전체)
    title TEXT NOT NULL,                 -- [매매분석] or [전략분석] prefix
    content TEXT NOT NULL,               -- 마크다운 본문
    report_type TEXT NOT NULL DEFAULT 'daily', -- daily, weekly (dashboard API accepts only these two)
    created_at TIMESTAMPTZ NOT NULL  -- no DB default; supplied by save_report()
);
```

> **⚠️** `report_date` is `DATE` type — use Python `datetime.date` object with asyncpg/SQLAlchemy.
> **⚠️** `created_at` has NO database default — always write via `AsyncAnalysisReportStore.save_report()` which supplies the timestamp.
> **⚠️** Dashboard API accepts `report_type` values: `daily`, `weekly` only.

## Common Mistakes

| 실수 | 수정 |
|------|------|
| `daily_bars`에 `market.` prefix 사용 | 모든 테이블이 `trading` DB에 통합 — prefix 불필요 |
| 마크다운 내 `'` 미이스케이프 | triple-quote Python 문자열 사용 또는 dollar-quoting `$$...$$` |
| KIS 토큰 만료 상태로 조회 | 로컬에서 fresh token으로 조회 |
| 리포트 중복 INSERT | `report_date + title`로 기존 확인 후 INSERT |
| UTC 시간 사용 | 모든 datetime은 KST (Asia/Seoul) |
| 12Q 분석 누락 | 모든 Q 항목 최소 요약이라도 포함 |
| 워치리스트 품질 검증 누락 | Q1-B 필수 — 선정 종목 가격·거래량 추이 분석 |
| 놓친 기회 원인 미분석 | Q2 필수 — 탈락 조건 갭 + 일시적/구조적 분류 |
| 전략 조건 현실성 평가 누락 | Q2-B 필수 — 동시충족률 + 비현실적 조건 |
| 진입/청산 타이밍 분석 누락 | Q3-B 필수 — 지연 분석 + 적정성 평가 |
| 전략 개선 추천 누락 | Q13-B 필수 — 파라미터 외 전략 수준 개선 추천 |
| Raw SQL INSERT 사용 | `AsyncAnalysisReportStore.save_report()` 사용 필수 — `created_at` NO DEFAULT |
| `asyncpg.connect()` 직접 사용 | `engine_factory` + `create_engine_from_url()` 사용 |
| `signals.execution_status` 분석 누락 | 신호 실행 상태 분포 분석 필수: `executed`, `queued`, `risk_rejected`, `qty_zero`, `no_position`, `error` |
| 정합성 수량 불일치 미보고 | KIS 계좌 vs DB 포지션 수량 mismatch 반드시 보고 |
| 실현 P&L 요약 누락 | 완료된 거래(`pnl`, `pnl_pct`, `exited_at` present) 기반 실현 손익 요약 포함 |
| 워치리스트 `status = 'qualified'` 사용 | `status = 'active'` 사용 (현재 프로덕션 값) |
| 정적 전략 레지스트리 의존 | `config/strategies.yaml`에서 런타임 파생 — 정적 목록 의존 금지 |

## References

- `references/report-templates.md` — 매매분석 + 전략분석 마크다운 템플릿
- `references/data-queries.md` — EC2 PostgreSQL + KIS API 통합 데이터 수집 쿼리
- `references/analysis-framework.md` — 12Q + Q2-B + Adjustment 분석 프레임워크 상세
- `references/metrics-glossary.md` — 30+ 메트릭 정의 및 임계값
