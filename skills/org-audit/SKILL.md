---
name: org-audit
description: "Use this skill when the user asks to audit, summarize, profile, inventory, or document a Salesforce org's configuration — custom objects and their purpose, installed packages, installed BRIX (reference only), available licenses, instance and edition, trial expiration date, and the connected user's locale. Generates a point-in-time org_ALIAS.md report in the current project (PROJECTS/{project}/) or the working directory, and records the username that ran the audit. Use when the user says \"audit this org\", \"what is in this org\", \"org summary\", \"org overview\", or \"document the org\", even if they do not say \"audit\". Do not use for changing org configuration (use org-builder or metadata-generator) or for BRIX upgrade recommendations (use brix-advisor). Do not use to compare two orgs or diff environments (use dx-org-analyze)."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) with an authenticated, connected Salesforce
  org (target-org set or passed with --target-org). Read-only: the skill only
  queries the org and writes a local Markdown file. QX is optional, used only to enrich BRIX register rows. qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.2.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "reference"
---

# org-audit: Salesforce Org Audit Report

Use this skill to produce a single, point-in-time Markdown audit of a connected
Salesforce org and write it to `org_<orgAlias>.md` in the current working
context.

## Contents

- When to use this skill — triggers and exclusions for org audits
- Instructions — six steps: confirm org and user, resolve output path, gather audit data, determine object purposes, list installed BRIX, render the report
- Project state tracking — how the audit records into project state
- Gotchas — known pitfalls when auditing orgs
- Examples — sample invocations and results
- Supporting files: README.md (overview), references/output-format.md (report layout), references/data-sources.md (queries and data sources), assets/org-audit-template.md (report template)

## When to use this skill

Use `org-audit` when the user asks to:

- Audit, summarize, profile, inventory, or document an org.
- Find out what is in an org — custom objects, installed packages, licenses.
- Capture an org's instance, edition, trial expiration date, or the connected
  user's locale.
- Produce a handover or reference document describing the current org.

Do not use this skill to change anything in an org. For building schema use
`metadata-generator`; for end-to-end org provisioning use `org-builder`; for
BRIX/QBrix identification and upgrade recommendations use `brix-advisor`; to
switch the active org use `switching-org`.

This skill is read-only. It only runs `sf` query/describe/list commands and
writes one local Markdown file.

## Instructions

Work in British English throughout the report (spelling and grammar).

### Step 1: Confirm the target org and capture the running user

Resolve the org this audit runs against. If the user named an org, switch to it
first (delegate to `switching-org`) or pass `--target-org <alias>` on each
command. Otherwise audit the current default target org.

Capture provenance — the alias, username, org ID, and instance URL — with:

```bash
sf org display --json
```

Record the `username` from this output. It becomes the "Audited by" line in the
report and the fallback for the file name. Note the `alias`; it drives the file
name `org_<alias>.md`.

If `sf org display` fails, the org is not connected — stop and tell the user to
authenticate (`sf org login web`) or switch orgs (`switching-org`).

### Step 2: Resolve the output path

Decide where `org_<alias>.md` is written:

1. If a `PROJECTS/` directory exists in the working directory and an active
   project can be resolved (see `project-state-tracking`), write to
   `PROJECTS/{project}/org_<alias>.md`.
2. Otherwise write `org_<alias>.md` to the current working directory.

File-name rules:

- Prefer the org alias: `org_acme01.md`.
- If the org has no alias, derive a safe name from the username by replacing
  `@` and `.` with `_`, e.g. `org_admin_example_com.md`.
- Lowercase the alias/username portion. Never overwrite silently — if the file
  exists, tell the user and confirm before replacing.

### Step 3: Gather the audit data

Run the queries documented in
[references/data-sources.md](references/data-sources.md). At a high level:

1. **Company / instance info** — SOQL on `Organization` for name, type,
   instance, sandbox flag, **trial expiration date**, default locale, language,
   currency, fiscal year start.
2. **Connected user locale** — SOQL on `User` filtered by the running username
   for `LanguageLocaleKey`, `LocaleSidKey`, `TimeZoneSidKey`,
   `EmailEncodingKey`, and profile.
3. **Custom objects** — list custom objects, then per object capture label, API
   name, and **purpose** (see Step 4). Add best-effort record counts. On a
   loaded demo org this list is large (300+ is common), so **split it**: report
   the org-native objects (plain `__c` with no managed namespace) in full, and
   summarize the package/system-delivered ones (`ns__Object__c`, `__mdt`, `__e`,
   `__hd`, `__ka`/`__kav`) as a count with a pointer to the package list. Do not
   describe or count all 300+ individually — see Step 3a.
4. **Installed packages** — `sf package installed list` for managed and
   unmanaged packages with namespace and version.
5. **Installed BRIX** — SOQL on the QBrix register custom metadata type
   `xDO_Base_QBrix_Register__mdt` (see Step 5). This is separate from installed
   packages.
6. **Licenses available** — SOQL on `UserLicense` and `PermissionSetLicense`
   for total, used, and remaining seats.

Read [references/data-sources.md](references/data-sources.md) before running the
queries — it has the exact commands, the JSON fields to read, and what to do
when a query is unsupported or empty.

#### Step 3a: Scale guard for loaded demo orgs

Demo orgs routinely carry 300+ custom objects, 70+ packages, and 500+ permission
set licenses. Batch and bound your work:

- Fetch object `Description` and record `COUNT()` only for the org-native
  objects, in batched Tooling queries (`WHERE QualifiedApiName IN (...)`, ~40
  per call) — not one round-trip per object across the whole 300+.
- For licenses, report **only the in-use rows** (`UsedLicenses > 0`) in the
  tables, with the provisioned totals noted as context. Listing every zero-use
  license buries the signal.
- Record counts run sequentially and can take minutes on hundreds of objects.
  Count the org-native set only; note in "Audit notes" that package-object
  counts were skipped.

### Step 4: Determine each custom object's purpose

For every custom object (`__c`), set a one-line purpose:

1. **Use the object's `Description` metadata** when it is present (query
   `EntityDefinition` via the Tooling API — see the reference). Use it verbatim
   (trimmed to one line).
2. **Where the description is blank or unavailable, infer** a short purpose from
   the object label, API name, and its key fields, and tag it `(inferred)` so
   the reader knows it was not authored in the org.

Never present an inferred purpose as if it came from the org. The `(inferred)`
tag is mandatory.

### Step 5: List installed BRIX from the QBrix register

Installed BRIX/QBrix are **not** the same as installed packages. The
authoritative source is the QBrix register custom metadata type, which every
QBrix-built org carries. Query it directly:

```bash
sf data query --target-org <alias> -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel" --json
```

Each row is one installed QBrix: `MasterLabel` is the QBrix name,
`xDO_Version__c` is the installed commit/version, `xDO_Repository_URL__c` is the
source repo. List every row in the report's BRIX section — a loaded demo org
commonly has 100+ registered QBrix.

If the query errors because the object does not exist
(`sObject type 'xDO_Base_QBrix_Register__mdt' is not supported`), the org was
not built with QBrix — report "No QBrix register found — org not built with
QBrix" and move on.

**Optional enrichment when `qx` is installed.** Check with `command -v qx`. If
present, you can pass the register's QBrix names to QLABS for friendly names and
descriptions:

```bash
qx qlabs brix-info --brix QBrix-1-xDO-Tool-QBrixRegister --brix QBrix-5-SDO-Plus --json
```

> **Run `qx` commands outside the agent command sandbox** (in Claude Code, set
> `dangerouslyDisableSandbox: true`; in Cursor/Codex, use the equivalent
> run-without-sandbox affordance), including `command -v qx` and `qx qlabs
> brix-info`. QX needs keyring access, `~/.qbrix/logs` writes, and network egress
> the default sandbox blocks; sandboxed it fails with `Unable to read secure
> setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `Cannot mint Unified Demos bearer token`,
> or `Operation not permitted: '.../.qbrix/logs/qx.log'`. Treat those as sandbox
> symptoms, not a QLABS outage — disable the sandbox before degrading to the
> no-enrichment path.

Add one `--brix <MasterLabel>` per QBrix (use the exact `MasterLabel` values from
the register query). The `--json` flag returns a records array with friendly
name, excerpt, long description, and what's-included. This is best-effort
enrichment — with 100+ QBrix it can be slow, so either batch a sensible number
or enrich only on request; the register query alone is sufficient for the audit.
If `qx` is not installed, skip enrichment and report the register rows as-is.

This skill lists installed BRIX and their versions. It does **not** recommend
which BRIX to add or whether to upgrade — for that, hand off:

> For BRIX/QBrix recommendations and upgrade analysis, run the `brix-advisor`
> skill against this org.

### Step 6: Render and write the report

Fill in [assets/org-audit-template.md](assets/org-audit-template.md) using the
section layout and rules in
[references/output-format.md](references/output-format.md). Write the completed
Markdown to the path resolved in Step 2.

After writing, tell the user the full file path, the org audited, and a one-line
summary (e.g. "12 custom objects, 70 packages, 121 QBrix, trial expires
2026-08-30").

## Project state tracking

This skill produces a file, so use `project-state-tracking` when working inside
a tracked project. Read or create `<project-root>/.solution_context/project-state.md`
through that skill before writing, and afterwards record: the
org audited (alias + username), the audit file path, the date generated, and any
sections that were incomplete (e.g. record counts skipped on a large org).

## Gotchas

- `Organization.TrialExpirationDate` is null on non-trial orgs and on
  production/sandbox orgs. Report "N/A — not a trial org" rather than a blank or
  a guessed date.
- Sandboxes have `IsSandbox = true` and no trial expiry. Say so explicitly.
- `EntityDefinition.Description` is not reliably populated or queryable in every
  org. If the Tooling API query errors or returns no `Description`, fall back to
  Step 4 inference — do not fail the whole audit.
- Record counts via `SELECT COUNT()` can be slow or hit limits on large orgs. If
  an object is very large or the count errors, write "not counted" and continue;
  never block the report on counts.
- `sf package installed list` returns only first/second-generation packages
  visible to the running user. Unmanaged customizations and unpackaged metadata
  will not appear — note this caveat in the report rather than implying the org
  has no custom build.
- `Organization.DefaultCurrencyIsoCode` returns the integer `0` (not a currency
  code, not an error) on a single-currency org where multi-currency is not
  enabled. Treat `0` as "single currency (multi-currency not enabled)" — do not
  print `0` as the currency.
- `UserLicense.UsedLicenses` is **not filterable** in SOQL — a
  `WHERE UsedLicenses > 0` clause errors. Query the full `UserLicense` list and
  filter to in-use rows client-side. `PermissionSetLicense.UsedLicenses` is
  filterable, so `WHERE UsedLicenses > 0` works there.
- A loaded demo org's custom-object list mixes org-native objects with hundreds
  of package/system entities. Split native (`__c`, no namespace) from delivered
  (`ns__*__c`, `__mdt`, `__e`, `__hd`, `__ka`/`__kav`); itemize native, summarize
  delivered. Do not attempt to describe or count all of them.
- **Installed BRIX are not installed packages.** Do not infer BRIX from package
  namespaces — it badly undercounts (a real org showed 4 BRIX-looking packages
  but 121 registered QBrix). Always query `xDO_Base_QBrix_Register__mdt` for the
  authoritative list.
- `xDO_Base_QBrix_Register__mdt` does not exist in orgs not built with QBrix. A
  query error there means "not a QBrix org", not a failure — report it and
  continue.
- `qx qlabs brix-info` enrichment is optional and only available when `qx` is
  installed. With 100+ QBrix it is slow; the register query alone is enough for
  the audit. Use exact `MasterLabel` values as `--brix` arguments and add
  `--json` for parseable output.
- The connected user's locale (`User.LocaleSidKey`) can differ from the org
  default locale (`Organization.DefaultLocaleSidKey`). Report both; do not
  collapse them into one value.
- The org alias lives in your local CLI config, not in the org. Two machines can
  use different aliases for the same org — that is expected; the username is the
  stable identifier and is always recorded.
- Use `sf data query` (not the deprecated `sf data soql query`); add
  `--use-tooling-api` only for the `EntityDefinition` description query.

## Examples

**User:** "Audit my acme01 org."

Run `sf org display --json` (capture username + alias `acme01`), resolve the
output path, run the queries in `references/data-sources.md`, set object
purposes (description-first, infer-and-tag otherwise), and write
`org_acme01.md`. Report: "Wrote PROJECTS/acme-demo/org_acme01.md — 9 custom
objects, 3 managed packages, 47 QBrix, Enterprise Edition, trial expires
2026-09-12, audited by admin@acme.demo."

**User:** "What's in this org? Document it."

Audit the current default target org. If it has no alias, write
`org_<sanitized-username>.md` to the working directory and tell the user the
path.

**User:** "Audit the org and tell me which BRIX to upgrade."

Run the audit — query `xDO_Base_QBrix_Register__mdt` and list every installed
QBrix with its version in `org_<alias>.md`. For the upgrade question hand off:
"The audit lists the installed QBrix and versions in `org_<alias>.md`. For
upgrade recommendations, run the `brix-advisor` skill — org-audit is read-only
and does not analyze whether a newer version exists."
