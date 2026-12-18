---
name: metadata-generator
description: "Turns a natural-language demo brief into a Salesforce data model and net-new metadata in one pass: custom objects, fields, tabs, picklist values, help text, descriptions, external IDs, admin access fragments, ERD notes, and review docs. Use when a Salesforce SE needs a demo schema from a use case, asks \"what objects should I create for X\", or wants a generated first draft instead of click-building in Setup. Prefer over raw afv-library object/field/tab skills. Do not use for retroactive picklist updates (picklist-generator) or help text updates (help-text-writer), nor for flows, validation rules, layouts, Apex, or LWC."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf), forcedotcom/afv-library installed
  (npx skills add forcedotcom/afv-library), and a project-level sfdx-project.json
  with sourceApiVersion. In BRIX projects, optionally uses qx utils access-checker
  when qx is installed to refresh Admin profile access in unpackaged/post.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.1.7"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Metadata Generator

Turn a demo use case into a proposed Salesforce data model — custom objects and custom fields, with types, relationships, and picklist values — that an SE can review, tweak, and push through `sf` to stand up a demo org fast.

## Contents

- When to use this skill, Instructions — situations and overall approach
- XML emission is delegated to forcedotcom/afv-library — how XML generation is handled
- Auto-populate picklists, help text, and descriptions — default content generation
- Inputs to accept, Pre-generation configuration — inputs and settings to confirm
- Always inventory existing metadata first — read what exists before writing
- What to produce — objects, fields, tabs, access fragments, ERD, review docs
- Design rules, Guardrails, Content this skill must produce — modelling rules and required content
- After writing files — deploy and verify steps
- Failure modes to avoid, Gotchas, Common deployment errors — pitfalls and fixes
- Workflow-level approval and specialist handoff, Project state tracking — approvals and shared state
- Examples — sample briefs and output
- references/ — review template, vertical and field-name calibration
- assets/ — admin profile fragment and external ID field templates

## When to use this skill
- SE has a demo brief ("a wealth manager wants to track client households and their advisors") and needs a starting schema.
- SE is about to click-build objects and fields in Setup and wants a generated first draft instead.
- SE asks "what objects should I create for X", "generate fields for a Y demo", or pastes a scenario and wants metadata.
- SE is iterating on an existing demo and wants to extend the model with new objects/fields to support a new narrative.

Do **not** use this skill to:
- Generate picklist values for an already-existing field in the org — use `picklist-generator` standalone for that. (This skill *does* fully populate picklist values on the *new* fields it creates — see "Auto-populate picklists, help text, and descriptions" below.)
- Fill in help text or descriptions on an existing schema — use `help-text-writer` standalone. (This skill *does* fully populate help text and descriptions on the *new* fields/objects it creates.)
- Generate flows, triggers, Apex, LWC, or any non-object/non-field metadata. Flag and stop.
- Generate validation rules — out of scope here. Surface a follow-up prompt to the SE so they can opt in deliberately (validation rules are narrative-driven and depend on the demo flow, not the schema).
- Modify standard Salesforce objects beyond adding custom fields (e.g. don't propose new standard fields, don't touch standard picklists like Opportunity.StageName).

## Instructions

1. Inventory existing metadata before proposing new schema.
2. Ask for the API name prefix once, then keep it stable for the session.
3. Plan the schema content: object names, field names, types, relationships, picklist values, help text, descriptions, tabs, and System Admin access artifacts.
4. Use the afv-library skills for XML shape and Salesforce metadata rules; this skill owns demo-world content and review artifacts.
5. Write deployable files under `force-app/main/default/` and review docs under `demo-reviews/`; in BRIX projects with qx installed, run `qx utils access-checker` after metadata emission so Admin profile access is generated in `unpackaged/post`.

## XML emission is delegated to forcedotcom/afv-library

**This skill is the planner, not the emitter.** It decides *what* to build (which objects, which fields, which tabs, which types, which relationships, which picklist values, which help text, which motifs) using demo-world reasoning. It does **not** decide *how to wrap that content in valid Salesforce Metadata XML* — that is owned by these afv-library skills, which are assumed to always be installed:

- **`generating-custom-object`** — authoritative for `.object-meta.xml` content. Owns required elements (`<label>`, `<pluralLabel>`, `<sharingModel>`, `<deploymentStatus>`, `<nameField>`, `<visibility>`), sharing-model-vs-MasterDetail rules (`ControlledByParent` when MD child fields exist), reserved-word avoidance, name-field-type decision (Text vs AutoNumber + `<displayFormat>` + `<startingNumber>`), and the rule that `<fullName>` is the filename, not a tag.
- **`generating-custom-field`** — authoritative for `.field-meta.xml` content. Owns Master-Detail forbidden-attribute rules (no `<required>`, no `<deleteConstraint>`, no `<lookupFilter>`), `<relationshipOrder>`, Lookup `<deleteConstraint>` requirement, Roll-Up Summary format (`ChildObject__c.Field__c` qualified format, no `<precision>`/`<scale>`/`<length>`), formula `<![CDATA[…]]>` wrapping and result-type rules, picklist `<restricted>` defaults, precision/scale math, TextArea fixed-255 rule, visibleLines rules.
- **`generating-custom-tab`** — authoritative for `.tab-meta.xml` content. Owns the strict element allowlist for object tabs (`<customObject>true</customObject>` + `<motif>` + optional `<description>` only — *no* `<label>`, `<sobjectName>`, `<fullName>`, `<tabVisibility>`, `<isHidden>`, etc.) and web/Visualforce tab variants.

**Contract.** This skill produces the *content*: object names, labels, plural labels, field types, picklist value sets, help text strings, descriptions, motif choices, relationship targets. The afv skills enforce the *XML shape*. When emitting any `.object-meta.xml`, `.field-meta.xml`, or `.tab-meta.xml` file, follow the rules in the corresponding afv skill — those rules supersede any XML examples that may appear elsewhere in this file. Do not improvise XML.

If a conflict arises (e.g. afv forbids a tag this skill historically emitted), afv wins and this skill should be updated.

## Auto-populate picklists, help text, and descriptions

Every new field and new object this skill produces must be emitted **fully populated** — demo-ready on first deploy, with no follow-up skill runs required. Inline the logic from `picklist-generator` and `help-text-writer` directly into generation; do not defer these to the SE as "run X next".

**For every new picklist / multi-select picklist field**, apply `picklist-generator` rules inline:
- 3-6 values (6-12 for multi-select), vertical-appropriate, using real industry terminology.
- Meaningful ordering (ordinal / lifecycle / frequency / alphabetical) — pick one and stay consistent.
- Exactly one `<default>true</default>` value (or none if truly no default is appropriate).
- Stable, safe API names (PascalCase, ≤40 chars, no year-stamped or prospect-specific values).
- Emit as `<valueSet><valueSetDefinition>…</valueSetDefinition></valueSet>` in the field XML.
- Capture the ordering rationale and default rationale in `review.md` per field.
- Only raise a ⚠ flag for picklist refinement if: (a) the SE asked for more values than the default count, (b) the vertical is ambiguous and you had to guess, or (c) the picklist is dependent/controlling (out of scope).

**For every new field**, apply `help-text-writer` rules inline:
- `<inlineHelpText>` — ≤255 chars, end-user-facing, one sentence, tells the user *when to fill this in* and *what value to use*. No Salesforce jargon ("picklist", "lookup") unless it aids the user.
- `<description>` — admin-facing, ≤500 chars. Explains what the field represents in the data model and, if non-obvious, how it's populated.
- Never restate the label. Never invent confident prose for a field whose purpose is ambiguous — flag with ⚠ in `review.md` and write conservative text.
- For Roll-Up Summary and formula fields (when this skill generates them — see Field-level rules 5 and 6): help text should explain the *result* in plain language ("Auto-totals all line item amounts", "Days since this record was created"). Description should name the source object/field and operation.

**For every new custom object**, apply `help-text-writer` rules inline:
- `<description>` — one sentence answering *"what is this object for in this demo?"* (not *"what is a Salesforce object?"*).

**Exceptions — when to flag instead of populate:**
- **Ambiguous field purpose** (`Flag_1__c`, `Status__c` on a generic object where status semantics are unclear from the brief): write conservative help text, mark ⚠ in `review.md`, and surface a help-text refinement prompt to the SE in plain language ("the help text on `<Field>` is conservative — want me to refine it once you confirm what the field is for?").
- **Ambiguous vertical**: generate values with best-guess vertical flavor and mark ⚠, surface a picklist refinement prompt to the SE in plain language ("want me to refine `<Field>`'s values for `<vertical>`?") if the SE later confirms a different vertical.
- **Sensitive fields** (SSN, salary, medical): help text is conservative, description notes handling care, flag in `review.md`.
- **Existing fields in the org** (not newly created): do not modify their help text, descriptions, or picklist values. Surface a plain-language prompt to the SE if they want those polished separately ("the existing `<Field>` already has values — want me to refresh them?").

The "next steps" block after generation should only surface picklist or help-text refinement prompts (in plain user-facing language, never as skill names) when a ⚠ flag was raised above, or when the SE wants to polish *existing* (pre-existing in org) fields this skill did not touch. If every new field was populated cleanly, omit those follow-ups entirely.

## Inputs to accept

1. **Use case / demo brief** — required. Any of:
   - A 1-3 sentence scenario ("a health payer processing claims for members across plans").
   - A longer demo narrative or customer story.
   - A pasted discovery doc / Quip excerpt.
   If the brief is vague (<1 sentence, or just a vertical), ask one clarifying question before generating. Do not guess between two plausible interpretations.
2. **Existing schema source** — required when the demo org is not empty. In order of preference:
   - **`org-audit` file (preferred, cheapest)** — an `org_<alias>.md` audit in `PROJECTS/{project}/` or the working directory already lists the org's custom objects and their purpose. Read it first and use it as the existing-metadata inventory. See "Check the org-audit file first" below for how to locate it, when to fall back to a live query, and the session-memory rule when it is absent.
   - Live org alias — use `sf org login list`, `sf sobject list --sobject-type custom`, `sf sobject describe`, or `sf project retrieve start -m CustomObject` to inventory what is already there.
   - Retrieved sfdx metadata folder (`objects/`, `package.xml`, etc.).
   - A prior schema summary already produced in this session (e.g. an inventory the SE pasted).
   If the SE does not provide any source and no audit file exists, follow the "Check the org-audit file first" flow below before generating. Only proceed to generate-from-scratch if the SE confirms the org is empty.
3. **Vertical / industry** — optional, infer from the brief. Examples: `banking`, `wealth_management`, `health_provider`, `health_payer`, `retail`, `manufacturing`, `telco`, `public_sector`, `nonprofit`, `insurance`, `automotive`. If ambiguous, ask.
4. **Scope hints** — optional:
   - `objects: [...]` — names the SE already has in mind. Use them verbatim as starting points.
   - `max_objects` (default 5) / `max_fields_per_object` (default 10) — prevent runaway generation.
5. **Standard objects to extend** — optional list (e.g. `Account`, `Contact`, `Opportunity`, `Case`). Add custom fields to these rather than creating parallel custom objects. Default: assume `Account` and `Contact` exist and hang the custom model off them when natural.

## Pre-generation configuration

Before generating anything, ask the SE one question. Do not generate metadata until it is answered. Skip if already answered earlier in this session.

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Once answered, lock the value for the session. Note it in `review.md`.

**Output path:** Always write generated metadata under `force-app/main/default/` in the standard SFDX source paths (`force-app/main/default/objects/<Object>/`, `force-app/main/default/tabs/`, `force-app/main/default/profiles/`, etc.). Do **not** generate a standalone `package.xml` or use a separate review folder — earlier separate-folder workflows caused deploy failures. Deploy is via source tracking or `sf project deploy start --source-dir force-app/main/default`.

## Always inventory existing metadata first

Before proposing any object or field, inventory what the org already has and map it against the brief. Demo orgs accumulate custom metadata over time — creating `Household__c` when `Family_Group__c` already exists clutters the org and embarrasses the SE on handoff.

**Inventory steps (in order):**

1. **Pull the custom inventory.** From the provided schema source, list every custom object (`*__c`), every custom field on both custom objects and standard objects, and every `CustomTab`. Capture: API name, label, type, picklist values if any, key relationships, tab visibility.
2. **Map brief nouns → existing objects.** For each noun/entity in the brief, check whether a semantically equivalent object already exists (match on label, API name root, and purpose — not just exact string match). Examples of matches to catch:
   - Brief says "households" and org has `Family_Group__c` → likely same concept, confirm with SE.
   - Brief says "policies" and org has `Policy__c` or `Insurance_Policy__c` → reuse.
   - Brief says "claims" and org has `Claim__c` → reuse; check its field set before adding new ones.
3. **Map brief attributes → existing fields.** For each attribute a brief implies (e.g. "track AUM per household"), check whether the target object already has a matching field. Match on type + semantic name, not just identical strings.
4. **Classify each match as one of:**
   - **Reuse as-is** — existing object/field covers the need fully.
   - **Reuse and extend** — existing object is the right parent, but the brief implies new fields that are missing.
   - **Reuse with conflict** — existing object is named or typed in a way that won't fit the demo (e.g. `Household__c` is `Private` sharing but the demo narrative needs rep collaboration). Flag; do **not** silently modify the existing object's settings.
   - **Net new** — no existing object/field is a reasonable match; propose creating one.

**Produce an `Existing Metadata Inventory` section at the top of `review.md`** (format below) before the proposed data model. The SE should be able to scan it and confirm reuse decisions before deploying.

**Reuse defaults and guardrails:**
- **Default to reusing.** When in doubt, surface the candidate match in `review.md` with a ⚠ flag and let the SE decide, rather than creating a duplicate.
- **Never rename, retype, or modify settings of existing custom objects/fields.** You may *add* new fields to an existing custom object; you may not change anything already there. Flag anything that would require modification and stop.
- **Never delete existing custom metadata.** Out of scope — always.
- **Respect existing picklist values.** If an existing picklist already has values and the brief needs more, list as "extend values" and refer to `picklist-generator`; do not silently overwrite.
- **API-name collisions are a hard stop.** If a proposed new field collides with an existing field API name on the same object, either reuse the existing field (if semantics match) or rename the proposed one. Never emit metadata that would overwrite.
- **Extend existing custom objects before spinning up new ones.** If the brief adds attributes to an existing object's concept, add fields there instead of creating `Household_Extended__c` or similar shadow objects.
## What to produce

Always write files directly under `force-app/main/default/` in the standard SFDX source paths.

**Review docs (`review.md`, `erd.mmd`, and any companion artifacts) live OUTSIDE `force-app/` so they never deploy.** Write them to `./demo-reviews/<slug>/` at the repo root (sibling to `force-app/`), where `<slug>` is the kebab-cased demo purpose (e.g. `wealth-household-tracker`). The same `<slug>` is reused across all skills in this session so review docs accumulate together. Nothing in `./demo-reviews/` is ever deployed.

Output is Salesforce metadata XML (sfdx source format) only.

### Files to write

1. **`objects/<Object>__c/<Object>__c.object-meta.xml`** — object metadata (label, plural, sharing model, name field). One per custom object.
2. **`objects/<Object>__c/fields/<Field>__c.field-meta.xml`** — field metadata per custom field (type, required, picklist values, referenceTo for lookups/MDRs, length/precision/scale as appropriate).
3. **`tabs/<Object>__c.tab-meta.xml`** — one `CustomTab` per new custom object so it is visible in the app navigator. Always emit — never skip. See "Tabs" below for motif/icon rules.
4. **System Admin access artifact** — grant full access to every net-new object, field, and tab. In a standard SFDX project, emit `profiles/Admin.profile-meta.xml` manually. In a BRIX project with qx installed, run `qx utils access-checker` and use its Admin profile output in `unpackaged/post` as the permission artifact. Never skip access generation when there is at least one net-new object or field.
5. ~~**`package.xml`**~~ — **not emitted.** Deploy uses source tracking or `--source-dir force-app/main/default`. The project's existing `package.xml` (if any) is unaffected.
6. **`./demo-reviews/<slug>/review.md`** — the artifact the SE reviews before deploying (format below). Lives outside `force-app/` so it never deploys.
7. **`./demo-reviews/<slug>/erd.mmd`** — a Mermaid ER diagram of the proposed model so the SE can eyeball relationships quickly. Lives outside `force-app/`.

Ask before overwriting existing files in the output folder. Never deploy, commit, or push automatically.

### API version (mirror the project, never hardcode)

Always read the Salesforce API version from the project rather than guessing. Resolution order:

1. **`sfdx-project.json` `sourceApiVersion`** at the project root (preferred). Read this file first; use the value verbatim in every `<apiVersion>` tag and in `package.xml`'s `<version>` tag.
2. **An existing `package.xml`** in the project — fall back to its `<version>` value if `sfdx-project.json` is missing or has no `sourceApiVersion`.
3. **An existing `*-meta.xml` file** in the project (e.g. retrieved via `sf project retrieve start`) — read the `<apiVersion>` tag if both files above are missing.
4. **Ask the SE.** If none of the above exist, ask: *"What API version should this metadata target? (Check `sfdx-project.json` or your org's latest supported version.)"* Do not guess. Do not hardcode.

Mirror the resolved version in:
- `package.xml` `<version>` tag.
- Any generated metadata file that includes `<apiVersion>`.

If you read the version from a file, note the source in `review.md` ("API version 60.0 mirrored from `sfdx-project.json`"). If the SE supplied it, note that too. Future runs in the same session can reuse the resolved value without re-reading.

### Always emit External_ID__c on every net-new custom object

Every net-new custom object this skill creates must include a standard `External_ID__c` Text field. This is **infrastructure, not narrative** — it does not count toward `max_fields_per_object`, does not get listed in the `## Data model` field table for the SE to review, and does not appear in `erd.mmd`. Mention it once in `review.md` under a separate "Standard infrastructure fields" line ("Every new object also gets `External_ID__c` (Text 255, unique, external ID) for data import and translation.") so the SE knows it exists.

Always emit using the exact template at `assets/external-id-field-template.xml` — copy verbatim, replace nothing. Every tag (`<fullName>`, `<label>`, `<description>` text, `<length>`, `<unique>`, `<externalId>`, `<caseSensitive>`, `<trackHistory>`, `<trackFeedHistory>`, `<required>`, `<type>`) is a fixed value. Do not paraphrase the description text — downstream data-import tooling depends on it.

File path: `objects/<Object>__c/fields/External_ID__c.field-meta.xml`. Include in `package.xml` along with other CustomFields.

**Skip the External_ID__c field when:**
- Adding fields to a *standard* object (Account, Contact, Opportunity, etc.) — they already have their own external ID semantics.
- Extending an *existing* custom object the org already has — check the inventory; if `External_ID__c` already exists, do not emit a duplicate. If it doesn't exist on a custom object the org owns, mention as ⚠ in `review.md` ("`<Object>__c` is missing `External_ID__c` — add manually if needed for data import") rather than silently injecting it into someone else's object.
- The brief explicitly states no external ID is needed (rare).

### Always grant System Admin full access

Every net-new object, field, and tab this skill emits must come with full System Admin access on day one. The single most common silent miss in demo-org builds is the SE deploying schema, opening the demo org as themselves (System Admin), and finding their own brand-new fields invisible because FLS wasn't granted. Profile-level permissions are *not* automatic on net-new metadata — they must be emitted or generated alongside the schema. This is **infrastructure, not narrative** — do it without asking.

Permission-generation path:
- **BRIX project + qx installed:** if the project root contains `cumulusci.yml` and `command -v qx` succeeds, run `qx utils access-checker` after writing metadata. It is idempotent and auto-generates/updates the Admin profile XML in `unpackaged/post` to match the metadata in the project. Treat that generated file as the permission artifact of record and do not hand-maintain a competing Admin profile fragment in another source path for the same metadata.
- **Non-BRIX project or qx unavailable:** emit `profiles/Admin.profile-meta.xml` manually using the rules below.

Manual `profiles/Admin.profile-meta.xml` content:
- **`<objectPermissions>`** for every net-new custom object: full CRUD + viewAll + modifyAll (`allowCreate`, `allowDelete`, `allowEdit`, `allowRead`, `viewAllRecords`, `modifyAllRecords` all `true`).
- **`<fieldPermissions>`** for every net-new custom field on net-new objects, every net-new field added to standard objects, every net-new field added to existing custom objects, **and** the `External_ID__c` infrastructure field on each net-new custom object: `editable: true`, `readable: true`.

  **Skip `<fieldPermissions>` entirely for any field that is required-by-design** — Salesforce rejects FLS entries on these and the deploy fails with *"You cannot deploy to a required field: <Object>.<Field>"*. Skip rules:
  - **Any field with `<required>true</required>` in its own field metadata** (not just MD).
  - **Master-Detail relationship fields** — required by design, inherit visibility from the parent.
  - **The Name field** (`Name`) — always required.
  - `External_ID__c` is *not* required-by-design, so it still gets `<fieldPermissions>`.

  Required fields are always editable for users with object-level access; the FLS entry would be redundant *and* rejected.
- **`<tabVisibilities>`** for every net-new `CustomTab`: `<visibility>DefaultOn</visibility>` so the tab shows in the System Admin's app launcher without manual toggling.
- **`<recordTypeVisibilities>`** — out of scope for this skill; record types are handled in `layout-generator`. This skill does not emit record types, so this block is empty here.

**Profile-fragment template:** see `assets/admin-profile-fragment-template.xml` for the structure (objectPermissions, fieldPermissions, tabVisibilities). The existing org's Admin profile is merged with this fragment by `sf project deploy` — existing entries are preserved, new entries are added.

**Important rules:**
- The `<object>` value uses the API name without `__c` for standard objects (`Account`) and *with* `__c` for custom objects (`AI_Household__c`).
- The `<field>` value is fully qualified: `<ObjectAPIName>.<FieldAPIName>` — including the `AI_` prefix when applied.
- `<tab>` value is the tab API name (matches the object API name for object tabs).
- `Admin.profile-meta.xml` is the standard System Administrator profile (developer name `Admin`). Do not invent a different profile name.
- Never overwrite the SE's other Admin-profile customisations — `sf project deploy` merges fragments, so this skill's emission is purely additive.
- For Roll-Up Summary and formula fields generated by this skill: still emit `<fieldPermissions>` with `editable: false` (they're auto-calculated, not user-editable) and `readable: true`. afv's `generating-custom-field` won't reject `editable: true` on these but the platform will silently ignore it — `false` is the truthful value.
- For Master-Detail fields, Name fields, and any field with `<required>true</required>`: skip `<fieldPermissions>` entirely. These are required-by-design — Salesforce rejects FLS entries on them. See the full skip rule under `<fieldPermissions>` above.

**Note in `review.md`** under a "Standard infrastructure" section: *"System Admin profile granted full CRUD + viewAll/modifyAll on every new object, read+edit FLS on every new field, and DefaultOn tab visibility on every new tab. Other personas need a separate persona-access pass."* The SE should know admin access is wired up so they don't waste time debugging missing FLS, but also know that *non-admin* personas still need a follow-up pass.

### Always prefix net-new API names with the configured prefix

Every net-new custom object and custom field this skill creates must have its API name prefixed. The prefix is resolved in "Pre-generation configuration" (Q2) before any metadata is generated. Default is `AI_`; the SE can choose a custom prefix or no prefix.

**The resolved prefix** (from pre-generation Q2) is the working default for the session. Note the resolved prefix in `review.md` ("API names prefixed with `AI_`" or "API names emitted without prefix per SE request").

**Where the prefix applies (apply automatically; do not ask):**
- Net-new custom object API names: `Household__c` → `AI_Household__c`. Filename and folder match: `objects/AI_Household__c/AI_Household__c.object-meta.xml`.
- Net-new custom field API names on net-new custom objects: `Aum__c` → `AI_Aum__c`. Filename matches: `objects/AI_Household__c/fields/AI_Aum__c.field-meta.xml`.
- Net-new custom field API names added to *standard* objects (e.g. `Account.Household__c` → `Account.AI_Household__c`).
- Net-new custom field API names added to *existing* (pre-existing in org) custom objects: prefix the field, do not change the object's existing API name.
- Roll-Up Summary and formula fields generated by this skill — same rule applies (`Total_AUM__c` → `AI_Total_AUM__c`).
- `relationshipName` for new lookup/MD relationships, since it derives from the field API name (`AIAccounts` is fine — relationshipName is PascalCase without underscores per Salesforce convention; just keep it consistent with the prefixed field).

**Where the prefix does NOT apply (do not prefix these):**
- Object **labels** and **plural labels** — those are user-facing, prefix would clutter the UI ("AI Household" looks like a typo). Labels stay clean: label `Household`, plural `Households`, API `AI_Household__c`.
- Field **labels** — same reason. Label `Assets Under Management`, API `AI_Aum__c`.
- **Relationship labels** — user-facing.
- Standard Salesforce objects and fields (Account, Contact, Name, etc.) — never modify these.
- `External_ID__c` — keep the API name verbatim per the standardized template above. (If the SE explicitly asks for `AI_External_ID__c`, do it; otherwise leave it.)
- `validationRule` `<fullName>` — that's a different naming convention (no `__c`, ≤40 chars); validation rules are out of scope for this skill anyway.
- Examples in this SKILL.md and other reference docs — they are illustrative, not literal. Apply the prefix at emission time.

**Cross-reference correctness.** When prefixing field API names, every reference to that field elsewhere must update too:
- `referenceTo` and `relationshipName` on lookup/MD fields stay consistent.
- Roll-Up Summary `summarizedField` and `summaryForeignKey` use the prefixed child object/field names (`AI_Order_Line_Item__c.AI_Amount__c`).
- Formula field formulas reference the prefixed field names.
- ERD (`erd.mmd`) shows the prefixed object names.
- `package.xml` lists prefixed API names.

**API-name length check.** API names are capped at 40 chars including `__c`. The `AI_` prefix consumes 3 chars, so the unprefixed root must fit in 37. If a generated name would overflow, shorten the root (prefer `Aum__c` over `Assets_Under_Management_Usd__c`) before emitting; never truncate the prefix.

### review.md format

The full template lives at `references/review-md-template.md`. Read that file before emitting `review.md` and follow its structure: top-of-file summary line; **Existing Metadata Inventory** with the reuse map and candidates-considered-but-not-reused; **Demo narrative**; per-object **Data model** sections (purpose, name field, sharing model, key relationships, field table); **Standard object extensions** sub-sections; **Relationships** diagram; **Flags / open questions**. Do not skip the inventory or flags sections.

## Design rules

### Object-level
1. **One object per noun in the narrative.** If the brief mentions "households", "goals", "advisors", each becomes a candidate. Collapse synonyms (e.g. "clients" + "customers" = Contact).
2. **Prefer extending standard objects** when the noun maps cleanly — customers on Account/Contact, deals on Opportunity, tickets on Case. Only spin up a custom object when the semantics truly differ.
3. **Always anchor every new custom object to a person or organization.** Demos almost always start from a customer record — the SE walks in, opens an Account or Contact, and drills into the related lists. A custom object with no path back to Account/Contact is an orphan in the demo. Default rules:
   - **Person-flavored objects** (anything that represents an individual's activity, holding, or relationship — `Financial_Goal__c`, `Authorization__c`, `Care_Plan__c`, `Loyalty_Activity__c`): emit a `Lookup(Contact)` field. Name it after the role (`Patient__c`, `Member__c`, `Member_Contact__c`).
   - **Org-flavored objects** (anything that represents a business-level record — `Loan_Application__c`, `Service_Contract__c`, `Branch__c`, `Engagement__c`): emit a `Lookup(Account)` field. Name it after the role (`Customer__c`, `Client_Account__c`, `Borrower__c`).
   - **Either-or objects** (could attach to a person or an org depending on the deal — `Policy__c`, `Order__c`, `Case`-like records): emit *both* lookups, mark one as the primary in `review.md`, and let the SE decide.
   - **Junction / child-only objects** that already have an MD parent which itself anchors to Account/Contact: skip the redundant lookup. The path back exists through the parent.
   - **Standard-object extensions** (adding fields to Account, Contact, Opportunity, etc.): no anchor needed — they *are* the anchor.

   This is *almost always* desirable but **not absolute**. Skip the anchor and flag in `review.md` with reasoning when:
   - The brief explicitly describes a system-level or admin-only object (`Audit_Log__c`, `Configuration__c`, `Reference_Code__c`).
   - The vertical doesn't have a "customer" concept (e.g. internal employee tools, manufacturing asset registries — though even these often anchor to Account for the operating company).
   - The object already has an MD parent that anchors to Account/Contact (avoid double-anchoring).

   When unsure, lean toward emitting the lookup and mark ⚠ in `review.md` for SE review.
4. **Name fields:** use `AutoNumber` with a vertical-appropriate prefix for transactional objects (claims, orders, applications — `CLM-{00000}`, `ORD-{00000}`). Use `Text` for naming-entity objects (Household, Project, Program).
5. **Sharing model:** default `ReadWrite`. Use `Private` only if the brief explicitly calls out confidentiality or the object holds sensitive data (compensation, medical, legal).
6. **Plural labels:** generate correctly — `Opportunity` → `Opportunities`, `Policy` → `Policies`, `Claim` → `Claims`. Never just append `s`.
7. **API names:** PascalCase singular + `__c` suffix. Max 40 chars including `__c`. Stable across label rewrites.

### Field-level
1. **Type comes from the noun + usage, not the label.** "Amount" → Currency, "Date of Birth" → Date, "Is Active" → Checkbox, "Score" → Number(3,0) or Percent, "Email" → Email, "Phone" → Phone, "Website" → Url.
2. **Required fields sparingly.** Only mark required when the demo would literally break without it (e.g. the lookup the child record hangs off). Demo orgs with aggressive required-field rules are miserable to click through.
3. **Lookup vs Master-Detail (planning decision):** use MDR when the child cannot exist without the parent and you want rollup summary fields. Use Lookup otherwise. Default to Lookup when unsure — MDR is hard to undo. (XML constraints — no `<required>`, no `<deleteConstraint>`, no `<lookupFilter>` on MD; sharingModel flips on parent — are owned by `generating-custom-field`.)
4. **Picklist values:** generate 3-6 values per picklist, vertical-appropriate. Use `picklist-generator`-style rules (real terminology, meaningful ordering, one default). Flag the field for deeper picklist refinement if the vertical needs it.
5. **Roll-Up Summary fields (actively propose when applicable). Master-Detail required.** Roll-Up Summary fields can ONLY be emitted on parents whose relationship from the child is `<type>MasterDetail</type>`. **Never** propose a Roll-Up Summary on a parent whose child relationship is a `Lookup` — Salesforce rejects the field at deploy with *"Roll-Up Summary requires a Master-Detail relationship"*. Before emitting any rollup, verify the underlying relationship is MD; if it's a Lookup, either (a) drop the rollup entirely, (b) flag it as ⚠ and ask the SE if the relationship should be converted to MD (rare; MD is hard to undo), or (c) replace with a formula field if the SE confirms a single-record-derived value works.

   When the relationship IS Master-Detail: scan the brief for an aggregation noun on the parent and emit a Roll-Up Summary if applicable. Operation mapping:
   - *"total / sum / aggregate"* → `sum` (requires summarized field on child)
   - *"count of / number of"* → `count` (no summarized field needed)
   - *"earliest / first / next"* → `min` (typically on a Date field on child)
   - *"latest / most recent / highest / max"* → `max`
   Common demo-relevant rollups: parent `Account.Open_Opportunity_Amount__c` (sum of child Opp.Amount), `Household__c.Total_AUM__c` (sum of Account.AUM__c), `Member__c.Open_Claim_Count__c` (count of Claims), `Order__c.Earliest_Due_Date__c` (min of Line_Item.Due_Date__c). Type the rollup field with the result type (Currency for sum-of-currency, Number for count, Date for min/max-of-date). Cap one rollup per child→parent relationship by default unless the brief implies more. The XML rules (qualified `ChildObject__c.Field__c` format, no `<precision>`/`<scale>`/`<length>`, no `<summarizedField>` for `count`) are owned by `generating-custom-field`.
6. **Formula fields (only when the brief explicitly implies derivation).** Propose a formula field only when the brief names a derived value or computed display:
   - *"Days to Close"*, *"Days Since Created"* → Date math, result type Number.
   - *"Full Name"*, *"Display Name"* → Text concat of two existing fields.
   - *"Is High Risk"*, *"Is Past Due"* → Checkbox from a numeric/date threshold.
   - *"Effective Rate"*, *"Margin Percent"* → simple arithmetic, result type Currency or Percent.
   - **Persona-anchor formulas (emit proactively when the object has a Lookup to a related User-bearing record).** When the demo narrative implies a persona-filtered view and the persona is anchored *one Lookup hop away* (e.g. an `Appointment` whose `Doctor__c` Lookup points to `Staff__c`, which has a `User__c` Lookup to `User`), emit a single-hop formula field that exposes the user ID directly: `Doctor_User__c = Doctor__r.User__c` (Text formula, result type Text). Same pattern for `Patient.Primary_Doctor_User__c = Primary_Doctor__r.User__c`.

     **What the formula does NOT do:** it does NOT enable `$User.Id` filtering in ListView XML — Salesforce restricts `$User.Id` to formula fields and Mobile Configuration filters, never as a ListView `<value>` literal. **For "My X" views, use `<filterScope>Mine</filterScope>` with the persona owning the record, not a formula-driven filter.** **What the formula IS useful for:** referencing in *other* formula fields, in validation rules, in reports, in workflow/flow conditions, and as a UI-edited filter the SE can apply post-deploy. Surface in `review.md`: *"Emitted `<Field>_User__c` formula for downstream use; persona list views should use `Mine` scope and demo data must set `OwnerId` per persona."*
   Do **not** propose formulas that reference fields that don't exist in this emission, cross multiple lookups (other than the single-hop persona-anchor pattern above), or use complex multi-function logic — flag those as ⚠ in `review.md` for the SE to add manually. The XML rules (`<![CDATA[…]]>` wrapping, no `<returnType>` tag, `<formulaTreatBlanksAs>` decision, function-specific gotchas like `ISPICKVAL` vs `==` for picklists) are owned by `generating-custom-field`.
7. **Validation rules:** out of scope. Surface a follow-up prompt to the SE — do not generate.
8. **Length / precision / scale (planning defaults):** Text(255) unless clearly short (Text(80) for names, Text(40) for codes), Currency(16,2), Number(18,0) for counts, Percent(5,2). (Hard XML constraints — `precision ≤ 18`, `scale ≤ precision`, TextArea fixed at 255 — are owned by `generating-custom-field`.)
9. **Field counts per object:** default cap 10 custom fields per object. Prioritize fields that *drive the demo narrative* over completeness. A demo org with 40 fields per object is unusable. Roll-Up Summary and formula fields count toward the cap.
10. **API names:** PascalCase + `__c`. Max 40 chars. Prefer `Aum__c` over `Assets_Under_Management_Usd__c`. (Reserved-word avoidance — `Order`, `Group`, `Select`, etc. — is owned by `generating-custom-object`/`generating-custom-field`.)

### Vertical flavor calibration and field-name-driven heuristics

Vertical-specific terminology (banking → households/loans, health → members/claims, retail → orders/stores, etc.) and field-name-pattern → type mappings (`*_Amount` → Currency, `Is_*` → Checkbox, `Total_*` → Roll-Up Summary candidate, etc.) live in `references/vertical-and-field-name-calibration.md`. Read that file when calibrating to a vertical or inferring a field type from its name. Treat the reference as starting points, not hardcoded answers — always generate fresh based on the specific brief.

## Guardrails

- **Never deploy, commit, or push.** Generate files, print the deploy/import commands, stop.
- **Never generate flows, triggers, Apex, LWC, or approval processes.** Flag as follow-up if the narrative needs them.
- **Never generate validation rules.** Out of scope here — surface a follow-up prompt to the SE so they can opt in.
- **Never generate reports or dashboards.** Out of scope across the skill set.
- **Always anchor net-new custom objects to a person or organization** unless the object is admin/system-only or already anchors transitively through an MD parent. See Object-level rule 3 for the full decision tree. Skipping the anchor must be a deliberate, ⚠-flagged decision in `review.md`, never a silent omission.
- **Always mirror the project's API version**, never hardcode. Read `sfdx-project.json` `sourceApiVersion` first; fall back to existing `package.xml`/metadata files; ask the SE if none exist. Note the source in `review.md`.
- **Always emit `External_ID__c`** on every net-new custom object using the exact template in "Always emit External_ID__c on every net-new custom object". This is infrastructure, not narrative — does not count toward `max_fields_per_object`, never appears in the field table or ERD. Skip only for standard-object extensions, existing custom objects that already have it, or when the SE explicitly opts out.
- **Always generate a System Admin access artifact** granting full CRUD + viewAll/modifyAll on every net-new object, read+edit FLS on every net-new field (including `External_ID__c`), and `DefaultOn` tab visibility on every net-new tab. In BRIX projects with qx installed, run `qx utils access-checker`; otherwise emit `profiles/Admin.profile-meta.xml` manually. Never skip — net-new metadata without explicit Admin permissions is invisible to the SE post-deploy. See "Always grant System Admin full access" for the full rule and template.
- **Always prefix net-new API names with the prefix resolved in pre-generation Q2** (default `AI_`; configurable to custom prefix or no prefix). Apply to net-new custom object API names, net-new custom field API names (on both custom and standard objects), and Roll-Up Summary / formula field API names. Do not prefix labels, plural labels, relationship labels, standard objects/fields, or the `External_ID__c` template field. Cross-references (`referenceTo`, `summarizedField`, `summaryForeignKey`, formula expressions, ERD, `package.xml`) must use the prefixed names. Note the resolved prefix in `review.md`.
- **Roll-Up Summary fields are in scope** — emit them when an MD relationship was just created and the brief implies aggregation on the parent (see Field-level rule 5).
- **Formula fields are in scope but narrow** — emit only when the brief explicitly implies derivation (see Field-level rule 6). Flag complex multi-function formulas, formulas that reference fields not in this emission, or formulas that cross multiple lookups as ⚠ and let the SE add manually.
- **Never create more objects than `max_objects`** (default 5) without explicit confirmation. Extra nouns in the brief get listed as "considered but omitted" in `review.md`.
- **Never create more than `max_fields_per_object`** (default 10) without explicit confirmation. Demo orgs do not need 40-field objects.
- **Never modify standard objects beyond adding custom fields.** No standard-field proposals, no standard-picklist edits.
- **Never use prospect or customer names** in object/field names or picklist values. The demo will be reused.
- **Never include PII-as-identifier** in labels (SSN as a label, full DOB in an object name). If the demo needs sensitive fields, flag them and note handling in the review doc.
- **Never silently replace an existing schema in `extend_existing` mode.** New objects/fields are additive; diffs surface in `review.md`.
- **Never propose Master-Detail into a standard object** the SE cannot convert (e.g. can't MDR into User). Use Lookup.
- **Never generate dependent picklists, record types, or page layouts.** Out of scope — flag in `review.md` and surface a plain-language follow-up prompt to the SE if the brief implies persona/variation needs ("want different layouts per persona?").
- **Never invent a vertical.** If the brief does not imply one and the SE did not specify, ask before generating values that commit to one.
- **Never skip the existing-metadata inventory.** If no schema source was provided, ask the SE whether the org is empty before generating. Do not assume.
- **Never emit metadata that duplicates an existing custom object/field** when a reuse candidate exists. Surface the candidate in `review.md` and let the SE decide.
- **Never modify existing metadata** (rename, retype, change sharing model, overwrite picklist values). Only additive changes — new fields on an existing custom object are OK; touching anything already there is not.
- **Never skip tab emission for a net-new custom object.** A tab-less object is invisible in the app navigator — that's an incomplete demo. Always include the `CustomTab` in `package.xml`.
- **Never emit a tab for a reused object that already has one.** Check the inventory; duplicate tabs on the same object will fail to deploy.
- **Never emit tabs for standard objects** (Account, Contact, etc.). They already have tabs.

## Content this skill must produce

### Tabs
- **Emit one `CustomTab` per net-new custom object.** Never skip — a custom object without a tab is invisible in the app navigator, which is an incomplete demo.
- **Reuse existing tabs.** If the inventory shows a `CustomTab` already exists for an object being reused, do not emit a duplicate. Flag if the existing tab is hidden and the demo needs it visible — but do not modify it.
- **Motif/icon selection (planning decision — this skill's job).** Pick a motif that matches the vertical and object purpose. Use a *unique* motif per object — do not default every tab to the same icon. Calibration table (use as reference, vary per object):
  - Banking / Wealth → `Custom67: Dollar`, `Custom50: Money Bag`, `Custom28: Piggy Bank`.
  - Health → `Custom52: Heart`, `Custom91: Stethoscope`, `Custom18: First Aid`.
  - Retail → `Custom66: Cart`, `Custom17: Flag`, `Custom40: Shopping Bag`.
  - Manufacturing → `Custom93: Tools`, `Custom32: Gear`, `Custom83: Wrench`.
  - Insurance → `Custom48: Shield`, `Custom25: Lock`, `Custom47: Safe`.
  - Telco → `Custom69: Phone`, `Custom27: Lightning`, `Custom11: Bell`.
  - Public Sector / Nonprofit → `Custom19: Flag`, `Custom84: People`, `Custom78: Handshake`.
  - Generic fallback → `Custom20: Star` or `Custom73: Pencil`.
- **XML shape is owned by `generating-custom-tab`.** Object tabs allow only `<customObject>true</customObject>` + `<motif>` + optional `<description>` — *no* `<label>`, no `<sobjectName>`, no `<fullName>`, no `<tabVisibility>`, no `<isHidden>`. Profile-level visibility is configured in permission sets / profiles, not in the CustomTab XML. The filename (e.g. `Loan_Application__c.tab-meta.xml`) drives the API name.
- **Do not emit tabs for standard object extensions.** Only net-new custom objects get tabs; adding fields to Account/Contact/etc. does not need a tab.

### Salesforce metadata XML (delegation)
- Well-formed `CustomObject`, `CustomField`, and `CustomTab` metadata per Salesforce Metadata API.
- **XML shape and required/forbidden elements are owned by the afv-library skills** (`generating-custom-object`, `generating-custom-field`, `generating-custom-tab`). This skill supplies the *content*; those skills enforce the *wrapping*. See "XML emission is delegated to forcedotcom/afv-library" near the top of this file.
- **Content this skill must produce for every emitted file** (afv enforces the XML wrapping; this skill must never leave these blank):
  - **Object content:** label, pluralLabel (correctly pluralized — `Policy → Policies`, `Opportunity → Opportunities`, never just `+s`), name-field decision (Text for naming entities; AutoNumber with vertical-appropriate prefix like `CLM-{0000}`, `LOAN-{0000}` for transactional objects), sharingModel choice (default `ReadWrite`; **emit `<sharingModel>ControlledByParent</sharingModel>` directly whenever the object has at least one Master-Detail child field** — afv-library will flip it on emission, but emitting the correct value up-front avoids a deploy error if afv is missing or the flip misfires), description (one sentence, demo-purpose-focused — *what is this object for in this demo*).
  - **Field content:** label, type decision (from field-name-driven heuristics below), populated `<inlineHelpText>` (≤255 chars, end-user-facing — see help-text-writer rules above), populated `<description>` (admin-facing — see help-text-writer rules above), and for picklists: a fully populated value set with 3-6 values (6-12 for multi-select), exactly one default, vertical-appropriate terminology, meaningful ordering (see picklist-generator rules above). For relationship fields: target object (referenceTo), relationship label, plural relationship name in PascalCase.
  - **Tab content:** the motif string (vertical-appropriate — see "Tabs" below for the calibration table). afv's allowlist for object tabs is strict: `<customObject>true</customObject>` + `<motif>` + optional `<description>` only — do not propose any other tags.
- Never produce a field with empty help text, empty description, or empty value set. If you cannot write something meaningful, mark ⚠ in `review.md` and write conservative text — do not leave the content blank.

### package.xml
- Not emitted. The skill writes directly into `force-app/main/default/`; deploy uses `--source-dir` or source tracking. The project's existing `package.xml` (if any) is left untouched.

### erd.mmd
- Mermaid `erDiagram` syntax.
- Show cardinality (`||--o{`, `}o--||`) and relationship label (e.g. `"has"`, `"belongs to"`).
- Include standard objects referenced (Account, Contact, User) in italics or with a comment so the SE sees them.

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
2. One-line summary per object: *"Household__c — 6 fields, Lookup to Account, AutoNumber name (HH-{00000})."*
3. Any ⚠ flags (ambiguous inferences, out-of-scope requests, vertical uncertainty, objects considered but omitted).
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
   Or if the project has source tracking enabled: `sf project deploy start --target-org <alias>`
5. Suggest next steps as **user prompts, not skill names** — frame each as something the SE can ask for. Never expose internal skill names (`/layout-generator`, `/list-view-generator`, etc.) in chat output. Pick from the list below based on what the brief implied:
   - **If the brief implies variation across personas, product lines, customer segments, or process stages:**
     > *"Want different page layouts and record types per persona / product line? Tell me which axis to vary on (e.g. 'loan officer vs underwriter view', 'consumer vs commercial loans') and I'll add them."*
   - **If a persona or narrative axis is in scope** (the SE will open the demo and want filtered records in view):
     > *"Want list views so the demo opens with the right records (e.g. 'My Open Loans', 'Claims In Review')? Tell me the personas and the views each should land on."*
   - **If the schema has more than one custom object** (the SE will want a branded app shell rather than navigating via the generic Sales or Service app):
     > *"Want a custom Lightning App so the demo opens to a branded nav bar with the right tabs in demo-flow order? Tell me the app name and branding colour (or I'll suggest one for your vertical)."*
   - **If the demo narrative implies one-click actions** (status transitions like approve/decline, creating child records like documents/notes, or quick data capture like logging visits):
     > *"Want quick actions on the record page action bar (e.g. 'Approve', 'New Document', 'Log Visit') for one-click demo polish? Tell me which actions each persona needs."*
   - **If the demo could benefit from data guardrails** (any narrative beat that hinges on a rule firing, or fields where bad data would embarrass — negative amounts, missing close reasons, claims without authorizations):
     > *"Want validation rules to enforce the demo narrative (e.g. 'can't close without a close reason', 'loan amount must be positive', 'authorization required before claim pays')? Tell me which behaviors to guard."*
   - **Only if a picklist field was ⚠-flagged** (ambiguous vertical, SE wants more values than the default, dependent picklist needed):
     > *"The picklist values on `<Field>` are a first-pass — want me to refine them for `<vertical>` or expand the value set?"*
     Do not surface this prompt for picklists that were populated cleanly.
   - **Only if a field was ⚠-flagged for ambiguous purpose, OR the SE wants to polish pre-existing fields this skill did not touch:**
     > *"The help text on `<Field>` is conservative because the purpose was ambiguous — want me to refine it once you confirm what the field is for?"*
     Do not surface this prompt for newly-generated fields that were populated cleanly.

   If nothing was flagged and the brief did not imply variation or a persona axis, do not append any follow-up prompts.

Do not auto-commit, auto-push, or auto-deploy.

## Failure modes to avoid

- **Generating a generic e-commerce model for a wealth demo.** Vertical terminology matters — `Household` not `Customer Group`, `AUM` not `Total Spend`.
- **Over-modeling.** A 12-object graph for a 30-minute demo narrative is unusable. Cap at what the story needs.
- **Required-field overload.** Demos break when every field is required. Reserve required for truly load-bearing fields.
- **Parallel custom objects that shadow standards.** Proposing `Customer__c` when Account/Contact would work is a common miss — extend the standard first.
- **Orphan custom objects with no anchor to Account/Contact.** Demos open from a customer record and drill into related lists. A custom object that doesn't lookup to Account or Contact (directly or transitively through an MD parent) breaks the demo flow — the SE has nowhere to navigate from. Always anchor unless explicitly system-only (see Object-level rule 3).
- **Master-Detail into objects the SE cannot MDR into** (User, standard objects where MDR isn't allowed). Default Lookup when unsure.
- **Fields that duplicate standard ones.** Don't propose `Account_Name__c` on Account — that's `Name`.
- **Invented picklist values that are stale in 6 months.** Avoid year-stamped or campaign-specific values — keep them evergreen.
- **Silent vertical assumptions.** If the brief is vague ("financial services"), ask banking vs wealth vs insurance before committing — they diverge sharply.
- **Generating flows or validation rules the SE didn't ask for.** Stay in the field/object lane (Roll-Up Summary and narrow formulas are in scope; everything else — flows, validation rules, reports, dashboards, automations — is out of scope).
- **Losing the SE's existing schema.** Only additive changes to existing custom objects — never rewrite what's already there.
- **Shadow objects.** Creating `Household__c` when `Family_Group__c` already models the same concept clutters the org. Always inventory first and propose reuse.
- **API-name collisions.** Emitting a `Status__c` field on `Claim__c` when one already exists would overwrite on deploy. Always cross-check new field API names against the inventory.
- **Assuming the org is empty.** A blank demo org is the exception, not the default. If no schema source was provided, ask before generating.
- **Emitting half-built fields and deferring polish to follow-up.** Every new field must ship with populated help text, description, and (for picklists) values. Suggesting picklist or help-text refinement to the user is only acceptable when explicitly flagged with ⚠ — never as the default output.
- **Surfacing internal skill names in chat output.** Never tell the SE to "run `/layout-generator`" or "use `/picklist-generator`" — they should not need to know skill names exist. Frame follow-ups as plain prompts the SE can send back ("want different layouts per persona?"), not as skill commands.
- **Suggesting picklist or help-text refinement unconditionally** at the end. Those follow-ups signal that this skill left work undone; only surface them when a flag actually warrants it.
- **Invisible objects.** Emitting a custom object without a `CustomTab` means the SE sees it in Setup but not in the UI navigator — they'll discover it mid-demo. Always emit tabs for net-new custom objects.

## Workflow-level approval and specialist handoff

When the SE approves a metadata plan, treat that as approval for the agreed schema-generation workflow: inventory, local file generation, review artifact creation, and validation. Re-ask before deploying, committing, pushing, changing the target org, or expanding beyond the approved object and field scope. For parallel work, hand a Salesforce metadata specialist the target project, source API version, approved objects and fields, naming prefix, access strategy, afv-library skills to use for XML correctness, and expected `review.md` contents.

## Project state tracking

Use `project-state-tracking` for every metadata generation run. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing files, and record what was asked for, what was agreed, decisions, generated metadata and review artifacts, validation, current state, and next actions before handoff.

## Gotchas

Non-obvious environment facts that bite users:

- **afv-library is strongly recommended.** Before emitting any object/field/tab XML, check whether afv-library is installed (for example, the `generating-custom-field` skill is available in the current agent). If missing, ask the SE: *"forcedotcom/afv-library isn't installed. It owns the XML correctness rules for object/field/tab metadata — without it there's a higher chance of deploy errors (wrong enum names, MD sharing-model issues, reserved-word collisions, etc.). Want to install it first (`npx skills add forcedotcom/afv-library`) and then resume, or proceed anyway? If you proceed without it and hit deploy errors, just ask and I'll help debug."* Wait for the SE's choice. If they proceed without afv, continue normally and lean on the "Common deployment errors" section below.
- **`AI_` prefix consumes 3 chars of the 40-char API name budget.** When generating long names, the unprefixed root must fit in 37 chars. Shorten the root rather than truncating the prefix.
- **External_ID__c template is verbatim — never paraphrase.** The `<description>` text "This is used to consistently import data to a version of the SDO and translate data into other languages." is exact. Changing it breaks downstream data-import tooling.
- **Admin profile artifact is additive, not replacement.** `sf project deploy` merges fragments, and BRIX `qx utils access-checker` rewrites the generated Admin profile in `unpackaged/post` to match source metadata. Existing Admin customisations are preserved outside the generated fragment; never hand-edit generated access-checker output when rerunning the command will update it.
- **Master-Detail parent sharingModel auto-flips.** When a child gets an MD field, afv-library forces the parent's sharingModel to `ControlledByParent`. The skill plans MD relationships freely; the wrapping handles the constraint.
- **Plural labels are not auto-pluralised by Salesforce.** `Policy → Policies`, `Opportunity → Opportunities`. Salesforce blindly appends `s` if you don't supply pluralLabel. Always supply it explicitly.
- **Reserved API names** (`Order`, `Group`, `Select`, `Date`, `Number`, `Type`, `User`, `External`, `View`) cause silent deploy failures. afv-library's reserved-word list handles this — don't try to override.
- **Per-object ceilings — count before you generate, not after the deploy fails.** Salesforce enforces hard caps that the agent must respect when proposing additive metadata. For *every* object the plan touches (standard or custom), inventory the current count first via `sf org list metadata` or a `Tooling API` query, then check that `existing + proposed` stays under the cap. If a generation request would breach a cap, stop and surface the conflict in `review.md` rather than emitting metadata that will fail to deploy or silently exclude fields.
  - **Custom fields per object: 800** (Unlimited/Performance Edition). Lower editions are tighter — check edition before quoting the cap. Source: Limits.txt.
  - **Relationship fields per object: 30** (Lookups + Master-Detail combined). Plans that anchor many custom objects to `Account` or `Contact` burn this fast. Source: Limits.txt.
  - **Roll-Up Summary fields per object: 25.** Auto-emitting rollups on `Total_*` / `Count_*` fields can blow this quickly on parent objects. Source: Limits.txt.
  - **Fields to Track History per object: 50.** If the brief implies history tracking, do not exceed this when selecting fields. Source: Limits.txt.
  - **Spanning relationships per object: 15** (unique relationships referenced in a single formula/object context). Affects formula fields that traverse multiple lookups. Source: Limits.txt.
  - **Filtered lookups per object: 15.** Limits how many lookup fields can carry filter criteria. Source: Limits.txt.
  - **External IDs per object: 5–800 (varies by edition).** This skill emits `External_ID__c` on every net-new object; on objects that already have several external IDs, verify headroom before generating. Source: Limits.txt.

## Common deployment errors (and how to avoid them)

These are real `sf project deploy start` failures we've seen. Items 1–2 are owned by afv-library when installed; item 3 is owned by this skill regardless.

1. **Roll-Up Summary `<type>` is `Summary`, not `RollupSummary`.** afv-library `generating-custom-field` knows this; without afv, easy to get wrong. Error: *"'RollupSummary' is not a valid value for the enum 'FieldType'"*.
2. **Master-Detail child's parent must have `<sharingModel>ControlledByParent</sharingModel>`.** afv auto-flips this when an MD field is added; without afv, you get *"Cannot set sharingModel to ReadWrite on a CustomObject with a MasterDetail relationship field"*.
3. **Profile XML elements must be grouped by type, not interleaved per object.** The `Profile` XSD requires all `<fieldPermissions>` together, then all `<layoutAssignments>`, then all `<objectPermissions>`, then all `<tabVisibilities>`. Alphabetical within each group is safest. Interleaving (e.g. one object's permissions then the next object's permissions) produces *"Element objectPermissions is duplicated at this location in type Profile"*. afv-library does **not** own profile XML. In BRIX projects, prefer `qx utils access-checker`; otherwise this skill must emit `profiles/Admin.profile-meta.xml` with the correct grouping.
4. **Never emit `<fieldPermissions>` for required-by-design fields.** Salesforce rejects FLS on Master-Detail fields, Name fields, and any field with `<required>true</required>` in its own metadata. Error: *"You cannot deploy to a required field: <Object>.<Field>"*. Skip these fields entirely from the Admin profile fragment — see the `<fieldPermissions>` rule under "Always grant System Admin full access" for the full skip list.
5. **Roll-Up Summary fields require Master-Detail, not Lookup.** Emitting a Roll-Up Summary on a parent whose child relationship is a `Lookup` fails with *"Roll-Up Summary requires a Master-Detail relationship"*. Before emitting any rollup, verify the child relationship's `<type>` is `MasterDetail`. If it's `Lookup`, drop the rollup or flag for SE review. See Field-level rule 5.

## Examples

**User:** "Build a data model for a wealth manager tracking households and goals."

Inventory existing objects, propose Account/Contact-anchored custom objects, add picklists and help text, generate object/field/tab metadata, and produce `review.md` before deploy.

**User:** "Add validation rules to this schema."

Do not use this skill for validation rules. Surface `validation-rule-generator` as the follow-up skill.

For version history, see [`README.md`](README.md#version-history).
