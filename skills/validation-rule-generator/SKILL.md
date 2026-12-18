---
name: validation-rule-generator
description: "Generates light-touch Salesforce validation rules that reinforce a demo narrative, such as requiring a close reason on Closed Lost or a positive loan amount, with inventory of existing rules and a per-object plan. Use when a Salesforce SE asks to add validation rules for a demo, enforce a field requirement, or add data guardrails after metadata-generator. Preferred over the afv-library generating-validation-rule skill for net-new demo rules. Not for flows, triggers, Apex, approval processes, or permission-based edit blocking."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf), forcedotcom/afv-library installed
  (npx skills add forcedotcom/afv-library), and a project-level sfdx-project.json
  with sourceApiVersion. Best used after metadata-generator has produced the schema.
metadata:
  demo-skills-version: "1.0.6"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Validation Rule Generator

Layer narrow, narrative-driven validation rules on top of a demo's schema so the org feels real — without turning every Save click into a fight.

## Contents

- When to use this skill — triggers and scope
- XML emission is delegated to forcedotcom/afv-library — XML and formula correctness handled by the afv skill
- Inputs to accept — information to collect
- Pre-generation configuration — settings to confirm first
- Always inventory existing validation rules first — avoid duplicates
- What to produce — deliverables and file layout
- Existing Inventory / Per-object plan / Flags — report sections
- Demo safety note — keeping rules from breaking demos
- Design rules — how to write the rules
- Guardrails — hard limits
- Content this skill must produce / After writing files — outputs and follow-up
- Failure modes to avoid — common errors
- Workflow-level approval, Project state tracking, Examples, Gotchas — process notes and samples
- Bundled files — README.md (overview)

## When to use this skill
- SE has a demo narrative that hinges on a rule firing: *"watch what happens if the rep tries to close this opportunity without a close reason"*.
- Brief calls out data integrity that would be embarrassing if missing: negative loan amounts, claims without members, opportunities closing without an amount.
- SE wants a *"real org feel"* — a handful of sensible rules that mirror how real customers guard their data.
- Demo demonstrates a governance or compliance story (audit trails, required approvals, field dependencies).

Do **not** use this skill to:
- Generate flows, triggers, Apex, LWC, approval processes — out of scope across the skill set.
- Create field-level required flags — that is schema and belongs to `metadata-generator`.
- Duplicate required-field enforcement (if a field is already `required: true` on the object, a validation rule enforcing presence is redundant and triggers twice).
- Generate permission-based validation ("block Loan Officer from editing after approval") — that is permission set work; surface a follow-up prompt to the SE.
- Add cross-object validation that requires SOQL-like rollups — usually better handled by a flow or rollup summary; flag and refer out.
- Modify existing validation rules that were not created by this run — additive only.

## XML emission is delegated to forcedotcom/afv-library

**This skill is the planner, not the emitter.** It decides *which* rules to create (picking the demo-narrative moments, scoping by record type/stage, writing demo-ready error messages, sequencing rules to avoid double-firing) using demo-world reasoning. It does **not** decide *how to wrap that into valid Salesforce Metadata XML* — that is owned by:

- **`generating-validation-rule`** — authoritative for `.validationRule-meta.xml` content. Owns required elements (`<fullName>`, `<active>`, `<errorConditionFormula>`, `<errorMessage>`), API name format rules (≤40 chars, must start with letter, no consecutive underscores, cannot end with underscore), file extension `.validationRule-meta.xml`, CDATA wrapping when the formula contains XML special characters, and function-specific formula rules (`ISPICKVAL` vs `=` on picklists, `TEXT()` only on non-Text fields, `CASE()` parameter-count parity, `DATEVALUE`/`DAY`/`MONTH` on Date vs DateTime, `ISCHANGED` for change detection, "update" vs "update to also" formula-modification semantics).

**Contract.** This skill produces the *content*: rule names, active flag (per `active_by_default`), description text (≤255 chars — Salesforce caps it and fails the deploy if exceeded), formula logic (the *what* — what condition blocks the save), error message text (≤255 chars, demo-ready, action-explaining), error display field (when the rule pins to one field). The afv skill enforces the *XML shape and formula correctness*. When emitting any `.validationRule-meta.xml`, follow the rules in `generating-validation-rule` — those rules supersede any XML examples that may appear elsewhere in this file. Do not improvise XML.

If a conflict arises (e.g. afv forbids a tag this skill historically emitted), afv wins and this skill should be updated.

## Inputs to accept

1. **Schema source** — required. One of:
   - Live org alias — use `sf sobject describe` and `sf project retrieve start -m CustomObject,ValidationRule` to inventory fields and existing rules.
   - Retrieved sfdx metadata folder.
   - A `metadata-generator` / `layout-generator` / `list-view-generator` output from this session.
   - A pasted schema summary already produced in this session.
   If no source is provided, ask once: *"Which org or metadata folder should I add validation rules to?"* Do not proceed without a source.
2. **Rule narrative / axis** — required. One or more of:
   - **Free-text rules**: *"Opportunities can't move to Closed Won without a close reason and an amount > 0"*, *"Loan Amount must be positive"*. Parse into field-level formulas.
   - **Narrative themes** — `data_integrity`, `compliance`, `stage_gates`, `dependent_fields`. The skill infers 2-4 rules per theme per object.
   - **Record-type-scoped rules** — e.g. *"Commercial loans must have a DSCR field populated"* only for the `Commercial_Loan` record type.
   If the SE names a rule that requires a field that doesn't exist, flag and refer to `metadata-generator`. Do not guess fields.
3. **Target objects** — required list, or the full set of custom objects from the schema source. Ask before generating rules for every object — scope down.
4. **Vertical / industry** — optional, inherit from earlier skills. Used to calibrate realistic rule narratives per vertical.
5. **Scope hints** — optional:
   - `max_rules_per_object` (default 3) — demos break under heavy validation. 3 is a sweet spot.
   - `active_by_default: true` (default) — rules deploy active. Set to `false` to emit inactive rules the SE toggles on mid-demo.
   - `severity: soft | hard` (default `soft`) — soft rules use warning-style messages ("Please add a close reason"), hard rules use strict ones ("Close reason is required and must be one of: ..."). Default soft for demos.

## Pre-generation configuration

Before generating anything, ask the SE one question. Do not generate metadata until it is answered. Skip if already answered earlier in this session.

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Once answered, lock the value for the session. Note it in `review.md`.

**Output path:** Always write generated rules under `force-app/main/default/objects/<Object>/validationRules/`. Do **not** generate a standalone `package.xml`. Deploy via source tracking or `sf project deploy start --source-dir force-app/main/default`.

## Always inventory existing validation rules first

Before emitting anything, list every `ValidationRule` on the target objects. Duplicate or overlapping rules cause the dreaded double-error popup ("Please provide a close reason" twice, from two rules).

**Inventory steps:**

1. **List existing rules** per target object: `<fullName>`, active/inactive, `<errorConditionFormula>`, error message, error location (field vs top of page).
2. **Map proposed rules to existing rules.** If the SE wants *"close reason required on closed opps"* and a rule `Close_Reason_Required` already exists — reuse, do not duplicate.
3. **Classify each proposed rule** as:
   - **Reuse as-is** — existing rule already enforces this. Do nothing.
   - **Reuse with concern** — existing rule enforces *part* of what the SE wants but diverges. Flag for SE decision; do not modify existing.
   - **Net new** — nothing comparable exists.
   - **Conflict** — proposed rule would double-fire against an existing rule. Flag; do not emit.

Surface the inventory in `review.md` so the SE can confirm before deploy.

## What to produce

Always write files directly under `force-app/main/default/`.

**Review docs (`review.md`, `rule-matrix.md`) live OUTSIDE `force-app/` so they never deploy.** Write them to `./demo-reviews/<slug>/` at the repo root (sibling to `force-app/`), where `<slug>` is shared across all skills in this session. Nothing in `./demo-reviews/` is ever deployed.

Output is Salesforce metadata XML (sfdx source format) only.

### Files to write

1. **`objects/<Object>/validationRules/<Rule>.validationRule-meta.xml`** — one per new rule. Include `<fullName>`, `<active>`, `<description>`, `<errorConditionFormula>`, `<errorMessage>`, `<errorDisplayField>` (when the error should pin to a specific field, otherwise omit).
2. ~~**`package.xml`**~~ — **not emitted.** Deploy uses source tracking or `--source-dir force-app/main/default`.
3. **`./demo-reviews/<slug>/review.md`** — the artifact the SE reviews before deploying (format below). Lives outside `force-app/`.
4. **`./demo-reviews/<slug>/rule-matrix.md`** — compact grid: object → rule name → trigger condition → error message → active/inactive, so the SE can eyeball coverage and spot rules that might blindside them mid-demo. Lives outside `force-app/`.

Ask before overwriting existing files. Never deploy, commit, or push.

### Permissions and access

ValidationRule metadata does not require Profile, Permission Set, CRUD, or FLS XML. Do **not** emit `profiles/Admin.profile-meta.xml` or permission-set XML for validation-rule-only work. If a requested rule depends on a new field, object, record type, or layout, stop and have the owning schema/layout skill create that metadata first; that skill must also generate the matching access artifact or run BRIX `qx utils access-checker`.

### review.md format

```markdown
# Validation Rule Review — <demo slug>

Generated <date>. Axis: <free-text | data_integrity | compliance | stage_gates>. Objects touched: <N>. Rules proposed: <R> (<N> new, <E> reused, <S> skipped due to conflict).

## Existing Inventory

Inventoried from: <source>.

### Reuse map
| Object | Existing rule | Active | Enforces | Decision |
|---|---|---|---|---|
| Opportunity | Amount_Required_At_Close | Yes | Amount > 0 when StageName = Closed Won | Reuse — covers "amount at close" narrative |
| Loan_Application__c | *(none)* | — | — | Net new rules only |

## Per-object plan

### Opportunity

| # | API name | Active | Triggers when | Error message | Error location | Demo moment |
|---|---|---|---|---|---|---|
| 1 | Close_Reason_Required | Yes | StageName IN ('Closed Won','Closed Lost') AND ISBLANK(Close_Reason__c) | "Please provide a close reason before closing this opportunity." | Close_Reason__c | Rep tries to close without reason — rule blocks, SE shows the governance story |

### Loan_Application__c

| # | API name | Active | Triggers when | Error message | Error location | Demo moment |
|---|---|---|---|---|---|---|
| 1 | Loan_Amount_Positive | Yes | Loan_Amount__c <= 0 | "Loan Amount must be greater than zero." | Loan_Amount__c | Data integrity — would embarrass the SE if a $0 loan existed in the demo |
| 2 | DSCR_Required_For_Commercial | Yes | RecordType.DeveloperName = 'Commercial_Loan' AND ISBLANK(DSCR__c) | "DSCR is required for commercial loans. Enter the debt service coverage ratio." | DSCR__c | Commercial underwriter narrative — DSCR is the hero metric |

## Flags
- ⚠ `Close_Reason__c` is referenced but does not exist on Opportunity. Add the field first (the SE can ask metadata-generator to extend the schema) before deploying this rule.
- ⚠ Considered a "no editing after approval" rule but flagged out — that's permission set work, not validation. Surface as a follow-up prompt to the SE.
- ⚠ Rule `Amount_Required_At_Close` already exists and enforces amount at close. The proposed `Opp_Amount_Positive` rule would overlap — skipped, left to SE.

## Demo safety note
All rules fire on SAVE. Before the demo, test the happy path: create a record with valid data and save. If any rule blocks the happy path, the demo will stall. Test with `sf data create record` or the UI logged in as each demo persona.
```

## Design rules

### What makes a good demo validation rule

1. **Fires at a narrative moment, not on every save.** *"Must have close reason on closed-won"* is demo gold — it blocks at a specific step the SE walks through. *"Name must not be blank"* fires constantly and adds nothing.
2. **Error message explains what to do, not just what is wrong.** *"Close reason is required"* is fine; *"Please choose a close reason — typically 'Competitor Won' or 'Budget Cut' — before moving to Closed Won"* is demo-ready. Messages must be ≤255 chars.
3. **Pins to the right field via `<errorDisplayField>`.** Inline errors are clearer than top-of-page errors. Omit `<errorDisplayField>` only when the rule spans multiple fields.
4. **Scoped to the record type / stage / scenario it matters for.** A rule that always fires on Opportunity regardless of stage fires 12 times during a demo. Scope with `StageName = 'X'` or `RecordType.DeveloperName = 'Y'` clauses.
5. **Formula is readable.** Prefer explicit field checks over nested IFs. A formula that needs a doc block to explain is probably doing too much.
6. **No dependency on external state** (SOQL results, other objects, running user) beyond what formula fields natively support. Cross-object rollups → refer to a flow/rollup summary.

### Formula patterns to use

- **Presence required when condition:** `AND(CONDITION, ISBLANK(Field__c))`
- **Required at a specific stage:** `AND(ISPICKVAL(StageName, 'Closed Won'), ISBLANK(Close_Reason__c))`
- **Required for a record type:** `AND(RecordType.DeveloperName = 'Commercial_Loan', ISBLANK(DSCR__c))`
- **Numeric range:** `Loan_Amount__c <= 0` or `AND(Discount__c > 0, Discount__c > 50)`
- **Date sanity:** `Close_Date__c < Open_Date__c` or `Close_Date__c > TODAY() + 365`
- **Dependent fields:** `AND(Has_Guarantor__c = TRUE, ISBLANK(Guarantor_Name__c))`
- **Picklist equality:** `ISPICKVAL(Status__c, 'Funded')` — never `Status__c = 'Funded'`. (afv's `generating-validation-rule` enforces this and the rest of the function-specific rules — `TEXT()` only on non-Text, `CASE()` parameter parity, `DATEVALUE`/`DAY`/`MONTH` on the right type, `ISCHANGED` for change detection. Don't restate them here; they live in afv.)
- **Multi-select picklist inclusion:** `INCLUDES(Preferences__c, 'Email')`.

### Formula anti-patterns (do not emit)

- **Formulas on fields that may not exist yet** — always cross-check every field reference against the schema source. Flag if missing.
- **Overly complex boolean chains** (>4 `AND`/`OR` levels) — hard to debug mid-demo. Break into multiple rules.
- **Rules that block the happy path** — if the valid demo flow would trip this rule, it's wrong. Test mentally before emitting.
- **Rules without record-type or stage scoping on objects that have many record types** — the rule fires for everyone.
- **Using `PRIORVALUE()` to block edits** — that's audit/governance territory and usually better as a permission set + record type combo. Flag instead.
- **Time-of-day comparisons** (`NOW()` arithmetic) — flaky across time zones and demo reruns.
- **Hardcoded user/role IDs** (`$User.Id = '005...'`) — break on persona swap. Use `$Profile.Name` or `$UserRole.Name` if role-scoped logic is needed.

### Vertical calibration (reference, not template)

- **Banking — Loan:** positive loan amount, interest rate in reasonable range, DSCR required on commercial, close date after application date.
- **Wealth — Household/Goal:** target amount > 0, target date in the future, assigned advisor required.
- **Health Provider — Encounter:** service date not in future (past encounters only), provider required, encounter type vs facility consistency.
- **Health Payer — Claim:** service date before received date, claim amount > 0, authorization required for inpatient.
- **Retail — Order:** order total ≥ sum of line items, fulfillment date after order date.
- **Insurance — Policy:** effective date < expiration date, premium > 0, insured required.
- **Public Sector — Case:** priority required on intake, assigned-to required before moving out of New.
- **Generic Opportunity patterns:** close reason on closed lost, amount > 0 on closed won, close date >= today.

Calibrate to the vertical but always regenerate from the specific object and fields available. Do not hardcode these.

## Guardrails

- **Never deploy, commit, or push.** Generate files, print the deploy command, stop.
- **Always mirror the project's API version** in any `<apiVersion>` tag inside individual `*-meta.xml` files, never hardcode. Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `package.xml` `<version>` (project root) → existing `*-meta.xml` `<apiVersion>` → ask the SE. Note the source in `review.md`. The skill itself does not emit `package.xml` — the project's existing one (if any) is left untouched.
- **Never emit profile or permission-set metadata for validation-rule-only work.** Validation rules run according to object/field access already in the org; permissions belong to the schema/layout skills that create access-controlled metadata.
- **Never emit a rule referencing a field that does not exist** on the object in the schema source. Cross-check every field. Flag and refer to `metadata-generator` when missing.
- **Never modify existing validation rules** that were not created by this run. Additive only.
- **Never emit a rule that duplicates or overlaps an existing active rule.** Inventory first; flag and skip on conflict.
- **Never exceed `max_rules_per_object`** (default 3) without confirmation. Demos drown in validation.
- **Never emit rules that block the demo's happy path.** If the valid flow would trip the rule, the rule is wrong — redesign or flag.
- **Never use `PRIORVALUE()` to enforce edit-blocking** — refer to permission sets.
- **Never reference fields from other objects** unless via cross-object formula syntax (`Account.Industry`) and the parent relationship is a real lookup/MDR on this object.
- **Never hardcode user IDs, role IDs, or specific dates** in formulas.
- **Never emit a rule without a populated `<description>`. The `<description>` is also capped at 255 chars** — Salesforce rejects ValidationRule `<description>` values over 255 with a deploy error. The `description` is what the next SE reads to understand *why* this rule exists; keep it ≤255 chars and informative. (afv enforces XML correctness — picklist `ISPICKVAL` vs `=`, errorMessage 255-char cap, function-specific gotchas. This skill enforces the *content* — description text, demo-narrative scoping, error-message quality.)
- **Never emit a rule that requires SOQL-like cross-object aggregation** (count children, sum related) — refer to flows / rollup summaries.
- **Never emit time-based rules using `NOW()` without understanding timezone implications.** Prefer `TODAY()` for date-only logic.

## Content this skill must produce

### Salesforce metadata XML (delegation)
- **XML shape and required/forbidden elements are owned by `generating-validation-rule`** in forcedotcom/afv-library. This skill supplies the *content*; that skill enforces the *wrapping and formula correctness*. See "XML emission is delegated to forcedotcom/afv-library" near the top of this file.
- **Content this skill must produce for every emitted rule** (afv enforces the XML shape; this skill must never leave these blank or unconsidered):
  - **Rule name** (PascalCase with underscores, descriptive — `Close_Reason_Required_At_Close_Won`, not `VR1`). afv enforces the format constraints (≤40 chars, must start with letter, no consecutive underscores, cannot end with underscore).
  - **Active flag** — default `true`; flip to `false` only when `active_by_default: false` was explicitly passed.
  - **Description** — one sentence answering *what this rule enforces and why* in demo-narrative terms ("Enforces deal-review discipline in the demo governance story"). **≤255 chars (hard cap — deploy fails if exceeded).** Never leave blank.
  - **errorConditionFormula** — the *what* that blocks the save. Use the formula patterns above. afv handles CDATA wrapping when special characters are present, plus all the function-specific gotchas (`ISPICKVAL` vs `=`, `TEXT()` vs Text fields, `CASE()` parameter parity, `DATEVALUE`/`DAY`/`MONTH` type rules, `ISCHANGED`).
  - **errorMessage** — ≤255 chars, demo-ready, action-explaining. Never just *"Invalid data"*.
  - **errorDisplayField** — name the specific field when the error should inline-pin; omit when the rule spans multiple fields.
- **Active state** — default `true`. Flip to `false` only when `active_by_default: false` was explicitly passed.
- Never emit an `errorMessage` over 255 chars (afv truncates), an empty `description`, or a rule referencing a field that doesn't exist on the schema source.

## After writing files

Print to chat:
1. Absolute path of the output folder.
2. Per object: one-line summary — *"Opportunity — 1 rule (Close_Reason_Required), active on deploy."*
3. The **happy-path safety checklist** — the 2-3 things the SE must verify before the demo: *"Before deploying, test that a Closed Won oppty WITH a close reason saves cleanly. Test that a Commercial loan WITH DSCR populated saves cleanly."*
4. Any ⚠ flags (missing fields, rule conflicts, overlap with existing rules, axis ambiguity).
5. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
6. Suggest next steps as **user prompts, not skill names** — frame each as something the SE can ask for. Never expose internal skill names in chat output. Surface only when conditions warrant:
   - **Only if a ⚠ flag surfaced a missing field the rule needs:**
     > *"Rule `<Name>` references `<Field>` which doesn't exist on `<Object>`. Want me to add the field to the schema first?"*
   - **Only if the SE asked for edit-blocking rules that should instead be permission-set-based:**
     > *"The 'block editing after approval' rule is better as permission-set work than validation. Want me to flag this for permission setup?"*
   - **If rules scope by record type or stage (so the SE will want filtered views aligned to the rule's scope):**
     > *"Want list views aligned to these rules' scoping (e.g. 'Commercial Loans Missing DSCR', 'Closed Won Without Reason')? Tell me which views to build."*
7. Strong reminder: **test the happy path before the demo.** A validation rule that fires on every save is worse than no rule at all — it stalls the story.

## Failure modes to avoid

- **Rules that block the happy path.** The single worst demo failure — SE clicks save, rule fires, demo stalls. Always mentally walk the happy path before emitting.
- **Double-firing rules.** Two rules triggering on the same save produce stacked errors. Always inventory existing rules first.
- **Generic error messages.** *"Invalid data"* tells the user nothing. Always explain what to do, not just what went wrong.
- **Rules without scoping.** A rule on Opportunity with no stage or record-type condition fires on every Oppty save, even drafts. Always scope to the moment the rule matters.
- **Picklist `=` comparisons.** `StageName = 'Closed Won'` compiles but evaluates wrong. Always `ISPICKVAL(StageName, 'Closed Won')`.
- **Fields that don't exist.** Emitting a rule referencing `Close_Reason__c` when the field hasn't been created makes the deploy fail and makes the SE debug in Setup. Always cross-check.
- **Required-field redundancy.** If the field is already `required: true`, don't emit a rule enforcing presence — it fires twice.
- **Overly clever formulas.** A formula with 6 nested IFs is impossible to debug mid-demo. Prefer 2 simple rules over 1 complex rule.
- **Using `PRIORVALUE()` for edit blocking.** Wrong tool — that's permission set territory.
- **Too many rules.** More than 3 validation rules per object on a demo object starts to feel adversarial. Cap at `max_rules_per_object`.
- **Leaving `<description>` blank.** The next SE reading the metadata needs to understand *why* this rule exists. A blank description is a time bomb for handoff.

## Workflow-level approval and specialist handoff

When the SE approves validation-rule behavior, continue with inventory, local rule generation, formula review, and happy-path validation inside the approved object and rule scope. Re-ask before deploying, committing, pushing, or adding blocking rules outside the accepted demo path. Hand off object, trigger scenario, formula intent, severity, active-by-default decision, error message, and happy-path test records.

## Project state tracking

Use `project-state-tracking` for every validation-rule generation run. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing files, and record what was asked for, what was agreed, decisions, generated rules, touched metadata, validation, current state, and next actions before handoff.

## Examples

Concrete examples drawn from the review.md per-object plan above:

- **Opportunity — `Close_Reason_Required`** — Triggers when `AND(ISPICKVAL(StageName, 'Closed Won'), ISBLANK(Close_Reason__c))`. Error message: *"Please provide a close reason before closing this opportunity."* Error display field: `Close_Reason__c`. Demo moment: rep tries to close without a reason — rule blocks, SE shows the governance story.
- **Loan_Application__c — `Loan_Amount_Positive`** — Triggers when `Loan_Amount__c <= 0`. Error message: *"Loan Amount must be greater than zero."* Error display field: `Loan_Amount__c`. Demo moment: data integrity — would embarrass the SE if a $0 loan existed in the demo.
- **Loan_Application__c — `DSCR_Required_For_Commercial`** — Triggers when `AND(RecordType.DeveloperName = 'Commercial_Loan', ISBLANK(DSCR__c))`. Error message: *"DSCR is required for commercial loans. Enter the debt service coverage ratio."* Error display field: `DSCR__c`. Demo moment: commercial underwriter narrative — DSCR is the hero metric.

## Gotchas

Non-obvious environment facts that bite users:

- **afv-library is strongly recommended.** Before emitting any `.validationRule-meta.xml`, check whether afv-library is installed (for example, the `generating-validation-rule` skill is available in the current agent). If missing, ask the SE: *"forcedotcom/afv-library isn't installed. It owns the formula-correctness rules (`ISPICKVAL` vs `=` on picklists, `TEXT()` only on non-Text fields, `CASE()` parameter parity, `DATEVALUE`/`DAY`/`MONTH` type rules) — without it there's a higher chance of deploy errors. Want to install it first (`npx skills add forcedotcom/afv-library`) and then resume, or proceed anyway? If you proceed and hit deploy errors, just ask and I'll help debug."* Wait for the SE's choice.
- **Validation rules fire on every save, not on field edit.** A rule scoped only by `ISBLANK(Field)` fires when the user opens-and-saves an old record where that field has always been blank. Always combine with a stage / record-type / `ISCHANGED` clause.
- **Picklist `=` looks like it works in the formula editor but evaluates wrong.** `StageName = 'Closed Won'` compiles cleanly but never returns true. Always `ISPICKVAL(StageName, 'Closed Won')`. afv-library enforces this at emission.
- **`PRIORVALUE()` for edit-blocking is the wrong tool.** It compiles, deploys, and *appears* to block edits — but bypasses easily and creates audit confusion. Use permission sets (out of scope for this release) for edit-blocking; surface as a follow-up prompt.
- **`<errorMessage>` is silently truncated at 255 chars by the platform.** Even though the field appears to accept longer text in some tools, the user only ever sees the first 255. Plan messages accordingly.
- **`<description>` is also capped at 255 chars on ValidationRule** — but unlike `errorMessage`, the description **fails the deploy** when it exceeds the cap rather than silently truncating. Always count description characters before emitting; trim to ≤255.
- **Field-level `required: true` and a presence-validation rule will both fire on the same save.** Two errors stacked is the worst demo experience. Always check the schema source — if the field is already required, skip the rule.
- **Validation rules block test-data import.** `sf data import` operations trigger save events and trip rules. Coordinate active-by-default rules with data loaders — sometimes deploying with `<active>false</active>` and toggling on after data load is the right call.

For version history, see [`README.md`](README.md#version-history).
