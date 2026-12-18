# Report Templates — 매매분석 + 전략분석

> 두 리포트 모두 마크다운 형식. `analysis_reports.content`에 저장.
> 모든 `'` → `''` 이스케이프 필수 (PostgreSQL INSERT).
> `{{placeholder}}` 마커는 실제 데이터로 치환하여 사용.
>
> **종목 표기 규칙**: 리포트 내 모든 종목/ETF는 종목명과 티커 모두를 Toss Invest 주문 페이지로 링크합니다.
> 형식: `[{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order))`
> 예: `[삼성전자](https://www.tossinvest.com/stocks/A005930/order) ([005930](https://www.tossinvest.com/stocks/A005930/order))`, `[KODEX 200](https://www.tossinvest.com/stocks/A069500/order) ([069500](https://www.tossinvest.com/stocks/A069500/order))`.
> `{{toss_stock_code}}` 정규화: 6자리 숫자 → `A` 접두사 추가 (`005930` → `A005930`); 이미 `A`/`a` 접두사가 있으면 대문자로 유지 (`A005930`/`a005930` → `A005930`); ❌ `AA005930` 절대 생성 금지.
> 렌더된 리포트에서 별도 `종목 | 종목명` 컬럼 분리 금지 — 단일 `종목` 컬럼에 위 템플릿 사용. (SQL/쿼리 내부에서는 별도 컬럼 허용)

---

## Template 1: 매매분석

```markdown
# 📊 [매매분석] {{DATE}} 일일 매매 리뷰

---

## 1. 시장 분석

<!-- 당일 시장 전체 상황을 정량적으로 파악 -->
<!-- 데이터 소스: DB ETF (KODEX 200(069500), KODEX 코스닥150(229200)) + 네이버 금융 -->
<!-- 네이버 금융 참조: KOSPI/KOSDAQ 지수, 업종별 등락, 투자자별 매매동향, 주요 뉴스 -->
<!-- 네이버 금융 접근 불가 시: DB 데이터 기반 분석 + "⚠️ 네이버 금융 참조 불가" 명시 -->

### 1.1 시장 개요
| 지표 | 값 | 판정 |
|------|------|------|
| 전종목 평균 등락률 | {{avg_change}}% | {{regime_label}} |
| 상승 비율 | {{adv_pct}}% ({{total_stocks}}개 중) | |
| 강한 상승 (>3%) | {{strong_up}}개 ({{strong_up_pct}}%) | |
| 강한 하락 (<-3%) | {{strong_down}}개 ({{strong_down_pct}}%) | |
| **시장 판단** | {{regime_emoji}} **{{regime}}** | |

### 1.2 시장 특성
<!-- 당일 주요 이벤트, 섹터 동향, 외국인/기관 수급 등 정성적 관찰 -->
- {{market_note_1}}
- {{market_note_2}}

---

## 2. 스크리닝 분석

<!-- 각 전략의 스크리너가 얼마나 효과적으로 종목을 선별했는지 평가 -->

### 2.1 스크리너 실행 결과
| 전략 | 시간 | Found | 신규 편입 | 이탈 | 평균 등락률 | 상승률 |
|------|------|------:|----------|------|----------:|-------:|
| {{strategy_name}} | {{time}} | {{found}} | {{new}} | {{dropped}} | {{avg_change}}% | {{adv_rate}}% |
...

### 2.2 스크리닝 장점
<!-- 잘 작동한 스크리너 조건, 적중한 종목, 효과적인 필터링 -->
- {{screening_strength_1}}
- {{screening_strength_2}}

### 2.3 스크리닝 단점 / 개선점
<!-- 놓친 기회, 과도한 필터링, 조건 완화/강화 필요 사항 -->
- {{screening_weakness_1}}
- {{screening_weakness_2}}

### 2.4 놓친 기회 (Top 5)
<!-- 스크리너가 포착하지 못한 당일 강세 종목과 미포착 사유 -->
| Rank | 종목 | 등락률 | 미포착 사유 |
|------|------|-------:|-----------|
| 1 | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | +{{change}}% | {{reason}} |
...

### 2.5 전략별 Best Picks
<!-- 각 전략에서 가장 성과가 좋았던 종목 -->
| 전략 | 종목 | 등락률 |
|------|------|-------:|
| {{strategy}} | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | +{{change}}% |
...

### 2.6 워치리스트 품질 검증
<!-- 오늘 선정된 종목이 가격/거래량 추이 기준으로 적절했는지 검증 -->

#### 선정 종목 가격 추이
| 종목 | 전략 | 5일 가격추이 | 당일 등락률 | 거래량 추이(5일) | 판정 |
|------|------|-------------|-----------|----------------|------|
| [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{strategy}} | {{price_trend_5d}} | {{today_change}}% | {{vol_trend_5d}} | {{verdict}} |
...

#### 판정 기준
- ✅ 적절: 가격·거래량 추이가 전략 아키타입에 부합 (예: 브레이크아웃 전략 → 가격 상승 추세 + 거래량 증가)
- ⚠️ 의문: 추이가 전략과 불일치 (예: 평균회귀 전략인데 강한 상승 추세)
- ❌ 부적절: 가격 하락 + 거래량 감소 종목이 모멘텀 전략에 선정

#### 종합 평가
- 적절 선정 비율: {{good_pct}}% ({{good_count}}/{{total_count}})
- {{watchlist_quality_summary}}

### 2.7 미선정 수익 종목 심층 분석
<!-- 워치리스트에 없었으나 당일 수익이 좋았던 종목의 미선정 원인 분석 -->

| Rank | 종목 | 등락률 | 탈락 조건 | 실제값 | 임계값 | 갭 | 최근5일 추이 |
|------|------|-------:|----------|--------|--------|-----|------------|
| 1 | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | +{{change}}% | {{failed_condition}} | {{actual}} | {{threshold}} | {{gap}} | {{trend_5d}} |
...

#### 탈락 패턴 분석
| 탈락 조건 | 빈도 | 비율 | 평균 갭(부족분) | 일시적 탈락 비율 |
|-----------|------|------|----------------|----------------|
| {{condition}} | {{count}} | {{pct}}% | {{avg_gap}} | {{temp_fail_pct}}% |
...

- **일시적 탈락**: 최근 5일 중 3일 이상 조건 충족 → 당일만 탈락 (시장 변동)
- **구조적 탈락**: 최근 5일 중 2일 이하 충족 → 종목 특성상 조건 미달

#### 핵심 발견
- {{missed_opp_finding_1}}
- {{missed_opp_finding_2}}

### 2.8 스크리닝 전략 개선 추천
<!-- 더 좋은 종목을 선정하기 위한 구체적 전략 개선 추천 -->

| 추천 | 전략 | 현재 조건 | 개선 방향 | 기대 효과 | 우선순위 |
|------|------|----------|----------|----------|---------|
| {{recommendation}} | {{strategy}} | {{current}} | {{proposed}} | {{expected_effect}} | {{priority}} |
...

#### 추천 유형
1. **조건 완화**: 특정 임계값 조정 (예: RSI 범위 확대, 거래량 기준 하향)
2. **새 지표 추가**: 기존 조건에 보완 지표 추가 (예: VWAP 확인 추가)
3. **스크리너 소스 변경**: pykrx 외 KIS 랭킹 API 병용 등
4. **조건 조합 단순화**: 과도하게 많은 조건 → 핵심 조건으로 축소

#### 핵심 추천
- {{screening_recommendation_1}}
- {{screening_recommendation_2}}

---

## 3. 진입/청산 내역

<!-- 당일 실행된 모든 매매의 시간순 기록과 성과 분석 -->

### 3.1 전체 타임라인
| 시간 | 전략 | 종목 | 액션 | 가격 | 보유시간 | PnL | KIS 체결 |
|------|------|------|------|-----:|--------:|----:|----------|
| {{time}} | {{strategy}} | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{action}} | {{price}} | {{hold}} | {{pnl}}% | {{kis_status}} |
...

### 3.2 성과 요약
<!-- 당일 매매 전체의 핵심 지표 -->
| 지표 | 값 | 판정 |
|------|------|------|
| 총 진입 | {{total_entries}}건 | |
| 총 청산 | {{total_exits}}건 | |
| 승률 | {{wins}}W / {{losses}}L = **{{win_rate}}%** | {{wr_verdict}} |
| 평균 수익 (승) | +{{avg_win}}% | |
| 평균 손실 (패) | {{avg_loss}}% | |
| 손익비 | **{{pl_ratio}}x** | {{plr_verdict}} |
| 평균 보유시간 | {{avg_hold}}분 | |
| 최고 수익 | {{best_ticker}} **+{{best_pnl}}%** | |
| 최고 손실 | {{worst_ticker}} **{{worst_pnl}}%** | |

### 3.3 진입/청산 장점
<!-- 타이밍, 가격, 전략 실행에서 잘된 점 -->
- {{execution_strength_1}}
- {{execution_strength_2}}

### 3.4 진입/청산 단점
<!-- 늦은 진입, 조기 청산, 손절 미이행 등 개선 필요 사항 -->
- {{execution_weakness_1}}
- {{execution_weakness_2}}

### 3.5 미체결 / Pending Orders
<!-- 장 마감 시점에 체결되지 않은 주문 -->
| 전략 | 종목 | 액션 | 상태 | 비고 |
|------|------|------|------|------|
| {{strategy}} | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{action}} | {{status}} | {{note}} |
...

### 3.6 진입/청산 타이밍 적정성 분석
<!-- 진입/청산이 최적 시점 대비 얼마나 적절했는지 정량 분석 -->

#### 진입 타이밍
| 전략 | 종목 | 신호 시간 | 체결 시간 | 지연(분) | 최적 진입가 | 실제 진입가 | 손실분 |
|------|------|----------|----------|---------|-----------|-----------|--------|
| {{strategy}} | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{signal_time}} | {{fill_time}} | {{delay_min}} | {{optimal_entry}} | {{actual_entry}} | {{loss_pct}}% |
...

#### 청산 타이밍
| 전략 | 종목 | 청산 시간 | 최적 청산 시간 | 지연(분) | 최적 청산가 | 실제 청산가 | 미실현 |
|------|------|----------|-------------|---------|-----------|-----------|--------|
| {{strategy}} | [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{exit_time}} | {{optimal_exit_time}} | {{delay_min}} | {{optimal_exit}} | {{actual_exit}} | {{unrealized_pct}}% |
...

#### 판정
- 진입 지연 평균: {{avg_entry_delay}}분 → {{entry_delay_verdict}}
- 청산 지연 평균: {{avg_exit_delay}}분 → {{exit_delay_verdict}}
- **판정 기준**: ≤5분 적시, 5-15분 소폭 지연, 15-30분 지연, >30분 과도 지연

### 3.7 전략 조건 현실성 평가
<!-- 전략의 진입/청산 조건이 현실적인지, 너무 까다롭거나 비현실적이지는 않은지 평가 -->

#### 진입 조건 충족 빈도
| 전략 | 조건 | 개별 충족률 | 조건수 | 전체 동시충족률 | 판정 |
|------|------|-----------|--------|-------------|------|
| {{strategy}} | {{condition_summary}} | {{individual_pass_rate}}% | {{condition_count}}개 | {{combined_pass_rate}}% | {{verdict}} |
...

#### 비현실적 조건 식별
| 전략 | 문제 조건 | 사유 | 개선 방안 |
|------|----------|------|----------|
| {{strategy}} | {{condition}} | {{reason}} | {{fix}} |
...

- **과도한 조건 조합**: 동시충족률 < 5% → 조건 수 감소 또는 일부 조건 OR로 전환
- **지표 불일치**: lookback 기간 > 보유 기간 (예: SMA_200을 인트라데이 전략에 사용)
- **시장 현실 괴리**: KRX 특성과 맞지 않는 조건 (예: 리테일 숏 조건)

### 3.8 진입/청산 전략 개선 추천
<!-- 진입/청산 타이밍과 조건을 어떻게 개선할지 구체적 추천 -->

| 전략 | 영역 | 현재 | 추천 | 근거 | 기대 효과 |
|------|------|------|------|------|----------|
| {{strategy}} | {{area}} | {{current}} | {{proposed}} | {{rationale}} | {{expected}} |
...

#### 핵심 추천
- {{entry_exit_recommendation_1}}
- {{entry_exit_recommendation_2}}

---

## 4. 리스크 & 포트폴리오

<!-- 리스크 관리 시스템의 효과성과 포트폴리오 상태 점검 -->

### 4.1 리스크 게이트 효과
<!-- 6개 리스크 게이트 각각의 거절 현황과 정확도 -->
| 게이트 | 거절 수 | False Rejection | 정확도 |
|--------|--------:|----------------:|-------:|
| {{gate}} | {{rejections}} | {{false_rej}} ({{false_pct}}%) | {{accuracy}}% |
...

### 4.2 포지션 집중도
<!-- 포트폴리오 분산도와 자본 활용 효율 -->
| 항목 | 값 |
|------|------|
| 동시 보유 최대 | {{peak_positions}}개 ({{peak_time}}) |
| 전략 간 중복 | {{overlap_count}}종목 |
| 자본 사용률 | swing {{swing_util}}% / intraday {{intra_util}}% |

### 4.3 슬리피지
<!-- 주문 가격 대비 실제 체결 가격의 차이 -->
| 전략 | 거래수 | 평균 | 최대 | 총 비용 |
|------|-------:|-----:|-----:|--------:|
| {{strategy}} | {{trades}} | {{avg_slip}}% | {{max_slip}}% | ₩{{cost}} |
...

---

## 5. KIS 계좌 & 정합성

<!-- KIS 실계좌와 시스템 상태의 일치 여부 확인 -->

### 5.1 KIS 계좌 현황 (장 마감)
| 항목 | 금액 |
|------|-----:|
| 예수금 | ₩{{cash}} |
| 매입합계 | ₩{{buy_total}} |
| 평가합계 | ₩{{eval_total}} |
| 평가손익 | ₩{{pnl_total}} |
| 총평가 | ₩{{net_total}} |

### 5.2 보유종목
| 종목 | 수량 | 평단 | 현재가 | 평가손익 |
|------|-----:|-----:|-------:|---------:|
| [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{qty}} | {{avg}} | {{cur}} | {{pnl}}% |
...

### 5.3 KIS ↔ EC2 포지션 정합성
<!-- 시스템(EC2)과 실계좌(KIS)의 포지션 불일치 점검 -->
| 종목 | EC2 상태 | KIS 상태 | 일치 |
|------|----------|----------|------|
| [{{name}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order) ([{{ticker}}](https://www.tossinvest.com/stocks/{{toss_stock_code}}/order)) | {{ec2_status}} | {{kis_status}} | {{match}} |
...

---

## 6. 종합 평가

<!-- 각 영역별 등급과 한줄 코멘트 -->
| 영역 | 판정 | 비고 |
|------|------|------|
| 시장 분석 | {{market_grade}} | {{market_note}} |
| 스크리닝 | {{screening_grade}} | {{screening_note}} |
| 진입/청산 | {{execution_grade}} | {{execution_note}} |
| 리스크 | {{risk_grade}} | {{risk_note}} |
| **종합** | **{{overall_grade}}** | **{{overall_note}}** |

---

## 📝 자유 메모

<!-- 
  위 분석 외 추가 관찰, 아이디어, 내일 계획 등 자유롭게 작성하세요.
  예: 특정 종목 관심 사항, 시장 이벤트 대응 방안, 수동 매매 기록,
      전략 아이디어, 시스템 개선 메모 등
-->

{{free_notes}}
```

---

## Template 2: 전략분석

```markdown
# 🔬 [전략분석] {{DATE}} 전략 운영 리뷰

---

## 1. 전략별 운영 현황

<!-- 모든 전략의 당일 성과를 한눈에 비교 -->

| 전략 | Mode | 신호 | 거래 | 승률 | PnL% | Health | 등급 |
|------|------|-----:|-----:|-----:|-----:|-------:|------|
| {{name}} | {{mode}} | {{signals}} | {{trades}} | {{wr}}% | {{pnl}}% | {{health}}/100 | {{grade}} |
...

---

## 2. 전략별 상세 진단

<!-- 각 전략을 스크리너/진입청산/리스크 3개 축으로 진단 -->

### {{strategy_name}} ({{archetype}} · {{grade}})

#### 스크리너
<!-- 스크리닝 효율과 주요 탈락 조건 -->
- 스크리닝 수: {{screened}}개 | Hit Rate: {{hit_rate}}%
- 주요 탈락 조건: {{top_fail_conditions}}

#### 진입/청산
<!-- 진입 정확도와 청산 효율 -->
- Entry Score: {{entry_score}}/100 | Exit Efficiency: {{exit_eff}}%
- 주요 청산 사유: {{exit_reasons}}

#### 리스크
<!-- 슬리피지, 체결률, 리스크 게이트 거절 현황 -->
- 슬리피지: {{slippage}}% | Fill Rate: {{fill_rate}}%
- 게이트 거절: {{rejections}}건

#### 진단 요약
<!-- 1-2문장 종합 진단 -->
{{diagnosis}}

#### 조건 현실성
<!-- 이 전략의 조건이 현실적인지 평가 -->
- 진입 조건 동시충족률: {{combined_pass_rate}}% ({{verdict}})
- 비현실적 조건: {{unrealistic_conditions}}
- 개선 방안: {{improvement_suggestion}}

<!-- (각 전략마다 위 구조를 반복) -->

---

## 3. 시스템 수정 현황

<!-- 당일 적용된 코드/설정 변경과 그 영향 -->

### 3.1 코드 변경
| 시간 | 변경 내용 | 영향 범위 | 결과 |
|------|----------|----------|------|
| {{time}} | {{change}} | {{scope}} | {{result}} |
...

### 3.2 설정 변경 (strategies.yaml)
| 전략 | 파라미터 | 이전값 | 변경값 | 사유 |
|------|---------|--------|--------|------|
| {{strategy}} | {{param}} | {{old}} | {{new}} | {{reason}} |
...

---

## 4. Q13 파라미터 조정 제안

> strategy-post-review 12Q 기반 · strategy-composer 가드레일 검증

<!-- 12Q 분석 결과를 바탕으로 한 구체적 파라미터 변경 제안 -->

### {{strategy_name}} ({{archetype}} · {{grade}})

| 파라미터 | 현재값 | 제안값 | 근거 (Qn) | 검증 |
|----------|--------|--------|-----------|------|
| {{param}} | {{current}} | {{proposed}} | {{rationale}} | {{validation}} |
...

<!-- (각 전략마다 위 구조를 반복) -->

### 전략 수준 개선 추천

> 파라미터 미세조정을 넘어 전략 구조 자체의 개선 추천

#### {{strategy_name}}

| 추천 유형 | 내용 | 근거 | 기대 효과 | 구현 난이도 | 우선순위 |
|----------|------|------|----------|-----------|---------|
| {{type}} | {{content}} | {{rationale}} | {{expected}} | {{difficulty}} | {{priority}} |
...

#### 추천 유형
1. **새 지표 추가**: 기존 조건에 보완 지표 추가
2. **조건 구조 변경**: AND → OR 전환, 조건 수 조정
3. **스크리너 소스 확장**: 추가 데이터 소스 활용
4. **아키타입 재검토**: 현 시장 환경에 맞는 아키타입인지 평가
5. **진입/청산 로직 변경**: 주문 타입, 타이밍 로직 개선

#### 우선순위 매트릭스
| 우선순위 | 기준 |
|---------|------|
| 🔴 긴급 | Health < 40 또는 조건 동시충족률 < 3% |
| 🟡 높음 | 2개+ Q에서 동일 방향 추천, 또는 기대 효과 큼 |
| 🟢 보통 | 단일 Q 근거, 백테스트 후 적용 |
| ⚪ 낮음 | 개선 여지 있으나 현행 유지 가능 |

### ⚠️ 변경 전 확인사항
1. strategy-composer 호환성 매트릭스 확인
2. 백테스트 후 적용 권장 (한 번에 1-2개 파라미터만)
3. 변경 후 최소 5거래일 모니터링

---

## 5. 내일 확인사항

<!-- 내일 장 시작 전/중/후 체크해야 할 항목 -->

### 모니터링 포인트
- [ ] {{check_item_1}}
- [ ] {{check_item_2}}
- [ ] {{check_item_3}}

### 예정 변경
<!-- 내일 적용 예정인 파라미터 변경, 코드 배포 등 -->
- {{planned_change_1}}

### 시장 이벤트
<!-- 내일 예정된 경제 지표 발표, 실적 발표, 옵션 만기 등 -->
- {{event_1}}

---

## 📝 자유 메모

<!-- 
  전략 관련 추가 아이디어, 실험 계획, 백테스트 결과, 관찰 노트 등
  자유롭게 작성하세요.
  예: 새 전략 아이디어, 시장 환경 변화 대응, 파라미터 실험 메모,
      다른 전략과의 상관관계 관찰, 장기 개선 방향 등
-->

{{free_notes}}
```

---

## INSERT 예시 (AsyncAnalysisReportStore)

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

    # 매매분석 (daily report → strategy='')
    id1 = await store.save_report(
        report_date=report_date,
        strategy='',
        title=f'[매매분석] {report_date} 일일 매매 리뷰',
        content=REPORT1_MARKDOWN,
        report_type='daily',
    )
    print(f'매매분석 inserted: id={id1}')

    # 전략분석 (daily report → strategy='')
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

> **⚠️ `report_type`**: `'daily'` 또는 `'weekly'`만 허용.
> **⚠️ `strategy`**: 일일 매매분석은 `''` (빈 문자열), 전략별 분석은 전략명 (예: `'sector_leader'`).
> **⚠️ `created_at`**: `save_report()` 내부에서 자동 공급 — DB DEFAULT 없음, 직접 지정 불필요.
> **⚠️ `report_date`**: `DATE` 타입 — Python `datetime.date` 객체 사용 (문자열 금지).

### 금지 패턴 (Anti-pattern)

아래 방식은 **절대 사용 금지** — `created_at` 컬럼에 DB DEFAULT가 없어 IntegrityError 발생:

```
# ❌ FORBIDDEN: raw SQL INSERT
INSERT INTO analysis_reports (..., created_at) VALUES (..., NOW());

# ❌ FORBIDDEN: asyncpg.connect() 직접 사용
conn = await asyncpg.connect(host='...', ...)

# ❌ FORBIDDEN: load_dotenv() — Python 3.14+ assertion 오류
from dotenv import load_dotenv; load_dotenv()
```

항상 `engine_factory` + `AsyncAnalysisReportStore.save_report()`를 사용하세요.
