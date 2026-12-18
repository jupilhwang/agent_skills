# 한국 주식시장 투자자 분류 체계

## 대분류

| 분류 | 영문 | 설명 |
|------|------|------|
| 외국인 | Foreigner | 해외 투자자 (외국인 등록 투자자) |
| 기관 | Institution | 기관 투자자 (아래 세부 분류의 합계) |
| 개인 | Individual | 개인 투자자 |

## 기관 세부 분류

| 분류 | 영문 | Toss API 필드 (net) | 설명 |
|------|------|---------------------|------|
| 금융투자 | Financial Investment | `netFinancialInvestmentBuyVolume` | 증권사, 자산운용사 등 |
| 보험 | Insurance | `netInsuranceBuyVolume` | 보험사 |
| 투신 | Trust | `netTrustBuyVolume` | 투자신탁 (공모펀드) |
| 은행 | Bank | `netBankBuyVolume` | 은행 |
| 연기금 | Pension Fund | `netPensionFundBuyVolume` | 국민연금 등 공적 연기금 |
| 사모펀드 | Private Equity | `netPrivateEquityFundBuyVolume` | 사모펀드 |
| 기타금융 | Other Financial | `netOtherFinancialInstitutionsBuyVolume` | 기타 금융기관 |
| 기타법인 | Other Corp | `netOtherCorporationBuyVolume` | 기타 법인 |

## 3자 동시 매수의 의미

외국인 + 기관(전체) + 금융투자(증권사)가 **모두 순매수** → 시장 참여자 합의 신호

### 왜 금융투자(증권사)를 별도로 보는가?

- **기관 전체**는 연기금, 보험 등 장기 투자자를 포함 → 단기 방향성 판단에 노이즈
- **금융투자(증권사)**는 자기매매(proprietary trading) 비중이 높음 → 단기 수급 방향 반영
- 외국인 + 기관 + 금융투자 3자가 동시에 매수하면:
  - 장기 투자자(기관)와 단기 트레이더(증권사) 모두 매수 → 강한 합의
  - 외국인까지 가세 → 글로벌 자금 유입 확인

### 해석 주의사항

- 장중에는 금융투자 세부 데이터가 0으로 표시됨 (장마감 후 확정)
- 기관 전체 순매수가 양수여도 금융투자가 음수일 수 있음 (연기금이 대량 매수한 경우)
- 반대로 기관 전체가 음수여도 금융투자만 양수일 수 있음 (증권사 자기매매)
