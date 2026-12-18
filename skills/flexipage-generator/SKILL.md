---
name: flexipage-generator
description: "Generates Lightning Record Pages and App Pages (FlexiPages) so each persona sees the right components, tabs, and related lists in Lightning Experience. Use when a Salesforce SE asks to build a Lightning record page, add related lists to a demo, create an App Page, customize record pages per persona, or set the default record page, after layouts and record types exist. Prefer over afv-library's generating-flexipage for demos. Do not use for objects or fields (metadata-generator), layouts or record types (layout-generator), list views (list-view-generator), or validation rules, flows, or automation."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and a project-level sfdx-project.json with
  sourceApiVersion. Best used after layout-generator has produced record types
  and classic layouts.
  Delegates XML emission to the forcedotcom/afv-library skills (npx skills add forcedotcom/afv-library).
metadata:
  demo-skills-version: "1.0.2"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# FlexiPage Generator

Build Lightning Record Pages and App Pages that put the right components, tabs, related lists, and highlights in front of the right persona — the visual layer that makes a demo feel like a real org.

## Contents

- When to use / Inputs to accept / Pre-generation configuration — applicability and what to gather
- Always inventory existing FlexiPages first
- What to produce / Region layouts / Standard components — output files, layouts, validated component names
- Default region layout / Activation / Visibility rules — defaults, activating pages, component visibility
- Design rules / Vertical calibration / Guardrails — design guidance and limits
- After writing files — post-generation steps
- Failure modes / Gotchas / Common deployment errors — pitfalls and fixes
- Examples

## When to use this skill

- SE finished `layout-generator` (or record types already exist) and now needs the Lightning UI layer: related lists, dynamic highlights, component visibility.
- Brief calls for persona-differentiated views that classic layouts cannot express: *"loan officers shouldn't see the financial analysis tab"*, *"show a custom LWC component only for commercial loans"*.
- SE says related lists are missing from the record page (because layout-generator correctly omits `<relatedLists>` from classic layout XML — FlexiPages are the right owner of related lists in Lightning Experience).
- SE wants an App Page (Home page, Welcome page) rather than a Record Page.
- SE wants to set a page as the org default, app-scoped default, or profile-scoped override for a given object.

Do **not** use this skill to:
- Create or modify custom objects or custom fields — use `metadata-generator`. This skill assumes the schema exists.
- Create classic page layouts, record types, or compact layouts — use `layout-generator`. Those must exist before this skill runs.
- Modify existing FlexiPages not created by this run — additive only.
- Generate list views — use `list-view-generator`.
- Generate validation rules, flows, triggers, Apex, or any automation metadata.
- Assign field-level security or object permissions — surface as a follow-up.

## Inputs to accept

1. **Schema source** — required. One of:
   - Live org alias — use `sf sobject describe`, `sf project retrieve start -m FlexiPage,RecordType,Layout` to inventory what is already there.
   - Retrieved sfdx metadata folder.
   - A `layout-generator` or `metadata-generator` output from this session.
   - A pasted schema or record-type summary from earlier in the conversation.
   If no source is provided, ask once: *"Which org or metadata folder should I build Lightning pages on top of?"* Do not proceed without a source.
2. **Page type** — required. Accept:
   - `record_page` (default) — a Lightning Record Page for a specific SObject. One per object per variant.
   - `app_page` — a Lightning App Page (one-column or two-region) for a home/welcome landing.
   - `home_page` — the standard Lightning Home Page override.
   If not stated, infer from context and confirm once before generating.
3. **Variation axis** — required for record pages with multiple personas. Accept any of:
   - `personas: [...]` — e.g. `[Loan Officer, Underwriter, Manager]`. One page per persona, assigned via profile overrides.
   - `record_type_axis` — one page variant per record type (useful when persona and record type align 1:1).
   - `single_page` — one org-default page that serves all users (simplest; good for prototypes).
   - Natural-language brief — infer and confirm once before generating.
4. **Objects to target** — required list, or inherit from the schema source. Ask before generating pages for every object in a large org.
5. **Components to include** — optional. Accept LWC component names, standard component names (see "Standard components" below), or natural-language descriptions ("I want a highlights panel, two tabs: Details and Activity, and a related list for Loan Applications"). If not stated, apply the default region layout (see "Default region layout" below).
6. **Vertical / industry** — optional, inherit from earlier in the session if present. Used to calibrate default related list and component choices.

## Pre-generation configuration

Before generating anything, ask the SE one question. Do not generate until it is answered. Skip if already answered in this session.

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Lock the value for the session and note it in `review.md`.

**Output path:** All FlexiPage files go under:
- `force-app/main/default/flexipages/<PageName>.flexipage-meta.xml`

Review docs live **outside** `force-app/` — write to `./demo-reviews/<slug>/` (same slug used by layout-generator if already run).

## Always inventory existing FlexiPages first

Before emitting anything, check what the target objects already have. Layering a second record page on top of an existing one without understanding activation context is the most common FlexiPage miss.

**Inventory steps:**

1. **List existing FlexiPages** per target object: page name, page type (`RecordPage`, `AppPage`, `HomePage`), whether it is currently activated as org/app/profile default.
2. **Identify the activation gap.** A deployed FlexiPage that is not activated does nothing — the org shows the system default. Many SE orgs have record pages that never got activated.
3. **Classify each proposed page** as:
   - **Reuse as-is** — already exists, is activated, and meets the brief.
   - **Reuse and supplement** — page exists but needs additional components or a second profile assignment.
   - **Net new** — no page exists for this object/variant.
   - **Conflict** — an existing activated page would be overwritten. Flag; never silently replace.

Surface the inventory in `review.md` before generating.

## What to produce

### Files to write

1. **`flexipages/<PageName>.flexipage-meta.xml`** — one per record page variant (or one per app page). Filename: `<ObjectAPIName>_<Variant>_Record_Page.flexipage-meta.xml` for record pages, `<Name>_App_Page.flexipage-meta.xml` for app pages.
2. **`./demo-reviews/<slug>/flexipage-review.md`** — the artifact the SE reviews before deploying. Lives outside `force-app/`.
3. **`./demo-reviews/<slug>/activation-matrix.md`** — a compact grid showing page → activation type (org/app/profile) → who sees it. Lives outside `force-app/`.

Write files directly. Ask before overwriting existing files. Never deploy, commit, or push.

Use `project-state-tracking` before writing. Require an explicit/current project
root, read or create `<project-root>/.solution_context/project-state.md`, and
record page and activation decisions, files changed, validation, blockers, and
the next action.

**Review docs live OUTSIDE `force-app/` so they never deploy.**

### FlexiPage XML generation — delegated to generating-flexipage

**This skill plans and decides; `generating-flexipage` (from forcedotcom/afv-library) owns the XML.**

The XML correctness rules, identifier uniqueness, facet structure, `Record.{Field}` format, property-value encoding, and CLI bootstrapping are all owned by `generating-flexipage`. This skill decides *which* pages to create, *what* components belong on each, and *how* activation works — then invokes `generating-flexipage` for emission.

**Mandatory CLI bootstrap (owned by generating-flexipage):**

Never hand-write FlexiPage XML from scratch. Always bootstrap via CLI:

```bash
sf template generate flexipage \
  --name <PageName> \
  --template <RecordPage|AppPage|HomePage> \
  --sobject <SObject> \
  --primary-field <PrimaryField> \
  --secondary-fields <Field1,Field2,Field3> \
  --detail-fields <Field4,Field5,Field6> \
  --output-dir force-app/main/default/flexipages
```

If the `sf template generate flexipage` command fails, install the templates plugin first:
```bash
sf plugins install templates
```

**Template-specific requirements (from generating-flexipage):**
- **RecordPage** — requires `--sobject`, `--primary-field`, `--secondary-fields`, `--detail-fields`
- **AppPage** — no additional requirements
- **HomePage** — no additional requirements

**Field selection rules:**
- Validate fields exist on the object before specifying them (`sf sobject describe`)
- Prefer compound fields: `Name` (not `FirstName`/`LastName`), `BillingAddress` (not individual parts)
- Include required fields in `--detail-fields` even if also used in `--primary-field`

**After CLI bootstrap, dry-run deploy:**
```bash
sf project deploy start --dry-run -d "force-app/main/default" --test-level NoTestRun --wait 10 --json
```

Fix any deployment errors before proceeding. Do not hand-edit the generated XML structure beyond what `generating-flexipage` permits (it enforces a "STOP after Step 2" rule for modifications — respect this boundary for XML integrity).

**What this skill owns vs what generating-flexipage owns:**

| Concern | Owner |
|---|---|
| Which pages to create, for which objects/personas | **flexipage-generator** (this skill) |
| Which components, tabs, and related lists belong on each page | **flexipage-generator** (this skill) |
| Inventory of existing FlexiPages and activation decisions | **flexipage-generator** (this skill) |
| Review docs, activation matrix, follow-up prompts | **flexipage-generator** (this skill) |
| CLI bootstrap command construction (field selection, template type) | **flexipage-generator** decides, **generating-flexipage** executes |
| XML structure, identifier uniqueness, facet nesting, encoding | **generating-flexipage** (afv-library) |
| Dry-run deploy validation | **generating-flexipage** (afv-library) |

## Region layouts

| Template name | When to use |
|---|---|
| `flexipage:recordHomeTemplateDesktop` | **Default for record pages.** Three regions: `header`, `main`, `sidebar`. Matches Lightning App Builder default output. |
| `RecordPageTemplate2Col12` | Standard record page — narrow left sidebar + wide main area. |
| `RecordPageTemplate3Col` | Three-column layout. Use when the SE needs a summary panel, detail panel, and activity panel side by side. |
| `RecordPageTemplate1Col` | Single column. Use for simple objects with few fields or mobile-first demos. |
| `AppPageTemplate2Col` | Two-column app page (Home / Welcome). Left + right panels. |
| `AppPageTemplate1Col` | Single-column app page. |

## Standard components (validation reference — do not hand-write)

The CLI bootstrap (`sf template generate flexipage`) produces the correct component names and structure automatically. **Do not hand-write component XML or substitute component names.** This table exists so you can validate CLI output looks correct — not as a source to copy from.

If the CLI output uses a component name not in this table, trust the CLI. If you need a component the CLI didn't produce, check `generating-flexipage` before hand-editing.

**Valid components (what the CLI generates):**

| Component name | What it renders | Properties needed |
|---|---|---|
| `force:detailPanel` | The record detail form (fields from the assigned page layout) | None |
| `force:highlightsPanel` | Compact layout highlights panel (reads from the object's active compact layout) | None |
| `force:relatedListContainer` | **All related lists** for the object — zero config, matches Lightning App Builder default | None |
| `force:relatedListQuickLinksContainer` | Compact related list quick links strip (sidebar) | None |
| `flexipage:richText` | Rich text / HTML content block | `markup` (HTML string, encoded) |
| `flexipage:pinnedListView` | A pinned list view in a sidebar or main region | `listViewApiName` |
| `force:chatter` | Chatter feed | None |

**Invalid components — if you see these in output or are tempted to hand-write them, STOP:**

| Wrong component | Why it fails | The CLI uses instead |
|---|---|---|
| `flexipage:recordDetail` | Does not exist — causes "couldn't retrieve design time component" | `force:detailPanel` |
| `flexipage:highlights4` | Not a valid component name in FlexiPage metadata | `force:highlightsPanel` |
| `flexipage:relatedListsQuickLinks` | Not a valid component name | `force:relatedListQuickLinksContainer` |
| `flexipage:relatedList` | Requires relationship name config that frequently fails to resolve | `force:relatedListContainer` |
| `force:relatedListSingleContainer` | `parentFieldApiName` format is fragile, frequently fails with "Could not find entity" | `force:relatedListContainer` |
| `flexipage:tab` / `flexipage:tabBar` | Inline `<facets>` tab nesting fails during parsing | Flat stacked components (what CLI produces) |
| `flexipage:activityTimeline` | Not a valid deployable component name | Omit — rendered automatically by the template |

**The rule is simple: let the CLI produce the XML, then validate it deployed cleanly via dry-run. Do not hand-edit component names or structure into the output.**

## Default region layout (when SE doesn't specify)

For a standard demo record page, the CLI bootstrap produces this structure — flat stacked components, no tabs:

1. **Header region** — `force:highlightsPanel` (reads compact layout)
2. **Main region** — stacked vertically:
   - `force:detailPanel` (record fields from the assigned page layout)
   - `force:relatedListContainer` (all related lists, zero config)
3. **Sidebar region** — `force:relatedListQuickLinksContainer`

This is what the CLI produces and what a dry-run deploy validates against. Use it to **verify** the CLI output looks right — not to hand-write XML from scratch.

**Reference XML (what `sf template generate flexipage` and Lightning App Builder produce):**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<FlexiPage xmlns="http://soap.sforce.com/2006/04/metadata">
    <description>Record page for AI Loan Application</description>
    <flexiPageRegions>
        <itemInstances>
            <componentInstance>
                <componentName>force:highlightsPanel</componentName>
                <identifier>highlights</identifier>
            </componentInstance>
        </itemInstances>
        <name>header</name>
        <type>Region</type>
    </flexiPageRegions>
    <flexiPageRegions>
        <itemInstances>
            <componentInstance>
                <componentName>force:detailPanel</componentName>
                <identifier>recordDetail</identifier>
            </componentInstance>
        </itemInstances>
        <itemInstances>
            <componentInstance>
                <componentName>force:relatedListContainer</componentName>
                <identifier>relatedLists</identifier>
            </componentInstance>
        </itemInstances>
        <name>main</name>
        <type>Region</type>
    </flexiPageRegions>
    <flexiPageRegions>
        <itemInstances>
            <componentInstance>
                <componentName>force:relatedListQuickLinksContainer</componentName>
                <identifier>relatedQuickLinks</identifier>
            </componentInstance>
        </itemInstances>
        <name>sidebar</name>
        <type>Region</type>
    </flexiPageRegions>
    <masterLabel>AI Loan Application Record Page</masterLabel>
    <sobjectType>AI_Loan_Application__c</sobjectType>
    <template>
        <name>flexipage:recordHomeTemplateDesktop</name>
    </template>
    <type>RecordPage</type>
</FlexiPage>
```

**If the CLI output differs from this reference, trust the CLI.** These rules help you spot problems if you must hand-validate:
- **No `<apiVersion>` element** — FlexiPage metadata does not support it. API version is controlled by `sfdx-project.json` `sourceApiVersion`.
- **No `<properties>` element** — the correct name is `<componentInstanceProperties>`.
- **No `<facets>` or tabbed nesting** — flat stacked `<itemInstances>` in each region.
- **Element order matters:** `<flexiPageRegions>` first, then `<masterLabel>`, `<sobjectType>`, `<template>`, `<type>`.
- **Template `<name>` has no child elements** — just the name element alone.

For multiple personas, run the CLI bootstrap separately per persona page. Use visibility rules for minor component differences; separate pages for major structural differences.

## Activation

FlexiPages are inert until activated. Activation happens at three levels:

| Level | Scope | When to use |
|---|---|---|
| **Org default** | Everyone who doesn't have an app or profile override | Start here for a single-persona demo |
| **App default** | Everyone using a specific Lightning App | Use when the demo has a custom app and you want its record pages to differ from the default |
| **Profile override** | A specific profile or permission set | Use for multi-persona pages — Loan Officer sees one page, Underwriter sees another |

**Activation is a Setup UI action — there is no CLI command for it.** `sf lightning page assign` does not exist in Salesforce CLI v2. Surface the UI steps to the SE instead.

**Activation steps to surface post-generation:**

> **Activate as org default:**
> 1. Open any record of the target object (e.g. an `AI_Loan_Application__c` record).
> 2. Click the gear icon (top-right) → **Edit Page**.
> 3. In the Lightning App Builder, click **Activation** (top-right button).
> 4. Select the **Org Default** tab → click **Assign as Org Default**.
> 5. Save.
>
> **Activate per app:**
> 1. Same steps, but select the **App Default** tab → choose the Lightning App → **Assign as App Default**.
>
> **Activate per profile:**
> 1. Same steps, but select the **App, Record Type, and Profile** tab → choose profile → assign this page.
>
> **Alternative — activate from Setup:**
> 1. Setup → Lightning App Builder → find the page → click the dropdown → **Activation**.

If the SE hasn't created the Lightning App or profile yet, note that app-scoped or profile-scoped activation requires those to exist in the org first.

## Visibility rules (component-level)

Use `<visibilityRule>` blocks inside `<componentInstance>` to show/hide components conditionally — without creating multiple pages.

Common demo patterns:

```xml
<!-- Show a component only when record type is Commercial -->
<visibilityRule>
    <booleanFilter>1</booleanFilter>
    <criteria>
        <label>isCommercialLoan</label>
        <name>isCommercialLoan</name>
        <operator>EqualTo</operator>
        <type>RecordType</type>
        <value>Commercial_Loan</value>
    </criteria>
</visibilityRule>
```

```xml
<!-- Show a component only when Status is Funded -->
<visibilityRule>
    <booleanFilter>1</booleanFilter>
    <criteria>
        <label>isFunded</label>
        <name>isFunded</name>
        <operator>EqualTo</operator>
        <type>FieldValue</type>
        <value>Funded</value>
        <fieldName>AI_Loan_Application__c.Status__c</fieldName>
    </criteria>
</visibilityRule>
```

Use visibility rules to keep page count down. One page with two conditionally-visible components is simpler to activate and maintain than two nearly-identical pages.

## Design rules

### Record pages
1. **Highlights first.** Always put `force:highlightsPanel` in the header region — SEs read these fields aloud. If no compact layout exists, flag it and suggest running `layout-generator` first.
2. **Flat stacked layout, not tabs.** Use `force:detailPanel` then `force:relatedListContainer` stacked vertically in the main region. Do NOT attempt tabbed layouts — they fail during parsing.
3. **Related lists via `force:relatedListContainer`, never via Layout XML.** Classic Layout XML `<relatedLists>` is rejected by the deploy validator. `force:relatedListContainer` shows all related lists automatically with zero config.
4. **One page per persona, not one page per field.** If only 2 fields differ between personas, use a visibility rule rather than two separate pages.
5. **No custom LWC unless named.** Proposing `c:customComponent` without a real component name creates broken XML. If the SE wants a custom component, ask for the exact component name and namespace.
6. **App Pages get a welcome / hero section.** For home page App Pages, add a `flexipage:richText` component in the top region with the demo tagline or scenario context.

### App pages
1. **Two regions max.** Left (navigation/summary) + right (detail/content). More regions look cluttered in demos.
2. **Pinned list view in the left region** — gives the SE a quick jump-off to the demo's key records.
3. **Dynamic highlights or a report chart in the right region** — gives the "executive overview" feel.

## Vertical calibration (reference, not template)

Calibrate which related lists and components belong on the record page per vertical. Do not hardcode — regenerate based on the specific object + persona.

- **Banking — Loan Application:** Related: Documents, Tasks, Notes. Activity Timeline always. Highlights: Name, Loan_Amount__c, Status__c, Risk_Rating__c.
- **Wealth — Household:** Related: Contacts (household members), Opportunities, Financial Accounts. Highlights: Name, Segment__c, AUM__c, Advisor__c.
- **Health Provider — Encounter:** Related: Diagnoses, Orders, Tasks. Activity Timeline. Highlights: Patient, Encounter_Type__c, Provider__c, Date__c.
- **Health Payer — Claim:** Related: Claim Lines, Attachments, Tasks. Highlights: Member, Claim_Amount__c, Status__c, Authorization__c.
- **Retail — Order:** Related: Order Items, Cases, Tasks. Highlights: Customer, Total__c, Status__c, Fulfillment__c.
- **Insurance — Policy:** Related: Claims, Endorsements, Contacts. Highlights: Insured, Policy_Type__c, Premium__c, Effective_Date__c.

## Guardrails

- **Never deploy, commit, or push.** Generate files, print the activation commands, stop.
- **Always use CLI bootstrap for new pages.** Never hand-write FlexiPage XML from scratch — `sf template generate flexipage` produces the valid structure. This is a `generating-flexipage` rule that this skill enforces.
- **Never include `<apiVersion>` in FlexiPage XML.** Unlike Apex/LWC, FlexiPage metadata does NOT support an `<apiVersion>` element. The API version is controlled by `sfdx-project.json` `sourceApiVersion`. Including it causes `Element apiVersion invalid at this location in type FlexiPage`.
- **Never use `<properties>` — always use `<componentInstanceProperties>`.** The short form does not exist in FlexiPage schema.
- **Never use `flexipage:recordDetail` — use `force:detailPanel`.** The `flexipage:recordDetail` component does not exist.
- **Never use `flexipage:highlights4` — use `force:highlightsPanel`.** The `flexipage:highlights4` component does not exist in FlexiPage metadata.
- **Never use `force:relatedListSingleContainer` — use `force:relatedListContainer`.** The single-container variant requires `parentFieldApiName` which is fragile and frequently fails. `force:relatedListContainer` renders all related lists with zero config.
- **Never use tabbed layouts (`flexipage:tab`/`flexipage:tabBar` with inline `<facets>`).** Tabbed structures fail during parsing. Use flat stacked components in a Region instead.
- **Never reference a component that doesn't exist** — custom LWC names must be confirmed by the SE before use.
- **Never silently overwrite an existing activated FlexiPage.** Flag the existing page in `review.md`; ask before replacing.
- **Never emit a FlexiPage without a `<masterLabel>`.** Required field; deploy fails without it.
- **Never create more than one org-default page per object.** Activating a second page as org default replaces the first — flag this explicitly if the SE's brief implies it.
- **Never generate classic page layouts or record types.** This skill emits FlexiPage only. If the brief needs layouts, refer to `layout-generator`.
- **Never generate flows, validation rules, Apex, LWC, or permission sets.** Out of scope.
- **Activation is a UI step, not a CLI command.** `sf lightning page assign` does not exist. Surface the Setup UI activation steps; never claim a CLI command exists for this.
- **Defer XML correctness to generating-flexipage.** This skill does not own identifier uniqueness, facet nesting, property encoding, or `Record.{Field}` format rules — `generating-flexipage` does. If an XML question arises, consult `generating-flexipage`.

## After writing files

Print to chat:
1. Absolute path of the output folder.
2. Per object: one-line summary — *"AI_Loan_Application__c — 2 record pages (Loan Officer, Underwriter), 1 app page (Demo Home)."*
3. Any ⚠ flags (missing compact layouts, unconfirmed LWC names, related list relationship names that couldn't be verified, existing activated pages that would be superseded).
4. Activation instructions (there is no CLI command — activation is UI-only):
   > *"To activate: open a record of the target object → gear icon → Edit Page → Activation → Org Default (or App/Profile tab). Or: Setup → Lightning App Builder → find the page → Activation."*
5. Suggest next steps as **user prompts, not skill names**:
   - **Always — if no custom Lightning App exists and the SE has more than one custom object:**
     > *"Want a custom Lightning App so the demo opens directly to the right tabs with branding and action overrides pointing to these record pages? Tell me the app name, branding colour, and which tabs to include."*
   - **If the demo narrative implies one-click actions on the record page:**
     > *"Want quick actions on the action bar (e.g. 'Approve', 'New Document', 'Log Visit') so the demo has one-click polish? Tell me which actions each persona needs."*
   - **If list views haven't been generated yet:**
     > *"Want list views so each persona's pinned list view shows the right records (e.g. 'My Open Loans', 'Commercial Loans In Underwriting')? Tell me the personas and the slices each should see."*

## Failure modes to avoid

- **Deploying without activating.** A FlexiPage that deploys but is never activated is invisible — the org still shows the system default. Always surface activation commands explicitly.
- **Related list relationship name mismatches.** `AI_Loan_Applications` vs `AI_Loan_Applications__r` — the FlexiPage property expects the child relationship name from `sf sobject describe`, which may or may not have the `__r` suffix. Always check.
- **Custom components that don't exist.** Proposing `c:loanSummary` when no such LWC is deployed creates a broken page. Ask the SE to confirm the component name before using it.
- **Omitting the `<masterLabel>`.** Salesforce rejects FlexiPages without one. It's required even though the UI auto-generates one — metadata deploy doesn't.
- **Forgetting activation after deploy.** Related lists appear "missing" because the old system-default page is still active. Always include activation instructions.
- **One FlexiPage per field variant.** Five personas with slightly different field visibility → five FlexiPages → five activation rules. Use visibility rules to collapse this to 1–2 pages.
- **Using invalid component names.** `flexipage:recordDetail`, `flexipage:highlights4`, `flexipage:relatedListsQuickLinks`, `flexipage:activityTimeline` all DO NOT EXIST. Use the `force:*` equivalents documented in the "Standard components" table.
- **Attempting tabbed layouts.** `flexipage:tab`/`flexipage:tabBar` with inline `<facets>` fails during parsing. Flat stacked components are the only reliable approach for metadata deploy.

## Gotchas

- **`<apiVersion>` is NOT a valid FlexiPage element.** Unlike Apex classes, triggers, and LWC, FlexiPage metadata does not support `<apiVersion>`. Including it causes `Element apiVersion invalid at this location in type FlexiPage`. The API version is controlled solely by `sfdx-project.json` `sourceApiVersion`.
- **`<properties>` is NOT valid inside `<componentInstance>` — use `<componentInstanceProperties>`.** The short form causes `Element properties invalid at this location in type ComponentInstance`.
- **`flexipage:recordDetail` does not exist — use `force:detailPanel`.** Using `flexipage:recordDetail` causes *"We couldn't retrieve the design time component information for component flexipage:recordDetail."*
- **`force:relatedListSingleContainer` is unreliable — use `force:relatedListContainer`.** The single-container requires `parentFieldApiName` whose format is fragile (neither `Patient__c` nor `Appointment__c.Patient__c` works reliably). `force:relatedListContainer` renders all related lists with zero config and matches what Lightning App Builder generates.
- **Tabbed layouts via `flexipage:tab`/`flexipage:tabBar` with inline `<facets>` fail during parsing.** Use flat stacked components in a Region instead — `force:detailPanel` followed by `force:relatedListContainer` is the reliable pattern.
- **FlexiPages must be activated after deploy — they are not auto-activated.** Deploy succeeds silently; the old page remains active until you activate via Setup UI (Lightning App Builder → Activation). There is no CLI command for activation.
- **Profile-scoped activation requires the profile to exist in the org.** Emitting an activation command for a "Loan Officer" profile that hasn't been deployed yet fails silently — the page deploys but the activation is ignored.
- **App-scoped FlexiPage activation requires the Lightning App to already be activated.** If the SE hasn't built a custom Lightning App yet, app-scoped activation falls back to org default.
- **`<masterLabel>` is required.** Missing it causes `Error: MISSING_ELEMENT: flexipage:masterLabel`. It cannot be inferred from the filename alone.
- **FlexiPage and classic Layout coexist.** The classic Layout drives field display inside `force:detailPanel`; the FlexiPage drives the surrounding region structure, related lists, and component visibility. Both must be correct for the page to look right.
- **Visibility rule `type` values are case-sensitive.** `RecordType` and `FieldValue` are correct; `recordType` and `fieldValue` fail with schema validation errors.

## Common deployment errors (and how to avoid them)

1. **`Element apiVersion invalid at this location in type FlexiPage`** — FlexiPage XML does NOT support `<apiVersion>`. Remove it entirely. API version comes from `sfdx-project.json`.
2. **`Element properties invalid at this location in type ComponentInstance`** — used `<properties>` instead of `<componentInstanceProperties>`. Always use the full element name.
3. **`We couldn't retrieve the design time component information for component flexipage:recordDetail`** — `flexipage:recordDetail` does not exist. Use `force:detailPanel`.
4. **`Invalid component [force:relatedListSingleContainer]: missing required property [parentFieldApiName]`** — this component's property format is fragile. Use `force:relatedListContainer` (no properties needed) instead.
5. **`UNKNOWN_EXCEPTION: Unable to find component: c:myComponent`** — custom LWC must be deployed before the FlexiPage that references it, or in the same deploy. Confirm component names with the SE.
6. **Profile-scoped activation fails silently if profile doesn't exist** — during Setup UI activation, selecting a profile that hasn't been deployed yet means the assignment is ignored. Ensure profiles exist before attempting profile-scoped activation.
7. **`We couldn't retrieve or load the information on the field`** — invalid field API name passed to `--primary-field`, `--secondary-fields`, or `--detail-fields`. Validate fields exist via `sf sobject describe` before constructing the CLI command.
8. **XML parsing failure with inline `<facets>` tab structure** — tabbed layouts using `flexipage:tab`/`flexipage:tabBar` with nested facets fail during deploy parsing. Use flat stacked components instead.

For XML-structural errors (duplicate identifiers, facet nesting, property encoding), consult `generating-flexipage` directly — this skill does not own those rules.

## Examples

**User:** "Add related lists to the loan application record page for the underwriter."

Inventory existing FlexiPages for `AI_Loan_Application__c`, discover no custom record page exists, propose a net-new page with Details + Related (Documents, Tasks) + Activity tabs, bootstrap via CLI with `--primary-field Name --secondary-fields Loan_Amount__c,Status__c,Risk_Rating__c`, surface activation command for org default, and write `flexipage-review.md`.

**User:** "Build a demo home App Page with a pinned list view of open loans."

Propose an App Page with `AppPageTemplate2Col`, pinned list view in the left region (referencing a list view from `list-view-generator`), and a `flexipage:richText` hero block in the right region. Bootstrap via CLI with `--template AppPage`, surface activation command.

**User:** "The loan officer and underwriter need different record pages."

Plan two record pages per object — one per persona — with different component visibility (loan officer sees intake fields; underwriter sees risk analysis). Use visibility rules where overlap is high, separate pages where the layouts diverge significantly. Surface profile-scoped activation commands for both personas.

For version history, see [`README.md`](README.md#version-history).
