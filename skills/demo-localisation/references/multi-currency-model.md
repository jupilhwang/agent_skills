# Multi-Currency Model Design for Demos

This reference covers Multi-Currency Model Design. Read it before enabling multi-currency in a demo org — that decision is **irreversible**.

The existing skill body covers the basic mechanical workflow (enabling multi-currency, swapping currency symbols, picking the corporate currency). This reference covers the design decisions that determine whether the demo holds together when the customer drills in.

---

## The three currency models

### Single-currency

- One currency for the entire org. Display formatting follows the corporate currency setting + the user's locale.
- Simplest to demo. Fastest to set up. **Default — and almost always what you want unless the brief explicitly requires multi-currency.**
- Use when: the demo focuses on one country / one region, or the customer doesn't care about cross-currency reporting.

### Multi-currency (basic)

- Adds `CurrencyIsoCode` to most standard objects. Each record can have its own currency.
- Adds `CurrencyType` (the active currency list with manual conversion rates) and conversion happens on report aggregation.
- Conversion uses the **single rate from `CurrencyType.ConversionRate`** in effect at the time of report run. There is no historical rate.
- Once enabled, **cannot be turned off**. Demo orgs are fine — production orgs are a one-way door.
- Use when: the demo features cross-border accounts / opportunities, multi-national pipeline, or revenue roll-ups that span currencies.

### Advanced Currency Management (ACM)

- Multi-currency plus **dated exchange rates** via `DatedConversionRate`.
- Opportunity amount conversions on reports use the rate active on the opportunity's close date, not the report run date.
- Required when the customer cares about FX-correct historical reporting (banking, treasury, multi-national CPG with FX exposure).
- **Only enable for demos that explicitly need it.** Otherwise you're paying complexity tax for nothing visible to the audience.

**Decision tree**:
```
Does the demo span multiple currencies in a single view?
  No  → Single-currency. Stop.
  Yes → Does the demo show historical reporting where the FX rate at transaction time matters?
          No  → Multi-currency.
          Yes → Advanced Currency Management.
```

---

## Irreversibility — the warning

Multi-currency cannot be disabled once enabled. ACM cannot be disabled once enabled. If you turn either on in a long-lived team demo org, you have made the decision for everyone using that org afterwards.

**Demo-safe practice**:

1. **Spin a fresh demo org** if the brief requires multi-currency / ACM and your existing org is single-currency. Don't mutate a colleague's working org.
2. **Verify the brief** before clicking the toggle. "The customer is in Europe" is *not* multi-currency justification. "The customer's pipeline spans EUR / GBP / CHF and they review consolidated reports" is.
3. **Note in the org's Description** field that multi-currency / ACM is enabled, so the next SE picking up the org doesn't waste time wondering.

---

## Corporate currency vs. personal currency

Two distinct concepts:

- **Corporate currency** — set at the org level. Reports default to this. Records without an explicit `CurrencyIsoCode` use this.
- **Personal currency** (User-level) — affects display in some places (My Domain home, certain list views) but **not** record currency.

**Demo gotcha**: changing a user's personal currency from USD to EUR does not change the displayed currency on Account, Opportunity, etc. — those are driven by `Account.CurrencyIsoCode`. Showing a French persona without changing record-level currency leaves euro-accented users staring at dollar signs.

**Setup order for a multi-currency demo**:

1. Enable multi-currency (irreversible)
2. Add the active currencies the demo needs (`CurrencyType`)
3. Set the corporate currency to the customer's HQ currency
4. Update demo data records to set `CurrencyIsoCode` correctly per account / opportunity
5. (Optional) Set the persona user's personal currency to the regional default

---

## Conversion rate freshness

Stock demo orgs ship with stale `ConversionRate` records — many were seeded years ago and never updated. This shows up the moment you run a multi-currency report and the conversions look wrong.

**Refresh before any FX-sensitive demo**:

```sql
-- Inspect current rates
SELECT IsoCode, ConversionRate, DecimalPlaces, IsCorporate, IsActive
FROM CurrencyType
ORDER BY IsoCode
```

Update via:

- **Setup → Company Settings → Manage Currencies → Edit Rates** — manual UI
- For ACM, use the *Dated Exchange Rates* page to add a new rate effective today

Use rates close to the day's spot rate from a public source (XE, ECB) — accuracy matters less than freshness.

**For ACM**: add a `DatedConversionRate` for at least the recent fiscal year so historical opportunities convert sensibly. If demo data is dated more than a year back, add rates for those dates too.

---

## Reports and roll-ups under multi-currency

Pipeline / revenue dashboards are where multi-currency surfaces most visibly. Validate before showing:

- **Summary fields and roll-ups** — `Opportunity.Amount` aggregations on parent Account display in the Account's currency; rollup uses each opportunity's `CurrencyIsoCode` then converts.
- **Report column total** — converts each row to the **report-run currency** (corporate, by default) using current `CurrencyType.ConversionRate` (or the dated rate under ACM).
- **Dashboard component currency** — set explicitly on the dashboard; mismatches between dashboard currency and component data cause silent conversion that confuses watchers.
- **Opportunity Stage History** — historical amounts may not convert as expected without ACM.

**Pre-demo checklist for any multi-currency report**:
- [ ] All currencies referenced have an active `CurrencyType` row
- [ ] Conversion rates updated within the last 30 days (or dated rates for ACM)
- [ ] Dashboard currency matches the persona's expectation
- [ ] Spot-check at least one cross-currency opportunity end-to-end through the report

---

## Region defaults SEs commonly miss

| Region | Common corporate currency | Watch out for |
| ------ | ------------------------- | ------------- |
| US | USD | Default — boring but expected |
| UK | GBP | Don't confuse with EUR |
| Eurozone | EUR | Multiple countries, one currency — fine |
| Switzerland | CHF | Often mistakenly set to EUR |
| Sweden / Denmark / Norway | SEK / DKK / NOK | All distinct — common conflation |
| Japan | JPY | **Zero decimal places** — see currency-formats reference |
| Korea | KRW | **Zero decimal places** |
| India | INR | Lakh / crore grouping in display (1,00,000 not 100,000) |
| Brazil | BRL | LGPD region |
| UAE | AED | Sometimes shown alongside USD for regional FINS |
| Singapore | SGD | Common APAC HQ currency |

**Common own-goal**: showing JPY or KRW values with two decimal places. The locale will format correctly if `CurrencyType.DecimalPlaces` is set to 0 on those currency rows.

---

## What to avoid in multi-currency demos

- Enabling multi-currency on a long-lived org "to see what it looks like" — irreversible, affects everyone after you
- Showing dashboards before refreshing rates
- Mixing currencies on a single record without thinking — e.g. an Opportunity in EUR with a USD-currency line item is technically valid but confusing
- Forgetting that `CurrencyIsoCode` is required on Custom Objects too once multi-currency is enabled
- Demoing roll-up summaries without checking the conversion behaviour first

---

## Quick-reference SOQL

```sql
-- Is multi-currency enabled in this org?
SELECT IsMultiCurrencyOrganization FROM Organization

-- All active currencies
SELECT IsoCode, ConversionRate, DecimalPlaces, IsCorporate, IsActive
FROM CurrencyType
WHERE IsActive = TRUE
ORDER BY IsoCode

-- Dated rates (only present if ACM enabled)
SELECT IsoCode, ConversionRate, StartDate, NextStartDate
FROM DatedConversionRate
ORDER BY IsoCode, StartDate DESC

-- Sample of records by currency, to validate demo data
SELECT CurrencyIsoCode, COUNT(Id) FROM Opportunity GROUP BY CurrencyIsoCode
SELECT CurrencyIsoCode, COUNT(Id) FROM Account GROUP BY CurrencyIsoCode
```
