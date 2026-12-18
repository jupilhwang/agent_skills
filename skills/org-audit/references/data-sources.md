# org-audit data sources

Exact commands for each audit section. All commands are read-only. Pass
`--target-org <alias>` explicitly when you are not relying on the default
target org. Add `--json` and read the documented fields from `result`.

US English throughout the generated report.

---

## 1. Provenance and instance (run first)

```bash
sf org display --json
```

Read from `result`:

- `username` → "Audited by" line and file-name fallback.
- `alias` → file name `org_<alias>.md`.
- `id` → Org ID (18-char).
- `instanceUrl` → instance URL.
- `apiVersion` → API version used.

## 2. Company / instance info

```bash
sf data query --query "SELECT Name, OrganizationType, InstanceName, IsSandbox, TrialExpirationDate, DefaultLocaleSidKey, LanguageLocaleKey, DefaultCurrencyIsoCode, FiscalYearStartMonth FROM Organization" --json
```

Read the single row from `result.records[0]`:

- `Name` → org name.
- `OrganizationType` → edition (e.g. "Enterprise Edition", "Developer Edition").
- `InstanceName` → instance (e.g. "EU45", "NA214").
- `IsSandbox` → true → it is a sandbox (no trial expiry).
- `TrialExpirationDate` → trial expiry. **Null on non-trial orgs** — report
  "N/A — not a trial org".
- `DefaultLocaleSidKey`, `LanguageLocaleKey`, `DefaultCurrencyIsoCode`,
  `FiscalYearStartMonth` → org-level locale/currency/fiscal defaults.

`DefaultCurrencyIsoCode` returns the integer `0` (not a currency code, not an
error) on single-currency orgs that have not enabled multi-currency. Treat `0`
as "single currency (multi-currency not enabled)" — do not print `0`.

## 3. Connected user locale

Filter `User` by the running username captured in step 1:

```bash
sf data query --query "SELECT Username, Name, LanguageLocaleKey, LocaleSidKey, TimeZoneSidKey, EmailEncodingKey, Profile.Name FROM User WHERE Username = '<RUNNING_USERNAME>'" --json
```

Read `result.records[0]`:

- `LanguageLocaleKey` → display language (e.g. `en_US`).
- `LocaleSidKey` → number/date/name formatting locale (e.g. `en_GB`).
- `TimeZoneSidKey` → time zone (e.g. `Europe/London`).
- `EmailEncodingKey` → email encoding.
- `Profile.Name` → the running user's profile.

The user locale can differ from the org default (step 2). Report both.

## 4. Custom objects

List custom objects:

```bash
sf sobject list --sobject custom --json
```

`result` is an array of API names ending in `__c`. On a loaded demo org this is
often 300+ entries — **split it before doing per-object work**:

- **Org-native**: plain `__c` with no managed namespace — i.e. the API name
  contains exactly one `__` (e.g. `Quota__c`, `Product_Video__c`). Itemize these
  in full.
- **Package/system-delivered**: namespaced (`FSL__Criteria__c`) or special
  suffixes (`__mdt`, `__e`, `__hd`, `__ka`, `__kav`). Summarize as a count and
  point to the package list; do not describe or count each one.

A quick native filter: keep names where `api.count("__") == 1` and the name ends
in `__c`. Everything else is delivered.

Per object, get label and fields:

```bash
sf sobject describe --sobject <ApiName> --json
```

Read `result.label`, `result.labelPlural`, and `result.fields[].label` /
`result.fields[].name` (use the field names to inform inferred purpose).

### Object descriptions (purpose, description-first)

Object `Description` is only available via the Tooling API:

```bash
sf data query --use-tooling-api --query "SELECT QualifiedApiName, Label, Description FROM EntityDefinition WHERE QualifiedApiName = '<ApiName>'" --json
```

- If `Description` is present and non-empty → use it verbatim (one line).
- If the query errors, returns no row, or `Description` is null → infer the
  purpose from label + field names and tag it `(inferred)`.

Some orgs reject `Description` in the `EntityDefinition` projection. If the whole
query errors, skip straight to inference for all objects and note it once in the
report.

### Record counts (best-effort)

```bash
sf data query --query "SELECT COUNT() FROM <ApiName>" --json
```

Read `result.totalSize`. If the query errors or the object is very large/slow,
write "not counted" for that object and continue. Never block the report on
counts.

## 5. Installed packages

```bash
sf package installed list --json
```

Read each `result[]` entry:

- `SubscriberPackageName` → package name.
- `SubscriberPackageNamespace` → namespace (blank for unmanaged).
- `SubscriberPackageVersionNumber` → version.
- `SubscriberPackageVersionId` → 04t ID.

If the command errors (e.g. user lacks access), note "package list unavailable
for this user" rather than implying no packages.

## 5a. Installed BRIX (QBrix register)

Installed BRIX are **not** the same as installed packages — do not infer them
from package namespaces (that badly undercounts). The authoritative source is
the QBrix register custom metadata type:

```bash
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel" --json
```

Read each `result.records[]` entry:

- `MasterLabel` → QBrix name (e.g. `QBrix-5-SDO-Plus`).
- `xDO_Version__c` → installed commit/version string.
- `xDO_Repository_URL__c` → source repository URL.

List every row — a loaded demo org commonly has 100+ registered QBrix.

If the query errors with `sObject type 'xDO_Base_QBrix_Register__mdt' is not
supported`, the org was not built with QBrix. Report "No QBrix register found —
org not built with QBrix" and continue.

### Optional `qx` enrichment

When `qx` is installed (`command -v qx`), enrich the register names with QLABS
friendly names and descriptions:

```bash
qx qlabs brix-info --brix <MasterLabel-1> --brix <MasterLabel-2> --json
```

- Repeat `--brix` once per QBrix; use the exact `MasterLabel` values from the
  register query.
- `--json` returns a records array (friendly name, excerpt, long description,
  what's included). Without `--json` it prints a table.
- This is best-effort. With 100+ QBrix it is slow — batch a sensible number or
  enrich only on request. The register query alone is sufficient for the audit.
- If `qx` is not installed, skip enrichment and report the register rows as-is.

## 6. Licenses available

User licenses (seat counts). **`UsedLicenses` is not filterable on
`UserLicense`** — a `WHERE UsedLicenses > 0` clause errors. Query the full list
and filter to in-use rows client-side:

```bash
sf data query --query "SELECT Name, TotalLicenses, UsedLicenses, Status FROM UserLicense ORDER BY Name" --json
```

Permission set licenses — here `UsedLicenses` **is** filterable, so bound it to
in-use rows directly (a demo org has 500+ PSLs, most with zero usage):

```bash
sf data query --query "SELECT MasterLabel, TotalLicenses, UsedLicenses, Status FROM PermissionSetLicense WHERE UsedLicenses > 0 AND Status = 'Active' ORDER BY MasterLabel" --json
```

For each row compute remaining = `TotalLicenses - UsedLicenses`. A
`TotalLicenses` of `-1` means unlimited — render "Unlimited" and omit remaining.
Report the **in-use** rows in the tables and note provisioned totals as context;
listing every zero-use license buries the signal. Only report
`Status = 'Active'` licenses unless the user asks for all.

## Error handling summary

- `sf org display` fails → org not connected; stop and route to
  `switching-org` / `sf org login web`.
- Any single SOQL/list query fails → record the gap in that report section and
  continue. One failed section must not abort the whole audit.
