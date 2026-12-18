# org-audit output format

How to render `org_<alias>.md`. Fill the template in
`assets/org-audit-template.md` with the data gathered per
`references/data-sources.md`. US English throughout.

## File name

- `org_<alias>.md`, alias lowercased (e.g. `org_acme01.md`).
- No alias → derive from username: replace `@` and `.` with `_`
  (e.g. `org_admin_acme_demo.md`).
- If the file already exists, confirm with the user before overwriting.

## Location

- Inside a tracked project → `PROJECTS/{project}/org_<alias>.md`.
- Otherwise → current working directory.

## Section order

1. **Header** — org name, alias, **Audited by** (username), date generated,
   Org ID, instance, edition, API version.
2. **Instance & company info** — org type/edition, instance, sandbox flag,
   **trial expiration date** (or "N/A — not a trial org"), org default locale,
   language, currency, fiscal year start.
3. **Connected user locale** — username, display language, locale, time zone,
   email encoding, profile. Note when it differs from the org default.
4. **Custom objects** — table: Label · API Name · Records · Purpose. Purpose is
   description-first; inferred purposes carry an `(inferred)` tag.
5. **Installed packages** — table: Package · Namespace · Version. Caveat that
   unmanaged/unpackaged metadata is not listed.
6. **Installed BRIX** — every QBrix from `xDO_Base_QBrix_Register__mdt` (name,
   version, repo), optionally enriched with `qx qlabs brix-info`. Not derived
   from packages. Plus the `brix-advisor` hand-off pointer. Do not analyze
   versions here.
7. **Licenses available** — table: License · Total · Used · Remaining · Status,
   for both User Licenses and Permission Set Licenses.
8. **Audit notes** — any skipped sections, uncounted objects, or queries that
   errored, so the reader knows what is incomplete.

## Rules

- The **date generated** must be the real current date (the agent knows it from
  context). Do not invent or hardcode a date.
- Never present an inferred object purpose as authored — the `(inferred)` tag is
  mandatory.
- Trial expiry: null → "N/A — not a trial org"; sandbox → state it is a sandbox.
- Record counts: unknown/skipped → "not counted".
- Unlimited licenses (`TotalLicenses = -1`) → "Unlimited".
- Keep purposes to one line. Move nothing sensitive (no credentials, no security
  tokens) into the report.
