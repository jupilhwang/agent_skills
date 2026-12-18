# Toss API 필드 매핑

## fetch_investor_trends (매수/매도 상위 종목)

- **Endpoint**: `GET wts-cert-api.tossinvest.com/api/v1/dashboard/wts/overview/rankings/by-investors?size=N`
- **Response path**: `result.rankings`
- **Response keys**: `foreigner`, `institution`, `individual`
- **Each has**: `buyStocks[]`, `sellStocks[]`

### Stock 필드

| 필드 | 타입 | 설명 | 예시 |
|------|------|------|------|
| `stockCode` | string | Toss 종목코드 (`A` + 6자리) | `"A005930"` |
| `stockName` / `name` | string | 종목명 | `"삼성전자"` |
| `amount` | number | 순매수/매도 금액 (원) | `50000000000` |
| `price` | number | 현재가 | `72000` |
| `priceChange` | number | 전일 대비 변동 | `1000` |
| `priceChangeRate` | number | 전일 대비 변동률 (%) | `1.41` |

### 종목코드 변환

`TossApiClient.extract_ticker(stockCode)` 사용:
- `"A005930"` → `"005930"` (6자리 KRX 코드)
- `"A000660"` → `"000660"`
- 비한국 종목 (예: `"NAS0..."`) → `None`

## fetch_trading_trend (종목별 세부 투자자 데이터)

- **Endpoint**: `GET wts-info-api.tossinvest.com/api/v1/stock-infos/trade/trend/trading-trend`
- **Params**: `productCode=A{ticker}`, `size=N`
- **Response path**: `result.body[]` → `TossTradingTrendItem`

### 주요 필드 (TossTradingTrendItem)

| 필드 | 타입 | 설명 |
|------|------|------|
| `baseDate` | date | 기준일 |
| `netForeignerBuyVolume` | int | 외국인 순매수 수량 |
| `netInstitutionBuyVolume` | int | 기관 순매수 수량 |
| `netIndividualsBuyVolume` | int | 개인 순매수 수량 |
| `foreignerBuyVolume` | int | 외국인 매수 수량 |
| `foreignerSellVolume` | int | 외국인 매도 수량 |
| `institutionBuyVolume` | int | 기관 매수 수량 |
| `institutionSellVolume` | int | 기관 매도 수량 |
| `close` | int | 종가 |
| `inMarketTime` | bool | 장중 여부 |

### 세부 투자자 필드 (raw_payload)

| 필드 | 투자자 | 장중 가용 |
|------|--------|----------|
| `netFinancialInvestmentBuyVolume` | 금융투자 | **아니오** (0 반환) |
| `netInsuranceBuyVolume` | 보험 | **아니오** |
| `netTrustBuyVolume` | 투신 | **아니오** |
| `netBankBuyVolume` | 은행 | **아니오** |
| `netPensionFundBuyVolume` | 연기금 | **아니오** |
| `netPrivateEquityFundBuyVolume` | 사모펀드 | **아니오** |
| `netOtherFinancialInstitutionsBuyVolume` | 기타금융 | **아니오** |
| `netOtherCorporationBuyVolume` | 기타법인 | **아니오** |

### 장중 제한사항

| 필드 | 장중 | 장마감 후 |
|------|------|----------|
| `netForeignerBuyVolume` | 실시간 업데이트 | 확정 |
| `netInstitutionBuyVolume` | 실시간 업데이트 | 확정 |
| `netFinancialInvestmentBuyVolume` | **0 반환** | 확정 |
| `netIndividualsBuyVolume` | **0 반환** | 확정 |
| `netInsuranceBuyVolume` | **0 반환** | 확정 |
| `netTrustBuyVolume` | **0 반환** | 확정 |
| `netBankBuyVolume` | **0 반환** | 확정 |
| `netPensionFundBuyVolume` | **0 반환** | 확정 |

> 장중에는 기관 세부 분류(금융투자, 보험, 투신 등)가 모두 0으로 표시됩니다.
> 기관 전체(`netInstitutionBuyVolume`)만 실시간으로 확인 가능합니다.
> 15:35 KST 이후 실행하면 모든 세부 데이터가 확정됩니다.
