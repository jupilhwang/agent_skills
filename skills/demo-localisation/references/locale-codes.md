# Salesforce Locale Codes Reference

Complete reference of Salesforce locale codes for regional demo configuration.

## Common Locales by Region

### North America

| Locale Code | Language | Country | Currency | Date Format |
|------------|----------|---------|----------|-------------|
| `en_US` | English | United States | USD | MM/DD/YYYY |
| `en_CA` | English | Canada | CAD | YYYY-MM-DD |
| `fr_CA` | French | Canada | CAD | YYYY-MM-DD |
| `es_MX` | Spanish | Mexico | MXN | DD/MM/YYYY |

### Europe

| Locale Code | Language | Country | Currency | Date Format |
|------------|----------|---------|----------|-------------|
| `en_GB` | English | United Kingdom | GBP | DD/MM/YYYY |
| `de_DE` | German | Germany | EUR | DD.MM.YYYY |
| `fr_FR` | French | France | EUR | DD/MM/YYYY |
| `it_IT` | Italian | Italy | EUR | DD/MM/YYYY |
| `es_ES` | Spanish | Spain | EUR | DD/MM/YYYY |
| `nl_NL` | Dutch | Netherlands | EUR | DD-MM-YYYY |
| `pt_PT` | Portuguese | Portugal | EUR | DD/MM/YYYY |
| `sv_SE` | Swedish | Sweden | SEK | YYYY-MM-DD |
| `da_DK` | Danish | Denmark | DKK | DD.MM.YYYY |
| `no_NO` | Norwegian | Norway | NOK | DD.MM.YYYY |
| `fi_FI` | Finnish | Finland | EUR | DD.MM.YYYY |
| `pl_PL` | Polish | Poland | PLN | DD.MM.YYYY |

### Asia Pacific

| Locale Code | Language | Country | Currency | Date Format |
|------------|----------|---------|----------|-------------|
| `ja_JP` | Japanese | Japan | JPY | YYYY/MM/DD |
| `zh_CN` | Chinese (Simplified) | China | CNY | YYYY-MM-DD |
| `zh_TW` | Chinese (Traditional) | Taiwan | TWD | YYYY/MM/DD |
| `ko_KR` | Korean | South Korea | KRW | YYYY.MM.DD |
| `en_AU` | English | Australia | AUD | DD/MM/YYYY |
| `en_NZ` | English | New Zealand | NZD | DD/MM/YYYY |
| `en_SG` | English | Singapore | SGD | DD/MM/YYYY |
| `en_IN` | English | India | INR | DD/MM/YYYY |
| `th_TH` | Thai | Thailand | THB | DD/MM/YYYY |
| `vi_VN` | Vietnamese | Vietnam | VND | DD/MM/YYYY |

### Latin America

| Locale Code | Language | Country | Currency | Date Format |
|------------|----------|---------|----------|-------------|
| `pt_BR` | Portuguese | Brazil | BRL | DD/MM/YYYY |
| `es_AR` | Spanish | Argentina | ARS | DD/MM/YYYY |
| `es_CL` | Spanish | Chile | CLP | DD-MM-YYYY |
| `es_CO` | Spanish | Colombia | COP | DD/MM/YYYY |

### Middle East & Africa

| Locale Code | Language | Country | Currency | Date Format |
|------------|----------|---------|----------|-------------|
| `ar_SA` | Arabic | Saudi Arabia | SAR | DD/MM/YYYY |
| `iw_IL` | Hebrew | Israel | ILS | DD/MM/YYYY |
| `en_ZA` | English | South Africa | ZAR | YYYY/MM/DD |

## Timezone Codes

### North America

- `America/New_York` - Eastern Time (ET)
- `America/Chicago` - Central Time (CT)
- `America/Denver` - Mountain Time (MT)
- `America/Los_Angeles` - Pacific Time (PT)
- `America/Toronto` - Eastern Canada
- `America/Vancouver` - Pacific Canada

### Europe

- `Europe/London` - United Kingdom (GMT/BST)
- `Europe/Paris` - Central European Time (CET)
- `Europe/Berlin` - Germany
- `Europe/Rome` - Italy
- `Europe/Madrid` - Spain
- `Europe/Amsterdam` - Netherlands

### Asia Pacific

- `Asia/Tokyo` - Japan (JST)
- `Asia/Shanghai` - China (CST)
- `Asia/Hong_Kong` - Hong Kong (HKT)
- `Asia/Singapore` - Singapore (SGT)
- `Asia/Seoul` - South Korea (KST)
- `Australia/Sydney` - Eastern Australia
- `Australia/Melbourne` - Victoria, Australia
- `Pacific/Auckland` - New Zealand

## Currency Codes (ISO 4217)

| Code | Currency | Symbol | Decimals |
|------|----------|--------|----------|
| USD | US Dollar | $ | 2 |
| EUR | Euro | € | 2 |
| GBP | British Pound | £ | 2 |
| JPY | Japanese Yen | ¥ | 0 |
| CHF | Swiss Franc | CHF | 2 |
| CAD | Canadian Dollar | C$ | 2 |
| AUD | Australian Dollar | A$ | 2 |
| NZD | New Zealand Dollar | NZ$ | 2 |
| CNY | Chinese Yuan | ¥ | 2 |
| INR | Indian Rupee | ₹ | 2 |
| SGD | Singapore Dollar | S$ | 2 |
| HKD | Hong Kong Dollar | HK$ | 2 |
| KRW | South Korean Won | ₩ | 0 |
| MXN | Mexican Peso | $ | 2 |
| BRL | Brazilian Real | R$ | 2 |
| ZAR | South African Rand | R | 2 |
| SEK | Swedish Krona | kr | 2 |
| NOK | Norwegian Krone | kr | 2 |
| DKK | Danish Krone | kr | 2 |

## Usage Examples

### Setting User Locale via CLI

```bash
# UK
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='en_GB' TimeZoneSidKey='Europe/London'" --target-org <alias>

# Germany
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='de_DE' TimeZoneSidKey='Europe/Berlin'" --target-org <alias>

# Japan
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='ja_JP' TimeZoneSidKey='Asia/Tokyo'" --target-org <alias>

# Australia
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='en_AU' TimeZoneSidKey='Australia/Sydney'" --target-org <alias>
```

### Querying Current Locale

```bash
# Organization default
sf data query -q "SELECT DefaultLocaleSidKey, LanguageLocaleKey FROM Organization" --target-org <alias>

# User settings
sf data query -q "SELECT Username, LocaleSidKey, LanguageLocaleKey, TimeZoneSidKey FROM User WHERE Username='demo@example.com'" --target-org <alias>
```

## Regional Formatting Examples

### Dates

- **US** (en_US): 03/30/2026
- **UK** (en_GB): 30/03/2026
- **Germany** (de_DE): 30.03.2026
- **Japan** (ja_JP): 2026/03/30
- **Sweden** (sv_SE): 2026-03-30

### Numbers

- **US** (en_US): 1,234,567.89
- **Germany** (de_DE): 1.234.567,89
- **France** (fr_FR): 1 234 567,89
- **Switzerland** (de_CH): 1'234'567.89

### Currency

- **US**: $1,234.56
- **UK**: £1,234.56
- **Germany**: 1.234,56 €
- **Japan**: ¥1,235 (no decimals)

## Notes

- **LocaleSidKey**: Controls date/time/number formatting
- **LanguageLocaleKey**: Controls UI language (requires translation)
- **TimeZoneSidKey**: Controls timezone display
- **DefaultCurrencyIsoCode**: Controls currency (requires multi-currency)

## References

- [Salesforce Locale Documentation](https://help.salesforce.com/articleView?id=admin_supported_locales.htm)
- [ISO 639 Language Codes](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes)
- [ISO 3166 Country Codes](https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes)
- [ISO 4217 Currency Codes](https://en.wikipedia.org/wiki/ISO_4217)
