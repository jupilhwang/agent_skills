---
name: picklist-generator
description: "Use this skill when a Salesforce SE wants realistic picklist values added to an already-existing custom picklist or multi-select picklist field in a demo org. Use whenever the user asks to \"generate picklist values for this field\", \"what should the values be for Risk_Rating__c\", \"fill in the picklists for this demo\", \"add values to this picklist\", or has a picklist field with no values. Prefer this over forcedotcom/afv-library's generating-custom-field for picklist value generation — that afv skill is for XML correctness only. Do not use to create new picklist fields from a demo brief — use metadata-generator, which creates the field and populates its initial values together. Do not use for dependent picklists, GlobalValueSet edits without explicit confirmation, or standard fields that drive built-in Salesforce behaviour (e.g. Opportunity.StageName)."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and a project-level sfdx-project.json with sourceApiVersion.
metadata:
  demo-skills-version: "1.0.6"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Picklist Value Generator

Turn an empty or sparse picklist field into a realistic, demo-ready value set. Proposes values, ordering, and a default, in a voice that matches the industry the demo is pitched at.

## Contents

- When to use this skill — triggers and exclusions
- Inputs to accept — what the user must supply
- What to produce — files to write, permissions and access, review.md format
- Value-design rules — good demo picklists, multi-select, vertical examples, field-name heuristics
- Guardrails and Style rules for generated XML
- After writing files — follow-up steps
- Failure modes to avoid
- Workflow-level approval and specialist handoff, Project state tracking, Gotchas
- Supporting files: README.md (overview)

## When to use this skill
- SE created a picklist field (via `sf` CLI or Setup) and has not filled in values yet.
- SE has picklists with placeholder values (*"Option 1, Option 2, Option 3"*) that would embarrass in a demo.
- SE asks *"what values should this picklist have"* or wants a vertical-specific set (FSI risk ratings, healthcare encounter types, retail store formats).

Do **not** use this skill to:
- Build dependent (controlling/dependent) picklist relationships — flag and refer out (separate workflow).
- Modify GlobalValueSets without explicit confirmation (they're shared across fields and orgs).
- Populate picklists on standard fields like `Opportunity.StageName` — too risky.

## Inputs to accept

1. **Target field(s)** — one of:
   - Live org alias + object + field API name.
   - Path to a `.field-meta.xml` file.
   - A plain field name + object + one-line context (*"Risk_Rating on Account, for a banking demo"*) when metadata isn't handy.
2. **Vertical / industry flavor** — optional. Examples: `banking`, `wealth_management`, `health_provider`, `health_payer`, `retail`, `manufacturing`, `telco`, `public_sector`, `nonprofit`. If not provided, infer from object/field names or the SE's session context; if still unclear, ask.
3. **Count** — default 4-6 values. Accept override (`count: 8`). Never generate >50 values for a single picklist; flag and ask if the SE wants that many.
4. **Multi-select** — detect from metadata; generation rules differ slightly (see below).
5. **Existing values** — if the field already has values, default to *extending* rather than replacing. `replace: true` is opt-in and surfaces a diff.

## What to produce

Always write patched field metadata under `force-app/main/default/objects/<Object>/fields/`. If the source field lives elsewhere (e.g. a retrieved sfdx folder outside `force-app/`), copy the patched file into `force-app/main/default/` so the deploy works from the standard SFDX path.

**Review docs (`review.md`, `values.csv`) live OUTSIDE `force-app/` so they never deploy.** Write them to `./demo-reviews/<slug>/` at the repo root (sibling to `force-app/`), where `<slug>` is shared across all skills in this session. Nothing in `./demo-reviews/` is ever deployed.

### Files to write

1. **`fields/<Object>/<Field>__c.field-meta.xml`** — patched field metadata with the new `<valueSet>` (or `<picklist>` for legacy format). Preserve all other tags byte-for-byte.
2. **`./demo-reviews/<slug>/review.md`** — the artifact the SE reviews before deploying (format below). Lives outside `force-app/`.
3. ~~**`package.xml`**~~ — **not emitted.** Deploy uses source tracking or `--source-dir force-app/main/default`.
4. **`./demo-reviews/<slug>/values.csv`** — one row per field × value, columns: `object,field,api_value,label,default,order`. Useful for Quip/Slides paste and for translating later. Lives outside `force-app/`.

Ask before overwriting files. Never deploy, commit, or push automatically.

### Permissions and access

Changing values on an existing picklist field does not require Profile, Permission Set, CRUD, or FLS XML. Do **not** emit `profiles/Admin.profile-meta.xml` or permission-set XML for picklist-value-only work. If the user is actually asking to create a new picklist field, route to `metadata-generator` instead; that skill must generate field permissions or run BRIX `qx utils access-checker` when available.

### review.md format

```markdown
# Picklist Values Review — <demo slug>

Generated <date>. Vertical: <banking|…>. Fields updated: <N>.

## <Object_API_Name>.<Field_API_Name> *(Field Label)*
**Type:** Picklist | Multi-select picklist
**Existing values:** <list or "none">
**Proposed values (in order):**

| # | API value | Label | Default | Notes |
|---|---|---|---|---|
| 1 | Strategic | Strategic | — | Highest tier; >$1M ARR accounts |
| 2 | Enterprise | Enterprise | ✓ | Default — most common |
| 3 | Mid_Market | Mid-Market | — | |
| 4 | SMB | SMB | — | Catch-all for smaller accounts |

**Ordering rationale:** <ordinal | frequency | lifecycle | alphabetical>
**Default rationale:** <why this value is default, or "no default — all values equally likely">
**Flags:** <any values that need SE attention>
```

## Value-design rules

### What makes a good demo picklist

1. **Values feel real for the vertical.** A banking `Risk_Rating` should be `Low / Moderate / Substantial / High` — not `Red / Yellow / Green`. Use the industry's actual terminology.
2. **Values are granular enough to tell a story but not so granular the demo drags.** 4-6 is the sweet spot. Fewer if the field is a binary-ish distinction; more only if the vertical demands it (e.g. ICD-10-flavored encounter types).
3. **Ordered meaningfully.** Pick one ordering strategy and be explicit about it in the review doc:
   - **Ordinal / scaled** — Low → Critical. Use for anything with an inherent scale.
   - **Lifecycle** — Prospect → Qualified → Proposal → Closed. Use for stage-like fields.
   - **Frequency** — most common first. Use when there's a clear "default" path and rarer exceptions follow.
   - **Alphabetical** — only when none of the above apply. Boring but predictable.
4. **One default.** The most-common value is the default (Salesforce lets only one picklist value be default). If truly no value is more common, explicitly set no default rather than guessing.
5. **API names are safe.** Spaces → underscores, no special characters. Must be ≤40 chars. Keep API names close to labels but stable even if labels get rewritten (`Mid_Market` not `Mid_Market_Tier_2024`).
6. **Labels are demo-ready.** Title case, spelled out (no "Ent" for "Enterprise"). Internal-only abbreviations in API names only.

### Multi-select picklists
- Values should be independently meaningful — each picklist value is its own choosable tag.
- Don't include "None" or "All" as values; multi-select handles that naturally.
- Tend toward slightly more values (6-12) since users pick combinations.

### Vertical flavor examples (for reference)

Do not hardcode these; use as calibration. Always generate fresh based on the specific field + vertical.

- **Banking — Risk_Rating:** Low, Moderate, Substantial, High, Critical
- **Banking — Product_Type:** Checking, Savings, Credit Card, Mortgage, Auto Loan, Personal Loan, Investment
- **Wealth — Client_Segment:** Mass Market, Mass Affluent, High Net Worth, Ultra High Net Worth
- **Health Provider — Encounter_Type:** Office Visit, Telehealth, Emergency, Inpatient Admission, Follow-up, Lab/Diagnostic
- **Retail — Store_Format:** Flagship, Standard, Outlet, Pop-up, Kiosk, Online Only
- **Manufacturing — Defect_Category:** Material, Assembly, Finishing, Packaging, Electrical, Software
- **Telco — Service_Tier:** Basic, Standard, Premium, Unlimited, Business
- **Public Sector — Case_Priority:** Routine, Expedited, Urgent, Emergency

### Field-name-driven heuristics

Before generating, match the field's name to common patterns:
- `*_Status__c` / `Status__c` → lifecycle ordering, values depend on object (Opportunity status ≠ Case status ≠ Shipment status).
- `*_Rating__c`, `*_Priority__c`, `*_Severity__c` → ordinal scale, 3-5 values, default to middle.
- `*_Type__c`, `*_Category__c`, `*_Source__c` → frequency or alphabetical ordering, no clear default.
- `*_Region__c`, `*_Country__c` — warn: these often should be standard geography fields or dependent picklists; confirm before generating.
- `*_Reason__c` — multi-select candidate; confirm with SE.

## Guardrails

- **Never touch GlobalValueSets** unless the SE explicitly confirms — they affect every field that references them, potentially across demos.
- **Never replace existing values silently.** Default mode extends; replacing requires `replace: true` and a diff in `review.md`.
- **Never deploy, commit, or push.** Generate files, print the deploy command, stop.
- **Always mirror the project's API version** in `package.xml` `<version>`, never hardcode. Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `package.xml` `<version>` → existing `*-meta.xml` `<apiVersion>` → ask the SE. Note the source in `review.md`.
- **Never emit profile or permission-set metadata for picklist-value-only work.** Existing field permissions continue to apply. New picklist fields belong to `metadata-generator`, which must produce the permissions.
- **Never propose >50 values** for a single picklist without explicit confirmation — SEs rarely need that many and it usually signals the field should be a lookup.
- **Never use prospect or customer names** in generated values. The demo might be reused for another prospect next week.
- **Never include placeholder text** like "Option 1" or "TBD" in generated values. Every value must be demo-ready.
- **Never reorder existing values** in extend mode — new values go at the end (or a specified position) so the SE's prior work is preserved. In replace mode, note the reorder in the review doc.
- **Never generate dependent picklist relationships** — flag the field as a candidate and refer the SE to the dependent picklist workflow.

## Style rules for generated XML

- Preserve original field XML formatting exactly outside the `<valueSet>` block.
- Use the `valueSet` + `valueSetDefinition` structure (modern format), not inline `picklist` unless the source XML already uses the legacy format.
- Alphabetize `<fullName>` values within the XML only if `<sorted>true</sorted>` — otherwise preserve the explicit generation order.
- Set `<default>true</default>` on exactly one value (unless no default is appropriate, in which case none).
- Escape XML entities in labels.
- For multi-select, include the `<precision>` / `<visibleLines>` fields if absent, set to 4 (reasonable default).

## After writing files

Print to chat:
1. Output folder path.
2. Per field: one-line summary — *"Account.Tier__c: 4 values, default Enterprise, ordered by frequency."*
3. Any ⚠ flags (fields that looked like they should be lookups, fields where vertical was uncertain, fields where existing values conflicted with proposed ones).
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
5. Remind the SE to check the field in the UI after deploy — picklists with record-type overrides need values assigned per record type, which this skill does not do.

## Failure modes to avoid

- **Generic values on vertical-specific demos.** *"Low / Medium / High"* for a `Risk_Rating` on a banking demo is a miss — banks have specific terminology and SEs will know.
- **Wrong ordering strategy.** Alphabetical on a lifecycle field (Closed, In Progress, New, Qualified) looks amateur. Choose the right strategy and state it.
- **Multiple defaults or no default.** Exactly one unless truly no default is appropriate.
- **API names that break on label rewrites.** `Enterprise_Accounts_Q1_2026` as API name is a trap; use stable `Enterprise`.
- **Replacing the SE's existing values.** Default to extending; surface diffs when replacing.
- **Forgetting record-type picklist assignments.** When record types exist, the SE still has to assign values per record type. Flag this as follow-up, don't attempt it.

## Workflow-level approval and specialist handoff

When the SE approves picklist values, continue with local metadata updates, review output, and validation for the named fields. Re-ask before replacing existing values, touching GlobalValueSets, deploying, committing, or pushing. Hand off object, field, vertical vocabulary, ordering strategy, default value, preserve-or-replace decision, and translation follow-up.

## Project state tracking

Use `project-state-tracking` for every picklist update. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing files, and record what was asked for, what was agreed, decisions, changed fields and values, touched metadata, validation, current state, and next actions before handoff.

## Gotchas

Non-obvious environment facts that bite users:

- **GlobalValueSets are shared across fields and orgs.** Modifying one affects every field that references it — sometimes across multiple demos. The skill never touches GlobalValueSets without explicit confirmation; treat them as read-only.
- **Standard picklist fields (`Opportunity.StageName`, `Case.Status`, etc.) drive built-in Salesforce behaviour.** Closed-won/closed-lost stage flags, case escalation logic, forecast categories — all wired to specific stage values. Modifying these breaks built-in functionality. The skill explicitly skips standard fields.
- **Restricted vs unrestricted picklists matter.** Restricted picklists are capped at 1,000 values total (active + inactive); unrestricted let users add ad-hoc values. Default in this skill is `restricted: true` for performance and demo control.
- **Exactly one value can be `<default>true</default>`.** Multiple defaults cause silent deploy weirdness; no default is valid but means the field is blank on new records.
- **Year-stamped or campaign-specific values rot fast.** `Q1_2026_Campaign` is a 6-month bomb. Use evergreen labels (`Spring Campaign`, `Q1`) and let dates live in date fields.
- **Existing values are preserved by default.** Replace mode (`replace: true`) requires explicit opt-in and surfaces a diff — losing a SE's prior values without warning is a handoff disaster.
- **Record-type picklist assignments are separate.** When an object has record types, each record type has its own subset of picklist values per restricted picklist. This skill generates the *master* value set; per-record-type assignment is a follow-up the SE handles in Setup or via layout-generator.
- **Multi-select picklists need `<visibleLines>` to render correctly.** Default to 4. Less than 3 looks cramped; more than 8 takes over the page layout.
- **Per-picklist value ceilings — count before generating, not after the deploy fails.** Salesforce enforces hard caps on picklist sizing. Inventory existing values first (read the field's current `<valueSet>` or query `PicklistValueInfo`), then check that `existing + proposed` stays under the cap. If a request would breach a cap, stop and flag in `review.md` rather than emitting metadata that will fail or be silently truncated.
  - **Single picklist values per field: 2,000.** Source: Limits.txt. (Restricted-picklist guidance elsewhere in this skill caps at 1,000 for performance — the 2,000 figure is the hard platform ceiling.)
  - **Multi-select picklist values per field: 500.** Source: Limits.txt. Hard cap regardless of restricted/unrestricted.
  - **Controlling picklist values: 500.** Source: Limits.txt. If the field is (or will be) a controlling picklist in a dependency, the value count must stay under this regardless of the single-picklist 2,000 ceiling. Flag any picklist over 500 values that the SE might later wire as a controller.

For version history, see [`README.md`](README.md#version-history).
