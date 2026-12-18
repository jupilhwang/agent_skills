---
name: daily-post-review
description: "Use when generating daily post-market reports after 15:35 KST, inserting trade analysis and strategy analysis into the analysis_reports table. PostgreSQL-only. Covers data gathering, KIS account reconciliation, and automated report registration. For the combined daily review, use auto-trader-review."
---

# Daily Post-Review

매일 장 마감 후 **매매분석 + 전략분석** 리포트를 자동 생성하여 DB에 등록. PostgreSQL (EC2) 전용.

## Contents

- **When to Use** — daily post-market reporting after 15:35 KST
- **Report Display Rules** — formatting rules for the generated report
- **Quick Workflow** — data gathering, KIS reconciliation, and report insertion steps
- **Report Types** — trade analysis and strategy analysis report variants
- **Data Sources** — where trade and account data come from
- **analysis_reports Table Schema** — columns of the target PostgreSQL table
- **5-Dimension Analysis Framework** — dimensions used to analyze each day
- **Common Mistakes** — pitfalls such as load_dotenv usage in scheduled jobs
- **References** — references/data-queries.md and references/report-templates.md

## When to Use

- 장 마감 후 (15:35+ KST) 일일 리뷰
- 사용자가 "일일 분석", "daily review", "오늘 분석" 요청 시
- 대시보드에 리포트 등록이 필요할 때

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

## Quick Workflow

### 0. DB Connection

**PostgreSQL only** — 모든 데이터는 EC2 PostgreSQL `trading` DB에 통합.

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

### 1. 데이터 수집

```bash
SSH="ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209"
PSQL="docker exec auto-trading-postgres psql -U postgres -d trading -t -A"
DATE="YYYY-MM-DD"  # 오늘 날짜 (KST)
```

**PostgreSQL** (signals, positions, trades, screener_runs, activity_log, watchlist, pending_orders, daily_bars, minute_bars, tickers):
```bash
$SSH "$PSQL -c \"<query>\""
```

**Multi-line queries** (heredoc):
```bash
$SSH "docker exec -i auto-trading-postgres psql -U postgres -d trading" <<'EOSQL'
<multi-line query>
EOSQL
```

> 상세 쿼리: `references/data-queries.md`

### 2. KIS 계좌 데이터 수집 (로컬)

```python
# 로컬에서 실행 — fresh token 필요
uv run python -c "
from src.infra.adapters.kis_broker_adapter import KisBrokerAdapter
from src.infra.config.kis_config import KisConfig
config = KisConfig.from_env()
broker = KisBrokerAdapter(config)
# 잔고 조회
balance = broker.get_balance()
# 체결 내역
orders = broker.get_order_history(date='$DATE')
print(balance, orders)
"
```

### 3. 리포트 생성

2개 리포트를 마크다운으로 생성:

| # | 리포트 | 제목 형식 | 내용 |
|---|--------|-----------|------|
| 1 | 매매분석 | `[매매분석] YYYY-MM-DD 일일 매매 리뷰` | 시장, 스크리닝, 진입/청산, 리스크, KIS 계좌, 종합 |
| 2 | 전략분석 | `[전략분석] YYYY-MM-DD 전략 운영 리뷰` | 전략별 현황, 상세진단, 시스템 수정, Q13, 내일 확인 |

> 템플릿: `references/report-templates.md`

### 4. DB INSERT (AsyncAnalysisReportStore — MANDATORY)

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

    report_date = datetime.now(KST).date()

    id1 = await store.save_report(
        report_date=report_date,
        strategy='',
        title=f'[매매분석] {report_date} 일일 매매 리뷰',
        content=REPORT1_MARKDOWN,
        report_type='daily',
    )
    id2 = await store.save_report(
        report_date=report_date,
        strategy='',
        title=f'[전략분석] {report_date} 전략 운영 리뷰',
        content=REPORT2_MARKDOWN,
        report_type='daily',
    )
    print(f'Inserted: 매매분석 id={id1}, 전략분석 id={id2}')
    await engine.dispose()

asyncio.run(insert_reports())
```

> **⚠️ NEVER** use raw SQL `INSERT INTO analysis_reports` — `created_at` has NO DEFAULT; raw SQL will FAIL.
> **⚠️ NEVER** use `asyncpg.connect()` directly — always `engine_factory`.
> **⚠️** `report_date` is `DATE` type — use Python `datetime.date` object.

### 5. 등록 확인

```bash
$SSH "$PSQL -c \"
SELECT id, report_date, title, report_type, created_at
FROM analysis_reports
WHERE report_date = '$DATE'
ORDER BY id DESC;
\""
```

## Report Types

### [매매분석] — 일일 매매 리뷰

5개 섹션으로 구성:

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
5. **KIS 계좌 & 종합** — 실계좌 잔고, 포지션 불일치, 종합 평가

### [전략분석] — 전략 운영 리뷰

6개 섹션으로 구성:

1. **전략별 운영현황** — 테이블 (전략, 모드, 거래수, 승률, PnL, Health)
2. **전략별 상세진단** — 각 전략의 스크리너/진입/청산/리스크 진단
3. **전략 조건 현실성 평가** — 조건 충족 빈도, 비현실적 조합, 개선 방안
4. **시스템 수정현황** — 당일 코드/설정 변경 사항
5. **Q13 파라미터 조정 제안** — strategy-post-review 12Q 기반 제안
   - 전략 수준 개선 추천 (새 지표 추가, 소스 변경, 아키타입 재검토, 우선순위 매트릭스)
6. **내일 확인사항** — 모니터링 포인트, 예정 변경

## Data Sources

| Source | Location | Tables |
|--------|----------|--------|
| EC2 PostgreSQL | `auto-trading-postgres` → `trading` | 모든 테이블 (단일 DB) |
| KIS API | 로컬 | account balance, order history |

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

> **⚠️** `report_date` is `DATE` type — use Python `datetime.date` object.
> **⚠️** `created_at` has NO database default — always write via `AsyncAnalysisReportStore.save_report()` which supplies the timestamp.
> **⚠️** Dashboard API accepts `report_type` values: `daily`, `weekly` only.

## 5-Dimension Analysis Framework

strategy-post-review의 12Q 프레임워크를 참조하되, 매매분석은 **서술형 리포트**로 작성:

| Dimension | 매매분석 반영 | 전략분석 반영 |
|-----------|-------------|-------------|
| Screening (Q1-Q2) | 스크리닝 장단점 | 전략별 스크리너 진단 |
| Execution (Q3-Q6) | 진입/청산 타임라인 + 장단점 | Entry Score, Exit Efficiency |
| Risk (Q7-Q10) | 리스크 게이트, 슬리피지 | 게이트 효과, pending orders |
| Health (Q11-Q12) | 종합 평가 | Health Score, 전략 등급 |
| Adjustment (Q13) | — | 파라미터 조정 제안 |
| Watchlist Quality | 선정 종목 가격·거래량 추이 | 전략별 선정 적절성 |
| Condition Realism | 조건 현실성 평가 | 비현실적 조건 목록 |
| Strategy Improvement | 개선 추천 요약 | 구체적 추천 + 우선순위 |

## Common Mistakes

| 실수 | 수정 |
|------|------|
| `daily_bars` 위치 혼동 | 모든 테이블이 `trading` DB에 통합 — prefix 불필요 |
| 마크다운 내 `'` 미이스케이프 | triple-quote Python 문자열 사용 또는 dollar-quoting `$$content$$` |
| KIS 토큰 만료 상태로 조회 | 로컬에서 fresh token으로 조회 |
| 리포트 중복 INSERT | `report_date + title`로 기존 확인 후 INSERT |
| UTC 시간 사용 | 모든 datetime은 KST (Asia/Seoul) |
| Raw SQL INSERT 사용 | `AsyncAnalysisReportStore.save_report()` 사용 필수 — `created_at` NO DEFAULT |
| `asyncpg.connect()` 직접 사용 | `engine_factory` + `create_engine_from_url()` 사용 |
| 워치리스트 `status = 'qualified'` 사용 | `status = 'active'` 사용 (현재 프로덕션 값) |
| `signals.execution_status` 분석 누락 | 신호 실행 상태 분포 분석 필수: `executed`, `queued`, `risk_rejected`, `qty_zero`, `no_position`, `error` |
| 정합성 수량 불일치 미보고 | KIS 계좌 vs DB 포지션 수량 mismatch 반드시 보고 |
| 실현 P&L 요약 누락 | 완료된 거래(`pnl`, `pnl_pct`, `exited_at` present) 기반 실현 손익 요약 포함 |
| 정적 전략 레지스트리 의존 | `config/strategies.yaml`에서 런타임 파생 — 정적 목록 의존 금지 |

## References

- `references/report-templates.md` — 매매분석 + 전략분석 마크다운 템플릿
- `references/data-queries.md` — EC2 PostgreSQL + KIS API 데이터 수집 쿼리
- `strategy-post-review` skill — 12Q + Adjustment 분석 프레임워크 상세
