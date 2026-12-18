---
name: layout-generator
description: "Generates Salesforce record types, page layouts, and compact layouts on a demo's custom and standard objects so the UI tells the right story per persona or variation axis. Use when a Salesforce SE asks to \"add record types for this demo\", \"build page layouts for the loan officer vs underwriter views\", \"different layouts per product line\", or \"make the compact layout show the right fields\", or wants UI polish after metadata-generator. Classic layouts only. Do not use to create objects or fields (metadata-generator), Lightning App Pages/FlexiPages (flexipage-generator), or validation rules, flows, or automation."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and a project-level sfdx-project.json with sourceApiVersion.
  Best used after metadata-generator has produced the schema. In BRIX projects, optionally
  uses qx utils access-checker when qx is installed to refresh Admin profile access in
  unpackaged/post.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.2.4"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Record Type & Layout Generator

Layer record types, page layouts, and compact layouts on top of an existing data model so the demo UI varies correctly across personas, product lines, segments, or process stages — without touching the schema itself.

## Contents

- When to use this skill — situations that call for layouts and record types
- Inputs to accept — brief, objects, personas, variation axes
- Pre-generation configuration — settings to confirm first
- Always inventory existing record types and layouts first — read what exists before writing
- What to produce — record types, layouts, compact layouts, and the review doc
- Examples, Layout & Record Type Review — sample output and review template
- Design rules, Vertical calibration — layout design conventions
- Guardrails, Style rules for generated XML — hard limits and XML conventions
- After writing files — deploy and verify steps
- Failure modes to avoid, Gotchas, Common deployment errors — pitfalls and fixes
- Workflow-level approval and specialist handoff, Project state tracking — approvals and shared state
- README.md — human-oriented overview

## When to use this skill
- SE finished `metadata-generator` and now needs layouts that put the right fields on the page for each persona.
- Brief calls out variation the schema alone cannot express: *"consumer vs commercial loans"*, *"B2B vs B2C accounts"*, *"inpatient vs outpatient encounters"*, *"new vs renewal policies"*.
- SE says the default layout is a wall of fields and the demo drags — asks to curate a page layout that highlights the narrative fields.
- SE wants compact layouts refined (the top-of-record highlight fields) so the demo screenshots look clean.

Do **not** use this skill to:
- Create or modify custom objects or custom fields — use `metadata-generator`. This skill assumes the schema exists.
- Modify existing record types or layouts that were not created by this run — additive only, never edit someone else's prior work silently.
- Generate Lightning App Pages (`FlexiPage`) — classic page layouts only. Flag Lightning Record Pages as a follow-up using `flexipage-generator`.
- Generate validation rules, flows, triggers, Apex, LWC, or any automation metadata. Out of scope.
- Create object/field CRUD/FLS or persona permission sets — surface as a follow-up prompt to the SE. This skill still generates the System Admin record-type visibility and layout-assignment access artifacts needed for its own metadata.
- Fill in picklist values, help text, or descriptions — surface as a follow-up prompt to the SE if a layout depends on values that aren't there yet.

## Inputs to accept

1. **Schema source** — required. One of:
   - Live org alias — use `sf org login list`, `sf sobject describe`, `sf project retrieve start -m CustomObject,RecordType,Layout,CompactLayout` to inventory what is already there.
   - Retrieved sfdx metadata folder.
   - A `metadata-generator` output folder from this session.
   - A pasted schema summary already produced in this session.
   If no source is provided, ask once: *"Which org or metadata folder should I layer record types and layouts onto?"* Do not proceed without a source.
2. **Variation axis** — required. The SE must name what drives the variation. Accept any of:
   - `personas: [...]` — e.g. `[Loan Officer, Underwriter, Manager]`. Produces distinct page layouts assigned via profiles/permission sets (this skill emits the layouts and the record-type-to-layout mapping; persona-level access bundling is a separate follow-up the SE can ask for).
   - `record_type_axis: <label>` + `values: [...]` — e.g. axis `Loan Type`, values `[Consumer, Commercial, SBA]`. Produces one record type per value and one layout per record type.
   - `process_stages: [...]` — e.g. `[Intake, Review, Approval, Funded]`. Produces layouts that surface stage-relevant fields (often combined with a single record type).
   - A natural-language brief — *"the demo needs to show how loan officers and underwriters see different things on the same loan application"* — infer axis and confirm once before generating.
3. **Objects to target** — required list, or the full set of custom objects from the schema source. Ask before generating layouts for every object in a large org — scope down.
4. **Vertical / industry** — optional, inherit from the schema source's `metadata-generator` context if present. Used to calibrate field ordering on layouts (e.g. put `Risk_Rating__c` prominent on a banking loan layout).
5. **Scope hints** — optional:
   - `max_record_types_per_object` (default 4) — guard against runaway.
   - `max_fields_per_layout_section` (default 8) — keeps layouts scannable.
   - `compact_layout_fields` (default 4, max 10) — per Salesforce limits.
   - `existing_record_types: preserve` (default) — new record types are additive; never touch existing ones.

## Pre-generation configuration

Before generating anything, ask the SE one question. Do not generate metadata until it is answered. Skip if already answered earlier in this session.

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Once answered, lock the value for the session. Note it in `review.md`.

**Output path:** Always write generated metadata under standard SFDX paths inside `force-app/main/default/`:
- Record types: `force-app/main/default/objects/<Object>/recordTypes/<RecordType>.recordType-meta.xml`
- Compact layouts: `force-app/main/default/objects/<Object>/compactLayouts/<Name>.compactLayout-meta.xml`
- **Page layouts:** `force-app/main/default/layouts/<Object>__c-<Layout>.layout-meta.xml` — **top-level `layouts/` folder, NOT nested under `objects/`.** The filename encodes the object association.
- Profiles: `force-app/main/default/profiles/Admin.profile-meta.xml`, or BRIX access-checker output in `unpackaged/post` when qx is available

Do **not** generate a standalone `package.xml`. Deploy via source tracking or `sf project deploy start --source-dir force-app/main/default`.

## Always inventory existing record types and layouts first

Before emitting anything, inventory what the target objects already have. Duplicate record types or a second "Loan Officer Layout" layered on top of one the SE already made is the most common miss.

**Inventory steps:**

1. **List existing record types** per target object: `<fullName>`, label, active/inactive, description.
2. **List existing page layouts** per target object: name, which record types they're assigned to, which profiles they're assigned to.
3. **List existing compact layouts** per target object: name, field list, whether it's the primary.
4. **Map the SE's variation axis to existing record types.** If the SE wants `Consumer` and `Commercial` loan types and the org already has `Consumer_Loan` as a record type — reuse it, don't duplicate.
5. **Classify each proposed record type / layout** as:
   - **Reuse as-is** — already exists and fits.
   - **Reuse and supplement** — record type exists, but no layout targets it; add a layout.
   - **Net new** — nothing comparable exists.
   - **Conflict** — the SE's requested axis clashes with existing record types (different name, different semantics). Flag; do not modify existing.

Surface the inventory in `review.md` so the SE can confirm before deploy.

## What to produce

Always write files directly under `force-app/main/default/`.

**Review docs (`review.md`, `layout-matrix.md`) live OUTSIDE `force-app/` so they never deploy.** Write them to `./demo-reviews/<slug>/` at the repo root (sibling to `force-app/`), where `<slug>` is shared across all skills in this session. Nothing in `./demo-reviews/` is ever deployed.

Output is Salesforce metadata XML (sfdx source format) only.

### Files to write

1. **`objects/<Object>/recordTypes/<RecordType>.recordType-meta.xml`** — one per new record type. Include `<fullName>`, `<label>`, `<active>true</active>`, `<description>` (populated), and `<picklistValues>` for any picklist fields the record type restricts.
2. **`layouts/<Object>__c-<Layout>.layout-meta.xml`** — one per new page layout, written at the **top-level `layouts/` folder inside `force-app/main/default/`** (NOT nested under `objects/<Object>/`). The filename encodes the object association via the `<Object>__c-<Layout>` prefix (e.g. `AI_Store__c-Store_Layout_Manager.layout-meta.xml`). Sectioned by narrative relevance (see "Layout design rules" below). **Never emit a `<relatedLists>` block** — see Page-layout rule 5 for why; the SE adds related lists via the Lightning App Builder UI post-deploy.
3. **`objects/<Object>/compactLayouts/<CompactLayout>.compactLayout-meta.xml`** — one per new compact layout, or one per record type if the highlights should differ.
4. **`profiles/` / layout assignments** — a `Profile.profile-meta.xml` fragment per affected profile *or* a `layoutAssignments` block, showing which layout each record type maps to per profile. Prefer Permission Set Group assignment over profile editing when possible — flag the choice to the SE.
5. **System Admin access artifact** — grants `recordTypeVisibilities` (visible + default) for every net-new record type, plus `layoutAssignments` mapping the most-complete/admin-facing layout per record type. In a standard SFDX project, emit `profiles/Admin.profile-meta.xml` manually. In a BRIX project with qx installed, run `qx utils access-checker` and use its Admin profile output in `unpackaged/post` as the permission artifact. Never skip access generation when there is at least one net-new record type or layout.
6. ~~**`package.xml`**~~ — **not emitted.** Deploy uses source tracking or `--source-dir force-app/main/default`.
6. **`./demo-reviews/<slug>/review.md`** — the artifact the SE reviews before deploying (format below). Lives outside `force-app/`.
7. **`./demo-reviews/<slug>/layout-matrix.md`** — a compact grid showing persona × record type → layout → visible sections, so the SE can eyeball the variation at a glance. Lives outside `force-app/`.

Ask before overwriting existing files. Never deploy, commit, or push.

### Always grant System Admin full access

Net-new record types are *invisible* to a profile until that profile has a `<recordTypeVisibilities>` entry — even System Admin. Net-new layouts default to whatever Salesforce picked for the profile, which is usually wrong. Both must be wired up explicitly. The single most common silent miss in layout deploys is the SE deploying record types and layouts, opening the org as themselves (System Admin), and finding only the default record type / default layout — wasting time debugging.

Permission-generation path:
- **BRIX project + qx installed:** if the project root contains `cumulusci.yml` and `command -v qx` succeeds, run `qx utils access-checker` after writing metadata. It is idempotent and auto-generates/updates the Admin profile XML in `unpackaged/post` to match the metadata in the project. Treat that generated file as the permission artifact of record and do not hand-maintain a competing Admin profile fragment in another source path for the same metadata.
- **Non-BRIX project or qx unavailable:** emit `profiles/Admin.profile-meta.xml` manually using the rules below.

Manual `profiles/Admin.profile-meta.xml` content:
- **`<recordTypeVisibilities>`** for every net-new record type: `<visible>true</visible>` and `<default>true</default>` on the *first* record type per object (the rest get `<default>false</default>`). Salesforce requires exactly one default record type per profile per object. If the SE explicitly designates a different default in the brief, honor that; otherwise default to the first record type emitted.
- **`<layoutAssignments>`** for every net-new record type, mapping it to the most-complete/admin-facing layout for that record type. Pick the layout that shows the *most* fields (typically the persona layout closest to "underwriter" / "analyst" / "manager" — whoever in the variation axis sees the most). If only one layout exists per record type, use that. Standard System Administrator should always see the full picture.
- **No `<objectPermissions>` or `<fieldPermissions>`** — those belong to `metadata-generator` (which emits them when fields/objects are created). This skill only adds layout and record-type wiring on top of an existing schema.

**Profile-fragment template:**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Profile xmlns="http://soap.sforce.com/2006/04/metadata">
    <custom>false</custom>
    <recordTypeVisibilities>
        <default>true</default>
        <recordType>AI_Loan_Application__c.Consumer_Loan</recordType>
        <visible>true</visible>
    </recordTypeVisibilities>
    <recordTypeVisibilities>
        <default>false</default>
        <recordType>AI_Loan_Application__c.Commercial_Loan</recordType>
        <visible>true</visible>
    </recordTypeVisibilities>
    <layoutAssignments>
        <layout>AI_Loan_Application__c-Consumer_Loan_Layout_Underwriter</layout>
        <recordType>AI_Loan_Application__c.Consumer_Loan</recordType>
    </layoutAssignments>
    <layoutAssignments>
        <layout>AI_Loan_Application__c-Commercial_Loan_Layout_Underwriter</layout>
        <recordType>AI_Loan_Application__c.Commercial_Loan</recordType>
    </layoutAssignments>
</Profile>
```

**Important rules:**
- `<recordType>` value format: `<ObjectAPIName>.<RecordTypeAPIName>` (no `__c` on the record type itself — Salesforce strips it).
- `<layout>` value format: `<ObjectAPIName>-<LayoutAPIName>` (yes, hyphen, not period — this is Salesforce's quirk).
- Exactly **one** record type per object must have `<default>true</default>`. If you emit two record types and don't pick a default, the deploy fails.
- The profile is `Admin.profile-meta.xml` — System Administrator's developer name. This is the same file that `metadata-generator` emits to (`sf project deploy` merges); both skills' fragments coexist via additive merge.
- For *standard* objects (Account, Contact, etc.) where this skill adds new record types — the standard object already has standard record types or a Master record type. New record types must still be assigned visibility on Admin or they're invisible.

**Note in `review.md`** under a "Standard infrastructure" section: *"System Admin profile granted visibility on every new record type (with `<First Record Type>` set as default) and assigned to the most-complete layout per record type. Other personas need a separate persona-access pass to see the persona-specific layouts."*

## Examples

The following concrete examples illustrate the artefacts this skill produces. The Admin profile-fragment template above (with `Consumer_Loan` / `Commercial_Loan` record types and their hyphen-separated layout assignments) is the canonical XML shape. The `review.md` block below is the canonical review document for a banking demo with two record types and two personas.

### review.md format

```markdown
# Layout & Record Type Review — <demo slug>

Generated <date>. Axis: <personas | record_type_axis | process_stages>. Objects touched: <N>.
Record types proposed: <R> (<N> new, <E> reused). Layouts proposed: <L>. Compact layouts: <C>.

## Existing Inventory

Inventoried from: <source>.

### Reuse map
| Object | Existing record type | Existing layout | Decision |
|---|---|---|---|
| Loan_Application__c | Consumer_Loan (active) | Loan Application Layout (default) | Reuse record type, add Loan Officer Layout + Underwriter Layout |
| Loan_Application__c | *(none)* | *(default only)* | Net new — Commercial_Loan record type + layouts |

## Variation design

**Axis:** Loan Type (record types) × Persona (layouts per record type).
**Why:** the demo needs to show that a commercial loan underwriter sees DSCR and collateral fields that a consumer loan officer never touches.

## Per-object plan

### Loan_Application__c

**Record types:**
| # | API name | Label | Description | Picklist restrictions |
|---|---|---|---|---|
| 1 | Consumer_Loan | Consumer Loan | Personal loans to retail customers | Loan_Type__c: Auto, Personal, Credit Card |
| 2 | Commercial_Loan | Commercial Loan | Business loans including SBA | Loan_Type__c: Term Loan, Line of Credit, SBA |

**Layouts (Loan Officer persona):**
- **Consumer_Loan_Layout_LoanOfficer** — sections: Applicant Basics, Loan Details, Risk Snapshot, Documents. Fields prioritized for intake.
- **Commercial_Loan_Layout_LoanOfficer** — sections: Business Basics, Loan Details, Collateral, Documents.

**Layouts (Underwriter persona):**
- **Consumer_Loan_Layout_Underwriter** — sections: Applicant Basics, Credit Analysis, Decisioning, Documents. Risk-heavy.
- **Commercial_Loan_Layout_Underwriter** — sections: Business Basics, Financial Analysis (DSCR, debt service, collateral), Decisioning, Documents.

**Compact layout:** `LoanApp_Highlights` — Name, Loan_Type__c, Loan_Amount__c, Status__c.

**Layout assignment matrix:**
| Profile / Permission Set | Consumer_Loan | Commercial_Loan |
|---|---|---|
| Loan Officer | Consumer_Loan_Layout_LoanOfficer | Commercial_Loan_Layout_LoanOfficer |
| Underwriter | Consumer_Loan_Layout_Underwriter | Commercial_Loan_Layout_Underwriter |
| Manager | Consumer_Loan_Layout_Underwriter | Commercial_Loan_Layout_Underwriter |

## Flags
- ⚠ `Loan_Type__c` picklist needs values `Term Loan`, `Line of Credit`, `SBA` to exist before Commercial_Loan record type deploys cleanly. Surface a follow-up prompt to refine picklist values first.
- ⚠ Manager persona reuses Underwriter layouts — confirm that's intended, or run again with `personas: [Manager]` to get a dedicated view.
```

## Design rules

### Record types
1. **One record type per meaningful process or product variation.** Don't create record types for cosmetic differences — those are just different layouts.
2. **API names stable and descriptive.** `Consumer_Loan`, not `Type_1`. Max 40 chars.
3. **Labels demo-ready.** Title case, no abbreviations.
4. **Picklist restrictions per record type** are the main reason to use them. For each picklist on the object, list which values are valid for this record type. Do not leave all values on all record types — that defeats the purpose.
5. **Always populate `<description>`** — one sentence on what this record type represents (e.g. *"Personal loans to retail customers — includes auto, unsecured personal, and credit card applications"*).
6. **Never deactivate existing record types.** Additive only.
7. **Respect the `max_record_types_per_object`** cap. More than 4 per object is almost always a signal the axis is wrong (e.g. it should be a picklist, not a record type).

### Page layouts
1. **Section by narrative, not alphabet.** Group fields into 3-6 sections that mirror how the persona moves through the record: *Intake → Analysis → Decision → Docs* for an underwriter, not *A-F, G-M, N-Z*.
2. **Put the hero fields at the top.** The most demo-critical fields (the ones the SE will point at) go in the first section, visible without scrolling.
3. **Max `<max_fields_per_layout_section>` fields per section** (default 8) — longer sections tire out the eye.
4. **`<behavior>` rules per field type.** Use `Required`, `Edit`, `Readonly`. Read the object's `<nameField>` type from the schema source before emitting Name behavior:
   - **Text Name field** → `<behavior>Required</behavior>`. The user types it on save, so Salesforce requires the layout to mark it required. Emitting `Edit` or `Readonly` fails with *"Field: Name has an invalid behavior. Behavior must be Required"*.
   - **AutoNumber Name field** → `<behavior>Readonly</behavior>`. Salesforce auto-populates AutoNumber Names and **rejects `Required`** for them — the user can't type a value the system will overwrite. Emitting `Required` fails with *"Field:Name must not be Required"*.
   - **Master-Detail fields and any non-Name field with `<required>true</required>` in its own metadata** → `<behavior>Required</behavior>` (same XSD rule as Text Name).
   - **Auto-populated fields** (Roll-Up Summary, formula fields): `<behavior>Readonly</behavior>`.
   - **Everything else editable**: `<behavior>Edit</behavior>`.
5. **Related lists — never emit a `<relatedLists>` block in Layout XML.** Salesforce's Layout deploy validator persistently rejects custom-object child relationship names in `<relatedList>` — both the bare relationship name (`Loan_Applications`) and the SOQL-flavored form (`Loan_Applications__r`) fail with *"Cannot find related list:<Name>"*, even on settled schemas where `sf sobject describe` confirms the relationship exists. **More importantly, the `<relatedLists>` block doesn't drive the Lightning UI at all** — the "Related" tab on a Lightning record page is rendered from a Lightning Record Page (FlexiPage) component, not from this metadata. The Layout `<relatedLists>` block only configures Salesforce Classic and the Mobile Classic UI, neither of which most demos use. Plan related lists as a **post-deploy UI step** — see "Related lists post-deploy (Lightning App Builder)" below for the instructions to surface to the SE. (FlexiPage-driven related lists are out of scope for this release; planned for a future release.)
6. **Persona-appropriate field sets.** An underwriter layout shows DSCR and credit metrics; a loan officer layout shows applicant contact info and stage. Do not dump every field on every layout.
7. **Compact layouts** — 4 fields by default (max 10 per Salesforce). Pick the fields the SE will read aloud: Name, Type, Amount, Stage. Avoid long text fields (they truncate ugly).
8. **Mini page layout** (related list hover) — omit unless the SE explicitly asks; defaults are usually fine.
9. **Consistent naming** — `<Object>_<RecordType>_Layout_<Persona>` or `<Object>_<RecordType>_Layout` when persona-agnostic. Avoid names with spaces or special characters.

### Layout assignments
1. **Prefer Permission Set Group assignment** over profile editing when the target org uses PSGs. Profile-based layout assignment is older, harder to reverse, and makes per-persona changes messy.
2. **Default assignment** — if the SE doesn't say which persona gets which, ask for the persona-to-permission-set mapping.
3. **Every record type needs at least one layout assigned per relevant profile/PSG.** Missing assignments = users see the default layout (usually a wall of fields).
4. **Standard profile (System Administrator)** — always assign it to the most complete/admin-facing layout so the SE can diagnose issues from the admin user.

### Compact layouts
1. **≤4 fields by default** — the Highlights Panel crops aggressively on smaller viewports.
2. **Order by: identifier → type/category → value/amount → status.** That's the information scent SEs depend on.
3. **One compact layout per record type** is usually right. A single shared compact layout across record types only works if all record types share the same hero fields.
4. **Never include long text areas or rich text fields** — they render badly in the highlights panel.

## Vertical calibration (reference, not template)

Calibrate which fields belong "above the fold" per vertical. Do not hardcode — regenerate based on the specific object + axis.

- **Banking — Loan layouts:** Applicant, Loan Amount, Rate, Term, Stage, Risk Rating prominent. Documents in its own section.
- **Wealth — Household layouts:** Advisor, AUM, Segment, Goals summary prominent.
- **Health Provider — Encounter layouts:** Patient, Encounter Type, Provider, Facility, Date/Time prominent. Clinical notes in a separate section.
- **Health Payer — Claim layouts:** Member, Plan, Service Date, Claim Amount, Status, Authorization prominent.
- **Retail — Order layouts:** Customer, Store, Total, Status, Fulfillment prominent.
- **Insurance — Policy layouts:** Insured, Policy Type, Premium, Effective Date, Status prominent.
- **Public Sector — Case layouts:** Constituent, Program, Priority, Assigned To, SLA prominent.

## Guardrails

- **Never deploy, commit, or push.** Generate files, print the deploy command, stop.
- **Always mirror the project's API version** in any `<apiVersion>` tag inside individual `*-meta.xml` files, never hardcode. Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `package.xml` `<version>` (project root) → existing `*-meta.xml` `<apiVersion>` → ask the SE. Note the source in `review.md`. The skill itself does not emit `package.xml` — the project's existing one (if any) is left untouched.
- **Always generate System Admin record-type visibility and a layout assignment** for every net-new record type. In BRIX projects with qx installed, run `qx utils access-checker`; otherwise emit `profiles/Admin.profile-meta.xml` manually. Net-new record types are invisible to all profiles by default — Admin included — until a `<recordTypeVisibilities>` entry exists. Exactly one record type per object must have `<default>true</default>`. See "Always grant System Admin full access" for the full rule and template.
- **Never create or modify custom fields / objects.** This skill assumes schema is done. If the layouts need a field that doesn't exist, flag it and refer to `metadata-generator`.
- **Never modify existing record types or layouts** that weren't created by this run. Additive only.
- **Never deactivate existing record types.**
- **Never silently overwrite a profile's layout assignments.** If the profile already has assignments for this object, surface them in `review.md` and ask before changing.
- **Never exceed `max_record_types_per_object`** (default 4) without confirmation. More is a signal the axis is wrong.
- **Never generate Lightning App Pages / FlexiPages.** Classic page layouts only. Flag Lightning Record Pages as a follow-up with `flexipage-generator`.
- **Never generate validation rules, flows, triggers, Apex, LWC.** Out of scope.
- **Never emit a record type without populated `<description>`** and at least one picklist restriction — those are the whole point of record types.
- **Never emit a page layout with a single mega-section** of all fields. If the object only has 3-4 fields, the layout can be sparse — but never dump-all.
- **Never include a field on a layout that does not exist** on the object in the schema source. Cross-check every field reference.
- **Never skip the existing-layout inventory.** Demo orgs accumulate layouts — duplicates are the most common miss.

## Style rules for generated XML

### Salesforce metadata XML
- Well-formed `RecordType`, `Layout`, `CompactLayout` metadata per Salesforce Metadata API.
- **RecordType XML must include:** `<fullName>`, `<label>`, `<active>true</active>`, `<description>` (populated), and `<picklistValues>` blocks per picklist controlled by the record type.
- **Layout XML structure:** `<layoutSections>` with `<label>`, `<columns>`, `<style>` (usually `TwoColumnsLeftToRight`), and nested `<layoutColumns><layoutItems>` per field. Include `<behavior>` on each item.
- **Related lists** — never emit `<relatedLists>` in Layout XML; the validator rejects custom-object child relationships and the block doesn't drive the Lightning UI. See Page-layout rule 5 and "Related lists post-deploy (Lightning App Builder)".
- **CompactLayout XML must include `<fullName>` as the first child element**, matching the filename without the `.compactLayout-meta.xml` suffix. Then `<label>` and `<fields>` (ordered list). Omitting `<fullName>` causes *"element fullName missing for a child of type CompactLayout"* and a cascading *"no CompactLayout named X.Y found"* on the object's `<defaultCompactLayoutAssignment>`. The filename alone is not sufficient — the tag must also be present inside the XML.
- **Profile layout assignments:** `<layoutAssignments>` block with `<layout>` and `<recordType>`.
- Escape XML entities in labels and descriptions.
- Two-space indentation, trailing newline.
- Never emit empty `<description>`, empty `<layoutSections>`, or a `<fields>` block with zero entries.

## After writing files

Before printing the final instructions:
- If the project root has `cumulusci.yml` and `command -v qx` succeeds, run:
  ```bash
  qx utils access-checker
  ```
  This is idempotent. It auto-generates or updates Admin profile XML in `unpackaged/post` to match the metadata in the BRIX project. Include the generated/updated profile path in the summary and `review.md`. If the command fails, report the failure and fall back to the manual `profiles/Admin.profile-meta.xml` guidance above when possible.

  > **Run `qx` with the agent command sandbox disabled** (Claude Code: `dangerouslyDisableSandbox: true`; Codex CLI: escalated permissions / full-access profile; Cursor: approve "run outside sandbox"), including `command -v qx` and `qx utils access-checker`. QX needs keyring access, `~/.qbrix/logs` writes, and network egress the default sandbox blocks; sandboxed it fails with `Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `Cannot mint Unified Demos bearer token`, or `Operation not permitted: '.../.qbrix/logs/qx.log'`. Those are sandbox symptoms — not an access-checker fault — so disable the sandbox up front rather than falling back to manual profile XML on a false failure.

Print to chat:
1. Absolute path of the output folder.
2. Per object: one-line summary — *"Loan_Application__c — 2 record types (Consumer, Commercial), 4 layouts (2 personas × 2 record types), 2 compact layouts."*
3. Any ⚠ flags (missing picklist values that record types depend on, conflicts with existing record types/layouts, persona ambiguity).
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
5. Suggest next steps as **user prompts, not skill names** — frame each as something the SE can ask for. Never expose internal skill names in chat output. Surface only when conditions warrant:
   - **Always — related lists are NOT in the layout metadata:**
     > *"Related lists are not in the deployed layouts — Salesforce's Layout deploy validator rejects `<relatedLists>` for custom-object child relationships, and the block doesn't drive the Lightning UI anyway (the Related tab in Lightning is rendered by the Lightning Record Page / FlexiPage, not the Page Layout). Want me to build Lightning Record Pages with the right related lists, highlights panel, and tab structure for each persona?"*
   - **Always — Lightning Record Pages (FlexiPages) are the next UI layer:**
     > *"Classic layouts are deployed but the Lightning record page structure (tab layout, related lists, component visibility per record type) is a separate step. Want me to build Lightning Record Pages for these objects?"*
   - **If multiple custom objects are in scope (the SE will want a branded app rather than navigating via the default Sales app):**
     > *"Want a custom Lightning App so the demo opens to a branded nav bar with the right tabs in demo-flow order? Tell me the app name and branding colour."*
   - **If record types were created (the SE will want filtered list views aligned to them):**
     > *"Want list views filtered by record type (e.g. 'My Commercial Loans', 'My Consumer Loans') to finish the UI story? Tell me the personas and which record-type slices each should land on."*
   - **Only if a ⚠ flag surfaced missing picklist values that a record type restricts:**
     > *"Record type `<Name>` restricts `<Field>` to values that don't exist yet. Want me to refine the picklist values first?"*
   - **If the demo narrative implies one-click actions** (status transitions, child record creation, quick data capture):
     > *"Want quick actions on the record page action bar (e.g. 'Approve', 'New Document', 'Log Visit')? Tell me which actions each persona needs."*
   - **Only if a layout needed a field that doesn't exist on the object:**
     > *"Layout `<Name>` references `<Field>` which doesn't exist on `<Object>`. Want me to add the field to the schema first?"*
6. Remind the SE to spot-check one record of each record type in the UI post-deploy, logged in as each persona, to catch missing field permissions (a separate persona-access pass).

### Related lists post-deploy (Lightning App Builder)

This skill never emits `<relatedLists>` in Layout XML — Salesforce's Layout deploy validator rejects custom-object child relationships (the validator can't resolve the relationship name even when `sf sobject describe` confirms it exists), and the block only drives Salesforce Classic and Mobile Classic — not Lightning. The Lightning "Related" tab is rendered by the Lightning Record Page (FlexiPage), which is out of scope for this release.

When the SE asks how to add related lists, surface these UI instructions verbatim — they take ~30 seconds per object and produce the same demo outcome:

> **Lightning App Builder (recommended for Lightning demos):**
> 1. Open a record of the parent object (e.g. a `Household` record).
> 2. Click the gear icon in the top-right → **Edit Page**.
> 3. On the record page, click the **Related** tab (or drag a *Related Lists* / *Related List - Single* component into a region from the left palette).
> 4. In the right-side properties pane, configure the visible related lists and the columns each should show.
> 5. **Save** → **Activate** (org default, or per app/profile).
>
> **Page Layout UI fallback (only if you actually need Salesforce Classic / Mobile Classic):**
> 1. Setup → Object Manager → `<Parent Object>` → **Page Layouts** → edit the layout.
> 2. From the palette, drag the child relationship (e.g. *Loan Applications*) onto the Related Lists section of the layout.
> 3. Save.
>
> The UI bypasses the deploy-time XSD check that fails on the metadata path, so it works even though the metadata file would not.

If the SE asks for related lists to be tracked in source control: the Lightning-driven path is the `FlexiPage` metadata type — use `flexipage-generator` to emit `flexipage-meta.xml` files that place `flexipage:relatedList` components in the correct regions. The UI-driven path is a quick alternative when source tracking isn't needed.

## Failure modes to avoid

- **Record types without picklist restrictions.** A record type that doesn't constrain any picklist is just a tag — it won't drive the demo's field-level variation. If you can't justify picklist restrictions, the axis is probably layouts-only, not record-types.
- **Wall-of-fields layouts.** A single section with every field is no better than the default. Always section by narrative.
- **Same layout for every persona.** If the layouts don't differ meaningfully, the persona axis was wrong — collapse to one layout and flag.
- **Missing layout assignments.** Emitting layouts but not assigning them to any profile/PSG means nobody sees them. Always emit assignments, or flag that the SE has to map them manually.
- **Record types explosion.** More than 4 record types per object almost always signals the axis should be a picklist instead.
- **Compact layouts with long text fields.** They render ugly in the highlights panel.
- **Duplicate record types / layouts.** Creating `Consumer_Loan` when `ConsumerLoan` exists clutters the org. Always inventory first.
- **Touching existing layouts.** A previously-built layout belongs to the previous SE — only add new ones.
- **Lightning Record Page confusion.** This skill emits classic `Layout` metadata, which drives field display inside `flexipage:recordDetail` but not the Lightning Record Page structure (tabs, related lists, component regions). Flag that Lightning Record Pages are a separate follow-up — use `flexipage-generator`.
- **Fields referenced that don't exist.** Cross-check every `<field>` in a layout against the object's actual field list from the schema source.

## Workflow-level approval and specialist handoff

When the SE approves the layout and record-type plan, continue through inventory, local metadata generation, access artifact generation, and validation inside that scope. Re-ask before deployment, commit, push, or adding new schema. A layout specialist handoff should include target objects, personas, variation axis, approved record types, layout sections, compact layout fields, BRIX access-checker status, and the expected review matrix.

## Project state tracking

Use `project-state-tracking` for every layout or record-type generation run. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing files, and record what was asked for, what was agreed, decisions, generated layouts or record types, touched metadata, validation, current state, and next actions before handoff.

## Gotchas

Non-obvious environment facts that bite users:

- **Net-new record types are invisible to all profiles by default — including System Admin.** Without an explicit `<recordTypeVisibilities>` entry, the user deploys, opens the record creation page, and only sees the original default record type. The skill generates Admin profile access to avoid this (via BRIX access-checker when available, otherwise a manual profile fragment); non-admin personas need a separate access pass.
- **Exactly one record type per object must have `<default>true</default>` per profile.** Two defaults causes deploy failure with a cryptic "ambiguous default" error.
- **Layout assignment uses hyphen, not period.** `<layout>AI_Loan_Application__c-Consumer_Loan_Layout</layout>` — the separator between object and layout is `-`, not `.`. Salesforce quirk; afv-library doesn't catch this since this skill doesn't delegate layout XML.
- **Record type `<recordType>` reference uses period and no `__c` suffix.** `<recordType>AI_Loan_Application__c.Consumer_Loan</recordType>` — no `__c` on `Consumer_Loan` even though the record type developer name lives in the `__c` object.
- **Picklist values must exist before the record type that restricts them deploys.** Order matters: deploy schema first (with all picklist values), then layouts and record types.
- **Modifying existing layout assignments is destructive.** When you write a `<layoutAssignments>` block to a profile, it replaces the existing assignments for that record type. The skill is explicitly additive — only emits assignments for *net-new* record types.
- **Lightning Record Pages (FlexiPages) are a separate metadata type.** Classic Layouts and FlexiPages coexist; users see the FlexiPage in Lightning Experience (tab structure, related lists, component regions) but the classic Layout drives the field detail form inside `flexipage:recordDetail`, plus mobile and Salesforce Classic. Both must be correct for the demo to look right. This skill emits classic layouts only — use `flexipage-generator` for the FlexiPage layer.
- **CompactLayouts are visible to all profiles automatically.** No `<compactLayoutAssignments>` block in profiles — Salesforce uses the primary CompactLayout for everyone unless overridden per record type.

## Common deployment errors (and how to avoid them)

These are real `sf project deploy start` failures we've seen on layout output. afv-library does not own classic Layout XML — every item below is owned by this skill.

1. **Layouts live at the top-level `layouts/` folder, NOT nested under `objects/<Object>/`.** In SFDX source format, `*.layout-meta.xml` files go at `force-app/main/default/layouts/`. The filename encodes the object association: `<Object>__c-<Layout>.layout-meta.xml` (e.g. `AI_Store__c-Store_Layout_Manager.layout-meta.xml`). Compact layouts, list views, record types, fields, and validation rules *do* nest under `objects/<Object>/`, but layouts do not. Errors: *"Unexpected child metadata ... found for parent type [CustomObject]"* and *"Expected a child type for layout in CustomObject but none was found"*.
2. **Never emit a `<relatedLists>` block in Layout XML.** Salesforce's Layout deploy validator persistently rejects custom-object child relationships in `<relatedList>` — both the bare relationship name (`Loan_Applications`) and the SOQL-flavored form (`Loan_Applications__r`) fail with *"Cannot find related list:<Name>"*, even on settled schemas where `sf sobject describe` confirms the relationship. Beyond the validator bug, the block only drives Salesforce Classic and Mobile Classic — Lightning's Related tab is rendered by the Lightning Record Page (FlexiPage), not by Layout XML. **Always omit `<relatedLists>` and surface the Lightning App Builder UI instructions to the SE post-deploy** (see "Related lists post-deploy (Lightning App Builder)").
3. **Profile XML elements must be grouped by type, not interleaved per object.** When this skill emits an Admin profile fragment with `<layoutAssignments>` and the SE's deploy combines it with a metadata-generator-emitted Admin fragment, the merged Profile XSD requires all `<fieldPermissions>` together, then all `<layoutAssignments>`, then all `<objectPermissions>`, then all `<tabVisibilities>` — alphabetical within each group is safest. Error: *"Element objectPermissions is duplicated at this location in type Profile"*. In BRIX projects, prefer `qx utils access-checker`; otherwise emit elements in this skill's fragment in the same canonical grouping so subsequent merges stay clean.
4. **Name field `<behavior>` depends on the object's name-field type — always check before emitting.** Read `<nameField>` from the object metadata:
   - **Text Name** → `<behavior>Required</behavior>`. Anything else fails with *"Field: Name has an invalid behavior. Behavior must be Required"*.
   - **AutoNumber Name** → `<behavior>Readonly</behavior>`. Salesforce auto-populates the value and **rejects `Required`** with *"Field:Name must not be Required"*.

   The same Required vs Readonly split applies to other auto-populated fields (formula, Roll-Up Summary → always `Readonly`) and to required-by-design fields (MD or `<required>true</required>` → always `Required`). See Page-layout rule 4.

For version history, see [`README.md`](README.md#version-history).
