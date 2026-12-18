# Currency Formats Reference

Comprehensive guide to currency formatting across all Salesforce supported locales.

**Source**: Salesforce Documentation - Supported Currencies
**Last Updated**: 2026-03-30

## Table of contents

- [Currency Format Components](#currency-format-components)
- [Common Currency Formats](#common-currency-formats)
- [Currency Symbols by Region](#currency-symbols-by-region)
- [Special Currency Cases](#special-currency-cases)
- [Currency Conversion Rates](#currency-conversion-rates)
- [Currency Best Practices for Demos](#currency-best-practices-for-demos)
- [Currency in Reports & Dashboards](#currency-in-reports--dashboards)
- [CLI Examples](#cli-examples)
- [Common Issues & Solutions](#common-issues--solutions)
- [References](#references)

## Currency Format Components

Every currency format consists of:
1. **Symbol**: The currency symbol ($ £ € ¥ ₹ etc.)
2. **Code**: ISO 4217 3-letter code (USD, GBP, EUR, JPY, INR)
3. **Decimal Separator**: Character separating whole and fractional parts
4. **Thousands Separator**: Character grouping thousands
5. **Symbol Placement**: Before or after the amount
6. **Negative Format**: How negative amounts are displayed

## Common Currency Formats

### Major World Currencies

| Code | Currency | Symbol | Example (Positive) | Example (Negative) | Decimals |
|------|----------|--------|-------------------|-------------------|----------|
| USD | U.S. Dollar | $ | $1,234.56 | -$1,234.56 | 2 |
| EUR | Euro | € | €1,234.56 | -€1,234.56 | 2 |
| GBP | British Pound | £ | £1,234.56 | -£1,234.56 | 2 |
| JPY | Japanese Yen | ¥ | ¥1,235 | -¥1,235 | 0 |
| CNY | Chinese Yuan | ¥ | ¥1,234.56 | -¥1,234.56 | 2 |
| CHF | Swiss Franc | CHF | CHF 1'234.56 | CHF-1'234.56 | 2 |
| CAD | Canadian Dollar | C$ | $1,234.56 | -$1,234.56 | 2 |
| AUD | Australian Dollar | A$ | $1,234.56 | -$1,234.56 | 2 |
| INR | Indian Rupee | ₹ | ₹12,34,567.89 | -₹12,34,567.89 | 2 |
| KRW | Korean Won | ₩ | ₩1,235 | -₩1,235 | 0 |

### Regional Variations

#### Euro (EUR) by Locale

| Locale | Format | Symbol Position | Separator |
|--------|--------|-----------------|-----------|
| de_DE | 1.234.567,89 € | After | Period (thousands), Comma (decimal) |
| fr_FR | 1 234 567,89 € | After | Space (thousands), Comma (decimal) |
| en_GB | €1,234,567.89 | Before | Comma (thousands), Period (decimal) |
| es_ES | 1.234.567,89 € | After | Period (thousands), Comma (decimal) |
| it_IT | 1.234.567,89 € | After | Period (thousands), Comma (decimal) |

#### Dollar ($) by Locale

| Locale | Currency | Format | Notes |
|--------|----------|--------|-------|
| en_US | USD | $1,234.56 | Standard US format |
| en_CA | CAD | $1,234.56 | Same as USD in English Canada |
| en_AU | AUD | $1,234.56 | Same format, different currency |
| en_SG | SGD | $1,234.56 | Singapore Dollar |
| en_NZ | NZD | $1,234.56 | New Zealand Dollar |
| es_MX | MXN | $1,234.56 | Mexican Peso (English locale) |
| es_AR | ARS | $ 1.234,56 | Argentine Peso (space after $, European separators) |

## Currency Symbols by Region

### Americas

| Code | Currency | Symbol | Countries |
|------|----------|--------|-----------|
| USD | U.S. Dollar | $ | United States, Ecuador, El Salvador, Puerto Rico |
| CAD | Canadian Dollar | C$ or $ | Canada |
| MXN | Mexican Peso | $ | Mexico |
| BRL | Brazilian Real | R$ | Brazil |
| ARS | Argentine Peso | $ | Argentina |
| CLP | Chilean Peso | $ | Chile |
| COP | Colombian Peso | $ | Colombia |
| PEN | Peruvian Sol | S/ | Peru |
| UYU | Uruguayan Peso | $ | Uruguay |
| VES | Venezuelan Bolivar | Bs.S | Venezuela |
| GTQ | Guatemalan Quetzal | Q | Guatemala |
| CRC | Costa Rican Colon | ₡ | Costa Rica |
| PAB | Panamanian Balboa | B/. | Panama |

### Europe

| Code | Currency | Symbol | Countries |
|------|----------|--------|-----------|
| EUR | Euro | € | 20+ EU countries (Germany, France, Spain, Italy, etc.) |
| GBP | British Pound | £ | United Kingdom |
| CHF | Swiss Franc | CHF | Switzerland, Liechtenstein |
| SEK | Swedish Krona | kr | Sweden |
| NOK | Norwegian Krone | kr | Norway |
| DKK | Danish Krone | kr. | Denmark |
| PLN | Polish Zloty | zł | Poland |
| CZK | Czech Koruna | Kč | Czech Republic |
| HUF | Hungarian Forint | Ft | Hungary |
| RON | Romanian Leu | RON | Romania |
| BGN | Bulgarian Lev | лв. | Bulgaria |
| HRK | Croatian Kuna | kn | Croatia (legacy, now EUR) |
| RUB | Russian Ruble | ₽ | Russia |
| UAH | Ukrainian Hryvnia | ₴ | Ukraine |
| TRY | Turkish Lira | ₺ | Turkey |

### Asia Pacific

| Code | Currency | Symbol | Countries |
|------|----------|--------|-----------|
| JPY | Japanese Yen | ¥ or ￥ | Japan |
| CNY | Chinese Yuan | ¥ | China |
| HKD | Hong Kong Dollar | HK$ | Hong Kong |
| TWD | Taiwan Dollar | NT$ | Taiwan |
| KRW | Korean Won | ₩ | South Korea |
| INR | Indian Rupee | ₹ | India |
| SGD | Singapore Dollar | S$ or $ | Singapore |
| MYR | Malaysian Ringgit | RM | Malaysia |
| THB | Thai Baht | ฿ | Thailand |
| IDR | Indonesian Rupiah | Rp | Indonesia |
| PHP | Philippine Peso | ₱ | Philippines |
| VND | Vietnamese Dong | ₫ | Vietnam |
| AUD | Australian Dollar | A$ or $ | Australia |
| NZD | New Zealand Dollar | NZ$ or $ | New Zealand |

### Middle East & Africa

| Code | Currency | Symbol | Countries |
|------|----------|--------|-----------|
| SAR | Saudi Riyal | ر.س. | Saudi Arabia |
| AED | UAE Dirham | د.إ. | United Arab Emirates |
| QAR | Qatari Riyal | ر.ق. | Qatar |
| KWD | Kuwaiti Dinar | د.ك. | Kuwait |
| BHD | Bahraini Dinar | د.ب. | Bahrain |
| OMR | Omani Rial | ر.ع. | Oman |
| JOD | Jordanian Dinar | د.أ. | Jordan |
| EGP | Egyptian Pound | ج.م. | Egypt |
| ILS | Israeli Shekel | ₪ | Israel |
| ZAR | South African Rand | R | South Africa |
| NGN | Nigerian Naira | ₦ | Nigeria |
| KES | Kenyan Shilling | Ksh | Kenya |
| GHS | Ghanaian Cedi | GH₵ | Ghana |

## Special Currency Cases

### Zero Decimal Currencies

Some currencies do not use decimal places:

| Code | Currency | Format | Reason |
|------|----------|--------|--------|
| JPY | Japanese Yen | ¥1,235 | Historically low denomination |
| KRW | Korean Won | ₩1,235 | Won has no subunit |
| VND | Vietnamese Dong | ₫1,235 | Dong has no subunit |
| CLP | Chilean Peso | $1,235 | Peso has no centavos |
| PYG | Paraguayan Guarani | Gs. 1,235 | No subdivision |

**Salesforce Handling**: Currency fields store 2 decimal places internally, but display may round for these currencies.

### Three Decimal Currencies

Some currencies use 3 decimal places:

| Code | Currency | Format | Notes |
|------|----------|--------|-------|
| BHD | Bahraini Dinar | د.ب. 1,234.567 | 1 dinar = 1000 fils |
| KWD | Kuwaiti Dinar | د.ك. 1,234.567 | 1 dinar = 1000 fils |
| OMR | Omani Rial | ر.ع. 1,234.567 | 1 rial = 1000 baisa |
| JOD | Jordanian Dinar | د.أ. 1,234.567 | 1 dinar = 1000 fils |
| TND | Tunisian Dinar | د.ت. 1,234.567 | 1 dinar = 1000 millimes |

**Salesforce**: Standard currency fields use 2 decimals. For 3-decimal currencies, consider using custom fields or adjusting scale.

### Indian Number System

Indian Rupee (INR) uses unique grouping:

```
Standard: 1,234,567.89
Indian:   12,34,567.89
```

**Pattern**: XX,XX,XXX.XX (groups of 2 after first 3 digits)

**Locales using this**: en_IN, hi_IN, gu_IN, kn_IN, ml_IN, mr_IN, pa_IN, ta_IN, te_IN, bn_IN

### Swiss Apostrophe Separator

Swiss locales use apostrophe for thousands:

```
German: 1.234.567,89
Swiss:  1'234'567.89
```

**Locales**: de_CH, fr_CH, it_CH, rm_CH

### Negative Number Formats

Different conventions for showing negative amounts:

| Style | Example | Used By |
|-------|---------|---------|
| Minus prefix | -$1,234.56 | Most English locales |
| Minus before symbol | -€1,234.56 | Many European locales |
| Parentheses | ($1,234.56) | Accounting (some US contexts) |
| RTL markers | ؜-١٬٢٣٤٫٥٧ ر.س.‏ | Arabic locales |

## Currency Conversion Rates

### Managing in Salesforce

```bash
# Query current exchange rates
sf data query -q "SELECT IsoCode, ConversionRate, IsActive, IsCorporate FROM CurrencyType WHERE IsActive=true" --target-org <alias>

# Update conversion rate (via Setup UI only)
# Setup → Company Settings → Manage Currencies → Edit Rate
```

### Advanced Currency Management

For dated exchange rates, use **Advanced Currency Management**:
- Enables dated exchange rates
- Maintain historical conversion rates
- Set future exchange rates
- Cannot be disabled once enabled

## Currency Best Practices for Demos

### 1. Choose Appropriate Currency

Match the prospect's region:
- **EMEA**: EUR (most common), GBP (UK)
- **APAC**: Local currencies (JPY, AUD, SGD, etc.)
- **LATAM**: Local currencies (BRL, MXN, ARS, etc.)
- **North America**: USD, CAD

### 2. Update Existing Data

When switching from USD demo data:

```bash
# Find records with $ symbol
sf data query -q "SELECT Id, Name FROM Opportunity WHERE Name LIKE '%$%'" --target-org <alias>

# Update via Data Editor (Demo Wizard → Customization → Data → Data Editor)
# Find/Replace: "$" → "£" (or appropriate symbol)
```

### 3. Use Regional Data Packs

**Recommended**: Use Regional Data Packs from Demo Wizard instead of manual conversion.

### 4. Multi-Currency Demos

**Only enable if requested**. Common scenarios:
- EMEA companies operating across Europe (EUR + GBP)
- Global enterprises with multiple subsidiaries
- Customer explicitly asks to see multi-currency features

### 5. Consistent Formatting

Ensure all currency displays match locale:
- Opportunity names
- Account descriptions
- Custom fields with currency amounts
- Reports and dashboards

## Currency in Reports & Dashboards

### Single Currency Orgs
- All amounts in corporate currency
- Simple aggregation

### Multi-Currency Orgs
- **Amounts**: Stored in record's currency
- **Totals**: Converted to user's currency or corporate currency
- **Historical Rates**: Use dated rates if Advanced Currency enabled
- **Filters**: Can filter by currency code

## CLI Examples

### Query Opportunities by Currency
```bash
# In multi-currency org
sf data query -q "SELECT Id, Name, Amount, CurrencyIsoCode FROM Opportunity WHERE Amount > 100000 AND CurrencyIsoCode='EUR'" --target-org <alias>
```

### Create Opportunity with Currency
```bash
# Requires multi-currency enabled
sf data create record -s Opportunity -v "Name='Euro Deal' Amount=50000 CurrencyIsoCode='EUR' StageName='Prospecting' CloseDate=2026-12-31 AccountId=<AccountId>" --target-org <alias>
```

### Bulk Update Currency Symbols
```bash
# Export data
sf data export tree -q "SELECT Id, Name FROM Opportunity WHERE Name LIKE '%$%'" -d ./data --target-org <alias>

# Edit JSON file (replace $ with £)
# Import updated data
sf data import tree -p ./data/Opportunity-plan.json --target-org <alias>
```

## Common Issues & Solutions

### Issue: Currency Not Displaying Correctly
**Solution**: Check user's DefaultCurrencyIsoCode and LocaleSidKey

### Issue: Wrong Decimal Places
**Solution**: Verify currency type (some have 0 or 3 decimals)

### Issue: Symbol in Wrong Position
**Solution**: Depends on locale, not currency (en_GB: £1,234 vs de_DE: 1.234 €)

### Issue: Can't Change Corporate Currency
**Solution**: Only changeable in single-currency orgs before data is created

## References

- [Salesforce Multi-Currency Setup](https://help.salesforce.com/articleView?id=admin_enable_multicurrency.htm)
- [ISO 4217 Currency Codes](https://en.wikipedia.org/wiki/ISO_4217)
- [Advanced Currency Management](https://help.salesforce.com/articleView?id=admin_enable_advanced_currency_management.htm)
- [Currency Exchange Rates](https://help.salesforce.com/articleView?id=admin_currency_exchange_rates.htm)
