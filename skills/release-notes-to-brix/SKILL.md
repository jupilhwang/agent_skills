---
name: release-notes-to-brix
description: "Turns a specific Salesforce release (Spring, Summer, Winter + year, or latest/current release) plus a feature or industry into a full implementation package: BRIX catalogue check, release auto-resolution, setup steps from Salesforce Help, permissions and licences, generated metadata (permission set, package.xml, Q Brix config YAML), CumulusCI tasks, xDO registration checks, and roboscript discovery. Use when a release is named alongside a feature. Not for plain BRIX search/install (brix-advisor), org audits (org-audit), or demo storytelling (demo-story-advisor)."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf), VPN access to Salesforce-EMU resources, and
  access to Salesforce Help release notes. Optional: access to qbrix_cli
  repository for roboscript reuse.
  Uses the Playwright MCP to read help.salesforce.com and the QLabs and brix MCP servers to check org state; without them, ask the user to paste the release-note text.
metadata:
  demo-skills-version: "1.9.3"
  demo-skills-author: "Sohail Azam"
  demo-skills-category: "demo-building"
---

# Release Notes to BRIX

## Contents

- When to use this skill — release-referenced requests; release calendar and auto-resolution
- Ownership boundary (strict) — what this skill does and does not own
- Instructions — steps 0-8: check existing BRIX, collect inputs, gather sources, extract prerequisites, build metadata/XML, roboscript opportunities, org strategy decision, Feature Delivery Dossier, handoff
- Project state tracking — recording progress
- Gotchas — common pitfalls
- Command references — CLI commands used
- Examples — Health Cloud, non-Health-Cloud industry, multi-feature intake
- README.md and references/ — supporting docs and reference material

## When to use this skill

Use this skill when the user wants to convert Salesforce release-note updates into a BRIX-ready implementation plan for a specific industry feature.

Typical requests:

- "Check the latest release for Health Cloud and tell me what to enable."
- "I want to pick a feature from Industries release notes and BRIX it."
- "Give me setup, permissions, licences, and metadata files for this feature."
- "Use release docs and map everything I need for a PR."

This skill supports multiple industries and always starts by asking for:

1. Target release (user-selected each run)
2. Target industry
3. Target feature

When the user says "current release" or "latest release", resolve to an explicit release label automatically using the release calendar below — do not ask the user to confirm unless the current date falls within a sandbox preview window where two releases overlap.

### Release calendar and auto-resolution

Salesforce has **3 release cycles per year**:

| Season | Sandbox preview | Production deployment | Release # |
|--------|-----------------|-----------------------|-----------|
| Winter | Early Sep       | Sep–Oct               | +0 from prior Summer |
| Spring | Early Jan       | Jan–Feb               | +2 |
| Summer | Early May       | May–Jun               | +4 |

Release numbers: Winter '25 = 252, increments by 2 each cycle (Summer '25 = 256, Winter '26 = 258, Spring '26 = 260, Summer '26 = 262 …).
API version formula: `api_version = 63.0 + (release_num - 254) / 2`
The calendar is a pattern, not a guarantee. If the user's date or release label conflicts with it, defer to the official Salesforce release schedule.

Use today's date to compute `{RELEASE_NUM}` and `{RELEASE_LABEL}` silently at skill start. State the resolved release label in the opening line of your response (for example: "Working from **Summer '26** (release=262, API v67.0).") so the user can correct it if wrong.

## Ownership boundary (strict)

This skill owns:

- Release-note-driven feature extraction and implementation preparation
- Setup dependencies, permissions/licences, and enablement sequencing
- Metadata/XML packaging guidance for BRIX PRs
- Roboscript candidate discovery from `qbrix_cli`

This skill does not own:

- BRIX order, install, or upgrade execution in Demo Store
- Full org inventory or broad readiness audits
- Storytelling, persona narrative, or talk track design

If user intent shifts to those areas, hand off immediately:

- BRIX search/install/upgrade -> [brix-advisor](../brix-advisor/SKILL.md)
- Org inventory/readiness -> [org-audit](../org-audit/SKILL.md)
- Storyline/talk track creation -> [demo-story-advisor](../demo-story-advisor/SKILL.md)

## Instructions

Follow this sequence every time.

### 0) Check if a BRIX already exists (mandatory first step)

Before extracting release notes or generating any files, check the live BRIX catalogue for the requested feature using `brix-advisor` MCP tools (`mcp__brix__searchRecipes`, `mcp__brix__qverse_search_formatted`, or `mcp__brix__neuron_search_typed`).

- **If a matching BRIX is found**: Tell the user, show the Demo Store link, and ask: "A BRIX for this feature already exists — do you want to install it, or do you still need a new PR package (e.g. for customisation or a fork)?" Only continue with the dossier if the user confirms they need a new PR package.
- **If no BRIX is found**: Continue to step 1 without asking — proceed with the full release-notes-to-BRIX workflow.

This avoids generating a full dossier for features that are already packaged and deployable.

### 1) Collect inputs first (mandatory)

Ask for:

1. Salesforce release target (for example: Spring, Summer, Winter + year)
2. Industry (for example: Health Cloud, Financial Services Cloud, Manufacturing Cloud)
3. Feature name(s) to implement

Then ask: "Do you have any extra documents or internal notes to include?"

- If yes: collect and prioritize those documents as first-class sources.
- If no: continue with Salesforce Help release notes only.

Do not begin implementation guidance before this intake is complete.

If release is ambiguous, ask a forced clarification:

- "Which exact release should I use (for example: Spring '26 / Summer '26 / Winter '27)?"

**Multi-feature batching rule**: when the user names more than one feature, generate one dossier per feature by default. Combine into a single dossier only when features share the same prerequisites and metadata dependencies strongly enough that splitting would duplicate content. State the batching decision explicitly at the top of the response.

### 2) Gather source material in priority order

Use this source precedence:

1. User-provided documents (internal setup guides, playbooks, prior PR docs)
2. Salesforce release notes for selected release
3. Salesforce feature/setup linked docs
4. `qbrix_cli` references for automation/roboscript reuse

For Salesforce release notes, navigate this path on `help.salesforce.com`:

Release -> Industries -> selected industry -> selected feature

Record source links for each extracted instruction.

Use execution path discipline for all data gathering:

**Release feature data (primary source)**
- Path A (preferred): fetch the release note page live from `help.salesforce.com` using the Playwright MCP browser tools — `help.salesforce.com` is JS-rendered and `WebFetch` returns a loading shell. Use this sequence:
  1. `mcp__playwright__browser_navigate` — navigate to the target URL (prefer exact `articleView?id=...` URLs when known)
  2. `mcp__playwright__browser_wait_for` — wait for the article body to appear (wait for text that should be in the article, or `time: 3` as a fallback)
  3. `mcp__playwright__browser_snapshot` — capture the accessibility tree to extract article text, headings, and links
  4. If the snapshot contains only shell content (`Loading`, `Sorry to interrupt`, `CSS Error`, or mostly nav/header text), treat it as a failed extraction — do not use as evidence
- Path A.1 (mandatory follow-through): release note pages typically link to dedicated "Set Up {Feature}" or "Configure {Feature}" articles that contain the full step-by-step detail the release note summary omits. **Follow every linked setup article found on the release note page** using the same Playwright MCP sequence — extract setup steps, prerequisites, permissions, and field/object names from each. If a linked article also returns a shell after the full sequence, record its URL under "Not Found / Blocked Items" and continue. Record every successfully fetched linked doc URL in section 1 of the dossier under "Additional setup/help links used".
- Path B (fallback): use user-provided documents, cached release note exports, or local references when `help.salesforce.com` is unreachable after Playwright MCP extraction attempts.

**Org state check (secondary — runs after Path A)**
- Once feature requirements are extracted, use the QLabs MCP server (`https://api.salesforce.com/platform/mcp/v1/platform/sobject-mutations`), with read-only queries only and never creating or updating records, to check the target QLabs org's live product and feature state.
- Use this to determine what is already provisioned — mark those items "already enabled" and exclude them from setup steps rather than recommending redundant actions.
- If the QLabs MCP is unavailable, skip this check and note it under "Not Found / Blocked Items"; do not block the dossier.

Do not mix evidence from stale fallback sources when fresher live source data is available.

### 3) Extract feature prerequisites and enablement path

For each selected feature, compile:

- Business summary and what the feature unlocks
- Edition/cloud dependency signals
- Required licences and permission prerequisites
- Required permission sets/permissions (named when available)
- Setup dependencies (switches, settings, object prerequisites)
- Sequence of setup steps in executable order
- Post-setup verification checks
- Confidence level for each major requirement (`high`, `medium`, `low`) with reason

If documentation is ambiguous, call out assumptions explicitly instead of guessing.

### 4) Build metadata/XML requirements package AND generate files

Convert setup findings into a BRIX PR metadata plan, then **generate the actual file content** for each artifact.

**Planning step** — identify:

- Candidate metadata types required (for example profiles, permission sets, custom metadata, layouts, app/page metadata, flows, settings)
- XML file and folder expectations by metadata type using SFDX source-format paths (`force-app/main/default/...`)
- Manifest/package guidance to capture deployable components
- Dependency notes (what must deploy before what)
- Retrieval command hints to verify each metadata type in a connected org

Do not fabricate component API names. Mark unknown component names with `[VERIFY: confirm in org]`.

**Generation step** — output the following as labelled code blocks. Generate all files; do not skip any:

**Always generate:**

1. **Permission Set XML** — `force-app/main/default/permissionsets/{FeatureName}_Access.permissionset-meta.xml`
   - Include custom permissions, object permissions, field-level security, and tab visibility for the feature
   - Use `[VERIFY: confirm field API name]` for any field names not confirmed in docs

2. **`manifest/package.xml`** — deployment manifest listing every metadata component at the current API version

3. **Custom Permission XML** (if feature uses custom permissions) — `force-app/main/default/customPermissions/{PermissionName}.customPermission-meta.xml`

4. **Custom Setting or Feature Parameter XML stub** (if the feature is toggled via a custom setting) — with `[VERIFY]` placeholder where exact values are not confirmed

5. **Q Brix config YAML** — `qbrix/QBrix-{FeatureName}.yml` — references the metadata files above and any roboscript candidates

   **CumulusCI task references**: populate `deploy.pre_steps` and `deploy.post_steps` with real CumulusCI task names where known (e.g. `assign_permission_sets`, `util_sleep`, `deploy_qbrix`). Use `[VERIFY: confirm task name in qbrix_cli cumulusci.yml]` for any task you are not certain of — never invent task names.

   **xDO registration check**: before generating the YAML, check whether `xDO_Base_QBrix_Register__mdt` already has a record for this feature in the target org. If it does, note "already registered in xDO_Base_QBrix_Register__mdt" and skip the registration step rather than creating a duplicate entry.

Output each file in a clearly labelled code block:

```xml
<!-- FILE: force-app/main/default/permissionsets/HomeHealth_Access.permissionset-meta.xml -->
...
```

```yaml
# FILE: qbrix/QBrix-HomeHealth.yml
...
```

Prefer QA-first verification sequencing when user has multiple environments:

1. Validate retrieval/deployment plan in QA
2. Apply refinements
3. Finalize BRIX PR package

### 5) Check roboscript/automation opportunities

Inspect `qbrix_cli` for reusable automation that can assist the feature rollout.

For each useful candidate:

- Script/asset name or path
- What setup step it automates
- Inputs required
- Any caveats or adaptation needed for this industry feature

If no reusable automation is found, state that clearly and continue with manual steps.

### 6) Prompt user: org strategy decision (mandatory before generating files)

Once all feature details are gathered from release notes and linked setup docs, **stop and ask the user** which implementation path they want before generating the metadata files. Present the three options clearly:

---

> **How do you want to proceed with this feature?**
>
> **Option A — Retrieve from a connected org (recommended if already set up)**
> You have an org where this feature is already enabled. I'll retrieve the actual permission sets, custom metadata, and config files directly from that org — this gives confirmed API names with zero `[VERIFY]` gaps.
> → Requires: connected org alias; `sf project retrieve start` commands will be run.
>
> **Option B — Deploy to a new org from scratch**
> You want to build and deploy the BRIX to a fresh org (scratch org or new demo org). I'll generate the metadata files based on release notes and you'll deploy them to that org.
> → Requires: target org alias; deploy commands will be provided.
>
> **Option C — Retrieve from source org, then deploy to target org (full BRIX pipeline)**
> You have a source org with the feature already set up and a separate target org to deploy to. I'll retrieve from the source, package it as BRIX, then deploy to the target.
> → Requires: source org alias + target org alias.

---

Wait for the user's choice before proceeding. Then:

**If Option A:**
- Run `sf org list` to confirm available connected orgs if the user hasn't named one
- Use `sf project retrieve start --manifest manifest/package.xml --target-org {alias}` to retrieve actual metadata
- Use retrieved files as the canonical source for generated XML — replace all `[VERIFY]` placeholders with real values
- Note any components that did not retrieve (missing from org) under "Not Found / Blocked Items"

**If Option B:**
- Generate metadata files from release notes (as normal)
- Provide the deploy command: `sf project deploy start --manifest manifest/package.xml --target-org {alias}`
- List any manual Setup steps that cannot be deployed via metadata (e.g. feature toggles that require clicking Setup UI)
- Include post-deploy verification steps

**If Option C:**
- First run retrieve from source org (Option A flow) to get confirmed metadata
- Then run deploy to target org (Option B flow) with those confirmed files
- Explicitly diff what was in source vs what will land in target — flag anything that may not transfer (e.g. org-specific custom metadata values, PSL availability)

For all options: list the exact `sf` commands the user needs to run, with the org alias substituted in.

### 7) Return the Feature Delivery Dossier (required format)

Always respond using this structure (template in [output-template.md](references/output-template.md)):

1. Release + Source Links
2. Feature Summary
3. Setup Steps (ordered)
4. Permissions & Licences
5. Required Metadata/XML Files (generated or retrieved — see steps 4 and 6)
6. Q Brix Config YAML (generated — see step 4)
7. Roboscript/Automation Candidates
8. PR Description (ready-to-paste Markdown)
9. BRIX PR Readiness Checklist
10. Not Found / Blocked Items

In section 1, also record: **Org strategy chosen** (Option A / B / C) and the org alias(es) used.

### 8) Handoff conditions

Handoff to `brix-advisor` immediately when user asks to:

- Search broader BRIX catalogue options
- Install/order/upgrade BRIX
- Build an execution plan tied to specific BRIX package deployment in Demo Store

In this skill, provide handoff context only:

- Feature chosen
- Prerequisites identified
- Metadata plan prepared
- Automation candidates discovered

Handoff to [tooling-advisor](../tooling-advisor/SKILL.md) when user asks for tool-choice decisions, CLI-vs-MCP strategy, or deep automation design choices.

## Project state tracking

Use `project-state-tracking` whenever this workflow will retrieve, generate,
deploy, or otherwise change artifacts or org configuration. After an explicit
or current project root is resolved, read or create
`<project-root>/.solution_context/project-state.md` through that skill before
the first write. Record the release, industry, feature, source links, the BRIX catalogue result, org strategy, org aliases, generated or retrieved files,
validation, blocked items, and next action. Update it again before handoff. If
no project root is established, ask for one and defer writes.

## Gotchas

- `help.salesforce.com` pages are JS-rendered — naive `WebFetch` returns a loading shell, not article content. Always use `mcp__playwright__browser_navigate` → `mcp__playwright__browser_wait_for` → `mcp__playwright__browser_snapshot` for extraction. Treat snapshots containing only `Loading`, `Sorry to interrupt`, `CSS Error`, or mostly nav/header text as failed extraction, not evidence. If extraction fails after retries, record the URL under "Not Found / Blocked Items" and continue.
- Salesforce has multiple annual release cycles; always confirm release selection instead of assuming "latest".
- Salesforce release materials can include major release notes and in-cycle updates; always pin to the user-selected target release scope.
- Industry feature names can vary between marketing labels and setup labels; capture both names when possible.
- Permissions and licences are often split across docs; cross-check before finalizing.
- Setup completion does not guarantee runtime readiness; include verification checks.
- Do not invent XML component names when docs are generic; tag those entries as needing org validation.
- If user provides internal documentation, prioritize it over generic external assumptions.
- If a requirement cannot be sourced from provided docs or official references, place it under "Not Found / Blocked Items" instead of inferring.
- Before recommending setup steps for a feature, use the QLabs MCP server (`https://api.salesforce.com/platform/mcp/v1/platform/sobject-mutations`), with read-only queries only and never creating or updating records, to check QLabs org state — a feature already enabled in the target org does not need a setup step; mark it "already provisioned" instead.
- Check `xDO_Base_QBrix_Register__mdt` for an existing record before generating a new Q Brix config YAML — a duplicate registration will cause deploy conflicts.
- CumulusCI task names in Q Brix config YAML must be real task names from `qbrix_cli/cumulusci.yml`. Never guess; always tag unconfirmed task names with `[VERIFY: confirm task name in qbrix_cli cumulusci.yml]`.
- **Health Cloud was renamed to Agentforce Health in release 262 (Summer '26).** The article ID prefix changed from `rn_health_cloud` to `rn_health`. The navigation path is: `rn_industries.htm` → `rn_health.htm` (not `rn_health_cloud.htm`). The article body confirms: "Health Cloud is now Agentforce Health."

## Command references

- For reusable retrieval and validation command snippets, use [validation-commands.md](references/validation-commands.md).

## Examples

### Example 1: Health Cloud feature update

**User request:** "For Summer release, in Health Cloud, help me enable Home Health and prepare a BRIX PR."

**Expected behavior:**

1. Ask for extra documents first.
2. Traverse release notes for Summer -> Industries -> Health Cloud -> Home Health.
3. Return setup, permissions/licences, metadata/XML requirements, and roboscript candidates.
4. End with a BRIX PR readiness checklist.

### Example 2: Non-Health-Cloud industry

**User request:** "For Summer release, Financial Services Cloud — I want to BRIX the Actionable Relationship Centre enhancements."

**Expected behavior:**

1. Ask for extra documents first.
2. Auto-resolve release to Summer '26 from calendar; state it in the opening line.
3. Navigate `help.salesforce.com`: Summer '26 → Industries → Financial Services Cloud → Actionable Relationship Centre.
4. Follow all linked "Set Up" articles from that release note page — extract full step-by-step detail, not just the summary.
5. Return setup steps, permissions/licences, generated XML/YAML, and roboscript candidates scoped to FSC.
6. End with a BRIX PR readiness checklist.

### Example 3: Multi-feature intake

**User request:** "Check current release for my industry and give me Utilization Management + ICM implementation package."

**Expected behavior:**

1. Ask user to pick exact release and confirm industry.
2. Apply multi-feature batching rule: one dossier per feature unless prerequisites strongly overlap.
3. For each feature, follow linked setup docs from the release note page before compiling the dossier.
4. Include source links and unresolved dependencies per feature.
5. Mark unknown metadata component names as `[VERIFY: confirm in org]`.
