# org-audit (developer notes)

Developer-only documentation for the `org-audit` skill. Not loaded by agents and
ignored by the npx installer.

## What it does

Produces a single, read-only, point-in-time Markdown audit of a connected
Salesforce org and writes it to `org_<alias>.md` in the active project
(`PROJECTS/{project}/`) or the working directory.

The report covers:

- Provenance — org alias, **username that ran the audit**, Org ID, instance,
  edition, API version.
- Instance/company info — edition, instance, sandbox flag, **trial expiration
  date**, org default locale/language/currency/fiscal start.
- **Connected user locale** — the running user's language, locale, time zone,
  email encoding, and profile (reported separately from the org default).
- Custom objects — label, API name, record count, and purpose
  (description-first, inferred-and-tagged otherwise).
- Installed packages — managed/unmanaged with namespace and version.
- Installed BRIX — read from the QBrix register `xDO_Base_QBrix_Register__mdt`
  (name, version, repo), optionally enriched via `qx qlabs brix-info`; hands off
  to `brix-advisor` for recommendations/upgrades.
- Licenses available — User Licenses and Permission Set Licenses (total / used /
  remaining / status).

## Design decisions

- **Read-only by design.** Only `sf` query/describe/list commands run; the only
  write is the local Markdown file. No deploys, no data mutation.
- **No QX dependency.** Unlike `switching-org`, this skill uses plain `sf` so it
  works anywhere an org is authenticated. Org selection delegates to
  `switching-org` when the user wants a different target.
- **Installed BRIX come from the QBrix register, not packages.** The
  authoritative source is the `xDO_Base_QBrix_Register__mdt` custom metadata
  type (`MasterLabel`, `xDO_Version__c`, `xDO_Repository_URL__c`). Inferring BRIX
  from package namespaces badly undercounts — on the stew8 test it found 4 vs
  the register's 121. Optional `qx qlabs brix-info --json` enrichment adds
  friendly names/descriptions when `qx` is installed. The audit lists what is
  installed; **recommendation and upgrade analysis stay with `brix-advisor`**.
- **Object purpose is description-first, then inferred.** Inferred purposes are
  always tagged `(inferred)` so a reader never mistakes a guess for authored
  metadata.
- **Output path follows the project-state contract.**
  `PROJECTS/{project}/org_<alias>.md` inside a tracked project, else CWD.
- **US English** in the generated report and skill content (per author
  instruction). Note: the repo's `guard-skill-conventions.sh` hook warns on US
  spellings but does not block.

## No bundled scripts

Per repo policy there is no `scripts/`. All data gathering is documented as `sf`
CLI / SOQL commands in `references/data-sources.md`; the agent runs them with its
own tools and renders `assets/org-audit-template.md`.

## Files

- `SKILL.md` — agent-facing workflow.
- `references/data-sources.md` — exact `sf`/SOQL commands and JSON field mapping.
- `references/output-format.md` — report section order and rendering rules.
- `assets/org-audit-template.md` — the report skeleton the agent fills in.

## Testing notes

- Triggering: run the `skill-triggering-reviewer` subagent against the
  `description`. Watch near-miss negatives — "switch to this org" (→
  `switching-org`), "which BRIX should I install" (→ `brix-advisor`), "build me
  an org" (→ `org-builder`) must NOT trigger org-audit.
- Functional: run against a trial org (expect a real `TrialExpirationDate`), a
  sandbox (expect "N/A — not a trial org" and `IsSandbox = true`), and an org
  with at least one custom object that has a blank Description (expect an
  `(inferred)` purpose).
- Confirm `org_<alias>.md` lands in `PROJECTS/{project}/` when a project is
  active and in CWD otherwise.

## Version history

| Version | Date       | Highlights        |
| ------- | ---------- | ----------------- |
| 1.2.3 | 2026-10-14 | Added a dx-org-analyze redirect, British English for the report, and corrected the compatibility note about optional QX. |
| 1.2.2   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.2.1   | 2026-06-05 | Added cross-tool guidance that the optional `qx qlabs brix-info` enrichment (and `command -v qx`) must run outside the agent command sandbox (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). Sandboxed QX keyring/log/network failures must not be misread as a QLABS outage. Requested by user. |
| 1.2.0   | 2026-06-03 | Corrected installed-BRIX source: query the QBrix register `xDO_Base_QBrix_Register__mdt` (name, version, repo) instead of inferring from package namespaces — the namespace heuristic found 4 where the register held 121. Added optional `qx qlabs brix-info --json` enrichment and a "not a QBrix org" fallback. |
| 1.1.0   | 2026-06-03 | Scale handling for loaded demo orgs after live test against stew8: split org-native vs package/system custom objects (itemize native, summarize delivered), batched description/count gathering, in-use license filtering. Gotchas: `DefaultCurrencyIsoCode` returns `0` on single-currency orgs; `UserLicense.UsedLicenses` is not SOQL-filterable. |
| 1.0.0   | 2026-06-03 | Initial release.  |
