# 스코어링 공식 — 주도주 탐색

## 1. 개별 종목 복합 스코어

### 거래대금 순위 점수

- 1위 = 30점, 2위 = 29점, ..., 30위 = 1점
- 공식: `amount_rank_score = max(31 - rank, 1)`
- 랭킹에 없는 종목: 0점

### 등락률 순위 점수

- 동일 방식: `change_rank_score = max(31 - rank, 1)`
- KIS 교차 검증 보너스: Toss 급등 랭킹 + KIS 등락률 랭킹 양쪽에 등장하면 +2점

### 복합 스코어

```
composite_score = amount_rank_score * 0.6 + change_rank_score * 0.4
```

**가중치 근거**: "돈이 몰리면서 오르는 종목" = 거래대금이 1차 필터, 등락률이 2차 확인

## 2. 섹터/테마 스코어

```
sector_score = sum(composite_score for all stocks in theme)
```

- 해당 테마에 속한 종목 수가 많을수록, 개별 점수가 높을수록 유리
- 단일 종목이 아닌 "돈이 집중되는 테마" 탐지

## 3. 주도주 선정

각 주도 테마(TOP 3) 내에서 `composite_score` 기준 TOP 3

## 4. 테마/섹터 매핑 우선순위

1. **Toss 트렌딩 카테고리** (`fetch_trending_categories`) — 실시간 "지금 뜨는 테마"
2. **sector_mapping.json** — 정적 업종/섹터 매핑 (Toss 미매핑 종목용)
3. **"기타"** — 위 두 소스 모두 미매핑

## 5. 파라미터 요약

| 파라미터 | 값 | 설명 |
|---------|---|------|
| TOP_N_STOCKS | 30 | 랭킹 조회 종목 수 |
| TOP_N_THEMES | 3 | 주도 테마 수 |
| TOP_N_LEADERS | 3 | 테마별 주도주 수 |
| AMOUNT_WEIGHT | 0.6 | 거래대금 가중치 |
| CHANGE_WEIGHT | 0.4 | 등락률 가중치 |
| KIS_BONUS | 2 | KIS 교차 검증 보너스 |
