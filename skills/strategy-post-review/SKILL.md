---
name: strategy-post-review
description: "Analyzes trading performance after market close using the 12Q + Q2-B + Adjustment (Q13/Q13-B) post-market framework for auto-trading systems, querying PostgreSQL only. Use when reviewing a day's trades, generating the post-market report, checking strategy metrics, or deciding adjustment actions. For the combined daily review, use auto-trader-review."
---

# Strategy Post-Review

## Contents

- Overview — what the post-market review covers
- When to Use — trigger conditions
- Report Display Rules — required report formatting
- Quick Workflow — steps to run the review
- Strategy Registry — strategies under review
- 5 Analysis Dimensions — dimensions of analysis
- Key Metrics Quick Reference — metric definitions at a glance
- Action Item Decision Tree — turning findings into actions
- Q13: Adjustment Recommendations — parameter adjustment guidance
- New Features — recent additions
- References — references/analysis-framework.md, metrics-glossary.md, sql-queries.md, scripts/post_market_review.py (report runner)

## Overview

12Q + Q2-B + Adjustment post-market analysis framework for auto-trading. Evaluates performance across 5 dimensions: **Screening**, **Execution**, **Risk**, **Health**, **Adjustment** — then synthesizes findings into **Q13: Strategy Adjustment Recommendations** with strategy-composer guardrail validation and **Q13-B: Strategy-Level Improvement Recommendations** for structural changes beyond parameter tuning.

**DB**: PostgreSQL `trading` database (EC2 Docker) — 모든 테이블 단일 DB.

## When to Use

- After market close (15:35+ KST) for daily review
- When tuning strategy parameters in `config/strategies.yaml`
- When diagnosing why a strategy underperforms
- When comparing screener quality across strategies
- When seeking specific parameter change suggestions validated against guardrails
- When analyzing pending order fill rates and broker reconciliation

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

### DB Connection

**PostgreSQL only** — 모든 데이터는 EC2 PostgreSQL `trading` DB에 통합.

```bash
ssh -i ~/works/ssh/jhwang-aws-ssh.pem ubuntu@13.124.230.209 "docker exec auto-trading-postgres psql -U postgres -d trading -t -A -c '<query>'"
```

> **⚠️ Anti-pattern**: `asyncpg.connect(host='...', ...)` 직접 사용 금지 — 항상 `engine_factory` 사용.
> **⚠️ Anti-pattern**: `sqlite3`, `trading.db`, `market.db`, `DB_BACKEND` 참조 금지 — SQLite 백엔드는 제거됨.

1. Gather data from DB (PostgreSQL EC2)
2. Query KIS account via local Python (fresh token + balance + order history)
3. Run 12Q analysis across 5 dimensions
4. Analyze `signals.execution_status` distribution: `executed`, `queued`, `risk_rejected`, `qty_zero`, `no_position`, `error`
5. Generate report in markdown
6. Review Q13 adjustment recommendations (guardrail-validated)
7. **INSERT report via `AsyncAnalysisReportStore.save_report()`**:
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

   async def main():
       engine = create_engine_from_url()
       store = AsyncAnalysisReportStore(engine)
       await store.init_db()
       row_id = await store.save_report(
           report_date=datetime.now(KST).date(),
           strategy='',
           title='[전략분석] ...',
           content=REPORT_MARKDOWN,
           report_type='daily',
       )
       print(f'Inserted: id={row_id}')
       await engine.dispose()

   asyncio.run(main())
   ```
   > **⚠️ NEVER** use raw SQL `INSERT INTO analysis_reports` — `created_at` has NO DEFAULT.
8. Apply parameter adjustments to `config/strategies.yaml` (use `strategy-composer` skill)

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

**Strategy derivation**: Always check `config/strategies.yaml` for the current list:
```bash
grep -E "^\\s*(name|enabled|book|regime):" config/strategies.yaml
```

## 5 Analysis Dimensions

> Q2 has sub-parts: Q2-A (Missed Opportunity) and Q2-B (Condition Realism). Other Qs have enhancement sub-sections (Q1-B, Q3-B, Q5-Q6 Enhancement, Q13-B) for deeper analysis.

| Dimension | Questions | Focus |
|-----------|-----------|-------|
| **Screening** | Q1, Q1-B, Q2, Q2-B | 스크리너 적중률, 워치리스트 품질, 놓친 기회, 조건 현실성 |
| **Execution** | Q3, Q3-B, Q4-Q6 | 진입/청산 타이밍 최적화, 진입 지연 분석 |
| **Risk** | Q7-Q10 | 리스크 게이트, 시장 환경, 집중도, 슬리피지, pending orders |
| **Health** | Q11-Q12 | 시간대 패턴, 전략 건강도 종합 |
| **Condition Realism** | Q2-B | 전략 조건 현실성, 동시충족률, 비현실적 조건 개선 |
| **Adjustment** | Q13, Q13-B | 전략 파라미터 조정 제안 (가드레일 검증), 전략 수준 개선 추천 |

## Key Metrics Quick Reference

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
| Win Rate (20d) | >50% | <35% | Q12 |
| Strategy Improvement Priority | — | — | Q13-B |

## Action Item Decision Tree

- **Health Score < 40** (Sick) -> Disable strategy, full parameter review
- **Health Score 40-59** (Warn) -> Tighten risk gates, reduce position size
- **False Rejection Rate > 40%** -> Loosen risk gate thresholds
- **Entry Score < 40** -> Review order type (limit vs market), timing
- **Exit Efficiency < 50%** -> Review trailing stop / take-profit levels
- **Screener Hit Rate < 15%** -> Review screener conditions in strategies.yaml
- **Watchlist Quality Rate < 50%** -> Review screener alignment with strategy archetype
- **Condition Combined Pass Rate < 5%** -> Reduce condition count or widen thresholds
- **Entry Delay > 15min consistently** -> Review order type (limit→market) or signal pipeline latency
- **Metrics within thresholds** -> No action needed, continue monitoring
- **Q13 suggestions** -> Apply guardrail-validated parameter changes (backtest first)
- **Q13-B strategy-level recommendations** -> Apply structural changes after backtest (new indicators, source changes)

## Q13: Adjustment Recommendations

Q13 cross-references all Q1-Q12 findings to generate per-strategy parameter change suggestions:

- **Screener relaxation** (from Q2 condition fail frequencies)
- **Entry timing** (from Q3/Q4 entry scores and improvements)
- **Exit parameters** (from Q5/Q6 exit quality and efficiency)
- **Risk gate tuning** (from Q7 false rejection rates)
- **Strategy enable/disable** (from Q12 health scores)
- **전략 조건 현실성 평가** (from Q2-B condition pass rates and unrealistic conditions)
- **전략 수준 개선 추천** (new indicators, screener source changes, archetype reassessment)
- **우선순위 매트릭스**: 효과 크기 × 구현 난이도 기반 우선순위

Each suggestion is validated against strategy-composer guardrails:
- ✅ Valid: within archetype parameter ranges
- ❌ HARD BLOCK: violates absolute prohibitions (e.g., swing SL < 5%, KRX short)

## New Features

- **Morning stale cleanup**: 장 시작 전 stale pending orders 정리
- **Broker reconciliation**: KIS 실계좌 vs 시스템 포지션 불일치 감지 (수량 mismatch 포함)
- **Pending order sell execution**: 미체결 매도 주문 재실행
- **Report destination**: `analysis_reports` table — PostgreSQL (EC2) via `AsyncAnalysisReportStore.save_report()`
- **Execution status analysis**: `signals.execution_status` 분포 분석 (`executed`, `queued`, `risk_rejected`, `qty_zero`, `no_position`, `error`)
- **Realized P&L summary**: 완료된 거래(`pnl`, `pnl_pct`, `exited_at` present) 기반 실현 손익 요약

## References

- `references/analysis-framework.md` — 12Q + Adjustment 분석 프레임워크 상세
- `references/sql-queries.md` — PostgreSQL 분석 쿼리 모음 (단일 trading DB)
- `references/metrics-glossary.md` — 30+ 메트릭 정의 및 임계값
- `daily-post-review` skill — 리포트 생성 및 DB INSERT 워크플로
