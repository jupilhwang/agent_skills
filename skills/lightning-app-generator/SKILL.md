---
name: lightning-app-generator
description: "Generates a custom Salesforce Lightning App for a demo: the branded navigation shell that groups tabs, sets app-level branding, and configures the utility bar. Use when a Salesforce SE asks to \"create a Lightning app for this demo\", \"build a custom app with these tabs\", \"set up the nav bar\", \"add a utility bar\", or \"console app for the support demo\". Prefer over forcedotcom/afv-library generating-custom-application (invoked internally for XML). Do not use for objects/fields (metadata-generator), FlexiPages (flexipage-generator), layouts/record types (layout-generator), or flows and validation rules."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and a project-level sfdx-project.json with
  sourceApiVersion. Can be used independently after metadata-generator, or after
  layout-generator and flexipage-generator for a full UI stack.
  Delegates XML emission to the forcedotcom/afv-library skills (npx skills add forcedotcom/afv-library).
metadata:
  demo-skills-version: "1.0.2"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Lightning App Generator

Build a custom Lightning App — the branded navigation shell that groups tabs, configures branding, sets the utility bar, wires action overrides to FlexiPages, and gives the demo a polished, role-specific entry point.

## Contents

- When to use this skill — situations that call for a custom app
- Inputs to accept — brief, tabs, branding, utility items
- Pre-generation configuration — settings to confirm first
- Always inventory existing apps first — read what exists before writing
- What to produce — app metadata and supporting artifacts
- Design rules — nav, branding, and utility bar conventions
- Guardrails — hard limits
- After writing files — deploy and verify steps
- Failure modes to avoid, Gotchas, Common deployment errors — pitfalls and fixes
- Examples — sample requests and output
- README.md — human-oriented overview

## When to use this skill

- SE has built schema (via `metadata-generator`) and wants a custom app to surface it — not the generic "Sales" or "Service" app nav.
- Brief calls for a branded experience: *"open the demo in a 'Lending Hub' app with our colours"*, *"the demo needs a console app for the service team"*.
- SE wants to control which tabs appear and in what order — demo flow depends on the nav bar telling a story left-to-right.
- SE needs a utility bar (timer, notes, recent items, Omni-Channel) at the bottom of the Lightning Experience.
- SE has FlexiPages and needs action overrides to route the "View" action through the custom record page instead of the default.
- SE wants different app experiences per profile (admin vs rep vs manager).

Do **not** use this skill to:
- Create custom objects or fields — use `metadata-generator`.
- Create Lightning Record Pages / FlexiPages — use `flexipage-generator`.
- Create classic page layouts or record types — use `layout-generator`.
- Create list views — use `list-view-generator`.
- Generate validation rules, flows, Apex, LWC, or permission sets.
- Deploy or assign the app to profiles — surface as instructions, not automated actions.

## Inputs to accept

1. **Schema source** — required. One of:
   - Live org alias — use `sf org login list`, `sf project retrieve start -m CustomApplication,CustomTab` to inventory what is already there.
   - Retrieved sfdx metadata folder.
   - A `metadata-generator`, `layout-generator`, or `flexipage-generator` output from this session.
   - A pasted schema or tab list from earlier in the conversation.
   If no source is provided, ask once: *"Which org or metadata folder should I build the Lightning app on top of?"* Do not proceed without a source.
2. **App name and label** — required. Ask if not stated:
   > *"What should the app be called? Give me a name (e.g. 'Lending Hub', 'Claims Console', 'Partner Portal Admin')."*
3. **Navigation type** — required. Ask if not inferable from context:
   > *"Should this be a Standard navigation app (tab bar, linear flow — best for most demos) or a Console app (split-view, multi-tab workspace — best for service/support demos)?"*
   Default to Standard unless the SE explicitly says console, support, service desk, or multi-record workflow.
4. **Tabs to include** — required. Ask if not stated:
   > *"Which tabs should appear in the nav bar, and in what order? (e.g. 'Home, Accounts, Loan Applications, Documents, Reports'). I'll include standard tabs like Home automatically unless you tell me to exclude them."*
5. **Branding** — ask once:
   > *"Want custom branding on the app header?
   > (a) Yes — give me a hex colour (e.g. '#0070D2' Salesforce blue, '#1B5E20' banking green, '#B71C1C' insurance red)
   > (b) No branding — use org defaults.
   > Which would you prefer?"*
6. **Utility bar** — optional. Ask only if the demo type suggests it (console apps, service demos, or SE mentions timer/notes):
   > *"Want a utility bar at the bottom? Common items: Notes, History, Timer, Omni-Channel. Tell me which, or say 'skip'."*
7. **Action overrides** — optional. If FlexiPages exist for the demo's objects, ask:
   > *"I see FlexiPages for [objects]. Should I wire the app to open those custom record pages by default (action overrides), or leave it on the standard view?"*
8. **Profile action overrides** — optional. If the demo has multiple personas, ask:
   > *"Should different profiles see different record pages when they open a record in this app? Tell me which profile gets which page (e.g. 'Loan Officer → LoanOfficer_Record_Page, Underwriter → Underwriter_Record_Page'), or say 'same for all'."*
9. **Vertical / industry** — optional. Inherit from session context. Used to calibrate default tab order and branding colour suggestions.

## Pre-generation configuration

Before generating, ask the SE one question if not already answered in this session:

**Q1 — API name prefix:**
> "What prefix should I use on net-new API names?
> (a) `AI_` (default)
> (b) A custom prefix — tell me what it is.
> (c) No prefix.
> Which would you prefer?"

Lock the value for the session and note it in `review.md`.

**Output path:** Application metadata goes under:
- `force-app/main/default/applications/<AppAPIName>.app-meta.xml`

Review docs live **outside** `force-app/` — write to `./demo-reviews/<slug>/` (same slug used by other skills if already run).

## Always inventory existing apps first

Before emitting anything, check what the org already has. Duplicate app names confuse SEs in the App Launcher.

**Inventory steps:**

1. **List existing custom applications**: name, label, navType (Standard/Console), tab list, whether they have custom branding.
2. **List existing tabs**: custom tabs from the schema, standard tabs already in use.
3. **List existing FlexiPages**: check if action overrides should reference them.
4. **Classify each proposed app** as:
   - **Reuse as-is** — an existing app already matches the brief.
   - **Reuse and supplement** — an existing app fits but needs tabs added or branding updated.
   - **Net new** — no comparable app exists.
   - **Conflict** — an existing app uses the same API name or label. Flag; do not silently replace.

Surface the inventory in `review.md`.

## What to produce

### Files to write

1. **`applications/<AppAPIName>.app-meta.xml`** — the custom application metadata. One file per app. Delegates XML structure to `generating-custom-application` (afv-library).
2. **`profiles/Admin.profile-meta.xml`** — System Admin profile fragment granting `<applicationVisibilities>` so the app is visible and (optionally) default for Admin immediately on deploy. See "Always grant System Admin app visibility" below.
3. **`./demo-reviews/<slug>/app-review.md`** — the artifact the SE reviews before deploying.

Write files directly. Ask before overwriting existing files. Never deploy, commit, or push.

Use `project-state-tracking` before writing. Require an explicit/current project
root, read or create `<project-root>/.solution_context/project-state.md`, and
record the app decision, files changed, validation, blockers, and next action.

**Review docs live OUTSIDE `force-app/` so they never deploy.**

### XML generation — delegated to generating-custom-application

**This skill plans and decides; `generating-custom-application` (from forcedotcom/afv-library) owns the XML.**

This skill determines:
- App name, label, description
- Navigation type (Standard vs Console)
- Tab list and ordering
- Branding configuration (header colour, override org theme)
- Utility bar reference
- Action overrides and profile action overrides
- Form factors
- Navigation settings

Then delegates to `generating-custom-application` for XML emission following its rules:
- `uiType` always `Lightning`
- `formFactors` always `["LARGE"]` (add `"SMALL"` only if SE asks for mobile)
- Navigation flags defaulted to `false`
- Branding block with valid hex colour
- Action overrides with `type: "Flexipage"` pointing to exact FlexiPage names

**What this skill owns vs what generating-custom-application owns:**

| Concern | Owner |
|---|---|
| Which app to create, what name/label/description | **lightning-app-generator** (this skill) |
| Navigation type decision (Standard vs Console) | **lightning-app-generator** (this skill) |
| Tab selection, ordering, and demo-flow rationale | **lightning-app-generator** (this skill) |
| Branding colour selection and accessibility check | **lightning-app-generator** (this skill) |
| Utility bar contents decision | **lightning-app-generator** (this skill) |
| Action override planning (which FlexiPages to wire) | **lightning-app-generator** (this skill) |
| Profile action override planning (persona → page mapping) | **lightning-app-generator** (this skill) |
| Inventory of existing apps and conflict detection | **lightning-app-generator** (this skill) |
| Review docs and follow-up prompts | **lightning-app-generator** (this skill) |
| XML structure, element ordering, property formats | **generating-custom-application** (afv-library) |
| Enhancement rules (auto-add standard tabs, branding enforcement) | **generating-custom-application** (afv-library) |
| Verification checklist enforcement | **generating-custom-application** (afv-library) |

### Always grant System Admin app visibility

A custom app that deploys without an `<applicationVisibilities>` entry on the Admin profile is **invisible in the App Launcher** — the SE deploys, opens the org, and can't find the app. This is the same class of problem as record types without `<recordTypeVisibilities>`.

Always emit a `profiles/Admin.profile-meta.xml` fragment containing:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Profile xmlns="http://soap.sforce.com/2006/04/metadata">
    <applicationVisibilities>
        <application>AI_Lending_Hub</application>
        <default>true</default>
        <visible>true</visible>
    </applicationVisibilities>
</Profile>
```

**Rules:**
- `<application>` = the app's `fullName` (API name), matching the filename without `.app-meta.xml`.
- `<visible>true</visible>` — always. Without it, the app doesn't appear in the App Launcher for Admin.
- `<default>true</default>` — set to `true` so the demo opens directly to this app when Admin logs in. If the SE explicitly says "don't make it the default", set to `false`. Only one app can be `<default>true</default>` per profile — setting a new default replaces the old one.
- The profile fragment is **additive** — `sf project deploy` merges it with existing Admin profile metadata. It won't overwrite other `<applicationVisibilities>` entries already on Admin.
- If multiple apps are generated in the same session, only one can be `<default>true</default>`. The most recently requested app gets default; others get `<default>false</default>` but `<visible>true</visible>`.

**Note in `app-review.md`** under a "Standard infrastructure" section: *"System Admin profile granted app visibility (visible + default). Other personas need the app assigned via Setup → App Manager → Assigned Profiles, or via a separate profile/permission-set deployment."*

## Design rules

### Navigation type
1. **Default to Standard.** Most demos are linear tab-based walkthroughs. Console adds cognitive load for prospects unfamiliar with split-view.
2. **Use Console only when the demo story demands multi-record context** — service desk scenarios, call-centre workflows, or any "manage multiple cases simultaneously" narrative.
3. **Never mix Standard and Console in a single demo** without the SE explicitly requesting it — switching between nav paradigms mid-demo confuses prospects.

### Tab ordering
1. **Home first, always.** Salesforce convention; removing it breaks App Launcher expectations.
2. **Demo-critical objects next.** The tabs the SE will click first in the demo flow go positions 2–4. Think left-to-right = demo-flow order.
3. **Standard objects after custom.** Accounts, Contacts, Opportunities go after the demo's custom objects — they're "supporting context", not the narrative focus.
4. **Limit to 7±2 tabs.** More than 9 tabs creates a "More" dropdown that hides demo objects. If the demo has 12 custom objects, curate — not all need a tab in this app.
5. **Reports/Dashboards last** (if included). They're demo "proof points", not daily-driver tabs.

### Branding
1. **Always suggest branding.** An unbranded app looks generic; a branded app looks "built for this customer." Low effort, high polish.
2. **Vertical colour defaults** (suggest these if SE doesn't specify):
   - Banking/Wealth: `#1B5E20` (deep green) or `#0D47A1` (navy blue)
   - Health: `#00695C` (teal) or `#1565C0` (medical blue)
   - Insurance: `#B71C1C` (deep red) or `#1A237E` (indigo)
   - Retail: `#E65100` (retail orange) or `#4A148C` (purple)
   - Public Sector: `#263238` (slate) or `#01579B` (civic blue)
   - Telco: `#311B92` (deep purple) or `#006064` (dark cyan)
   - Generic/Salesforce: `#0070D2` (Salesforce blue)
3. **WCAG AA contrast check.** White text on the header colour must have ≥4.5:1 contrast ratio. All colours above pass. If the SE picks a light colour, warn that header text may be unreadable.
4. **`shouldOverrideOrgTheme: false` by default.** Only set to `true` if the SE explicitly wants this app to look completely different from the rest of the org.

### Utility bar
1. **Omit by default for Standard nav apps** — most demo walkthroughs don't need it and it adds visual noise.
2. **Include by default for Console apps** — console users expect Notes, History, and Timer at minimum.
3. **Common utility items for demos:**
   - Notes — always useful, low noise
   - History — helps SE navigate back mid-demo
   - Timer / Stopwatch — useful for SLA demos
   - Omni-Channel — essential for routing demos
4. **Max 4 items.** More clutters the bottom bar.

### Action overrides
1. **Only create action overrides if FlexiPages exist.** No FlexiPage = no override. Don't override to the standard page — that's the default behaviour.
2. **Wire "View" action to the record page FlexiPage.** This is the most common override — when a user clicks a record, open the custom record page instead of the default.
3. **Wire "Tab" action to an App Page FlexiPage** if one exists for the Home tab.
4. **Always set `formFactor` to "Large"** unless the SE explicitly asks for mobile overrides.
5. **Type is always "Flexipage"** when overriding with a Lightning record page.
6. **Never override standard objects unless the SE explicitly asks.** Standard Salesforce tabs (Account, Contact) have their own record pages that work fine. Override only custom objects.

### Profile action overrides
1. **Only use when the demo has persona-specific FlexiPages.** If `flexipage-generator` produced one page per persona, wire the per-profile overrides here.
2. **Profile must exist in the org.** If the profile hasn't been created yet, flag it — don't emit an override that will be silently ignored.
3. **Always include an "Admin" profile override** pointing to the most-complete page (same pattern as layout-generator's Admin profile fragment).

## Guardrails

- **Never deploy, commit, or push.** Generate files, surface the deploy command, stop.
- **Always emit `profiles/Admin.profile-meta.xml`** with `<applicationVisibilities>` for every net-new app. Without it, the app is invisible in the App Launcher even for Admin.
- **Always mirror the project's API version.** Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `*-meta.xml` `<apiVersion>` → ask the SE.
- **Never silently overwrite an existing custom application.** Flag conflicts in `review.md`; ask before replacing.
- **Never include tabs that don't exist.** Cross-check every tab reference against the inventory. A tab for a non-existent object causes deploy failure.
- **Never override actions to FlexiPages that haven't been deployed.** The FlexiPage must exist in the org (or be in the same deploy package) before the override can reference it.
- **Never default to Console navigation.** Standard is the default; Console requires explicit SE confirmation.
- **Never exceed 9 tabs without confirmation.** More than 9 creates a "More" dropdown that hides objects from the demo flow.
- **Never emit an action override for a standard object** without explicit SE confirmation. Standard objects have their own record pages.
- **Never generate FlexiPages, layouts, objects, or fields.** Out of scope. Surface as follow-ups.
- **Defer XML correctness to generating-custom-application.** This skill does not own XML element ordering, tag structure, or property formats.

## After writing files

Print to chat:
1. Absolute path of the output file.
2. One-line summary: *"AI_Lending_Hub — Standard nav, 6 tabs, branded (#1B5E20), utility bar (Notes, History), 2 action overrides (Loan_Application, Document)."*
3. Any ⚠ flags (missing tabs, FlexiPages not yet deployed, profile overrides pointing to profiles that don't exist, existing app conflicts).
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
   (Deploys both the app and the Admin profile fragment together.)
5. Post-deploy setup instructions:
   > *"System Admin can already see this app (profile fragment deployed). For other personas, assign the app via Setup → Apps → App Manager → [App Name] → Manage → Assigned Profiles. Or deploy a `*.appMenu-meta.xml` if you want to control visibility via metadata."*
6. Suggest next steps as **user prompts, not skill names**:
   - **If FlexiPages don't exist yet for the demo's objects:**
     > *"The action overrides reference custom record pages that don't exist yet. Want me to build Lightning Record Pages for [objects] so the app opens to the right view?"*
   - **If list views haven't been generated yet:**
     > *"Want list views so the tabs open with the right records in view (e.g. 'My Open Loans') instead of Recently Viewed?"*
   - **If no compact layouts exist (highlights will look generic):**
     > *"Want compact layouts for the highlights panel so the record page header shows the right fields at a glance?"*

## Failure modes to avoid

- **App without branding.** An unbranded app looks like a default sandbox. Always suggest branding — it takes one hex colour and transforms the perception.
- **Tabs in wrong order.** The nav bar is the demo's table of contents. If "Reports" is tab 2 and the demo object is tab 7, the SE has to scroll past irrelevant tabs mid-demo.
- **Action overrides to missing FlexiPages.** Deploys succeed but clicking a record shows a blank page or an error. Always verify FlexiPages exist.
- **Console nav for a simple demo.** Console adds split-view UI complexity that confuses prospects. Only use when the demo story requires multi-record context.
- **10+ tabs.** The "More" dropdown hides tabs. If the SE has 12 objects, curate the app's tabs to the 7 most critical and access the rest from Search or Related Lists.
- **Profile overrides to non-existent profiles.** The override deploys cleanly but has no effect — the profile doesn't exist so no one gets the override.
- **Missing Home tab.** Users expect Home in position 1. Removing it breaks App Launcher convention and confuses orientation.

## Gotchas

- **Apps must be assigned to profiles before users see them in the App Launcher.** Deploying the `*.app-meta.xml` alone creates the app in the org but doesn't make it visible. This skill always emits an Admin profile fragment with `<applicationVisibilities>` so Admin sees it immediately. Other profiles need manual assignment or a separate profile deployment.
- **Action override `content` value must match the FlexiPage `fullName` exactly** — case-sensitive, no `.flexipage-meta.xml` suffix. `AI_Loan_Application_Record_Page`, not `AI_Loan_Application_Record_Page.flexipage-meta.xml`.
- **Console apps require a `UtilityBar` to be functional.** A console without a utility bar looks broken — the bottom panel is empty. Always pair console nav with at least a basic utility bar.
- **`navType` cannot be changed after app creation in the UI** — it can only be changed via metadata deploy. If the SE picks the wrong nav type, they'll need to re-deploy rather than edit in Setup.
- **Tab API names differ between standard and custom.** Standard tabs: `standard-Account`, `standard-Contact`, `standard-home`. Custom object tabs: the object API name minus `__c` plus suffix — but safest to use the tab API name from `sf project retrieve start -m CustomTab`.
- **`shouldOverrideOrgTheme: true` affects ALL pages in this app** — not just the header. It can make dialogs and popovers look different from the rest of the org. Default to `false`.
- **Utility bar items require separate metadata** (`UtilityBar` type). This skill references them by name but doesn't emit utility bar metadata — if a custom utility bar doesn't exist, flag it.
- **The App Launcher shows all apps assigned to the user's profile.** If the SE's Admin profile has 15 apps assigned, the demo app gets lost in the grid. Consider making it the default app for the demo profile.

## Common deployment errors (and how to avoid them)

Most XML-structural errors are caught by `generating-custom-application`. The errors below are planning-level — owned by this skill:

1. **`Tab not found: AI_Loan_Application__c`** — tab references must match deployed `CustomTab` API names. Always verify tabs exist in the inventory before including them.
2. **`FlexiPage not found: AI_Loan_Record_Page`** — action override `content` references a FlexiPage that hasn't been deployed. Deploy FlexiPages first, or include them in the same source-dir deploy.
3. **`Profile not found: Loan Officer`** — profile action overrides reference a profile that doesn't exist in the target org. Flag in `review.md`.
4. **`Duplicate application API name`** — an app with the same `fullName` already exists. Surface in inventory; ask before overwriting.
5. **`Invalid hex color format`** — branding `headerColor` must be a valid 6-digit hex with `#` prefix (e.g. `#0070D2`). 3-digit shorthand (`#07D`) is not supported.

## Examples

**User:** "Create a custom Lightning app called 'Lending Hub' for this banking demo."

Inventory existing apps, confirm net-new. Ask for tab list (SE says: "Home, Loan Applications, Documents, Accounts, Reports"). Default to Standard nav. Suggest branding `#1B5E20` (banking green). Omit utility bar (Standard nav). Wire action overrides for `AI_Loan_Application__c` → FlexiPage if one exists. Emit `AI_Lending_Hub.app-meta.xml` via `generating-custom-application`. Surface profile assignment instructions.

**User:** "Build me a console app for the service team with a utility bar."

Confirm Console nav. Ask for tabs and utility bar items (SE says: "Cases, Accounts, Contacts, Knowledge" + utility "Notes, History, Omni-Channel"). Suggest branding `#0070D2`. Emit with `navType: Console`, utility bar reference. Flag that Omni-Channel requires a routing config to be deployed first.

**User:** "I just need a simple app that groups my 3 custom objects — no branding."

Inventory custom tabs from the schema. Propose Standard nav, Home + 3 custom object tabs + Accounts. Branding: org default (no override). No utility bar, no action overrides. Minimal output.

For version history, see [`README.md`](README.md#version-history).
