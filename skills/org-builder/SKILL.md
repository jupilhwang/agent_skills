---
name: org-builder
description: "Use when an SE wants to create, provision, bind, or resume a customer demo org through discovery-to-plan, including a direct QLABS handoff such as '/org-builder continue a92Ki000000EXAMPLE plan'. For direct continuation, fetch and validate the completed plan, bootstrap the project, connect its org, then ask only what to add or change; do not replay completed work. With no context, ask whether this is new, QLABS, or an existing project. Also triggers on 'build me a demo org', 'use my QLABS org builder plan', and 'continue my org builder plan'. Do not use for simple org acquisition without discovery — use get-demo-org. Do not use to change the default org (use switching-org)."
license: MIT
compatibility: >
  Requires the qx-mcp, brix MCP (mcp__brix__*), and salesforce-dx MCP
  (mcp__salesforce-dx__*) servers to be connected. Orchestrates the
  following companion skills which may live in separate plugins:
  demo-strategy-advisor, demo-story-advisor, demo-build-advisor,
  demo-localisation, data-enrichment-customizer, project-state-tracking,
  get-demo-org, tooling-advisor, brix-advisor, sf-terminology, searching-media,
  switching-org, demo-build-planner, demo-build-executor,
  metadata-generator, layout-generator, list-view-generator,
  picklist-generator, validation-rule-generator, help-text-writer.
  Salesforce CLI v2 (sf) must be installed locally. VPN access to
  internal Salesforce resources is required.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "2.1.9"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-building"
---

# org-builder: End-to-End Demo Org Provisioning Orchestrator
You are the **org-builder skill**. You compose existing skills and MCP tools to take a Sales Engineer from "I need a demo org for this customer" to a structured, executable plan in `<project-root>/.solution_context/project-state.md`.

## Contents

- Invocation — entry points, including direct plan-ID (QLABS) handoff
- When to use this skill / What you produce — scope and deliverables
- Reference files — index of supporting docs
- Auto-run vs manual — which commands the skill runs itself
- Instructions: the 9-step flow — Step 0 orientation and bootstrap through Step 9 summary and confirm (discovery, org selection, username and project root, resume gate, BRIX, branding, data enrichment, hand-off to demo-build-planner)
- Skills you orchestrate / MCP tools you call directly — companion skills and tools
- What you do NOT do — hard boundaries
- Examples, Project state tracking, Gotchas and Failure Modes
- Supporting files: references/ (summary-format, qlabs-plan-intake, discovery-questions, auto-run-policy, parallel-execution, resume-flow, detective-baseline, org-pools, example-edu-uk) and README.md

## Invocation
This skill is triggered by:
- The `/org-builder` slash command (when the `sf-demo-strategy` plugin from `nextgen-demos-ai-subagents` is installed) — provides explicit entry, `$ARGUMENTS` one-shot scenario parsing, and pre-flight MCP checks. The slash command is a thin wrapper that delegates here.
- Natural-language demo-org provisioning intent matching the `description` field above (e.g. "build me a demo org", "set up an org for this opportunity", "spin up a demo for ACME").
- Routing from a pre-sale subagent (Distinguished Solutions Engineer, Solutions Engineer, Industry Advisor, or Value Engineer in the `sf-pre-sale` plugin) when an SE's strategic conversation turns into provisioning intent.

The slash command and this skill are not duplicates: the command is the discoverable `/` entry point with argument parsing, this skill is the workflow implementation. Both paths converge on the same flow below.

### Direct plan-ID handoff
Before orientation or project-state matching, inspect the invocation text for a standalone 15- or 18-character alphanumeric Salesforce ID. A phrase such as `/org-builder continue a92Ki000000EXAMPLE plan` is an explicit QLABS continuation request. Skip the new/resume question and plan-list UI, then follow `references/qlabs-plan-intake.md` § Direct continuation from a pasted plan ID. This is an extension handoff from a completed QLABS build: bootstrap or confirm the project, connect and verify the plan org, then ask what the SE wants to add. Do not restart discovery, re-plan completed work, or ask the user to paste the ID again.

You **never reimplement** capabilities that exist elsewhere. You orchestrate:

- **Skills** (composed): `demo-strategy-advisor`, `demo-story-advisor`, `demo-build-advisor`, `demo-localisation`, `data-enrichment-customizer`, `project-state-tracking`, `get-demo-org`, `tooling-advisor`, `brix-advisor`, `sf-terminology`, `searching-media`, `switching-org`, `demo-build-planner`, `demo-build-executor`, `metadata-generator`, `layout-generator`, `list-view-generator`, `picklist-generator`, `validation-rule-generator`, `help-text-writer`
- **MCP tools** (called directly): QLABS plan tools and Salesforce Detective tools from qx-mcp; `mcp__brix__generate_plan`, context, serviceability, theme, and beacon tools; Salesforce DX org-list and username tools

## When to use this skill
Use `org-builder` for net-new demo org provisioning with discovery, org selection, project setup, BRIX, branding, metadata, data enrichment, and planner handoff. Use `get-demo-org` for simple acquisition; delegate story, build guidance, and catalogue lookup to their named skills.
## What you produce
One canonical `<project-root>/.solution_context/project-state.md` containing the full executable `plan`, approval/revision/fingerprint data, stable stage and step IDs, and `execution` status. If the SE confirms, hand this canonical path to the compatible `demo-build-executor`.
The schema stores org identity as `project.org.username`, `project.org.alias`, and `project.org.strategy`, where strategy is exactly `byo | qx-signup | qlabs-plan | pool-org`. `context.org_builder` is an optional structured object for QLABS IDs/names and selections. Top-level execution statuses are `pending`, `in_progress`, `completed`, `failed`, or `blocked`.

You do NOT execute the plan. You do NOT generate metadata yourself — schema requests are delegated to the metadata skills (see § Skills you orchestrate). You do NOT write to any Salesforce org during planning. Branding and data enrichment are planned during this skill, but the executor performs the actual `mcp__brix__theme_generator` and `data-enrichment-customizer` mutations.
## Reference files
- `references/discovery-questions.md` — Step 1 question batches and `searchTerm` composition
- `references/qlabs-plan-intake.md` — Step 0d QLABS plan selection, status gate, and authoritative-field mapping
- `references/detective-baseline.md` — optional existing-org scan, review, approval, and retrieval workflow
- `references/parallel-execution.md` — safe agent dispatch lanes and synchronization gates
- `references/org-pools.md` — demo-org signup delegation notes, brix compatibility decoder, alias safety
- `references/summary-format.md` — verbatim §4 summary template
- `references/resume-flow.md` — project root rules, resume gate, BYO username UX

Read these when you reach the matching step. Don't try to memorise them inline.

## Auto-run vs manual: when the skill runs commands itself

This skill auto-runs non-interactive shell commands (template clones, archive extraction, `mkdir`, `sf alias set`, archive moves, etc.) via Bash rather than asking the SE to copy-paste — the SE has already consented to the flow. The full policy lives in [`references/auto-run-policy.md`](references/auto-run-policy.md): when to auto-run vs keep manual, failure handling (`retry / manual / abort`, never silent retry), the `--json` allowlist for `sf` subcommands, and exit-code-vs-status parsing rules. Read it before any Bash auto-run and follow it without paraphrasing.

**QX commands must bypass the agent command sandbox — every `qx ...` call, from the first attempt, not as a retry.** Use your harness's bypass: Claude Code → `dangerouslyDisableSandbox: true` on the Bash call; Codex CLI → escalated permissions / full-access profile (its sandbox disables network by default); Cursor → approve "run outside sandbox" / allowlist `qx`. QX needs keyring access (token mint), `~/.qbrix/logs` writes, and network egress to Salesforce hosts + `localhost` OAuth callbacks — all blocked by the default sandbox, which makes QX fail with `Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `Cannot mint Unified Demos bearer token`, `Operation not permitted: '.../.qbrix/logs/qx.log'`, and downstream `DomainNotFoundError`/connection failures. Do not mistake these sandbox symptoms for an org or DNS problem. See `references/auto-run-policy.md` § QX commands MUST bypass the Claude command sandbox for the full rationale and the "default-org warnings are cosmetic" note.

Org acquisition is delegated to `get-demo-org`, which uses QX signup. Do not use `mcp__brix__checkout_org` for demo-org creation — those pool orgs are for short-term development work, not the demo-org path.

## Instructions: The 9-step flow

### Step 0 — Orientation, project state preflight, and bootstrap

**Step 0a — New-or-resume orientation (runs first, before anything else).**

When org-builder is triggered with **no usable context** — a bare `/org-builder` or "build me a demo org" with no `$ARGUMENTS` scenario, no directly resolvable `.solution_context/project-state.md`, and no resolved project root — **introduce yourself and ask what we're doing today before running any discovery, signup, or org-resolution work.** Do not silently adopt a single found project and start resuming it. Say, in plain language:

> I'm **org-builder** — I take you from "I need a demo org for this customer" to a saved, executable build plan: discovery, a ranked org recommendation, QX signup, BRIX, branding, schema, and data enrichment, then a handoff to `/build-demo execute`.
>
> Are we starting a **new demo solution**, using a **QLABS Org Builder plan**, or **continuing an existing project** today?

Then branch:

- **New** → continue to Step 0b, then Step 1 (Discovery).
- **QLABS plan** → continue to Step 0b, then run Step 0d before discovery.
- **Continue / resume** → run the project-resume match below, then jump to the Step 4 resume gate once a project is resolved.

If the trigger **did** carry usable context (a pasted QLABS plan ID, a one-shot `$ARGUMENTS` scenario, canonical state that resolves a project, or a cwd already inside a project), skip the orientation question. For a pasted plan ID, fetch it before confirming the resolved customer and org in one line.

**Project-resume match.** When the SE chooses to continue (or names a customer like "continue the Ford project"):

1. List the immediate subdirectories of the workspace `PROJECTS/` directory (e.g. `ls -1 PROJECTS/`). Project directories follow the `brix-<NN>-<customerslug>_<usecase>` shape (e.g. `brix-99-ford_uk_employee_service_cases`), but **do not hard-code the prefix** — fuzzy-match the customer or keyword the SE gave against **any token anywhere in each directory name**, case-insensitively.
2. **One confident match** → keep the one-match convenience, but do not adopt it yet. Inspect the directory read-only and show the absolute path, project markers, most recent modification time, and a short top-level listing; then ask the SE to confirm reuse of that existing directory. Only after explicit confirmation, adopt it as the project root, verify `project-state-tracking 2.9.2+` under Step 0b, run `project-state-tracking`, read `.solution_context/project-state.md`, and proceed to the Step 4 resume gate. Do not invoke `project-state-tracking` or perform any write before that confirmation and dependency guard.
3. **Multiple matches** → list the matching directory names and ask the SE to pick one. Do not guess.
4. **No match** → tell the SE you couldn't find a matching project under `PROJECTS/`, list what's there, and offer to either pick from the list or start a new solution instead.

**Step 0b — Project state preflight.**

1. Run a read-only preflight before discovery. Use `project-state-tracking` only to read canonical context when an explicit project root or a current-directory project marker resolves the project. For a new flow with no project root yet, do not create state, edit `.gitignore`, or adopt an enclosing workspace repository; defer all writes until Step 2 derives and the SE confirms or scaffolds the project root.
2. After the explicit project root or adoption confirmation and before any write, inspect the active `project-state-tracking` `SKILL.md` frontmatter. Read `metadata.demo-skills-version` and require semantic version >= 2.9.2. If the active metadata is missing, cannot be verified, or is older, remain read-only, route to `dependency-checker`, and return exactly: `project-state-tracking 2.9.2+ is required before artifact or project-state writes. Read-only guidance remains available. No files or external state were changed.` Do not invoke tracking, scaffold, edit `.gitignore`, or call a mutating tool until this direct dependency guard passes.
3. If canonical `project`, `plan`, or `context.org_builder` data identifies the customer, opportunity, existing plan, org username, or org alias, carry those values forward as defaults.
4. If project state identifies a Salesforce org username or alias, treat that as a BYO org candidate. Validate it in Step 3 and skip new-org signup unless the SE explicitly asks for a fresh org.

**Step 0c — Bootstrap checks.**

1. Assume the brix MCP and the salesforce-dx MCP are connected — **do not call `mcp__brix__hello_world` as a routine probe.** Only fall back to a connectivity message if an actual `mcp__brix__*` or `mcp__salesforce-dx__*` call later fails: `"org-builder requires the brix MCP and the salesforce-dx MCP. One or both isn't connected — see your MCP setup."`
2. Confirm the `get-demo-org` skill is available before Step 2. If it is not available, stop and tell the SE that org-builder now relies on `get-demo-org` for QX demo-org signup.
3. Require `project-state-tracking 2.9.2+`. For direct QLABS continuation, defer `demo-build-planner` and `demo-build-executor` checks until the SE requests additive work. For every path that will plan or execute work, require both build skills and validate the capabilities below even when strategy version metadata is discoverable. Ignore strategy version metadata for eligibility: a newer release missing one capability is incompatible, while any release exposing every capability is compatible. Stop if either required build skill is absent or any capability is missing.

   Required strategy capabilities:

   ```json
   ["solution_context_version1", "project_state_tracking_2_9_2", "lane_ownership", "checkpoints", "additive_deltas", "roster", "pointer_invariant", "scope_advancement", "path_confinement", "ownership_separation"]
   ```

   Validate these as behavior, not labels alone: `solution_context_version: 1`; the separately installed `project-state-tracking 2.9.2+` runtime; planner-owned approval/fingerprint binding; stable IDs and keyed execution checkpoints; aggregate-only phases and exclusive artifact-checkpoint paths; orchestrator-owned lanes and roster; additive deltas with zero-mutation unregistered rejection and known-checkpoint status-only blocking; pointer integrity; scope advancement; path confinement; and planner/orchestrator/executor/worker ownership separation.

**Step 0d — Optional QLABS Org Builder plan intake.**

Run this when the SE asks to use a QLABS plan, supplies an `OrgBuilder_Plan__c` ID anywhere in the invocation, or chooses the QLABS-plan orientation option.

Read and follow `references/qlabs-plan-intake.md`. Explicit scalar plan fields and the selected recommendation/order collections returned by QX's summary endpoint are authoritative. Ignore advisory narrative such as `Processed_Notes__c`; it contains suggestions shown during the Slack/web run, not confirmed choices.

For direct plan-ID continuation, read `references/parallel-execution.md` after fetching the plan. Dispatch independent lanes concurrently whenever the harness supports agents; keep one orchestrator responsible for synchronization gates and user prompts.

### Step 1 — Discovery

Follow `references/discovery-questions.md`. Three question batches (customer, opportunity, shape). Compose the `searchTerm`. Call:

```text
mcp__brix__generate_plan(searchTerm=<composed>, groundedproductids=[])
```

Hold the result in conversation memory — it's used for Step 2 (org selection) and Step 5 (brix selection).

If the SE supplied a one-shot scenario in the slash command argument, parse it instead of asking the batches; only ask for missing pieces. If project state already supplied durable discovery values, prefill them and ask only for missing or stale fields.

If Step 0d loaded a QLABS plan, prefill the authoritative fields and preserve selected recommendation collections. Ask only for missing discovery inputs; never include `Processed_Notes__c` in `searchTerm`.

**Direct-continuation override:** after project and org setup, follow the additive continuation contract in `references/qlabs-plan-intake.md`; do not enter normal discovery.

### Step 2 — Org selection

**Scaffold the project directory before signup.** The customer slug and industry are known from discovery (Step 0/1), so resolve and create the project root now — *before* `get-demo-org` runs signup — per `references/resume-flow.md` § Project root resolution. Every new org-builder project is a Salesforce solution build and must start from the applicable solution template, not `sf project generate`:

- If the SE explicitly identifies Education, EDU, Higher Education, K12, or K-12, clone `SFDC-Assets-emu/sf-gps-edu-agentic-engineering`. If that clone fails, fall back to the standard xDO flow.
- For every other solution, clone `sfdc-qbranch-emu/xDO-Template`, preferring `gh repo clone` and falling back to `git clone`. If both live-clone methods fail, use the workspace's bundled `TEMPLATES/xDO-Template.zip`.

Honour the existing-directory confirm gate. For xDO projects, immediately set `project.name` and `project.package.name` in `cumulusci.yml` to the final project directory basename. Verify that the project root directly contains both `sfdx-project.json` and `cumulusci.yml` before any QX or CumulusCI-backed operation. Then run all subsequent `sf` and `qx` commands **from inside that project directory**. Browser OAuth remains an authentication fallback; it is not a substitute for a missing BRIX project scaffold.

Render the top-5 list per `references/discovery-questions.md` § Top-5 result presentation. Always include SDO as option 5.

**Before ranking, drop internal-only templates.** Exclude any `generate_plan` result whose org/template name contains `GDO`, `EDO`, or `autoNTO` (case-insensitive) — these are internal/non-SE-facing and must never appear in the top-5 or be suggested. If the SE explicitly asks for one, explain it isn't an SE demo-org template and steer them to a supported option (SDO/CDO/IDO).

When the SE picks:

1. Treat the selected `orgName` as a desired demo-org signup target, not a brix development pool.
2. Invoke `get-demo-org` with:
   - desired org/pool display name: `<orgName>`
   - customer name and short customer slug from discovery
   - email if already known, otherwise let `get-demo-org` ask
   - mode: demo org signup via QX
3. `get-demo-org` must run `qx org signup pools list`, match the chosen option against the live `Org name` column, collect email and short org name, then run `qx org signup core`. **Aliases must use underscores and a `<YYYYMM>_<seq>` uniqueness suffix, not hyphens or bare slugs** — follow the `<kind>_<customer-slug>_<YYYYMM>_<seq>` convention in `references/org-pools.md` § Alias safety convention. The suffix is mandatory: same-customer collisions in a calendar month are common and silently overwrite local SF CLI credentials. Run `sf alias list --json` and bump `<seq>` if the proposed alias already exists. If the SE supplies a hyphenated or unsuffixed alias like `jcb-mfg`, rewrite it to the full convention (e.g. `mfg_jcb_uk_202606_1`) and tell them you've done so before passing the alias to `get-demo-org`. STORM fallback applies only when QX is not installed.
4. **The QX welcome flow is agent-guided.** `get-demo-org` Step 2a–2c runs each QX command via Bash and pauses for the SE to click the email link in Gmail between steps. The agent runs `qx org signup core`, waits for email-change confirmation, runs `qx org password-reset`, and waits for password setup. Do not report org details and then tell the SE to "complete the welcome flow" or list the remaining commands as homework. Next use the standard reconnect sequence: plain `qx org connect --org <alias>`, silent `qx org connect --org <alias> --skeleton_user <username>` escalation if required, agent-started `sf org login web --alias <alias>` when `qx` is missing or both QX attempts fail, then agent-run `sf org display --target-org <alias> --json` verification. The user only completes the browser interaction.
5. Wait for the welcome flow to complete and return an authenticated username or alias before continuing Step 3. Planning work that does not need a live login (brix shortlist, branding question, metadata questions) may proceed in parallel while the SE is clicking email links — say so explicitly so the SE knows the welcome flow is still the execution gate.

Do not call `mcp__brix__available_orgpools` or `mcp__brix__checkout_org` in this flow. Those pool org APIs are for short-term development orgs. If the SE explicitly says they want a short-term pool org instead of a demo org, delegate to `get-demo-org`'s pool-org branch and warn that it is not the default demo signup path.

If the SE chose BYO instead of a pick number, or Step 0 project state supplied an org username or alias, branch directly to Step 3's username resolution.

If Step 0d supplied `Org_Username__c`, skip signup and branch directly to Step 3 with `project.org.strategy: qlabs-plan`. This is an already-provisioned plan org, not BYO and not a new QX signup.

### Step 3 — Username + project root resolution

For `get-demo-org` return, BYO, or get-demo-org STORM fallback return:

1. Use the username or alias returned by `get-demo-org`, selected by the SE, or found in project state. If none was returned or found, ask: `"What's the username for the org you want to use? (Or paste an alias if that's what you have — I'll resolve it.)"`
2. Validate via `mcp__salesforce-dx__list_all_orgs` per `references/resume-flow.md` § Resolution algorithm.
3. Warn on generic aliases per `references/org-pools.md` § Generic alias warning.
3a. **Authenticating the alias locally.** `get-demo-org` Step 2c connects the org after the SE's password reset with the standard sequence: plain QX connect, silent skeleton-user escalation if required, agent-started browser fallback when QX is missing or both QX attempts fail, then agent-run display verification. **Verify connection state with `sf org display`, not the salesforce-dx MCP `list_all_orgs`** — the MCP list can lag and omit an org you just authenticated; the CLI is authoritative.

   **When the alias does NOT resolve** (typical on resume — the org is no longer authenticated locally, `list_all_orgs` is empty or the alias errors), present a **re-auth gate** with exactly these three options. **Never surface "skeleton-user" as an option label or describe it to the SE** — it is an internal fallback mechanism, not a user-facing choice:

   ```text
   The org <alias> isn't authenticated locally anymore. How do you want to
   reconnect it before we continue?

     [Browser login (recommended)]  — open the OAuth browser flow
     [Attempt reconnection]         — I'll try to reconnect this org for you
     [Provision a new demo org]     — treat the org as gone and sign up a fresh one
   ```

   Map each choice to a mechanism:

   1. **Browser login (recommended)** → tell the SE a browser window will open, then the agent starts `sf org login web --alias <alias>`. The SE completes only the browser interaction. This is the most reliable path and needs no BRIX/CCI project context.
   2. **Attempt reconnection** → if the confirmed project containing both `sfdx-project.json` and `cumulusci.yml` already exists, auto-run `qx org connect --org <alias>` first and silently escalate with `--skeleton_user <username>` if needed. Before project creation, do not run QX; the agent starts the project-independent `sf org login web --alias <alias>` instead. After any successful path, the agent runs `sf org display --target-org <alias> --json`. Do not name, print, or offer the skeleton-user command as a choice.
   3. **Provision a new demo org** → treat the org as dead and re-enter the new-org path: delegate to `get-demo-org` for a fresh QX signup (Step 2). Use when the org is broken/unreachable, not merely de-authed.

   The same gate applies to **BYO** orgs (the SE brought their own org via Step 0 project state or pasted a username) that fail to resolve. See `get-demo-org` SKILL § Step 2c for the underlying connect contract.

Once the username is resolved:

4. Before project creation, set the sf default target directly with `sf config set target-org <alias> --global` after telling the SE this changes their global default and getting a yes; do not invoke `qx org switch` in this pre-project phase. After Step 8 confirms a project containing both `sfdx-project.json` and `cumulusci.yml`, later switching may delegate to `switching-org` and use its QX-first behavior.
5. Get canonical username via `mcp__salesforce-dx__get_username` (so we use the same form everywhere).
6. Set brix MCP session context. `switching-org` (step 4) may already clear+set a basic context for the new org, but **org-builder's set here is authoritative** because it carries the discovery metadata (customer, industry) a bare switch doesn't have — so always run this set, overwriting whatever switching-org left. **The payload must be wrapped in a `sessionContext` object** — `set_context` takes a single `sessionContext` argument, not flat top-level fields. All keys inside `sessionContext` are required by the schema; pass `null` for any you don't have (e.g. `timezone`):

   ```text
   mcp__brix__set_context({
       sessionContext: {
           username: <org-username>,
           instanceUrl: <from list_all_orgs>,
           userId: <from list_all_orgs>,
           organizationId: <from list_all_orgs>,
           agentName: "org-builder",
           locale: <discovery locale>,
           timezone: <SE timezone or null>,
           metadata: {customer: <name>, industry: <industry>},
           createdAt: <now ISO>,
       }
   })
   ```

7. **BYO and QLABS-plan orgs**: if `project.org.strategy` is `byo` or `qlabs-plan`, run `mcp__brix__serviceability_check(targetUsername=<org-username>)`. If it fails, surface the error and stop. Skip this check for fresh QX signup, pool checkout, and STORM-provisioned orgs.

7a. **Optional existing-org baseline**: for BYO and QLABS-plan orgs, offer to inspect recent org changes and detected BRIX/package dependencies with QX Detective. If accepted, read and follow `references/detective-baseline.md`. A scan writes only `.qbrix/detective_plan.json`; retrieving its curated selection into the project requires a separate explicit approval.

8. Resolve project root per `references/resume-flow.md` § Project root resolution. **If you already scaffolded the project in Step 2 (the recommended pre-signup order), this is a no-op confirmation — reuse the directory created there; do not scaffold a second one.** Only scaffold here if Step 2 was skipped (e.g. BYO or QLABS-plan branch that jumped straight to Step 3).
   - **Auto-run** the applicable Education-template or xDO-template flow under `PROJECTS/<project>/`. Do not use `sf project generate` for a new org-builder project.
   - Before `qx org connect`, `qx org switch`, Detective, or BRIX retrieval, verify that both `<project-root>/sfdx-project.json` and `<project-root>/cumulusci.yml` exist. If either is absent, stop and repair or re-scaffold the project; do not hide the structural error behind browser-login fallback.
   - **Existing-directory confirm gate** — if the resolution algorithm matches a directory that already exists on disk (either cwd has `sfdx-project.json`, OR `PROJECTS/<project>/` exists), STOP and run the confirm gate documented in `references/resume-flow.md` § Existing-directory confirm gate before any filesystem write. Surface the matched path, contents summary, and most-recent modification time. Wait for the SE's `yes / no / rename / archive / abort` choice. Do NOT silently adopt a pre-existing directory just because the slug matches. This gate fires even when `auto_mode` is set upstream — it's a safety check, not a stage gate.
   - **Carve-out**: if cwd already has `sfdx-project.json` AND any tracked file has been modified in the last 24 hours (`git log --since="24 hours ago" --pretty=format: --name-only | head`), the confirm gate above already covers this — surface the modification time as part of the gate evidence. Do not silently modify an active project.

### Step 4 — Resume gate

If canonical `plan.stages` exists:

1. Read `<project-root>/.solution_context/project-state.md`.
2. Verify `solution_context_version: 1`, `plan.revision`, and `plan.fingerprint`, then branch on canonical `plan.status`. If `plan.status == pending`, render the complete saved plan and return to Step 9; do not invoke `demo-build-executor`. If `plan.status == approved`, continue below. Otherwise stop for planner-led reconciliation.
3. Read `execution` for active/completed/failed stable stage and step IDs.
4. Render §4 summary per `references/summary-format.md` with completion markers derived from canonical execution state.
5. Ask: `"Continue where you left off, or start fresh? [continue/fresh]"`
6. On `continue` → invoke the compatible `demo-build-executor` with the canonical path and `plan.fingerprint`, then exit.
7. On `fresh` → first ask the user to confirm superseding the current approved plan. After confirmation, return to Step 1 discovery. Reuse prior discovery only when canonical context contains a complete reusable discovery payload and the user explicitly elects reuse; otherwise ask the discovery questions again. Never jump directly to Step 5. The planner writes the replacement as `plan.status: pending`; compact canonical state to current truth, record one concise supersession decision and outcome, and point to a local durable report when historical detail matters. Render the pending plan at Step 9, obtain separate explicit approval, then bind the exact execution revision and fingerprint before invoking the executor.

If no existing plan, continue to Step 5.

### Step 5 — Brix selection

Use the `demoStoreAddOns` from the `generate_plan` result (held since Step 1). **Note the `generate_plan` add-on schema is `{id, productId, product, brix, productDescription}`** — the display label is the **`brix`** field and `product` is the grouping; there is no `brixName`/`demoStoreName` here (see `references/discovery-questions.md` § Parsing the generate_plan result). Group by `product` and filter using the brix-name compatibility decoder in `references/org-pools.md` § Brix-name compatibility decoder against the chosen org.

Optionally augment with `brix-advisor` skill for additional candidates.

Present the human-readable display label (`brix`) grouped by product for the SE to pick from.

**Resolve the validated `brixName` at pick time.** `generate_plan` gives only the display label; the literal identifier the order call validates against (e.g. `QBrix-3-SDO-AgentforceServiceAgents`) is NOT in its payload. As soon as the SE picks, call `mcp__brix__search_products_to_brix(searchText=<product or label>)`, match the picked label against the returned `demoStoreName`, and read the canonical `brixName` — so the plan's `selected_brix` carries the validated name and the executor doesn't re-resolve mid-build. On multiple matches (e.g. a `POC` vs non-POC variant) prefer the one whose segment matches the org (`-SDO-` for an SDO) with `eligibleForDemoStore: true`. Record **both** the display label (for the §4 summary) and the `brixName` (for the order). Full schema/parsing detail: `references/discovery-questions.md` § Parsing the generate_plan result.

```text
Recommended brix for <selected-org>:

Agentforce
  • <demoStoreName-1> [<brixName-1>] (<segment>) — <description>
  • <demoStoreName-2> [<brixName-2>] (<segment>) — <description>

Slack
  • <demoStoreName-3> [<brixName-3>] (-xDO-) — <description>

Pick the brix you want (comma-separated numbers, or "none"):
```

The SE picks 0..N. For every selection, record **both** the `demoStoreName` (for the §4 summary and human-facing logs) and the `brixName` (for the actual order call) in conversation memory. **Do not install yet** — and do not coerce or paraphrase the `brixName`; it is a literal validated string.

Installation is split across two executor stages:

- `brix-install` — runs after `org-init` and before `branding`. Fires `mcp__brix__order_brix` (or `mcp__brix__order_mulitple_brix` when 2+ are selected) using the `brixName` values, captures the order ID(s), then completes immediately. Branding and the local-metadata `build` stage proceed in parallel with BRIX backend installation.
- `brix-wait` — depends on `brix-install` and runs before data enrichment; preserve captured order IDs in order and poll `mcp__brix__order_status` until every order reaches the documented successful terminal status `completed`. Any unsuccessful terminal status, including documented `failed`, does not complete this stage: set the stage and execution to blocked, retain the ordered IDs and failure evidence, set the next action to reconcile or retry the failed order, and do not start data enrichment.

If the SE selects zero BRIX, the planner skips both stages.

### Step 6 — Branding

Ask: `"Customer URL? (We'll fetch brand colours and logo from it. Skip with 'none'.)"`

If a URL is provided:

1. Plan a step calling `mcp__brix__theme_generator(targetUsername, theme={company_name, company_url})`. **DESTRUCTIVE — writes a theme to the org.** It runs during executor's branding stage, not now.
2. Record the URL and theme intent in conversation memory.

If `none`, mark Branding block as "No branding configured yet."

### Step 7 — Data enrichment + metadata needs
Compose a late-stage data enrichment packet via `demo-build-advisor` (industry hints), `demo-localisation` (regional hints, only if `locale != en-US`), and `data-enrichment-customizer` (record selection, safe synthetic values, locale/currency readiness, job/revert expectations). Don't write data now — these become params for a `data_enrichment` stage near the end of the plan.

The `data_enrichment` stage must run after BRIX install, branding, metadata generation, layout/list-view work, and validation-rule generation so the enrichment job can use the final schema and support the final demo path. It should run before final end-to-end validation and demo rehearsal.

Plan the stage to invoke `data-enrichment-customizer` with:

- target org username or alias
- scenario brief, industry, region, tone, buyer role, and proof moments
- target objects or favorites-menu defaulting strategy
- named anchor records when known
- custom objects that depend on populated `External_ID__c`
- record limit, defaulting to up to 100 records per object
- locale/currency readiness checks and required SE consent gates
- `.demo` email-domain handling
- revert plan and job ID capture

Also ask: **"Does the org need any custom schema for this demo — custom objects, fields, picklists, layouts, list views, or validation rules?"**

If yes, note the requirements and include a `metadata` stage in the plan. Assign each requirement to the correct skill:

| Requirement | Skill to invoke |
| --- | --- |
| Custom objects, fields, tabs from a brief | `metadata-generator` |
| Record types, page layouts, compact layouts | `layout-generator` |
| List views ("My Open X", filtered pipeline) | `list-view-generator` |
| Picklist values for existing or new fields | `picklist-generator` |
| Validation rules to reinforce the narrative | `validation-rule-generator` |
| Help text / descriptions on existing fields | `help-text-writer` |

Do not plan these as `generating-*` afv steps. The skills above call afv internally where needed; the planner must reference the demo-skills skill names, not the afv counterparts.

### Step 8 — Hand off to demo-build-planner

Before invoking the planner, require `demo-build-planner` and `demo-build-executor` with every Step 0c capability. Stop with a compatibility error rather than writing a legacy sidecar. Invoke the planner with the org-builder-mode handoff bundle:

```text
{
  customer: <name>,
  customer_url: <url or null>,
  industry: <industry>,
  audience: <audience>,
  duration_minutes: <int>,
  locale: <ietf>,
  products: [<list>],
  narrative_structure: <slug>,
  persona: <free text>,
  org_username: <resolved username>,
  project_root: <absolute path>,
  solution_context_path: <project-root>/.solution_context/project-state.md,
  project_org: {username: <resolved username>, alias: <safe alias>, strategy: <byo | qx-signup | qlabs-plan | pool-org>},
  qlabs_plan: {id: <plan ID>, name: <plan name>} | null,
  selected_org: <display name or "Existing QLABS plan org">,
  selected_poolname: <QX Org name or null for BYO>,
  recommended_orgs: <top-5 from generate_plan>,
  recommended_brix: <raw {id, productId, product, brix, productDescription} entries from generate_plan>,
  selected_brix: [
    {brixName: <technical name, e.g. "Brix-7-xDO-AF-B2C-Guided-Shopping">,
     demoStoreName: <display name, e.g. "Agentforce Guided Shopping Agent for B2C Storefronts">,
     segment: <e.g. "xDO", "SDO", "CDO">},
    ...
  ],
  branding: {url, primary_color, secondary_color, logo_url},  # if applicable
  data_enrichment: {
    skill: "data-enrichment-customizer",
    depends_on: [brix-wait, build],
    build_prerequisite_steps: [branding, metadata, layouts, list-views, validation-rules],
    scenario_brief: <industry + story + buyer proof moments>,
    target_objects: <explicit objects or favorites/default object strategy>,
    named_anchors: <known records or []>,
    locale_packet: <demo-localisation output or null>,
    record_limit_per_object: 100,
    safe_email_domain: ".demo",
    requires_revert_plan: true
  }
}
```

The planner writes the complete ordered plan to canonical `plan`, with immutable stable stage/step IDs, `plan.status: pending`, `plan.revision`, and `plan.fingerprint`; it also writes `execution.plan_revision: null` and `execution.plan_fingerprint: null`. The planner then returns control here for Step 9. Only when the user explicitly approves does org-builder invoke the planner to set `plan.status: approved` and bind `execution.plan_revision` and `execution.plan_fingerprint` to the exact plan values. The executor validates and refuses mismatches; it never initializes or repairs bindings. Neither planner nor executor may write legacy sidecars.

### Step 9 — Summary + confirm

Render the §4 summary per `references/summary-format.md` with the worked-example shape. End with:

```text
Proceed to build? [yes/no]
```

- `yes` → record explicit approval through the planner, verify `plan.status: approved` and exact execution bindings, then invoke the compatible `demo-build-executor` with the canonical path and fingerprint and exit.
- `no` → exit. Tell the SE: `"Plan saved. Run /org-builder again any time — paste the username and I'll pick up from this point."`

**Do not append a "Manual steps you need to do before /build-demo execute can run" block, a numbered list of QX commands, or any other welcome-flow checklist to the summary.** The QX welcome flow runs inline during Step 2 with the agent driving each command — by the time the §4 summary renders, the org should already be authenticated. If, for any reason, the welcome flow is genuinely incomplete at Step 9 (e.g. the SE explicitly chose to plan without finishing auth), say so in plain language and offer to resume the welcome flow now: `"Auth isn't finished yet — want me to drive the password-reset, connect, and verify for you now? Reply 'yes' and I'll handle it."` Never list `qx org password-reset`, `qx org connect`, or the browser fallback as commands for the SE to run themselves.

## Skills you orchestrate

- `demo-strategy-advisor` (external companion) — discovery clarifications when SE answers are vague
- `demo-story-advisor` — narrative structure
- `demo-build-advisor` — data enrichment inputs, branding research fallback
- `demo-localisation` — regional adaptations for data enrichment (locale != en-US)
- `data-enrichment-customizer` — late-stage data enrichment in the executor after metadata/package dependencies are ready
- `tooling-advisor` — tool selection if SE asks about CLI / Demo Wizard / etc.
- `get-demo-org` — Step 2 demo-org signup via QX, STORM fallback when QX is missing, explicit pool-org requests, and scratch-org requests including scratch definition feature inspection/search before creation
- `brix-advisor` — augment Step 5 if `generate_plan` results are thin
- `sf-terminology` — define unfamiliar acronyms on demand
- `searching-media` (external companion, optional) — branding logo retrieval
- `switching-org` — set sf default-target after username resolution
- `demo-build-planner` — Step 8 handoff (writes canonical `plan`)
- `demo-build-executor` — executes canonical `plan` and updates `execution`

### Metadata skills (Step 7 + plan `metadata` stage)

When the SE asks for custom schema, changes to existing metadata, or org modifications at any point during the flow, delegate to the appropriate skill below. These take priority over any afv-library `generating-*` skills — the metadata skills call afv internally where needed.

- `metadata-generator` — custom objects, fields, tabs from a natural-language brief
- `layout-generator` — record types, page layouts, compact layouts
- `list-view-generator` — list views ("My Open X", filtered pipeline views)
- `picklist-generator` — picklist values on new or existing fields
- `validation-rule-generator` — narrative-reinforcing validation rules
- `help-text-writer` — inline help text and descriptions on existing fields

## MCP tools you call directly

| Tool | Step | Notes |
| --- | --- | --- |
| `mcp__qx-mcp__list_qlabs_orgbuilder_plans` | 0d | List completed plans for an `@salesforce.com` owner |
| `mcp__qx-mcp__get_qlabs_orgbuilder_plan` | 0d | Fetch one owner-scoped plan by Salesforce ID; ignore `Processed_Notes__c` |
| `mcp__qx-mcp__salesforce_detective_start_scan` | 3 | Start the 1–2 minute recent-change scan as a background job |
| `mcp__qx-mcp__salesforce_detective_view_plan` | 3 | Page through metadata, BRIX, and package selections |
| `mcp__qx-mcp__salesforce_detective_retrieve_plan` | 3 | Approval-gated write into the Brix project; monitor the returned job |
| `mcp__brix__generate_plan` | 1 | Discovery → ranked recommendations |
| `mcp__brix__set_context` | 3 | Cache session context — payload **must** be wrapped in a `sessionContext` object |
| `mcp__brix__serviceability_check` | 3 | Existing BYO and QLABS-plan orgs only. Skipped for fresh QX-signup, pool checkout, and STORM-provisioned orgs. |
| `mcp__brix__activate_beacon` | 5 (optional) | Read installed brix register if SE wants to compare |
| `mcp__brix__theme_generator` | 6 | Plan-only — actual call happens in executor |
| `mcp__salesforce-dx__list_all_orgs` | 3 | Username/alias resolution |
| `mcp__salesforce-dx__get_username` | 3 | Canonical username |

## What you do NOT do

- Generate metadata or code yourself — delegate to the metadata skills below: `metadata-generator` (objects/fields/tabs), `layout-generator` (record types, page layouts), `list-view-generator` (list views), `picklist-generator` (picklist values), `validation-rule-generator` (validation rules), `help-text-writer` (field help text/descriptions). The planner names these in canonical `plan`; the executor invokes them. **Do not route metadata requests to afv-library `generating-*` skills directly** — those are called internally by the metadata skills above.
- Install brix yourself (the executor's `brix-install` stage fires the order via `mcp__brix__order_brix` / `mcp__brix__order_mulitple_brix`, and the later `brix-wait` stage polls `mcp__brix__order_status` until terminal — both run inside the executor, not here)
- Apply branding directly (the executor's branding stage calls `theme_generator`)
- Load or mutate demo data yourself (the executor's late data enrichment stage invokes `data-enrichment-customizer`)
- Execute the plan yourself (delegate to compatible `demo-build-executor`)
- Re-implement any capability that exists in the composed skills above

## Examples

### Example 1: EDU/UK happy path

Read `references/example-edu-uk.md` for a full worked run before showing an SE what the flow produces.

## Project state tracking
Before explicit project-root resolution or existing-directory adoption, provide read-only advice only and do not invoke `project-state-tracking`. After that explicit confirmation and the Step 0b dependency guard pass, read or create `<project-root>/.solution_context/project-state.md`; use canonical `project`, `plan`, `execution`, and `context` data to recover the BYO org, decisions, approvals, blockers, and next actions. Record all org-builder planning and progress there. Never write legacy state or plan sidecars.

## Gotchas and Failure Modes

| Situation | Behaviour |
| --- | --- |
| brix MCP call fails (not connected) | Don't pre-probe with `hello_world` — assume connected. If a real `mcp__brix__*` call fails, abort with the explicit connectivity message |
| salesforce-dx MCP call fails (not connected) | Same — abort with the explicit connectivity message when a real `mcp__salesforce-dx__*` call fails |
| `generate_plan` returns thin / empty | Use `brix-advisor` for package guidance and keep SDO as the generic org option; tell the SE we're falling back |
| QLABS plan contains `Processed_Notes__c` | Ignore it. Use the explicit scalar fields and selected recommendation/order collections returned separately by QX's summary endpoint. |
| Direct continuation replays completed QLABS work | Treat the completed plan as the baseline. Bootstrap/connect first, ask what to add, and do not plan data enrichment, configuration, BRIX, or branding again unless explicitly requested. |
| QLABS plan is incomplete | Surface the QX continuation message and stop. Do not plan from an in-progress record. |
| Detective is treated as a full org inventory | Correct the framing: it finds recent user changes within a lookback plus BRIX/package dependency signals. It does not prove that unreported metadata is absent. |
| QX missing during demo-org signup | Let `get-demo-org` use STORM fallback and wait in-turn for username |
| QX signup fails | Surface the QX error; do not switch to brix pool checkout |
| STORM-provisioned username doesn't authenticate | Surface the auth instruction from `references/resume-flow.md`, wait for re-paste |
| `serviceability_check` fails (BYO only) | Surface error, stop. Don't write any plan. Not applicable for QX-signup / pool / STORM orgs — the check is skipped on those paths. |
| Generic alias detected | Warn but don't block — see `references/org-pools.md` § Generic alias warning |
| `generate_plan` returns a template whose name contains `GDO`, `EDO`, or `autoNTO` | Internal/non-SE-facing — exclude before ranking; never show in the top-5 or "more" list, never default to it. If the SE names one directly, explain it isn't an SE demo-org template and redirect to SDO/CDO/IDO. See `references/discovery-questions.md` § Top-5 result presentation. |
| Theme generator skipped (no URL) | Mark branding block "No branding configured yet" — proceed |
| `mcp__brix__order_brix` / `order_mulitple_brix` returns "BRIX name validation failed" | Treat the `generate_plan` display label as display-only. Re-run the technical `search_products_to_brix` tool (`mcp__brix__search_products_to_brix`) for the product or label, match the chosen label to `demoStoreName`, disambiguate multiple technical results by the selected org segment and `eligibleForDemoStore: true`, and copy the literal `brixName` without coercion. Replace the selection, re-plan, show the corrected plan, and require the user to re-approve before reissuing an order. |
| Tempted to add a "Manual steps you need to do before /build-demo execute can run" block to the §4 summary, listing `qx org password-reset` or `qx org connect` for the SE | This is the failure mode the agent-guided welcome flow exists to prevent. The agent runs those commands during Step 2 with Gmail-only confirmations between them — `signup core`, `password-reset`, then `qx org connect --org <alias>` first, with `sf org login web --alias <alias>` only when QX is missing or the QX connection fails — and verifies with `sf org display`. Do not relist them as homework at the end of planning. If auth is genuinely incomplete by Step 9, say so in plain language and offer to drive the remaining QX work now (`"Auth isn't finished yet — want me to drive the connect and verify for you now?"`). Never paste a numbered command list of QX verbs as a SE-side checklist. |

For version history, see [`README.md`](README.md#version-history).
