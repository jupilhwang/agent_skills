---
name: investor-flow-analysis
description: "투자자별 매매동향을 분석해 외국인·기관·금융투자가 동시에 순매수한 종목을 찾는다. Toss API 실시간 데이터로 Markdown 리포트를 만들고 대시보드 analysis_reports에 업로드한다. 투자자별 수급, 외국인/기관 동시 순매수, 금융투자 순매수 종목 탐색, 수급 리포트 생성을 요청받을 때 사용한다."
---

# 스킬: 투자자별 매매동향 분석 (Investor Flow Analysis)

> Toss Securities API를 활용하여 외국인, 기관, 금융투자(증권사)가 동시에 순매수하고 있는 종목을 탐색합니다.
> 분석 결과는 Markdown 리포트로 생성되어 대시보드 `analysis_reports` 테이블에 저장됩니다.

## Contents

- 빠른 시작 — 프로젝트 루트에서 분석 스크립트 실행하는 방법
- 워크플로 — 데이터 수집부터 리포트 업로드까지 단계
- 스케줄 — 실행 시점과 주기
- 데이터 소스 — 사용하는 Toss API 엔드포인트
- 투자자 분류 체계 — 외국인·기관·금융투자 구분
- 핵심 파일 — 관련 스크립트와 모듈 위치
- Toss API 필드 매핑, Toss 종목 링크 — 응답 필드 해석과 링크 규칙
- 리포트 구조, 장중 제한사항 — 출력 형식과 장중 데이터 한계
- 관련 스킬 — 연계 스킬
- references/ — 투자자 분류, Toss API 필드 설명
- scripts/ — investor_flow_analysis.py 분석 실행 스크립트

## 빠른 시작

```bash
# 프로젝트 루트에서 실행 (src/ 임포트가 필요하므로 workdir 필수)
cd /Users/jhwang/works/test/auto-trading
uv run python ~/.config/opencode/skills/investor-flow-analysis/scripts/investor_flow_analysis.py
```

> **주의**: 반드시 프로젝트 루트(`/Users/jhwang/works/test/auto-trading`)에서 실행해야 합니다.
> 스크립트가 `src.infra.adapters.toss_api_client` 등 프로젝트 모듈을 임포트합니다.

## 워크플로

```
1. Toss fetch_investor_trends(size=30)
   → 외국인/기관 매수 상위 30개 종목 조회

2. 교집합 추출
   → 외국인 + 기관 동시 매수 종목 식별

3. 교집합 + 전체 후보 → fetch_trading_trend()
   → 종목별 세부 투자자 데이터 (금융투자, 연기금, 보험 등)

4. 3자 동시 매수 필터링
   → 외국인 + 기관 + 금융투자 모두 순매수 > 0

5. Markdown 리포트 생성
   → Toss 종목 링크 포함, 테이블 형식

6. PostgreSQL analysis_reports 저장
   → 대시보드 자동 반영
```

## 스케줄

- **실행 시간**: 평일 14:30 KST (opencode scheduler)
- **이유**: 장중 외국인+기관 실시간 데이터 확인 가능, 금융투자 세부는 장마감 후 확정
- **장마감 후 재실행 권장**: 15:35 KST 이후 실행하면 금융투자(증권사) 데이터까지 확정된 결과 확인 가능

## 데이터 소스

| 소스 | 엔드포인트 | 용도 |
|------|-----------|------|
| Toss investor_trends | `wts-cert-api.tossinvest.com/api/v1/dashboard/wts/overview/rankings/by-investors` | 외국인/기관/개인 매수·매도 상위 종목 |
| Toss trading_trend | `wts-info-api.tossinvest.com/api/v1/stock-infos/trade/trend/trading-trend` | 종목별 세부 투자자 분류 (금융투자, 연기금 등) |

## 투자자 분류 체계

`references/investor-categories.md` 참조.

- **대분류**: 외국인, 기관, 개인
- **기관 세부**: 금융투자, 보험, 투신, 은행, 연기금, 사모펀드, 기타금융, 기타법인
- **3자 동시 매수**: 외국인 + 기관(전체) + 금융투자(증권사) 모두 순매수 → 시장 참여자 합의 신호

## 핵심 파일

| 파일 | 역할 |
|------|------|
| `src/infra/adapters/toss_api_client.py` | `TossApiClient` — Toss API HTTP 클라이언트 |
| `src/infra/adapters/toss_trading_trend_models.py` | `TossTradingTrendItem`, `TossTradingTrendResponse` — 응답 모델 |
| `src/infra/db/async_analysis_report_store.py` | `AsyncAnalysisReportStore` — 리포트 저장 |
| `src/infra/db/engine_factory.py` | `create_engine_from_url()` — PostgreSQL 엔진 팩토리 |
| `scripts/investor_flow_analysis.py` | 분석 스크립트 (이 스킬) |

## Toss API 필드 매핑

`references/toss-api-fields.md` 참조.

## Toss 종목 링크

리포트에 포함되는 종목 링크 형식:

```
https://www.tossinvest.com/stocks/{ticker}
```

예: [삼성전자](https://www.tossinvest.com/stocks/005930)

## 리포트 구조

생성되는 Markdown 리포트는 다음 섹션으로 구성됩니다:

1. **외국인 + 기관 동시 순매수** — 교집합 종목, 매수 금액(억원)
2. **외국인 + 기관 + 금융투자 3자 동시 순매수** — 세부 순매수 수량
3. **세부 투자자 데이터** — 전체 후보 종목의 투자자별 순매수 수량
4. **외국인 순매수 TOP 10** — 외국인 순매수 상위
5. **기관 순매수 TOP 10** — 기관 순매수 상위

## 장중 제한사항

- `netFinancialInvestmentBuyVolume`: 장중에는 0 반환 → 장마감 후 확정
- `netIndividualsBuyVolume`: 장중에는 0 → 장마감 후 확정
- `netForeignerBuyVolume`, `netInstitutionBuyVolume`: 장중 실시간 업데이트
- 3자 동시 매수 분석은 **15:35 KST 이후** 실행 시 가장 정확

## 관련 스킬

| 스킬 | 관계 |
|------|------|
| `daily-post-review` | 장마감 후 매매 분석 리포트 (매매 실적 중심) |
| `strategy-post-review` | 전략별 성과 분석 (전략 파라미터 중심) |
| `trade-analysis` | 매매 기록 기반 성과 지표 (승률, MDD 등) |
| `watchlist-management` | 스크리너 기반 워치리스트 관리 |
