# Salesforce Supported Locales - Complete Reference

Complete list of all Salesforce supported locales with currency formats, number formats, and ICU patterns.

**Source**: Salesforce Documentation - Supported Locales
**Last Updated**: 2026-03-30

## Table of contents

- [How to Use This Reference](#how-to-use-this-reference)
- [Quick Locale Lookup](#quick-locale-lookup)
- [Complete Locale Table](#complete-locale-table)
- [Number Format Patterns](#number-format-patterns)
- [Currency Symbol Placement](#currency-symbol-placement)
- [RTL (Right-to-Left) Considerations](#rtl-right-to-left-considerations)
- [CLI Usage Examples](#cli-usage-examples)
- [Important Notes](#important-notes)
- [References](#references)

## How to Use This Reference

Each locale entry includes:
- **Locale Code**: The code used in Salesforce (e.g., `en_US`, `en_GB`)
- **Locale Name**: Native language name
- **Default Currency**: The standard currency for this locale
- **Currency Code**: ISO 4217 code
- **Currency Format**: Example showing positive and negative number formatting
- **Number Separators**: How thousands and decimals are formatted

## Quick Locale Lookup

### By Region

- **North America**: en_US, en_CA, fr_CA, es_MX
- **Europe (Western)**: en_GB, de_DE, fr_FR, es_ES, it_IT, nl_NL, pt_PT
- **Europe (Northern)**: sv_SE, no_NO, da_DK, fi_FI, is_IS
- **Europe (Eastern)**: pl_PL, cs_CZ, hu_HU, ro_RO, bg_BG, uk_UA, ru_RU
- **Middle East**: ar_SA, ar_AE, iw_IL, tr_TR
- **Asia Pacific**: ja_JP, zh_CN, zh_TW, ko_KR, en_AU, en_NZ, en_SG, en_IN, th_TH
- **Latin America**: pt_BR, es_AR, es_CL, es_CO, es_MX
- **Africa**: en_ZA, fr_MA, sw_KE, ar_EG

## Complete Locale Table

| Locale Code | Locale Name | Currency | Code | Positive Format | Negative Format | Decimal | Thousands |
|-------------|-------------|----------|------|-----------------|-----------------|---------|-----------|
| af_ZA | Afrikaans (Suid-Afrika) | South African Rand | ZAR | R 1 234 567,57 | -R 1 234 567,57 | , | (space) |
| am_ET | አማርኛ (ኢትዮጵያ) | Ethiopian Birr | ETB | ብር 1,234,567.57 | -ብር 1,234,567.57 | . | , |
| ar_AE | العربية (الإمارات) | UAE Dirham | AED | ١٬٢٣٤٬٥٦٧٫٥٧ د.إ.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ د.إ.‏ | ٫ | ٬ |
| ar_BH | العربية (البحرين) | Bahraini Dinar | BHD | ١٬٢٣٤٬٥٦٧٫٥٧ د.ب.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ د.ب.‏ | ٫ | ٬ |
| ar_DZ | العربية (الجزائر) | Algerian Dinar | DZD | د.ج.‏ 1.234.567,57 | ‎-د.ج.‏ 1.234.567,57 | , | . |
| ar_EG | العربية (مصر) | Egyptian Pound | EGP | ١٬٢٣٤٬٥٦٧٫٥٧ ج.م.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ج.م.‏ | ٫ | ٬ |
| ar_IQ | العربية (العراق) | Iraqi Dinar | IQD | ١٬٢٣٤٬٥٦٧٫٥٧ د.ع.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ د.ع.‏ | ٫ | ٬ |
| ar_JO | العربية (الأردن) | Jordanian Dinar | JOD | ١٬٢٣٤٬٥٦٧٫٥٧ د.أ.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ د.أ.‏ | ٫ | ٬ |
| ar_KW | العربية (الكويت) | Kuwaiti Dinar | KWD | ١٬٢٣٤٬٥٦٧٫٥٧ د.ك.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ د.ك.‏ | ٫ | ٬ |
| ar_LB | العربية (لبنان) | Lebanese Pound | LBP | ١٬٢٣٤٬٥٦٧٫٥٧ ل.ل.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ل.ل.‏ | ٫ | ٬ |
| ar_LY | العربية (ليبيا) | Libyan Dinar | LYD | د.ل.‏ 1.234.567,57 | ‎-د.ل.‏ 1.234.567,57 | , | . |
| ar_MA | العربية (المغرب) | Moroccan Dirham | MAD | د.م.‏ 1.234.567,57 | ‎-د.م.‏ 1.234.567,57 | , | . |
| ar_OM | العربية (عُمان) | Omani Rial | OMR | ١٬٢٣٤٬٥٦٧٫٥٧ ر.ع.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ر.ع.‏ | ٫ | ٬ |
| ar_QA | العربية (قطر) | Qatari Riyal | QAR | ١٬٢٣٤٬٥٦٧٫٥٧ ر.ق.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ر.ق.‏ | ٫ | ٬ |
| ar_SA | العربية (السعودية) | Saudi Riyal | SAR | ١٬٢٣٤٬٥٦٧٫٥٧ ر.س.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ر.س.‏ | ٫ | ٬ |
| ar_SD | العربية (السودان) | Sudanese Pound | SDG | ١٬٢٣٤٬٥٦٧٫٥٧ ج.س. | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ج.س. | ٫ | ٬ |
| ar_TN | العربية (تونس) | Tunisian Dinar | TND | د.ت.‏ 1.234.567,57 | ‎-د.ت.‏ 1.234.567,57 | , | . |
| ar_YE | العربية (اليمن) | Yemeni Rial | YER | ١٬٢٣٤٬٥٦٧٫٥٧ ر.ي.‏ | ؜-١٬٢٣٤٬٥٦٧٫٥٧ ر.ي.‏ | ٫ | ٬ |
| az_AZ | Azerbaijani | Azerbaijan Manat | AZN | 1.234.567,57 ₼ | -1.234.567,57 ₼ | , | . |
| be_BY | Belarusian | Belarusian Ruble | BYN | 1 234 567,57 Br | -1 234 567,57 Br | , | (space) |
| bg_BG | Български | Bulgarian Lev | BGN | 1234567,57 лв. | -1234567,57 лв. | , | (none) |
| bn_BD | বাংলা (বাংলাদেশ) | Bangladesh Taka | BDT | ১২,৩৪,৫৬৭.৫৭৳ | -১২,৩৪,৫৬৭.৫৭৳ | . | , |
| bn_IN | বাংলা (ভারত) | Indian Rupee | INR | ১২,৩৪,৫৬৭.৫৭₹ | -১২,৩৪,৫৬৭.৫৭₹ | . | , |
| bs_BA | Bosanski | Convertible Marks | BAM | 1.234.567,57 KM | -1.234.567,57 KM | , | . |
| ca_ES | Català | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| cs_CZ | Čeština | Czech Koruna | CZK | 1 234 567,57 Kč | -1 234 567,57 Kč | , | (space) |
| cy_GB | Cymraeg | British Pound | GBP | £1,234,567.57 | -£1,234,567.57 | . | , |
| da_DK | Dansk | Danish Krone | DKK | 1.234.567,57 kr. | -1.234.567,57 kr. | , | . |
| de_AT | Deutsch (Österreich) | Euro | EUR | € 1.234.567,57 | -€ 1.234.567,57 | , | . |
| de_BE | Deutsch (Belgien) | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| de_CH | Deutsch (Schweiz) | Swiss Franc | CHF | CHF 1'234'567.57 | CHF-1'234'567.57 | . | ' |
| de_DE | Deutsch | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| de_LI | Deutsch (Liechtenstein) | Swiss Franc | CHF | CHF 1'234'567.57 | -CHF 1'234'567.57 | . | ' |
| de_LU | Deutsch (Luxemburg) | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| dz_BT | Dzongkha | Bhutan Ngultrum | BTN | Nu. ༡༢,༣༤,༥༦༧.༥༧ | -Nu. ༡༢,༣༤,༥༦༧.༥༧ | . | , |
| el_CY | Ελληνικά (Κύπρος) | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| el_GR | Ελληνικά | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| en_AD | English (Andorra) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_AE | English (UAE) | UAE Dirham | AED | AED 1,234,567.57 | -AED 1,234,567.57 | . | , |
| en_AG | English (Antigua) | East Caribbean Dollar | XCD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_AL | English (Albania) | Albanian Lek | ALL | ALL 1,234,567.57 | -ALL 1,234,567.57 | . | , |
| en_AT | English (Austria) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_AU | English (Australia) | Australian Dollar | AUD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_BA | English (Bosnia) | Convertible Marks | BAM | BAM 1,234,567.57 | -BAM 1,234,567.57 | . | , |
| en_BB | English (Barbados) | Barbados Dollar | BBD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_BE | English (Belgium) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_BG | English (Bulgaria) | Bulgarian Lev | BGN | BGN 1,234,567.57 | -BGN 1,234,567.57 | . | , |
| en_BM | English (Bermuda) | Bermuda Dollar | BMD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_BS | English (Bahamas) | Bahamian Dollar | BSD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_BW | English (Botswana) | Botswana Pula | BWP | P 1,234,567.57 | -P 1,234,567.57 | . | , |
| en_BZ | English (Belize) | Belize Dollar | BZD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_CA | English (Canada) | Canadian Dollar | CAD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_CH | English (Switzerland) | Swiss Franc | CHF | CHF 1'234'567.57 | CHF-1'234'567.57 | . | ' |
| en_CM | English (Cameroon) | CFA Franc (BEAC) | XAF | FCFA 1,234,567.57 | -FCFA 1,234,567.57 | . | , |
| en_CY | English (Cyprus) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_CZ | English (Czechia) | Czech Koruna | CZK | CZK 1,234,567.57 | -CZK 1,234,567.57 | . | , |
| en_DE | English (Germany) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_DK | English (Denmark) | Danish Krone | DKK | 1.234.567,57 kr. | -1.234.567,57 kr. | , | . |
| en_DM | English (Dominica) | East Caribbean Dollar | XCD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_EE | English (Estonia) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_ER | English (Eritrea) | Eritrea Nakfa | ERN | Nfk 1,234,567.57 | -Nfk 1,234,567.57 | . | , |
| en_ES | English (Spain) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_FI | English (Finland) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_FJ | English (Fiji) | Fiji Dollar | FJD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_FK | English (Falkland Is.) | Falkland Islands Pound | FKP | £1,234,567.57 | -£1,234,567.57 | . | , |
| en_FR | English (France) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_GB | English (UK) | British Pound | GBP | £1,234,567.57 | -£1,234,567.57 | . | , |
| en_GD | English (Grenada) | East Caribbean Dollar | XCD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_GH | English (Ghana) | Ghanaian Cedi | GHS | GH₵1,234,567.57 | -GH₵1,234,567.57 | . | , |
| en_GI | English (Gibraltar) | Gibraltar Pound | GIP | £1,234,567.57 | -£1,234,567.57 | . | , |
| en_GM | English (Gambia) | Gambian Dalasi | GMD | D 1,234,567.57 | -D 1,234,567.57 | . | , |
| en_GR | English (Greece) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_GY | English (Guyana) | Guyana Dollar | GYD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_HK | English (Hong Kong) | Hong Kong Dollar | HKD | HK$1,234,567.57 | -HK$1,234,567.57 | . | , |
| en_HR | English (Croatia) | Kuna | HRK | HRK 1,234,567.57 | -HRK 1,234,567.57 | . | , |
| en_HU | English (Hungary) | Hungarian Forint | HUF | HUF 1,234,567.57 | -HUF 1,234,567.57 | . | , |
| en_ID | English (Indonesia) | Indonesian Rupiah | IDR | IDR 1,234,567.57 | -IDR 1,234,567.57 | . | , |
| en_IE | English (Ireland) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_IL | English (Israel) | Israeli Shekel | ILS | ₪1,234,567.57 | -₪1,234,567.57 | . | , |
| en_IN | English (India) | Indian Rupee | INR | ₹12,34,567.57 | -₹12,34,567.57 | . | , |
| en_IS | English (Iceland) | Iceland Krona | ISK | ISK 1,234,567.57 | -ISK 1,234,567.57 | . | , |
| en_IT | English (Italy) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_JM | English (Jamaica) | Jamaican Dollar | JMD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_JP | English (Japan) | Japanese Yen | JPY | ¥1,234,567.57 | -¥1,234,567.57 | . | , |
| en_KE | English (Kenya) | Kenyan Shilling | KES | Ksh 1,234,567.57 | -Ksh 1,234,567.57 | . | , |
| en_KN | English (St. Kitts) | East Caribbean Dollar | XCD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_KR | English (South Korea) | Korean Won | KRW | ₩1,234,567.57 | -₩1,234,567.57 | . | , |
| en_KY | English (Cayman Is.) | Cayman Islands Dollar | KYD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_LC | English (St. Lucia) | East Caribbean Dollar | XCD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_LI | English (Liechtenstein) | Swiss Franc | CHF | CHF 1,234,567.57 | -CHF 1,234,567.57 | . | , |
| en_LR | English (Liberia) | Liberian Dollar | LRD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_LT | English (Lithuania) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_LU | English (Luxembourg) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_LV | English (Latvia) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_MC | English (Monaco) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_ME | English (Montenegro) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_MG | English (Madagascar) | Malagasy Ariary | MGA | Ar 1,234,567.57 | -Ar 1,234,567.57 | . | , |
| en_MK | English (N. Macedonia) | Macedonian Denar | MKD | MKD 1,234,567.57 | -MKD 1,234,567.57 | . | , |
| en_MT | English (Malta) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_MU | English (Mauritius) | Mauritius Rupee | MUR | Rs 1,234,567.57 | -Rs 1,234,567.57 | . | , |
| en_MW | English (Malawi) | Malawi Kwacha | MWK | MK 1,234,567.57 | -MK 1,234,567.57 | . | , |
| en_MY | English (Malaysia) | Malaysian Ringgit | MYR | RM 1,234,567.57 | -RM 1,234,567.57 | . | , |
| en_NA | English (Namibia) | Namibian Dollar | NAD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_NG | English (Nigeria) | Nigerian Naira | NGN | ₦1,234,567.57 | -₦1,234,567.57 | . | , |
| en_NL | English (Netherlands) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_NO | English (Norway) | Norwegian Krone | NOK | NOK 1,234,567.57 | -NOK 1,234,567.57 | . | , |
| en_NZ | English (New Zealand) | New Zealand Dollar | NZD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_PG | English (Papua N.G.) | Papua New Guinea Kina | PGK | K 1,234,567.57 | -K 1,234,567.57 | . | , |
| en_PH | English (Philippines) | Philippine Peso | PHP | ₱1,234,567.57 | -₱1,234,567.57 | . | , |
| en_PK | English (Pakistan) | Pakistani Rupee | PKR | Rs 1,234,567.57 | -Rs 1,234,567.57 | . | , |
| en_PL | English (Poland) | Polish Zloty | PLN | PLN 1,234,567.57 | -PLN 1,234,567.57 | . | , |
| en_PT | English (Portugal) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_RO | English (Romania) | Romanian Leu | RON | RON 1,234,567.57 | -RON 1,234,567.57 | . | , |
| en_RS | English (Serbia) | Serbian Dinar | RSD | RSD 1,234,567.57 | -RSD 1,234,567.57 | . | , |
| en_RW | English (Rwanda) | Rwanda Franc | RWF | RF 1,234,567.57 | -RF 1,234,567.57 | . | , |
| en_SB | English (Solomon Is.) | Solomon Islands Dollar | SBD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_SC | English (Seychelles) | Seychelles Rupee | SCR | SR 1,234,567.57 | -SR 1,234,567.57 | . | , |
| en_SE | English (Sweden) | Swedish Krona | SEK | 1 234 567,57 kr | -1 234 567,57 kr | , | (space) |
| en_SG | English (Singapore) | Singapore Dollar | SGD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_SH | English (St. Helena) | St Helena Pound | SHP | £1,234,567.57 | -£1,234,567.57 | . | , |
| en_SI | English (Slovenia) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_SK | English (Slovakia) | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| en_SL | English (Sierra Leone) | Sierra Leone Leone | SLE | SLE 1,234,567.57 | -SLE 1,234,567.57 | . | , |
| en_SX | English (Sint Maarten) | Neth Antilles Guilder | ANG | NAf. 1,234,567.57 | -NAf. 1,234,567.57 | . | , |
| en_SZ | English (Eswatini) | Eswatini Lilageni | SZL | E 1,234,567.57 | -E 1,234,567.57 | . | , |
| en_TH | English (Thailand) | Thai Baht | THB | THB 1,234,567.57 | -THB 1,234,567.57 | . | , |
| en_TO | English (Tonga) | Tonga Pa'anga | TOP | T$1,234,567.57 | -T$1,234,567.57 | . | , |
| en_TR | English (Turkey) | Turkish Lira | TRY | TRY 1,234,567.57 | -TRY 1,234,567.57 | . | , |
| en_TT | English (Trinidad) | Trinidad&Tobago Dollar | TTD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_TW | English (Taiwan) | Taiwan Dollar | TWD | NT$1,234,567.57 | -NT$1,234,567.57 | . | , |
| en_TZ | English (Tanzania) | Tanzanian Shilling | TZS | TSh 1,234,567.57 | -TSh 1,234,567.57 | . | , |
| en_UG | English (Uganda) | Ugandan Shilling | UGX | USh 1,234,567.57 | -USh 1,234,567.57 | . | , |
| en_US | English (US) | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_VC | English (St. Vincent) | East Caribbean Dollar | XCD | $1,234,567.57 | -$1,234,567.57 | . | , |
| en_VU | English (Vanuatu) | Vanuatu Vatu | VUV | VT 1,234,567.57 | -VT 1,234,567.57 | . | , |
| en_WS | English (Samoa) | Samoa Tala | WST | WS$1,234,567.57 | -WS$1,234,567.57 | . | , |
| en_ZA | English (South Africa) | South African Rand | ZAR | R 1 234 567,57 | -R 1 234 567,57 | , | (space) |
| en_ZW | English (Zimbabwe) | Zimbabwe Gold | ZIG | ZiG 1,234,567.57 | -ZiG 1,234,567.57 | . | , |
| es_AD | Español (Andorra) | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| es_AR | Español (Argentina) | Argentine Peso | ARS | $ 1.234.567,57 | -$ 1.234.567,57 | , | . |
| es_BO | Español (Bolivia) | Bolivian Boliviano | BOB | Bs 1.234.567,57 | -Bs 1.234.567,57 | , | . |
| es_CL | Español (Chile) | Chilean Peso | CLP | $1.234.567,57 | $-1.234.567,57 | , | . |
| es_CO | Español (Colombia) | Colombian Peso | COP | $ 1.234.567,57 | -$ 1.234.567,57 | , | . |
| es_CR | Español (Costa Rica) | Costa Rican Colon | CRC | ₡1 234 567,57 | -₡1 234 567,57 | , | (space) |
| es_DO | Español (Rep. Dominicana) | Dominican Peso | DOP | RD$1,234,567.57 | -RD$1,234,567.57 | . | , |
| es_EC | Español (Ecuador) | U.S. Dollar | USD | $1.234.567,57 | $-1.234.567,57 | , | . |
| es_ES | Español (España) | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| es_GT | Español (Guatemala) | Guatemalan Quetzal | GTQ | Q 1,234,567.57 | -Q 1,234,567.57 | . | , |
| es_HN | Español (Honduras) | Honduran Lempira | HNL | L 1,234,567.57 | -L 1,234,567.57 | . | , |
| es_MX | Español (México) | Mexican Peso | MXN | $1,234,567.57 | -$1,234,567.57 | . | , |
| es_NI | Español (Nicaragua) | Nicaraguan Cordoba | NIO | C$1,234,567.57 | -C$1,234,567.57 | . | , |
| es_PA | Español (Panamá) | Panamanian Balboa | PAB | B/. 1,234,567.57 | -B/. 1,234,567.57 | . | , |
| es_PE | Español (Perú) | Peruvian Sol | PEN | S/ 1,234,567.57 | -S/ 1,234,567.57 | . | , |
| es_PR | Español (Puerto Rico) | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| es_PY | Español (Paraguay) | Paraguayan Guarani | PYG | Gs. 1.234.567,57 | Gs. -1.234.567,57 | , | . |
| es_SV | Español (El Salvador) | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| es_US | Español (Estados Unidos) | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| es_UY | Español (Uruguay) | Uruguayan Peso | UYU | $ 1.234.567,57 | -$ 1.234.567,57 | , | . |
| es_VE | Español (Venezuela) | Venezuelan Bolivar | VES | Bs.S 1.234.567,57 | Bs.S-1.234.567,57 | , | . |
| et_EE | Eesti | Euro | EUR | 1 234 567,57 € | −1 234 567,57 € | , | (space) |
| eu_ES | Euskara | Euro | EUR | 1.234.567,57 € | −1.234.567,57 € | , | . |
| fi_FI | Suomi | Euro | EUR | 1 234 567,57 € | −1 234 567,57 € | , | (space) |
| fr_BE | Français (Belgique) | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| fr_CA | Français (Canada) | Canadian Dollar | CAD | 1 234 567,57 $ | -1 234 567,57 $ | , | (space) |
| fr_CH | Français (Suisse) | Swiss Franc | CHF | 1 234 567.57 CHF | -1 234 567.57 CHF | . | (space) |
| fr_FR | Français | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| fr_GN | Français (Guinée) | Guinean Franc | GNF | 1 234 567,57 FG | -1 234 567,57 FG | , | (space) |
| fr_HT | Français (Haïti) | Haitian Gourde | HTG | 1 234 567,57 G | -1 234 567,57 G | , | (space) |
| fr_KM | Français (Comores) | Comorian Franc | KMF | 1 234 567,57 CF | -1 234 567,57 CF | , | (space) |
| fr_LU | Français (Luxembourg) | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| fr_MA | Français (Maroc) | Moroccan Dirham | MAD | 1.234.567,57 MAD | -1.234.567,57 MAD | , | . |
| fr_MC | Français (Monaco) | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| fr_MR | Français (Mauritanie) | Mauritanian Ouguiya | MRU | 1 234 567,57 UM | -1 234 567,57 UM | , | (space) |
| fr_WF | Français (Wallis) | CFP Franc | XPF | 1 234 567,57 FCFP | -1 234 567,57 FCFP | , | (space) |
| ga_IE | Gaeilge | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| gu_IN | ગુજરાતી | Indian Rupee | INR | ₹12,34,567.57 | -₹12,34,567.57 | . | , |
| haw_US | ʻŌlelo Hawaiʻi | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| hi_IN | हिन्दी | Indian Rupee | INR | ₹12,34,567.57 | -₹12,34,567.57 | . | , |
| hmn_US | Hmong | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| hr_HR | Hrvatski | Euro | EUR | 1.234.567,57 EUR | −1.234.567,57 EUR | , | . |
| ht_HT | Haitian Creole (Haiti) | Haitian Gourde | HTG | HTG 1,234,567.57 | -HTG 1,234,567.57 | . | , |
| ht_US | Haitian Creole (US) | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| hu_HU | Magyar | Hungarian Forint | HUF | 1 234 567,57 Ft | -1 234 567,57 Ft | , | (space) |
| hy_AM | Հայերեն | Armenian Dram | AMD | 1 234 567,57 ֏ | -1 234 567,57 ֏ | , | (space) |
| in_ID | Indonesia | Indonesian Rupiah | IDR | Rp 1.234.567,57 | -Rp 1.234.567,57 | , | . |
| is_IS | Íslenska | Iceland Krona | ISK | 1.234.567,57 ISK | -1.234.567,57 ISK | , | . |
| it_CH | Italiano (Svizzera) | Swiss Franc | CHF | CHF 1'234'567.57 | CHF-1'234'567.57 | . | ' |
| it_IT | Italiano | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| iw_IL | עברית | Israeli Shekel | ILS | ‏1,234,567.57 ₪ | ‏‎-1,234,567.57 ₪ | . | , |
| ja_JP | 日本語 | Japanese Yen | JPY | ￥1,234,567.57 | -￥1,234,567.57 | . | , |
| ji_US | Yiddish | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| ka_GE | ქართული | Georgia Lari | GEL | 1 234 567,57 ₾ | -1 234 567,57 ₾ | , | (space) |
| kk_KZ | Қазақ тілі | Kazakhstan Tenge | KZT | 1 234 567,57 ₸ | -1 234 567,57 ₸ | , | (space) |
| kl_GL | Kalaallisut | Danish Krone | DKK | kr. 1.234.567,57 | kr.-1.234.567,57 | , | . |
| km_KH | ខ្មែរ | Cambodia Riel | KHR | 1.234.567,57៛ | -1.234.567,57៛ | , | . |
| kn_IN | ಕನ್ನಡ | Indian Rupee | INR | ₹1,234,567.57 | -₹1,234,567.57 | . | , |
| ko_KR | 한국어 | Korean Won | KRW | ₩1,234,567.57 | -₩1,234,567.57 | . | , |
| ky_KG | Kyrgyz | Kyrgyzstan Som | KGS | 1 234 567,57 сом | -1 234 567,57 сом | , | (space) |
| lb_LU | Lëtzebuergesch | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| lo_LA | Lao | Lao Kip | LAK | ₭1.234.567,57 | ₭-1.234.567,57 | , | . |
| lt_LT | Lietuvių | Euro | EUR | 1 234 567,57 € | −1 234 567,57 € | , | (space) |
| lu_CD | Luba-Katanga | Congolese Franc | CDF | 1.234.567,57 FC | -1.234.567,57 FC | , | . |
| lv_LV | Latviešu | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| mi_NZ | Te reo | New Zealand Dollar | NZD | $ 1,234,567.57 | -$ 1,234,567.57 | . | , |
| mk_MK | Македонски | Macedonian Denar | MKD | 1.234.567,57 ден. | -1.234.567,57 ден. | , | . |
| ml_IN | മലയാളം | Indian Rupee | INR | ₹1,234,567.57 | -₹1,234,567.57 | . | , |
| mr_IN | मराठी | Indian Rupee | INR | ₹१,२३४,५६७.५७ | -₹१,२३४,५६७.५७ | . | , |
| ms_BN | Melayu (Brunei) | Brunei Dollar | BND | $ 1.234.567,57 | -$ 1.234.567,57 | , | . |
| ms_MY | Melayu (Malaysia) | Malaysian Ringgit | MYR | RM 1,234,567.57 | -RM 1,234,567.57 | . | , |
| mt_MT | Malti | Euro | EUR | €1,234,567.57 | -€1,234,567.57 | . | , |
| my_MM | မြန်မာ | Myanmar Kyat | MMK | ၁,၂၃၄,၅၆၇.၅၇ K | -၁,၂၃၄,၅၆၇.၅၇ K | . | , |
| ne_NP | Nepali | Nepalese Rupee | NPR | नेरू १२,३४,५६७.५७ | -नेरू १२,३४,५६७.५७ | . | , |
| nl_AW | Nederlands (Aruba) | Aruban Florin | AWG | Afl. 1.234.567,57 | Afl. -1.234.567,57 | , | . |
| nl_BE | Nederlands (België) | Euro | EUR | € 1.234.567,57 | € -1.234.567,57 | , | . |
| nl_NL | Nederlands | Euro | EUR | € 1.234.567,57 | € -1.234.567,57 | , | . |
| nl_SR | Nederlands (Suriname) | Suriname Dollar | SRD | $ 1.234.567,57 | $ -1.234.567,57 | , | . |
| no_NO | Norsk | Norwegian Krone | NOK | kr 1 234 567,57 | kr −1 234 567,57 | , | (space) |
| pa_IN | ਪੰਜਾਬੀ | Indian Rupee | INR | ₹ 12,34,567.57 | -₹ 12,34,567.57 | . | , |
| pl_PL | Polski | Polish Zloty | PLN | 1 234 567,57 zł | -1 234 567,57 zł | , | (space) |
| ps_AF | Pashto | Afghanistan Afghani | AFN | ۱٬۲۳۴٬۵۶۷٫۵۷ ؋ | ‎-‎۱٬۲۳۴٬۵۶۷٫۵۷ ؋ | ٫ | ٬ |
| pt_AO | Português (Angola) | Angolan Kwanza | AOA | 1 234 567,57 Kz | -1 234 567,57 Kz | , | (space) |
| pt_BR | Português (Brasil) | Brazilian Real | BRL | R$ 1.234.567,57 | -R$ 1.234.567,57 | , | . |
| pt_CV | Português (Cabo Verde) | Cape Verde Escudo | CVE | 1 234 567$57 ​ | -1 234 567$57 ​ | $ | (space) |
| pt_MZ | Português (Moçambique) | Mozambican Metical | MZN | 1 234 567,57 MTn | -1 234 567,57 MTn | , | (space) |
| pt_PT | Português | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| pt_ST | Português (São Tomé) | Dobra | STN | 1 234 567,57 Db | -1 234 567,57 Db | , | (space) |
| rm_CH | Rumantsch | Swiss Franc | CHF | 1'234'567.57 CHF | −1'234'567.57 CHF | . | ' |
| rn_BI | Rundi | Burundi Franc | BIF | 1.234.567,57 FBu | -1.234.567,57 FBu | , | . |
| ro_MD | Română (Moldova) | Moldovan Leu | MDL | 1.234.567,57 L | -1.234.567,57 L | , | . |
| ro_RO | Română | Romanian Leu | RON | 1.234.567,57 RON | -1.234.567,57 RON | , | . |
| ru_AM | Русский (Армения) | Armenian Dram | AMD | 1 234 567,57 AMD | -1 234 567,57 AMD | , | (space) |
| ru_BY | Русский (Беларусь) | Belarusian Ruble | BYN | 1 234 567,57 Br | -1 234 567,57 Br | , | (space) |
| ru_KG | Русский (Киргизия) | Kyrgyzstan Som | KGS | 1 234 567,57 сом | -1 234 567,57 сом | , | (space) |
| ru_KZ | Русский (Казахстан) | Kazakhstan Tenge | KZT | 1 234 567,57 ₸ | -1 234 567,57 ₸ | , | (space) |
| ru_LT | Русский (Литва) | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| ru_MD | Русский (Молдова) | Moldovan Leu | MDL | 1 234 567,57 L | -1 234 567,57 L | , | (space) |
| ru_PL | Русский (Польша) | Polish Zloty | PLN | 1 234 567,57 PLN | -1 234 567,57 PLN | , | (space) |
| ru_RU | Русский | Russian Ruble | RUB | 1 234 567,57 ₽ | -1 234 567,57 ₽ | , | (space) |
| ru_UA | Русский (Украина) | Ukrainian Hryvnia | UAH | 1 234 567,57 ₴ | -1 234 567,57 ₴ | , | (space) |
| sh_BA | Serbian (Latin, Bosnia) | Convertible Marks | BAM | 1.234.567,57 KM | -1.234.567,57 KM | , | . |
| sh_ME | Montenegrin | Euro | EUR | 1.234.567,57 € | -1.234.567,57 € | , | . |
| sk_SK | Slovenčina | Euro | EUR | 1 234 567,57 € | -1 234 567,57 € | , | (space) |
| sl_SI | Slovenščina | Euro | EUR | 1.234.567,57 € | −1.234.567,57 € | , | . |
| sm_US | Samoan (US) | U.S. Dollar | USD | $1,234,567.57 | -$1,234,567.57 | . | , |
| sm_WS | Samoan (Samoa) | Samoa Tala | WST | WST 1,234,567.57 | -WST 1,234,567.57 | . | , |
| so_DJ | Somali (Djibouti) | Djibouti Franc | DJF | Fdj 1,234,567.57 | -Fdj 1,234,567.57 | . | , |
| so_SO | Somali (Somalia) | Somali Shilling | SOS | S 1,234,567.57 | -S 1,234,567.57 | . | , |
| sq_AL | Shqip | Albanian Lek | ALL | 1 234 567,57 Lekë | -1 234 567,57 Lekë | , | (space) |
| sr_BA | Serbian (Cyrillic, Bosnia) | Convertible Marks | BAM | 1.234.567,57 КМ | -1.234.567,57 КМ | , | . |
| sr_RS | Српски | Serbian Dinar | RSD | 1.234.567,57 RSD | -1.234.567,57 RSD | , | . |
| sv_FI | Svenska (Finland) | Euro | EUR | 1 234 567,57 € | −1 234 567,57 € | , | (space) |
| sv_SE | Svenska | Swedish Krona | SEK | 1 234 567,57 kr | −1 234 567,57 kr | , | (space) |
| sw_KE | Kiswahili | Kenyan Shilling | KES | Ksh 1,234,567.57 | -Ksh 1,234,567.57 | . | , |
| ta_IN | தமிழ் (இந்தியா) | Indian Rupee | INR | ₹ 12,34,567.57 | -₹ 12,34,567.57 | . | , |
| ta_LK | தமிழ் (இலங்கை) | Sri Lanka Rupee | LKR | Rs. 12,34,567.57 | -Rs. 12,34,567.57 | . | , |
| te_IN | తెలుగు | Indian Rupee | INR | ₹12,34,567.57 | -₹12,34,567.57 | . | , |
| tg_TJ | Tajik | Tajik Somoni | TJS | 1 234 567,57 сом. | -1 234 567,57 сом. | , | (space) |
| th_TH | ไทย | Thai Baht | THB | ฿1,234,567.57 | -฿1,234,567.57 | . | , |
| ti_ET | Tigrinya | Ethiopian Birr | ETB | Br 1,234,567.57 | -Br 1,234,567.57 | . | , |
| tl_PH | Tagalog | Philippine Peso | PHP | ₱1,234,567.57 | -₱1,234,567.57 | . | , |
| tr_TR | Türkçe | Turkish Lira | TRY | ₺1.234.567,57 | -₺1.234.567,57 | , | . |
| uk_UA | Українська | Ukrainian Hryvnia | UAH | 1 234 567,57 ₴ | -1 234 567,57 ₴ | , | (space) |
| ur_PK | اردو | Pakistani Rupee | PKR | Rs 1,234,567.57 | ‎-Rs 1,234,567.57 | . | , |
| uz_LATN_UZ | Uzbek (Latin) | Uzbekistan Sum | UZS | 1 234 567,57 soʻm | -1 234 567,57 soʻm | , | (space) |
| vi_VN | Tiếng Việt | Vietnamese Dong | VND | 1.234.567,57 ₫ | -1.234.567,57 ₫ | , | . |
| xh_ZA | IsiXhosa | South African Rand | ZAR | R 1 234 567.57 | -R 1 234 567.57 | . | (space) |
| yo_BJ | Yoruba | CFA Franc (BCEAO) | XOF | F CFA 1,234,567.57 | -F CFA 1,234,567.57 | . | , |
| zh_CN | 中文（中国） | Chinese Yuan | CNY | ¥1,234,567.57 | -¥1,234,567.57 | . | , |
| zh_HK | 中文（香港） | Hong Kong Dollar | HKD | HK$1,234,567.57 | -HK$1,234,567.57 | . | , |
| zh_MO | 中文（澳門） | Macau Pataca | MOP | MOP$1,234,567.57 | -MOP$1,234,567.57 | . | , |
| zh_MY | 中文（马来西亚） | Malaysian Ringgit | MYR | MYR 1,234,567.57 | -MYR 1,234,567.57 | . | , |
| zh_SG | 中文（新加坡） | Singapore Dollar | SGD | $1,234,567.57 | -$1,234,567.57 | . | , |
| zh_TW | 中文（台灣） | Taiwan Dollar | TWD | $1,234,567.57 | -$1,234,567.57 | . | , |
| zu_ZA | IsiZulu | South African Rand | ZAR | R 1,234,567.57 | -R 1,234,567.57 | . | , |

## Number Format Patterns

### Decimal Separator

- **Period (.)**: Most English locales, Asian locales (en_US, en_GB, ja_JP, zh_CN, ko_KR)
- **Comma (,)**: Most European locales (de_DE, fr_FR, es_ES, it_IT, pt_PT)
- **Special**: Cape Verde uses $ as decimal (pt_CV)

### Thousands Separator

- **Comma (,)**: Most English locales (en_US, en_GB, en_AU)
- **Period (.)**: Most European locales (de_DE, es_ES, it_IT)
- **Space**: French, Nordic, Eastern European (fr_FR, sv_SE, pl_PL, ru_RU)
- **Apostrophe (')**: Swiss locales (de_CH, fr_CH, it_CH)
- **None**: Bulgarian (bg_BG)

### Indian Number System

Indian locales (en_IN, hi_IN, gu_IN, etc.) use a unique grouping:
- **Format**: 12,34,567.57 (groups of 2 after first 3 digits)
- **Example**: ₹12,34,567.57 instead of ₹1,234,567.57

### Japanese Yen Note

Japanese Yen (JPY) typically has:
- **No decimal places** in Salesforce currency fields
- **Format**: ¥1,234,567 (no .57)
- Display may vary by locale (ja_JP vs en_JP)

## Currency Symbol Placement

### Symbol Before Amount
- **US/UK Style**: $1,234.57 | £1,234.57 | €1,234.57
- **Used by**: en_US, en_GB, en_AU, ga_IE

### Symbol After Amount
- **European Style**: 1.234,57 € | 1 234 567,57 kr
- **Used by**: de_DE, fr_FR, es_ES, it_IT, sv_SE, no_NO

### Symbol After with Space
- **Nordic/Eastern European**: 1 234 567,57 kr | 1 234 567,57 ₽
- **Used by**: sv_SE, no_NO, fi_FI, ru_RU, pl_PL

## RTL (Right-to-Left) Considerations

Arabic and Hebrew locales (ar_*, iw_IL) have:
- **RTL text direction**
- **Arabic numerals** (٠١٢٣٤٥٦٧٨٩) vs Western (0123456789)
- **Bi-directional markers** in formatting
- **Special negative formatting** with RTL markers

Example Arabic (ar_SA):
- Positive: ١٬٢٣٤٬٥٦٧٫٥٧ ر.س.‏
- Negative: ؜-١٬٢٣٤٬٥٦٧٫٥٧ ر.س.‏

## CLI Usage Examples

### Query User Locale and Currency
```bash
# Get current user's locale settings
sf data query -q "SELECT Username, LocaleSidKey, LanguageLocaleKey, TimeZoneSidKey, DefaultCurrencyIsoCode FROM User WHERE Username='demo@example.com'"
```

### Set User Locale
```bash
# UK locale
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='en_GB' LanguageLocaleKey='en_GB'"

# German locale
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='de_DE' LanguageLocaleKey='de_DE'"

# Japanese locale
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='ja_JP' LanguageLocaleKey='ja_JP'"

# French locale
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='fr_FR' LanguageLocaleKey='fr_FR'"
```

### Query Available Currencies
```bash
# List all active currencies in org
sf data query -q "SELECT IsoCode, ConversionRate, IsActive, IsCorporate FROM CurrencyType WHERE IsActive=true"
```

## Important Notes

1. **Multi-Currency**: Once enabled, cannot be disabled
2. **Corporate Currency**: Can only be changed if multi-currency is not enabled
3. **User Currency**: In multi-currency orgs, users have a personal currency preference
4. **Date/Time Formats**: Covered in separate reference file
5. **Translation Workbench**: Required for full UI translation

## References

- [Salesforce Supported Locales](https://help.salesforce.com/articleView?id=admin_supported_locales.htm)
- [ISO 639 Language Codes](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes)
- [ISO 3166 Country Codes](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)
- [ISO 4217 Currency Codes](https://en.wikipedia.org/wiki/ISO_4217)
- [ICU Number Format Patterns](https://unicode-org.github.io/icu/userguide/format_parse/numbers/)
