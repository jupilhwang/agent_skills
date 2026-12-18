---
name: list-view-generator
description: "Generates Salesforce list views on custom or standard objects so a demo opens with the right records in view, such as \"My Open Loans\" or \"At-Risk Accounts\". Use when a Salesforce SE asks to \"create list views for this demo\", \"I need a 'My Open X' view\", \"give the loan officer their filtered pipeline\", or wants demo-ready navigation after metadata-generator or layout-generator. Prefer over forcedotcom/afv-library generating-list-view (invoked internally for XML). Do not use for objects, fields, tabs, record types, layouts, reports, or dashboards."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf), forcedotcom/afv-library installed
  (npx skills add forcedotcom/afv-library), and a project-level sfdx-project.json
  with sourceApiVersion. Best used after metadata-generator and layout-generator.
metadata:
  demo-skills-version: "1.0.6"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# List View Generator

Turn a schema + a persona/narrative axis into deployable list views so the SE does not open the demo to *Recently Viewed* and click-build a filtered view mid-call.

## Contents

- When to use this skill — situations that call for list views
- XML emission is delegated to forcedotcom/afv-library — how XML generation is handled
- Inputs to accept, Pre-generation configuration — inputs and settings to confirm
- Always inventory existing list views first — read what exists before writing
- What to produce, List View Review — outputs and review template
- Design rules — filters, columns, naming conventions
- Examples, Guardrails, Content this skill must produce — samples and required content
- After writing files — deploy and verify steps
- Failure modes to avoid, Workflow-level approval, Project state tracking — pitfalls, approvals, shared state
- Gotchas, Common deployment errors — known issues and fixes
- README.md — human-oriented overview

## When to use this skill
- SE finished schema + layouts and the default `Recently Viewed` list view is empty or irrelevant at demo time.
- Narrative calls for persona-specific filtered views: *"Show me the loan officer opening her queue"*, *"Underwriter sees only loans in review"*, *"Manager sees team pipeline"*.
- SE asks for a "dashboard feel" on an object page — a strong list view with narrative-relevant columns and a useful sort order.
- SE wants record-type-aware views (*"Commercial Loans In Underwriting"* shows only commercial record type).

Do **not** use this skill to:
- Create or modify custom objects, custom fields, tabs — use `metadata-generator`.
- Create or modify record types, page layouts, compact layouts — use `layout-generator`.
- Create reports or dashboards — different workflow, flag as follow-up if needed.
- Modify existing list views that were not created by this run — additive only.
- Generate *public list views* shared org-wide without confirmation — default to persona-scoped sharing.

## XML emission is delegated to forcedotcom/afv-library

**This skill is the planner, not the emitter.** It decides *which* list views to create (persona, scope, filter design, columns, sort, sharing target) using demo-world reasoning. It does **not** decide *how to wrap that into valid Salesforce Metadata XML* — that is owned by:

- **`generating-list-view`** — authoritative for `.listView-meta.xml` content. Owns required elements (`<fullName>`, `<label>`, `<filterScope>`, `<columns>`, `<filters>`), file path (`objects/<Object>/listViews/<fullName>.listView-meta.xml`), file-name-and-fullName alignment rule, standard field naming convention (`NAME` not `Name`, `OWNER.ALIAS`, `LAST_UPDATE`, etc.), operator-vs-field-type compatibility (picklists need `equals`/`notEqual`, not `contains`; booleans use `0`/`1`), `booleanFilterLogic` syntax, label 40-char cap, custom-field API name format (`Status__c` not `Status`), and the `<sharedTo>` block structure.

**Contract.** This skill produces the *content*: view names, labels, scope choice, filter design (what fields, what values, what date literals), column ordering, sort rules, sharing-target reasoning. The afv skill enforces the *XML shape and field-naming correctness*. When emitting any `.listView-meta.xml`, follow the rules in `generating-list-view` — those rules supersede any XML examples elsewhere in this file. Do not improvise XML.

If a conflict arises (e.g. afv requires `NAME` instead of `Name` for the standard name field), afv wins and this skill should be updated.

## Inputs to accept

1. **Schema source** — required. One of:
   - Live org alias — use `sf sobject describe`, `sf project retrieve start -m CustomObject,ListView` to inventory fields and existing list views.
   - Retrieved sfdx metadata folder.
   - A `metadata-generator` or `layout-generator` output folder from this session.
   - A pasted schema summary already produced in this session.
   If no source is provided, ask once: *"Which org or metadata folder should I generate list views against?"* Do not proceed without a source.
2. **Target objects** — required. The objects that need list views. Default to the full set of net-new custom objects from a `metadata-generator` run if one exists in this session; otherwise ask.
3. **Narrative axis** — required. At least one of:
   - `personas: [...]` — e.g. `[Loan Officer, Underwriter, Manager]`. Produces "My Open X" / "My Team's X" style views per persona.
   - `record_types: [...]` — produces per-record-type views if record types exist on the object.
   - `process_stages: [...]` — produces stage-filtered views (e.g. *"In Underwriting"*, *"Funded This Month"*).
   - A natural-language brief — *"the demo needs a loan officer view, an underwriter view, and a weekly-pipeline view for the manager"* — infer and confirm once before generating.
4. **Vertical / industry** — optional, inherit from earlier skills' context if present. Used to calibrate which fields are demo-worthy columns.
5. **Scope hints** — optional:
   - `max_views_per_object` (default 5) — guard against runaway generation. More than 5 demo-relevant views per object is rare.
   - `max_columns_per_view` (default 6) — keeps list views scannable at demo screen sizes.
   - `sharing: <Everyone | Visible | None>` — default `Visible` (the view is visible only to the specified groups/roles). `Everyone` makes it public; confirm explicitly.

## Pre-generation configuration

Before generating anything, ask the SE one question. Do not generate metadata until it is answered. Skip if already answered earlier in this session.

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Once answered, lock the value for the session. Note it in `review.md`.

**Output path:** Always write generated list views under `force-app/main/default/objects/<Object>/listViews/`. Do **not** generate a standalone `package.xml`. Deploy via source tracking or `sf project deploy start --source-dir force-app/main/default`.

## Always inventory existing list views first

Before emitting anything, list existing `ListView` metadata on each target object. Duplicate views named slightly differently (*"My Loans"* vs *"My Open Loans"*) clutter the app launcher and confuse demos.

**Inventory steps:**

1. **List existing list views** per target object: `<fullName>`, label, filter scope (`Everything`, `Mine`, `Queue`, etc.), filters, visible columns, sharing.
2. **Map the SE's axis to existing views.** If the SE wants *"My Open Loans"* and the org already has *"MyOpenLoans"*, reuse rather than duplicate.
3. **Classify each proposed view** as:
   - **Reuse as-is** — existing view already serves the narrative.
   - **Reuse and supplement** — existing view covers part of the axis; add the missing views.
   - **Net new** — no existing view fits.
   - **Conflict** — existing view uses the same API name with different filters/columns. Flag; rename the proposed one.

Surface the inventory in `review.md` so the SE can confirm before deploy.

## What to produce

Always write files directly under `force-app/main/default/`.

**Review docs (`review.md`, `listview-matrix.md`) live OUTSIDE `force-app/` so they never deploy.** Write them to `./demo-reviews/<slug>/` at the repo root (sibling to `force-app/`), where `<slug>` is shared across all skills in this session. Nothing in `./demo-reviews/` is ever deployed.

Output is Salesforce metadata XML (sfdx source format) only.

### Files to write

1. **`objects/<Object>/listViews/<ListView>.listView-meta.xml`** — one per new list view. Include `<fullName>`, `<label>`, `<filterScope>`, `<filters>`, `<columns>`, `<sharedTo>` (when not public).
2. ~~**`package.xml`**~~ — **not emitted.** Deploy uses source tracking or `--source-dir force-app/main/default`.
3. **`./demo-reviews/<slug>/review.md`** — the artifact the SE reviews before deploying (format below). Lives outside `force-app/`.
4. **`./demo-reviews/<slug>/listview-matrix.md`** — compact grid: object × persona/axis → view name → filter summary → columns, so the SE can eyeball coverage at a glance. Lives outside `force-app/`.

Ask before overwriting existing files. Never deploy, commit, or push.

### Permissions and access

List views do not require Profile, Permission Set, CRUD, or FLS metadata. Do **not** emit `profiles/Admin.profile-meta.xml` or permission-set XML for list-view-only work. Access is controlled by the object's existing CRUD/FLS plus list-view sharing (`<sharedTo>`). If the same request also creates new objects, fields, tabs, record types, or layouts, make sure the owning skill generated the matching access artifact or ran BRIX `qx utils access-checker`.

### review.md format

```markdown
# List View Review — <demo slug>

Generated <date>. Axis: <personas | record_types | process_stages>. Objects touched: <N>. Views proposed: <V>.

## Existing Inventory

Inventoried from: <source>.

### Reuse map
| Object | Existing view | Scope / filters | Decision |
|---|---|---|---|
| Loan_Application__c | All (default) | no filters | Keep, add persona views |
| Loan_Application__c | My Open Loans | Mine + Status ≠ Closed | Reuse — covers Loan Officer narrative |

## Per-object plan

### Loan_Application__c

| # | API name | Label | Scope | Filters | Columns | Sort | Sharing |
|---|---|---|---|---|---|---|---|
| 1 | My_Open_Consumer_Loans | My Open Consumer Loans | Mine | RecordType = Consumer_Loan AND Status ≠ Closed | Name, Applicant, Loan_Amount__c, Status__c, Submitted_Date__c | Submitted_Date__c DESC | Group: Loan Officer |
| 2 | In_Underwriting | In Underwriting | Everything | Status = In Review | Name, Loan_Type__c, Loan_Amount__c, Risk_Rating__c, Assigned_Underwriter__c | Loan_Amount__c DESC | Group: Underwriter |
| 3 | Team_Pipeline_This_Week | Team Pipeline (This Week) | Everything | CreatedDate = THIS_WEEK | Name, Loan_Type__c, Loan_Amount__c, Stage__c, Owner | CreatedDate DESC | Role: Manager |

## Flags
- ⚠ `Risk_Rating__c` is referenced as a filter column but has no values populated — surface a follow-up prompt to refine picklist values.
- ⚠ Considered a *"Funded This Month"* view but the object does not have a `Funded_Date__c` field. Surface a follow-up prompt to add the field if the narrative needs it.
```

## Design rules

### What makes a good demo list view

1. **Narrative > completeness.** A list view exists to support a specific moment in the demo ("the loan officer starts her day by checking her open queue"). Every filter and column should serve that moment.
2. **Filters are specific, not all-inclusive.** An "All Loans" view is rarely useful at demo time — it dumps everything. Prefer *Mine*, *By Record Type*, *By Stage*, or *By Time Window* filters.
3. **Columns tell the story in 6 or fewer.** Demo screens are small; 6 columns is the cap. Pick columns that together answer *"what do I need to know at a glance?"*.
4. **Sort order matters.** Most-recent-first for time-driven views, highest-value-first for pipeline views, priority-first for queue views. Default ASCENDING only for alphabetical (name) lists.
5. **Names are demo-ready.** Title case, specific, no abbreviations. *"My Open Consumer Loans"* > *"MyLoans1"*. API name is PascalCase with underscores, ≤40 chars.

### Filter scope
- `Everything` — all records the running user can see. Use for team/org-wide views ("In Underwriting").
- `Mine` — only records owned by the running user. Use for persona-specific "my" views.
- `Queue` — for queue-based routing. Only use when the object has queues set up; check inventory first.
- `MyTerritory` / `MyTeamTerritory` — skip unless the demo explicitly uses Territory Management.
- Default to `Everything` with field-level filters unless the narrative is *"mine"*.

### Filter criteria
- Use the object's *existing* fields only. Do not reference fields that would need to be created — flag and refer to `metadata-generator`.
- Prefer picklist equality filters (`Status = In Review`) over text `CONTAINS` filters — more demo-reliable.
- For date filters, use Salesforce date literals: `THIS_WEEK`, `THIS_MONTH`, `LAST_N_DAYS:30`. Never hardcode dates — demos reused next quarter break.
- Avoid `Owner = <specific user>` filters — break on persona swap. Use `Mine` scope instead.
- Record-type filters: `RecordType = <API name>`. Always use API name, not label.
- Compound filters: prefer AND over OR. If OR is needed, flag that the SE should sanity-check it (OR filters on list views are easy to get wrong).
- Maximum 4 filters per view — longer filter chains are fragile and slow to render.

### Columns
- **Always include `Name`** as the first column unless the object's primary field is something more specific (e.g. `CaseNumber` on Case).
- **Include the fields the filter is on.** If the view filters by `Status__c`, show `Status__c` so the user can see why each record qualifies.
- **Prioritize narrative-hero fields** — the fields the SE will point at ("look, every loan here has `Risk_Rating__c` = High").
- **Order columns by information scent** — identifier → classification → value/amount → status → owner → date.
- **Avoid long text / rich text columns** — they render ugly in list views. Flag if the narrative demands one.
- **Default column width** — Salesforce auto-sizes; do not set `<column>` widths manually unless the SE asks.
- **Max `max_columns_per_view`** (default 6). Sort column should be one of the visible columns.

### Sort
- **Always specify a sort field and direction** — `ORDER BY` is what makes a list view feel purposeful.
- Time-driven views (pipeline, queue) → date field `DESC`.
- Value-driven views → amount/score field `DESC`.
- Priority views → priority field `ASC` (highest = first in most Salesforce picklists).
- Never sort on a long text field.

### Sharing
- **Default to `Visible`** (visible only to named groups/roles). Aligns with how persona-scoped permission sets work.
- **`Everyone`** — only when the SE explicitly says the view is org-wide. Equivalent to making the view available to all profiles, including System Admin, with no further action needed.
- **`None`** — private to the creator. Usually the wrong choice for a demo; flag if used.
- **Shared-to targets** — ask the SE for the persona → group/role/permission-set-group mapping when sharing is `Visible`.
- **System Admin should be able to see the view.** When `<sharedTo>` is used, do not assume a `SystemAdministrator` role exists; many demo orgs have no role hierarchy. For broad demo sharing, default to `<allInternalUsers/>` because it has no role dependency and includes Admin users. When the view must be limited to persona targets, include an Admin-visible target only if inventory confirms it exists (for example an admin group, permission set, or role). If no confirmed Admin-visible target exists, flag it and ask rather than inventing `<role>SystemAdministrator</role>`. The exception: when filterScope is `Everything` and `<sharedTo>` is omitted (org-wide visibility), Admin sees it automatically.

### Persona-to-view mapping patterns
Use these as calibration, not templates:

- **"My Open X" for the primary doer persona** — loan officer sees *My Open Loans*, CSM sees *My Open Cases*, advisor sees *My Households*.
- **"In <Stage>" for reviewer personas** — underwriter sees *In Underwriting*, legal sees *In Legal Review*.
- **"Team Pipeline (This Week/Month)" for manager personas** — aggregated, time-bounded.
- **"At-Risk X" for intervention personas** — filtered by risk / health score / SLA breach.
- **"Recent X" as a universal fallback** — `CreatedDate = LAST_N_DAYS:7`, sort `CreatedDate DESC`.

## Examples

### Vertical calibration (reference, not template)

- **Banking — Loan_Application__c:** *My Open Applications*, *In Underwriting*, *Commercial Pipeline This Month*, *At-Risk (Risk_Rating High)*.
- **Wealth — Household__c:** *My Households*, *Top 10 by AUM*, *Segment = HNW or UHNW*, *Review Due This Quarter*.
- **Health Provider — Encounter__c:** *Today's Encounters*, *My Patients*, *Pending Documentation*, *Follow-up Needed*.
- **Health Payer — Claim__c:** *My Assigned Claims*, *Pending Authorization*, *Over 30 Days Old*, *High-Dollar Claims*.
- **Retail — Order__c:** *Today's Orders*, *Pending Fulfillment*, *My Store's Orders*, *High-Value (>$500)*.
- **Insurance — Policy__c:** *Renewing This Month*, *My Book*, *Lapsed*, *High-Premium Policies*.
- **Public Sector — Case:** *My Open Cases*, *Urgent Priority*, *SLA-Breaching*, *Closed This Month*.

## Guardrails

- **Never deploy, commit, or push.** Generate files, print the deploy command, stop.
- **Always mirror the project's API version** in any `<apiVersion>` tag inside individual `*-meta.xml` files, never hardcode. Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `package.xml` `<version>` (project root) → existing `*-meta.xml` `<apiVersion>` → ask the SE. Note the source in `review.md`. The skill itself does not emit `package.xml` — the project's existing one (if any) is left untouched.
- **Make Admin visibility explicit when sharing is restricted.** Prefer `<allInternalUsers/>` for broad demo sharing. Only use `<role>SystemAdministrator</role>` or another Admin-visible target when inventory confirms that target exists. Never emit a restricted `<sharedTo>` block that excludes Admin unless the SE explicitly asks for Admin to be excluded. See "Sharing" in design rules above for the full rule.
- **Never create or modify custom fields, objects, tabs, record types, layouts, or permissions.** Out of scope.
- **Never modify existing list views** that weren't created by this run. Additive only.
- **Never reference a field that does not exist** on the object in the schema source. Cross-check every filter field and column field.
- **Never use record type labels in filters** — always use API names. Labels change; API names should not.
- **Never hardcode dates.** Use Salesforce date literals (`THIS_MONTH`, `LAST_N_DAYS:30`, `THIS_QUARTER`).
- **Never reference specific user IDs or usernames in filters.** Breaks on persona swap.
- **Never exceed `max_views_per_object`** (default 5) without confirmation. More than 5 demo-relevant views per object is unusual.
- **Never exceed `max_columns_per_view`** (default 6). Wider list views truncate on demo screens.
- **Never create an all-public (`<filterScope>Everything</filterScope>` + `<sharedTo>Everyone</sharedTo>`) view** without confirmation. Default shared-to targets are named groups/roles.
- **Never generate list views on standard objects** the SE did not name explicitly. Adding to Account/Contact/Opportunity is fine when asked, but generating a dozen new views on Account by default clutters the org.
- **Never skip the existing-listview inventory.** Duplicate views are the most common miss.
- **Never emit a list view with no filters** unless the SE explicitly asks for a "show all" view. A filter-less view is just the default `All` — redundant.
- **Never emit a list view without a sort.** An unsorted list view is noise.

## Content this skill must produce

### Salesforce metadata XML (delegation)
- **XML shape and required/forbidden elements are owned by `generating-list-view`** in forcedotcom/afv-library. This skill supplies the *content*; that skill enforces the *wrapping and field-naming correctness*. See "XML emission is delegated to forcedotcom/afv-library" near the top of this file.
- **Content this skill must produce for every emitted view** (afv enforces the XML shape; this skill must never leave these unconsidered):
  - **API name** (`<fullName>`) — PascalCase with underscores, descriptive (`My_Open_Consumer_Loans`, not `LV1`). afv enforces ≤40-char label cap, file-name-and-fullName alignment, and folder placement under `objects/<Object>/listViews/`.
  - **Label** — title case, demo-ready, ≤40 chars.
  - **Filter scope** — `Everything` / `Mine` / `Queue` choice driven by the design rules above.
  - **Filter design** — field, operator, value triples; afv enforces operator-vs-field-type compatibility (picklist needs `equals`/`notEqual`, boolean uses `0`/`1`, etc.) and `booleanFilterLogic` syntax for multi-filter clarity.
  - **Columns** — ordered list of field API names per the design rules above. afv enforces standard-field naming (`NAME` not `Name`, `OWNER.ALIAS`, `LAST_UPDATE`, `RECORDTYPE`, etc.) and custom-field API name format (`Status__c`).
  - **Sort** — `<sortedBy>` (must be one of the columns) and `<sortedByOrder>`.
  - **Sharing** — `<sharedTo>` block when scope is `Visible`; afv handles the child element types (`<group>`, `<role>`, `<roleAndSubordinates>`, `<permissionSet>`). Prefer `<allInternalUsers/>` for broad sharing; only use role/group/permission-set targets that were confirmed in inventory.
- Never omit a sort, never emit a filter-less view (unless explicitly asked), never reference a field that doesn't exist on the schema source.

## After writing files

Print to chat:
1. Absolute path of the output folder.
2. Per object: one-line summary — *"Loan_Application__c — 3 views (My Open Consumer Loans, In Underwriting, Team Pipeline This Week)."*
3. Any ⚠ flags (fields referenced that do not exist, record types assumed but not confirmed, sharing targets that need SE input).
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
5. Suggest next steps as **user prompts, not skill names** — frame each as something the SE can ask for. Never expose internal skill names in chat output. Surface only when conditions warrant:
   - **Only if a ⚠ flag surfaced a missing field a filter or column needs:**
     > *"View `<Name>` references `<Field>` which doesn't exist on `<Object>`. Want me to add the field to the schema first?"*
   - **Only if a filter depends on a picklist with no values:**
     > *"`<Field>` filter is set but the picklist has no values yet. Want me to refine the picklist values?"*
6. Remind the SE to spot-check each view in the UI post-deploy (one record must exist matching each filter, otherwise the view looks empty mid-demo).

## Failure modes to avoid

- **Empty views.** A filtered view with no matching records looks broken mid-demo. Flag if the filter criteria do not match any existing records (or the demo-data-generator hasn't been run yet).
- **Duplicate views.** Creating *"My Open Loans"* when *"MyOpenLoans"* exists clutters the view picker. Always inventory first.
- **Filter-less "All" views.** The default `All` view already exists — do not recreate it. Filter-less views are only acceptable if the SE asked for "show everything, sorted by X" explicitly.
- **Hardcoded dates / user IDs.** Break on reuse. Use date literals and `Mine` scope.
- **Too many columns.** 10-column list views truncate at demo screen sizes. Keep it ≤6.
- **Missing sort order.** An unsorted view looks random.
- **Wrong filter-scope / sharing pairing.** `Mine` scope + `sharedTo: Everyone` is nonsensical — everyone sees "their own", which works but reads sloppily in review. Default to `Mine` scope + no `<sharedTo>` (private view per user) *or* `Everything` + specific shared-to.
- **Record type labels in filters.** Labels are translatable and editable; API names are stable. Always use `RecordType.DeveloperName = <api>`.
- **Generating views on every standard object.** A demo does not need new views on Account just because Account exists in the org. Stay scoped to the target objects the SE named.
- **Fabricated field names.** If the narrative calls for a "Fraud Score" column but no such field exists, flag it — do not guess a field name.

## Workflow-level approval and specialist handoff

When the SE approves list-view coverage, proceed with inventory, local list-view metadata generation, and validation for the approved personas and objects. Re-ask before adding schema, changing sharing targets, deploying, committing, or pushing. Hand off target objects, personas, filter logic, columns, sort field, sharing model, and any date-literal requirements.

## Project state tracking

Use `project-state-tracking` for every list-view generation run. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing files, and record what was asked for, what was agreed, decisions, generated views, touched metadata, validation, current state, and next actions before handoff.

## Gotchas

Non-obvious environment facts that bite users:

- **afv-library is strongly recommended.** Before emitting any `.listView-meta.xml`, check whether afv-library is installed (for example, the `generating-list-view` skill is available in the current agent). If missing, ask the SE: *"forcedotcom/afv-library isn't installed. It owns the standard-field-naming convention (`NAME` not `Name`, `OWNER.ALIAS`, `LAST_UPDATE`) and operator-vs-field-type compatibility — without it there's a higher chance of deploy errors. Want to install it first (`npx skills add forcedotcom/afv-library`) and then resume, or proceed anyway? If you proceed and hit deploy errors, just ask and I'll help debug."* Wait for the SE's choice.
- **Standard fields use UPPERCASE names in list views.** `NAME` not `Name`, `RECORDTYPE` not `RecordType`, `OWNER.ALIAS` not `Owner.Alias`. Custom fields stay PascalCase with `__c`. afv-library enforces this at emission.
- **`<filterScope>Mine</filterScope>` and `<sharedTo>` together is nonsensical but doesn't error.** "Mine" already filters per-user; `<sharedTo>Everyone</sharedTo>` makes the view available to everyone showing *their own* records. Confusing in review docs but valid XML.
- **Empty filtered views show "No records" mid-demo.** A filter like `Status = 'Funded'` returns nothing if no Funded records exist. Always coordinate with the demo's data set; flag empty-data risks in `review.md`.
- **Picklist filters require `equals`/`notEqual`, not `contains`.** afv-library enforces this. `contains` on a picklist deploys cleanly but matches nothing.
- **Boolean filters use `0` and `1`, not `true`/`false`.** Another silent-fail trap that afv-library catches.
- **`booleanFilterLogic` indexes are 1-based.** `1 AND (2 OR 3)` references the first, second, and third `<filters>` blocks in document order. Misalignment is the #1 list-view deploy error.

## Common deployment errors (and how to avoid them)

These are real `sf project deploy start` failures we've seen — items 1–2 below are owned by this skill regardless of whether afv-library is installed.

1. **Never emit `<sortedBy>` or `<sortedByOrder>` elements on a ListView.** Sort order is a UI-only setting and does not deploy via metadata. Only emit `<columns>`, `<filters>`, `<filterScope>`, `<booleanFilter>`, `<sharedTo>`. Error: *"Element {http://soap.sforce.com/2006/04/metadata}sortedBy invalid at this location in type ListView"*. Note the intended sort order in `review.md` for the SE to apply post-deploy.
2. **Never emit `<sharedTo><role>SystemAdministrator</role></sharedTo>` without confirming the role exists.** Many demo orgs don't configure the standard role hierarchy; the deploy fails with *"In field: role - no Role named SystemAdministrator found"*. Default to `<sharedTo><allInternalUsers/></sharedTo>` for broad sharing — no role dependencies, works in every org. Only use `<role>` when the inventory confirms the role is present.
3. **Never emit `<filterScope>Mine</filterScope>` on a Master-Detail child object.** MD children don't have an `OwnerId` (sharing is controlled by parent), so *"Invalid scope:Mine, not allowed on:<Object>"* fires. Detection: when the target object's schema has any `<type>MasterDetail</type>` field, never propose a `Mine`-scoped view for it. Use `<filterScope>Everything</filterScope>` and rely on hard-coded field filters tied to the demo data (e.g. a status picklist, a record-type filter, or a literal value chosen so the demo data lights up the right rows). **Do not use `$User.Id` in a filter** — see Common Deployment Error #4.
4. **`$User.Id` (and any `$User.*` literal) is NOT allowed as a filter literal in ListView XML.** Salesforce restricts `$User.Id` to formula fields and Mobile Configuration filters only. A filter like `<value>$User.Id</value>` deploys with *"$User.Id is only allowed in Mobile Configuration Filters"* (or similar). For "My X" views, **use `<filterScope>Mine</filterScope>`** — Salesforce filters by `OwnerId = current user` natively, no `$User.Id` literal needed. Document the demo-data implication in `review.md`: each record's `OwnerId` must be set to the persona who should see it (e.g. for a "My Outbound Referrals" view, the PCP who issued the referral must own the record; on assignment to a specialist, ownership transfers).
5. **Never traverse two Lookup hops in a `<filters>` block.** A filter like `Doctor__r.User__c = X` (where `Doctor__c` is a Lookup on the queried object pointing to `Staff__c`, which itself has a `User__c` Lookup to `User`) fails at deploy — Salesforce ListView XML doesn't support cross-object Lookup→Lookup traversal in filters. One Lookup hop (e.g. `Doctor__r.Name`) works for *display* in `<columns>` but is unreliable in `<filters>`. **Two complementary fixes — pick based on the use case:**
   - **For "My X" views:** use `<filterScope>Mine</filterScope>` (preferred). No formula needed; relies on `OwnerId`. See item 4 above for the demo-data ownership requirement.
   - **For non-Mine views that still need a User-anchored filter** (e.g. *"Specialist's Inbound Referrals where assigned specialist is current user but the SE wants this visible to anyone, not just the owner"*): ask `metadata-generator` to add a single-hop persona-anchor formula field on the queried object (e.g. `Specialist_User__c = Specialist__r.User__c`, Text formula). The formula collapses the two-hop into one field. Note that even with the formula, **you cannot filter `Specialist_User__c = $User.Id` directly in ListView XML** (item 4) — the formula field is useful for UI-edited filters, downstream automation, or as the basis for a `Mine` view if ownership is restructured around it. Flag the limitation in `review.md`.
6. **`<operation>includes</operation>` is only valid on multi-select picklists.** Using `includes` on a single-select picklist (or any non-multi-select field) fails with *"Invalid operator for filter"*. For single-select picklists, use `<operation>equals</operation>` with a comma-separated `<value>` to match multiple values (e.g. `<value>Scheduled,Confirmed,In Progress</value>`). Detection: read the field's `<type>` from the schema source — `MultiselectPicklist` → `includes` is OK; `Picklist` → must be `equals`/`notEqual`.

For version history, see [`README.md`](README.md#version-history).
