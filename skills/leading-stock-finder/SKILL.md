---
name: leading-stock-finder
description: "주도주를 탐색한다. 장 시작 직후(9:15 KST) 거래대금·등락률 상위 종목을 테마/섹터로 매핑해 주도 테마 TOP 3와 주도주 TOP 3를 식별하고, Toss+KIS API 데이터로 Markdown 리포트를 만들어 대시보드에 업로드한다. 주도주 찾기, 오늘 돈이 몰리는 테마, 장초반 거래대금 상위 분석을 요청받을 때 사용한다."
---

# 스킬: 주도주 탐색 (Leading Stock Finder)

> 장 시작 직후(9:15 KST) 거래대금 상위 종목을 수집하고,
> 테마/섹터별로 그룹핑하여 **"지금 돈이 몰리는 테마"**와 **"그 테마의 주도주"**를 자동 식별합니다.
> 분석 결과는 Markdown 리포트로 생성되어 대시보드 `analysis_reports` 테이블에 저장됩니다.

## Contents

- 빠른 시작 — 프로젝트 루트에서 스크립트 실행
- 워크플로 — 수집, 테마 매핑, 주도주 선정, 업로드 단계
- 스케줄 — 실행 시점
- 데이터 소스 — Toss, KIS API
- 스코어링 공식 — 주도 테마·주도주 점수 계산
- 리포트 구조 — Markdown 리포트 형식
- Toss 종목 링크 — 종목 링크 규칙
- 핵심 파일 — 관련 스크립트 위치
- 관련 스킬 — 연계 스킬
- references/ — scoring_formula.md 점수 공식
- scripts/ — leading_stock_finder.py 실행 스크립트

## 빠른 시작

```bash
# 프로젝트 루트에서 실행 (src/ 임포트가 필요하므로 workdir 필수)
cd /Users/jhwang/works/test/auto-trading
uv run python ~/.config/opencode/skills/leading-stock-finder/scripts/leading_stock_finder.py
```

> **주의**: 반드시 프로젝트 루트(`/Users/jhwang/works/test/auto-trading`)에서 실행해야 합니다.
> 스크립트가 `src.infra.adapters.toss_api_client`, `src.infra.adapters.kis_market_data_adapter` 등을 임포트합니다.

## 워크플로

1. Toss `fetch_ranking("biggest_total_amount")` → 거래대금 TOP 30
2. Toss `fetch_ranking("heavy_soar")` + KIS `get_fluctuation_ranking(30)` → 등락률 TOP 30
3. 병합 + 복합 스코어링 (거래대금 0.6 + 등락률 0.4) → 상위 30개 cap
4. Toss `fetch_trending_categories()` → 트렌딩 테마 → `fetch_category_stocks()` → 종목 교차매핑 → `sector_mapping.json` fallback
5. 섹터 스코어 계산 → 주도 테마 TOP 3
6. 테마별 composite TOP 3 → 주도주 선정
7. Markdown 리포트 생성 (Toss 종목 링크 포함)
8. PostgreSQL `analysis_reports` 저장

## 스케줄

- **자동 1차**: 평일 09:15 KST (장 초반 포착)
- **자동 2차**: 평일 10:00 KST (30분 후 검증)
- **수동 호출**: opencode 대화에서 수시 가능

## 데이터 소스

| 소스 | 엔드포인트 | 용도 |
|------|-----------|------|
| Toss ranking | `wts-cert-api.tossinvest.com` ranking | 거래대금/급등 순위 |
| Toss categories | `wts-info-api.tossinvest.com` tics | 트렌딩 테마 + 구성종목 |
| KIS ranking | KIS market data `/ranking/fluctuation` | 등락률 교차 검증 (Optional) |
| `config/sector_mapping.json` | 로컬 파일 | 종목↔섹터 정적 매핑 fallback |

## 스코어링 공식

`references/scoring_formula.md` 참조.

- **개별 종목**: `composite = amount_rank_score * 0.6 + change_rank_score * 0.4`
- **섹터/테마**: `sector_score = sum(composite_score for stocks in theme)`
- **주도주**: 각 주도 테마(TOP 3) 내 `composite_score` 기준 TOP 3

## 리포트 구조

1. **핵심 요약** — 주도 테마 TOP 3, 각 테마 주도주 TOP 3, Toss 종목 링크
2. **주도주 상세** — 테마별 거래대금, 등락률, 복합점수
3. **복합 스코어 TOP 30** — 거래대금+등락률 복합 스코어 기준 전체 목록

## Toss 종목 링크

리포트에 포함되는 종목 링크 형식:

```
https://www.tossinvest.com/stocks/{ticker}
```

예: [삼성전자(005930)](https://www.tossinvest.com/stocks/005930)

## 핵심 파일

| 파일 | 역할 |
|------|------|
| `src/infra/adapters/toss_api_client.py` | `TossApiClient` — Toss API 클라이언트 |
| `src/infra/adapters/kis_market_data_adapter.py` | `KISMarketDataAdapter` — KIS 랭킹 |
| `config/sector_mapping.json` | 종목↔섹터 정적 매핑 |
| `src/infra/db/async_analysis_report_store.py` | 리포트 DB 저장 |
| `scripts/leading_stock_finder.py` | 분석 스크립트 (이 스킬) |

## 관련 스킬

| 스킬 | 관계 |
|------|------|
| `investor-flow-analysis` | 투자자 매매동향 분석 (동일 DB 저장 패턴) |
| `watchlist-management` | 스크리너 기반 워치리스트 관리 |
| `trade-analysis` | 매매 기록 기반 성과 지표 |
