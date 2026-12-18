---
name: quick-action-generator
description: "Generates Salesforce quick action metadata (create child record, update field, log a call, launch a flow, global actions) for a demo's objects and places them in the record page action bar. Use when a Salesforce SE asks to \"add quick actions to this demo\", \"create a Log Site Visit action\", \"add a button to create a child record\", or \"add actions to the action bar\". Not for custom objects/fields (metadata-generator), FlexiPages (flexipage-generator), Lightning Apps (lightning-app-generator), page layouts/record types (layout-generator), or validation rules, flows, Apex, LWC."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and a project-level sfdx-project.json with
  sourceApiVersion. Can be used independently on standard objects or after
  metadata-generator has produced the schema.
metadata:
  demo-skills-version: "1.0.2"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Quick Action Generator

## Contents

- When to use this skill / Inputs to accept — triggers and required inputs
- Pre-generation configuration / Always inventory existing quick actions first — setup and discovery
- Quick action types / Predefined field values (fieldOverrides) — action kinds and defaults
- Action layout design rules / Placement in the page layout — design and action bar placement
- Global vs object-specific — scoping actions
- What to produce — files to write and review.md format
- Guardrails / After writing files / Failure modes to avoid / Gotchas — safety and verification
- Files: `README.md`, `references/quick-action-types.md`, `references/vertical-calibration.md`

## When to use this skill

- SE wants a "Log Site Visit" or "Escalate Case" button on the record page action bar.
- Brief calls for streamlined child record creation: *"loan officers should create documents from the loan application with one click"*.
- SE wants a field-update action: *"add an 'Approve' action that sets Status to Approved and populates Approved_Date"*.
- SE needs a Flow-based action: *"launch the onboarding flow from the Account page"*.
- SE wants global actions for the publisher or utility bar: *"add a Quick Log Call action accessible from anywhere"*.
- SE says the record page action bar is cluttered with standard actions and wants it curated for the demo narrative.

Do **not** use this skill to:
- Create custom objects or fields — use `metadata-generator`. This skill assumes the schema exists.
- Create FlexiPages or Lightning Record Pages — use `flexipage-generator`.
- Create Lightning Apps or action overrides — use `lightning-app-generator`.
- Create classic page layouts or record types — use `layout-generator`.
- Generate validation rules, flows, Apex, or LWC — out of scope. If an action needs a flow, the flow must already exist or be flagged as a prerequisite.
- Modify permission sets or profiles — surface as a follow-up.

## Inputs to accept

1. **Schema source** — required. One of:
   - Live org alias — use `sf sobject describe`, `sf project retrieve start -m QuickAction,Layout` to inventory what is already there.
   - Retrieved sfdx metadata folder.
   - A `metadata-generator` or `layout-generator` output from this session.
   - A pasted schema summary from earlier in the conversation.
   If no source is provided, ask once: *"Which org or metadata folder should I build quick actions on top of?"* Do not proceed without a source.
2. **Target objects** — required. Ask if not stated:
   > *"Which objects should get quick actions? (e.g. 'Loan Application, Account, Case'). Or say 'all custom objects from this session'."*
3. **Actions to create** — required. Accept any of:
   - Natural-language descriptions: *"a Log Site Visit action on Account that captures date, notes, and contact met"*
   - A list of action types per object: *"Loan Application: Create Document, Update Status. Account: Log Visit."*
   - A persona-driven brief: *"what actions would a loan officer need on the Loan Application record?"*
   If not stated, ask once:
   > *"What actions do you need? Common patterns:
   > - **Create child record** (e.g. create a Document from a Loan Application)
   > - **Update fields** (e.g. set Status to Approved, populate a date)
   > - **Log a Call** (standard activity logging)
   > - **Launch a Flow** (guided screen flow from the record page)
   > - **Custom** (send email, custom LWC — tell me what)
   > Which actions and on which objects?"*
4. **Vertical / industry** — optional. Inherit from session context. Used to calibrate action labels, icons, and predefined field values.
5. **Persona context** — optional. If personas are known, actions can be tailored: loan officers get intake actions, underwriters get decisioning actions.

## Pre-generation configuration

Before generating, ask the SE one question if not already answered in this session:

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Lock the value for the session and note it in `review.md`.

**Output path:** All quick action files go under the **top-level `quickActions/` folder** — NOT nested under `objects/`:
- Object-specific: `force-app/main/default/quickActions/<Object>.<ActionName>.quickAction-meta.xml`
- Global: `force-app/main/default/quickActions/<ActionName>.quickAction-meta.xml`

**Critical:** SFDX source format does NOT recognise `quickActions/` as a valid child folder under `objects/<Object>/`. Placing files there causes `TypeInferenceError: Unexpected child metadata [...] found for parent type [CustomObject]`. The filename encodes the object association via dot-separated prefix: `Patient__c.Schedule_Appointment.quickAction-meta.xml`.

Review docs live **outside** `force-app/` — write to `./demo-reviews/<slug>/`.

## Always inventory existing quick actions first

Before emitting anything, check what the target objects already have. Duplicate actions clutter the action bar and confuse SEs.

**Inventory steps:**

1. **List existing quick actions** per target object: action name, type (Create, Update, LogACall, Flow, LWC, SendEmail), target object (for Create type), label.
2. **List the current page layout action section** — which actions are already assigned to "Salesforce Mobile and Lightning Experience Actions" on the layout.
3. **Identify overridden vs default action lists.** If the layout's action section says "override the default" vs "use the publisher default", note it — adding a new action to a non-overridden section won't show it.
4. **Classify each proposed action** as:
   - **Reuse as-is** — already exists and does what the SE needs.
   - **Net new** — no comparable action exists.
   - **Conflict** — an existing action with a similar name does something different. Flag; do not silently replace.

Surface the inventory in `review.md`.

## Quick action types

Read `references/quick-action-types.md` before emitting any quick action XML. It holds the per-type examples and planning rules (Create, Update, Log a Call, Flow, Send Email, Custom LWC) and the common deployment errors with fixes. Each type has different required elements, so do not write XML from memory.

## Predefined field values (fieldOverrides)

Use `<fieldOverrides>` to pre-populate fields when the action opens. This is the highest demo-polish feature — it reduces clicks and shows the "smart defaults" story.

```xml
<fieldOverrides>
    <field>Status__c</field>
    <formula>"Approved"</formula>
</fieldOverrides>
<fieldOverrides>
    <field>Approved_Date__c</field>
    <formula>TODAY()</formula>
</fieldOverrides>
<fieldOverrides>
    <field>Approved_By__c</field>
    <formula>$User.FirstName &amp; " " &amp; $User.LastName</formula>
</fieldOverrides>
```

**Rules:**
- `<formula>` supports Salesforce formula syntax — text literals in quotes, `TODAY()`, `NOW()`, `$User.*`, `$Record.*`
- For picklist pre-fill: use the exact picklist API value in quotes
- For lookup pre-fill: use the 18-char record ID or `$Record.FieldName` for context inheritance
- XML-encode `&` as `&amp;` and `"` as `&quot;` inside formula values
- Max 5 predefined values per action — more than that and the SE should just use the full page layout

## Action layout design rules

1. **Max 6 fields per action layout.** Quick actions are small forms — not mini page layouts. More than 6 fields defeats the "quick" purpose.
2. **Two-column layout by default** (`TwoColumnsLeftToRight`). Use `OneColumn` only for actions with 1–2 fields.
3. **Put the hero field first.** The field the SE will point at (Status, Amount, Type) goes position 1.
4. **`uiBehavior` rules:**
   - `Required` — field must be filled before Save (Name, required lookups)
   - `Edit` — editable but optional
   - `Readonly` — shown for context but not editable (formula fields, auto-populated fields)
5. **Never include fields that don't exist on the target object.** Cross-check against the schema inventory.
6. **For Create actions, always include the Name field** unless the object uses AutoNumber (in which case omit it — AutoNumber is auto-populated).

## Placement in the page layout

Quick actions must be **assigned to the page layout's action section** to appear on the record page action bar. Generating the `QuickAction` metadata alone is not enough — the layout's `<platformActionList>` must reference it.

**Two options:**

1. **Override the publisher default** — emit a `<platformActionList>` block in the page layout XML that explicitly lists which actions appear and in what order.
2. **Leave on publisher default** — the action appears in the layout's action pool but Salesforce controls the order and visibility.

**This skill emits the `QuickAction` metadata AND updates the relevant page layout's `<platformActionList>` section** so the action is immediately visible on the record page after deploy.

```xml
<platformActionList>
    <actionListContext>Record</actionListContext>
    <platformActionListItems>
        <actionName>AI_Loan_Application__c.Approve</actionName>
        <actionType>QuickAction</actionType>
        <sortOrder>0</sortOrder>
        <subtype>Action</subtype>
    </platformActionListItems>
    <platformActionListItems>
        <actionName>AI_Loan_Application__c.New_Document</actionName>
        <actionType>QuickAction</actionType>
        <sortOrder>1</sortOrder>
        <subtype>Action</subtype>
    </platformActionListItems>
    <platformActionListItems>
        <actionName>Edit</actionName>
        <actionType>StandardButton</actionType>
        <sortOrder>2</sortOrder>
        <subtype>StandardButton</subtype>
    </platformActionListItems>
</platformActionList>
```

**Placement rules:**
- `<actionListContext>` is a direct child of `<platformActionList>` — declared **once per block**, NOT inside each `<platformActionListItems>`. Placing it inside items causes `Error parsing file: Element actionListContext invalid at this location in type PlatformActionListItem`.
- `<platformActionListItems>` children contain only: `<actionName>`, `<actionType>`, `<sortOrder>`, `<subtype>` — nothing else.
- Custom actions go **before** standard buttons (Edit, Delete, Clone) — they're the demo story.
- `sortOrder` is 0-indexed and determines left-to-right order in the action bar.
- Always keep `Edit` in the list — removing it confuses users mid-demo.
- `actionName` format for object-specific actions: `<Object>.<ActionAPIName>`
- `actionName` format for global actions: just the action API name
- Cap visible actions at 5 — beyond that they spill into the "more actions" dropdown.

## Global vs object-specific

| Type | Scope | Where it appears | When to use |
|---|---|---|---|
| **Object-specific** | One SObject | That object's record page action bar | Most demo actions — "Approve Loan", "New Document" |
| **Global** | Org-wide | Publisher (utility bar, Home, any page) | Cross-object actions — "Log a Call", "New Task", "Quick Note" |

**Default to object-specific.** Global actions are useful for utility-bar items in console apps, but most demo actions are contextual to a record.

## What to produce

### Files to write

1. **`quickActions/<Object>.<ActionName>.quickAction-meta.xml`** — one per object-specific action. Top-level `quickActions/` folder, filename dot-prefixed with the object API name.
2. **`quickActions/<ActionName>.quickAction-meta.xml`** — one per global action (no object prefix).
3. **Updated `layouts/<Object>-<Layout>.layout-meta.xml`** — add `<platformActionList>` block to assign actions to the record page action bar. Only modify the action list section — never touch field sections, related lists, or other parts of the layout.
4. **`./demo-reviews/<slug>/action-review.md`** — the artifact the SE reviews before deploying.

Write files directly. Ask before overwriting existing files. Never deploy, commit, or push.

Use `project-state-tracking` before writing. Require an explicit/current project
root, read or create `<project-root>/.solution_context/project-state.md`, and
record action and placement decisions, files changed, validation, blockers, and
the next action.

### review.md format

```markdown
# Quick Action Review — <demo slug>

Generated <date>. Objects touched: <N>. Actions proposed: <A> (<N> new, <E> reused).

## Existing Inventory

### <Object>
| Existing action | Type | Label | In action bar? |
|---|---|---|---|
| New_Note | Create | New Note | Yes (position 3) |

## Proposed Actions

### <Object>

| # | API name | Type | Label | Fields | Predefined values |
|---|---|---|---|---|---|
| 1 | Approve | Update | Approve | Status__c (Required), Approved_Date__c (Edit), Approval_Notes__c (Edit) | Status__c = "Approved", Approved_Date__c = TODAY() |
| 2 | New_Document | Create → AI_Document__c | New Document | Name (Required), Document_Type__c (Edit), Status__c (Edit) | Status__c = "Draft" |

### Action bar order (after placement)
1. Approve *(new)*
2. New Document *(new)*
3. Edit *(standard)*
4. Delete *(standard)*

## Flags
- ⚠ None
```

## Guardrails

- **Never deploy, commit, or push.** Generate files, surface the deploy command, stop.
- **Always mirror the project's API version.** Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `*-meta.xml` `<apiVersion>` → ask the SE.
- **Never reference fields that don't exist.** Cross-check every field in the action layout and field overrides against the schema inventory.
- **Never reference a Flow that doesn't exist.** If the SE wants a Flow action, verify the flow is deployed or flag it as a prerequisite.
- **Never reference an LWC that doesn't exist.** Confirm the exact component name with the SE.
- **Never silently overwrite an existing quick action.** Flag conflicts; ask before replacing.
- **Never modify page layout sections other than `<platformActionList>`.** This skill touches only the action bar — field sections, related lists, and other layout parts are layout-generator's territory.
- **Never exceed 6 fields in an action layout.** It's a quick form, not a page layout.
- **Never exceed 5 actions in the visible action bar.** More spill into "more actions" and are invisible during demos.
- **Never generate flows, Apex, LWC, validation rules, or permission sets.** Out of scope.
- **Never create a Create action without verifying the parent-child relationship exists.** The `targetParentField` must be a real lookup/MD field on the child object pointing to the parent.

## After writing files

Print to chat:
1. Absolute path of the output folder.
2. Per object: one-line summary — *"AI_Loan_Application__c — 3 actions (Approve, New Document, Submit for Review), action bar updated."*
3. Any ⚠ flags (missing fields, referenced flows/LWC that don't exist, actions that reference record types not yet deployed).
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
5. Suggest next steps as **user prompts, not skill names**:
   - **If FlexiPages exist but no custom app:**
     > *"Want a custom Lightning App with branding so the demo opens to the right tabs and action bar? Tell me the app name."*
   - **If the demo has no validation rules yet and actions create/update data:**
     > *"Want validation rules to make the demo feel real (e.g. 'can't approve without notes', 'loan amount must be positive')? Tell me which behaviours to guard."*
   - **If a Flow-based action was flagged as needing a flow that doesn't exist:**
     > *"The 'Start Onboarding' action needs a flow called `AI_Onboarding_Flow` — want me to build that flow?"*

## Failure modes to avoid

- **Actions not visible on the record page.** Generating `QuickAction` metadata without updating the page layout's `<platformActionList>` means the action exists but nobody sees it. Always update placement.
- **Too many fields in the action layout.** A 12-field "quick" action is slower than editing the record directly. Cap at 6.
- **Predefined values that reference non-existent fields.** `$Record.Approved_By__c` fails silently if the field doesn't exist on the object.
- **Create actions without a valid parent-child relationship.** `targetParentField` must point to a real lookup/MD field — if it's wrong, the action opens but the parent isn't pre-populated.
- **Flow actions referencing deleted/renamed flows.** The action deploys but clicking it shows "Flow not found." Always verify.
- **Action bar overflow.** More than 5 custom actions in the visible bar means the SE has to click "more" mid-demo. Curate ruthlessly.
- **Forgetting Edit/Delete in the action bar.** Overriding `<platformActionList>` replaces the defaults entirely. Always keep standard buttons unless the SE explicitly excludes them.

## Gotchas

- **Quick action files go at the TOP-LEVEL `quickActions/` folder, NOT under `objects/<Object>/`.** SFDX source format does not recognise `quickActions/` as a valid child directory under an object folder. The filename encodes the object association: `<Object>.<ActionName>.quickAction-meta.xml`. Nesting under objects causes `TypeInferenceError`.
- **`<actionListContext>` is a child of `<platformActionList>`, NOT of `<platformActionListItems>`.** Declared once per block. Placing it inside each item causes `Element actionListContext invalid at this location`. Items contain only `<actionName>`, `<actionType>`, `<sortOrder>`, `<subtype>`.
- **Overriding `<platformActionList>` replaces ALL default actions.** Once you add a `<platformActionList>` block to a layout, Salesforce stops using the publisher default. If you list 3 custom actions but forget Edit/Delete/Clone, those standard buttons disappear. Always include the standard buttons the SE expects.
- **`actionName` format differs between object-specific and global actions.** Object-specific: `<Object>.<ActionAPIName>` (e.g. `AI_Loan_Application__c.Approve`). Global: just the API name (e.g. `LogACall`).
- **Quick actions are per-layout, not per-record-type.** If an object has 3 record types with 3 layouts, you need to update `<platformActionList>` on all 3 layouts — or only the layouts where the action should appear.
- **`targetParentField` is the API name of the lookup field ON THE CHILD, not the parent.** For `AI_Document__c` looking up to `AI_Loan_Application__c` via a field called `Loan_Application__c`, the value is `Loan_Application__c` (the field API name on the child).
- **`targetRecordType` format: `<ChildObject>.<RecordTypeDeveloperName>`** — no `__c` on the record type developer name itself. Same format as profile record-type references.
- **Field overrides use formula syntax, not literal values.** Text must be in quotes: `"Approved"`, not `Approved`. Dates use `TODAY()`. User references use `$User.FirstName`.
- **`optionsCreateFeedItem` should be `false` for demos.** Setting it to `true` posts to Chatter every time the action fires — noisy and distracting during demos.
- **AutoNumber Name fields cannot appear in Create action layouts.** If the child object uses AutoNumber, omit the Name field from the action layout — it auto-populates. Including it shows a read-only empty field that confuses the audience.
- **Action layout fields MUST exist on the target object (for Create) or the source object (for Update).** A Create action on `AI_Document__c` can only show `AI_Document__c` fields — not fields from the parent `AI_Loan_Application__c`.
- **Global actions don't have record context.** You cannot use `$Record.*` in predefined values on global actions — there's no parent record. Use `$User.*` or literal values instead.

## Vertical calibration

If the demo has a known vertical and you want a starting set of industry-appropriate actions, read [`references/vertical-calibration.md`](references/vertical-calibration.md) for a per-industry action table (Banking, Wealth, Health Provider/Payer, Retail, Insurance, Public Sector). Do not hardcode — pick the 2–4 actions that fit the demo narrative and verify them against the schema inventory.

## Examples

**User:** "Add an Approve action to the Loan Application record page."

Inventory existing actions on `AI_Loan_Application__c`. Propose an Update action named `Approve` with fields: Status__c (Required, predefined to "Approved"), Approved_Date__c (Edit, predefined to `TODAY()`), Approval_Notes__c (Edit). Update the layout's `<platformActionList>` to show Approve at position 0, Edit at position 1. Emit `quickActions/Approve.quickAction-meta.xml` and the updated layout fragment.

**User:** "Create a quick action to log site visits on Account."

Propose a LogACall action named `Log_Site_Visit` with Subject (Required, predefined to "Site Visit"), Description (Edit), and ActivityDate (Edit, predefined to `TODAY()`). Place at position 0 in Account's action bar. Emit as `force-app/main/default/quickActions/Account.Log_Site_Visit.quickAction-meta.xml`.

**User:** "Add a New Document button that creates a child record from the Loan Application."

Verify the parent-child relationship: `AI_Document__c` has lookup `Loan_Application__c` to `AI_Loan_Application__c`. Propose a Create action named `New_Document` targeting `AI_Document__c`, with fields: Name (Required), Document_Type__c (Edit), Status__c (Edit, predefined to "Draft"). Set `targetParentField` to `Loan_Application__c`, pre-select record type if one exists. Place in the loan application layout action bar.

For version history, see [`README.md`](README.md#version-history).
