# org-builder — Developer Notes

> **Audience**: Contributors maintaining or extending this skill. Not loaded by AI agents — see [`SKILL.md`](SKILL.md) for the agent-facing spec.

End-to-end demo org provisioning orchestrator. Takes a Sales Engineer from "I need a demo org for this customer" to a saved executable plan and execution state in `<project-root>/.solution_context/project-state.md`, then optionally hands off to a compatible `demo-build-executor`.

This README covers:

- [What the skill is and is not](#scope)
- [Architecture and skill orchestration](#architecture)
- [The 9-step flow at a glance](#flow)
- [Required MCP servers and companion skills](#dependencies)
- [Files in this directory](#files)
- [Local development and testing](#testing)
- [Common change scenarios](#change-scenarios)
- [Known gaps and roadmap](#gaps)
- [Version history](#version-history)

---

<a id="scope"></a>

## Scope

### What it does

- Captures customer discovery via three batched question groups
- Lists and loads completed QLABS Org Builder plans through qx-mcp, using only explicit plan fields and ignoring `Processed_Notes__c`
- Optionally runs QX Detective as a background recent-change baseline, reviews its BRIX/package signals, and retrieves an approved curated selection into the project
- Calls `mcp__brix__generate_plan` to compose a ranked top-5 of recommended demo orgs
- Delegates the SE's org pick to `get-demo-org`, which signs up demo orgs through QX and uses STORM only when QX is missing
- Creates or binds an org username for the build flow (BYO remains supported)
- Generates a safe alias and imports the org via `sf` CLI
- Creates an SF DX project under the active workspace `PROJECTS/{project}/` directory (or wires into the active sfdx project)
- Recommends and records brix selections, branding intent, and a late-stage data enrichment plan
- Hands off to `demo-build-planner` to write canonical `plan`
- Renders a §4 summary and asks whether to proceed to `demo-build-executor`
- Resumes from any point on a later session via canonical project state and the org username
- Treats direct continuation from a completed QLABS plan as bootstrap/connect plus optional additive work, not a replay of discovery or completed build stages

### What it does NOT do

- Generate metadata, code, layouts, or list views (the planner names the right `generating-*` skills; the executor invokes them)
- Install brix (deferred to the executor's `brix-install` and `brix-wait` stages)
- Apply branding (deferred to the executor's `branding` stage via `mcp__brix__theme_generator`)
- Load or mutate demo data directly (deferred to the executor's late `data_enrichment` stage via `data-enrichment-customizer`)
- Execute the plan itself (`demo-build-executor` owns execution)
- Re-implement anything the orchestrated skills already do

If a contribution would have this skill take on any of the above, push back — the orchestration boundary is deliberate and keeps the surface area testable.

---

<a id="architecture"></a>

## Architecture

```
┌────────────────────────────────────────────────────────────────────┐
│  org-builder (this skill — orchestrator only)                       │
│                                                                     │
│   ┌─ Step 0  Orientation (new/QLABS/resume) + state + bootstrap     │
│   ├─ Step 1  Discovery → searchTerm → mcp__brix__generate_plan      │
│   ├─ Step 2  Top-5 → SE pick → get-demo-org QX signup               │
│   │            ├─ QX demo org signup                                │
│   │            ├─ STORM fallback only when QX is missing            │
│   │            └─ BYO (paste username)                              │
│   ├─ Step 3  Username + project root + brix context + serviceability│
│   ├─ Step 4  Resume gate (canonical plan? continue / fresh)         │
│   ├─ Step 5  Brix selection (from generate_plan demoStoreAddOns)    │
│   ├─ Step 6  Branding (URL → theme_generator step in plan)          │
│   ├─ Step 7  Data enrichment + metadata needs                       │
│   ├─ Step 8  Hand off to demo-build-planner → canonical plan        │
│   └─ Step 9  §4 summary → proceed? → demo-build-executor            │
└────────────────────────────────────────────────────────────────────┘
       │
       ├─ composes ──→ demo-strategy-advisor, demo-story-advisor,
       │               demo-build-advisor, demo-localisation,
       │               tooling-advisor, brix-advisor, sf-terminology,
       │               searching-media, switching-org,
       │               demo-build-planner
       │
       └─ calls ─────→ mcp__qx-mcp__* + mcp__brix__* + mcp__salesforce-dx__*
```

### Why orchestration, not implementation

Each composed skill has its own scope, version, and triggering. Re-implementing any of them inside org-builder would:

1. Fragment authoritative truth (e.g. brix recommendations now live in two places)
2. Make versioning brittle (org-builder bumps every time brix-advisor bumps)
3. Increase the SKILL.md token budget past the 5000-token soft ceiling

The skill is intentionally a *thin* coordinator. If you find yourself adding domain logic here, ask whether the right home is the composed skill instead.

---

<a id="flow"></a>

## The 9-step flow at a glance

| # | Step | Source of truth | Destructive? |
| - | ---- | ---------------- | ------------ |
| 0 | Orientation (new, QLABS plan, or resume) + project state preflight + bootstrap | `project-state-tracking`, qx-mcp plan tools, project-resume match against `PROJECTS/` | No |
| 1 | Discovery | `references/discovery-questions.md` + `mcp__brix__generate_plan` | No |
| 2 | Org selection | `get-demo-org` + `references/org-pools.md` | **Yes** (QX creates a demo org) |
| 3 | Username + project root | `mcp__salesforce-dx__list_all_orgs` + `references/resume-flow.md` | No (filesystem only) |
| 4 | Resume gate | canonical `plan` + `execution` | Supersede only on approved `fresh` |
| 5 | Brix selection | `generate_plan` result + `brix-advisor` (optional) | No (recorded only) |
| 6 | Branding | SE-supplied URL | No (recorded only) |
| 7 | Data enrichment + metadata needs | `demo-build-advisor` + `demo-localisation` + `data-enrichment-customizer` | No (recorded only) |
| 8 | Plan hand-off | `demo-build-planner` writes canonical `plan` | No (writes ignored context only) |
| 9 | Summary + confirm | `references/summary-format.md` | No (or hands off to executor) |

The only step that mutates remote state during org-builder planning is Step 2's QX demo org signup inside `get-demo-org`. Everything else is local filesystem or read-only MCP calls until the executor runs the saved plan. The saved plan should place `data-enrichment-customizer` near the end, after BRIX, branding, metadata, layouts, list views, and validation rules, and before final validation and demo rehearsal.

Direct QLABS continuation is a short branch through Steps 0 and 3: bootstrap or confirm the project, connect and verify the completed plan's org, then ask what to add or change. `nothing` stops there. Requested additions produce an additive plan only; data enrichment, configuration, BRIX, and branding are not repeated unless explicitly requested.

### Auto-run policy

Steps 2 and 3 collect local scaffolding and `sf` CLI commands (Education/xDO template clone, fallback archive extraction, alias-corrected import command, `mkdir`). The skill **runs them inline via Bash** rather than asking the SE to copy-paste, provided:

1. The command is non-interactive (no browser flow)
2. It's reversible or scoped to the local machine
3. The SE has already crossed the consent gate for the surrounding stage

The carve-outs (`sf org login web`, polluting an active sfdx project, etc.) are documented in [`SKILL.md`](SKILL.md). When `--json` is supported, the skill appends it and parses the JSON body's `status` field rather than relying on the bash exit code alone — many `sf` subcommands exit `0` for soft failures.

---

<a id="dependencies"></a>

## Dependencies

### MCP servers

| Server | Tools used | Purpose |
| ------ | ---------- | ------- |
| `qx-mcp` | `list_qlabs_orgbuilder_plans`, `get_qlabs_orgbuilder_plan` | Owner-scoped QLABS plan discovery and retrieval |
| `qx-mcp` | `salesforce_detective_start_scan`, `salesforce_detective_view_plan`, curation tools, `salesforce_detective_retrieve_plan` | Background recent-change baseline and approval-gated project retrieval |
| `brix` | `generate_plan`, `set_context`, `serviceability_check`, `activate_beacon`, `theme_generator` | Discovery, recommendations, context, branding |
| `salesforce-dx` | `list_all_orgs`, `get_username` | Username resolution and canonicalisation |

> **`set_context` payload shape**: `mcp__brix__set_context` takes a single `sessionContext` argument wrapping all fields (`username`, `instanceUrl`, `userId`, `organizationId`, `agentName`, `locale`, `timezone`, `metadata`, `createdAt`) — not flat top-level keys. All keys are required by the schema; pass `null` for any you don't have. See SKILL.md Step 3.
>
> **Connectivity**: org-builder assumes both MCP servers are connected and does **not** call `mcp__brix__hello_world` as a routine Step 0 probe. The abort-with-message behaviour fires only if a real MCP call later fails.

At Step 0, the skill first resolves the project read-only. A fuzzy-matched existing directory is inspected and requires explicit reuse confirmation before `project-state-tracking` or any write. Once confirmed, the skill reads canonical `.solution_context/project-state.md`; legacy files are imported only as read-only inputs. If either MCP is not connected after that preflight, the skill aborts with an explicit message. There is no degraded mode.

### Companion skills (orchestrated)

| Skill | Where it lives | Used at |
| ----- | -------------- | ------- |
| `demo-strategy-advisor` | external plugin (sf-demo-strategy) | Step 1 (clarifications) |
| `demo-story-advisor` | this repo | Narrative structure |
| `demo-build-advisor` | this repo | Step 7 data enrichment inputs |
| `demo-localisation` | this repo | Step 7 regional data enrichment inputs (`locale != en-US`) |
| `data-enrichment-customizer` | this repo | Step 7 plan for late-stage data enrichment during execution |
| `project-state-tracking` | this repo | Step 0 preflight and all handoffs |
| `get-demo-org` | this repo | Step 2 (QX demo org signup, STORM fallback, explicit pool-org branch, scratch feature inspection/search) |
| `tooling-advisor` | this repo | On-demand if SE asks about tools |
| `brix-advisor` | this repo | Step 5 augmentation |
| `sf-terminology` | this repo | On-demand glossary |
| `searching-media` | external | Step 6 (logo retrieval, optional) |
| `switching-org` | external | Step 3 (set sf default-target) |
| `demo-build-planner` | external plugin (sf-demo-strategy) | Step 8 (writes canonical `plan`) |
| `demo-build-executor` | external plugin (sf-demo-strategy) | Step 9/resume (updates canonical `execution`) |

> **Heads-up for npx-only installs**: five orchestrated skills (`demo-strategy-advisor`, `demo-build-planner`, `demo-build-executor`, `searching-media`, `switching-org`) are not bundled in this repo. Canonical orchestration requires `project-state-tracking 2.9.2+`. Planner and executor eligibility is based only on the required strategy capabilities listed in `SKILL.md` Step 0c; strategy version metadata is ignored. Installing only this repository via `npx` does not provide those companion skills, so org-builder stops before planning when either is absent or incompatible.

Required strategy capabilities:

```yaml
- solution_context_version1
- project_state_tracking_2_9_2
- lane_ownership
- checkpoints
- additive_deltas
- roster
- pointer_invariant
- scope_advancement
- path_confinement
- ownership_separation
```

### Local toolchain

- `sf` CLI v2.x (`@salesforce/cli`)
- `git` (for the active-project carve-out check at Step 3)
- Node 18+ for `npx skills` cross-agent installs
- Python 3.12+ for `tools/validate_skills.py`
- VPN for internal Salesforce resources

---

<a id="files"></a>

## Files in this directory

```
skills/org-builder/
├── SKILL.md                            # Agent-facing spec (loaded at trigger time)
├── README.md                           # This file (developer-only)
└── references/
    ├── discovery-questions.md          # Step 1 — three-batch question flow + searchTerm composition
    ├── org-pools.md                    # Step 2 — get-demo-org delegation notes, brix compatibility, alias safety
    ├── resume-flow.md                  # Step 3 + 4 — project root rules, resume gate, BYO username UX
    └── summary-format.md               # Step 9 — verbatim §4 summary template
```

The references are loaded **on demand** — `SKILL.md` points to the right file at the right step rather than inlining the content. This keeps the SKILL.md token footprint small while letting the detailed rules (alias warning, brix compatibility, project-root precedence) live alongside the workflow.

When editing references:

- Keep cross-references back to the `SKILL.md` step number current
- Don't move logic between references and `SKILL.md` without checking the agent still has a strong pointer to the new location ("If the region is DACH, read `references/dach-tax-ids.md`" beats "See references for details")
- The four references are independent — touching one shouldn't require touching the others

---

<a id="testing"></a>

## Local development and testing

### 1. Spec compliance

```bash
npm install -g @agentskills/skills-ref
skills-ref validate ./skills/org-builder
```

Should pass without warnings. If `name` and parent directory drift apart, this catches it.

### 2. Triggering tests

Run the following queries in Claude Code with verbose output and confirm the skill loads:

| Query | Should trigger? | Notes |
| ----- | --------------- | ----- |
| "build me a demo org for ACME" | ✅ | Canonical positive |
| "set up a demo org for this opportunity" | ✅ | Canonical positive |
| "spin up an org for a UK retail customer" | ✅ | Region + intent |
| "I need a demo org" | ✅ | Bare intent |
| "/org-builder ACME, FINS UK, 30min day-in-life" | ✅ | One-shot scenario |
| "/org-builder continue a92Ki000000EXAMPLE plan" | ✅ | Direct QLABS plan-ID continuation; no list/select prompt |
| "what brix are available for retail?" | ❌ | Use `brix-advisor` |
| "help me plan my demo strategy" | ❌ | Use `demo-strategy-advisor` |
| "execute the plan" | ❌ | Use `demo-build-executor` |
| "what is BRIX?" | ❌ | Use `sf-terminology` |
| "localise my demo for Germany" | ❌ | Use `demo-localisation` |

Mix formal and casual phrasings. Re-run each 3 times — model output is nondeterministic. ≥50% match rate per query is the bar.

### 4. End-to-end smoke test

Requires a connected brix MCP, salesforce-dx MCP, sf CLI, QX CLI, and an available QX signup pool you're allowed to consume:

1. From a fresh session: `/org-builder ACME University, Higher Ed UK, 30min day-in-life for VPs, focus on student lifecycle`
2. Confirm Step 1 returns top-5 with EDU IDO ranked highly and SDO at position 5
3. Pick option 1, confirm `get-demo-org` signs up through QX rather than brix pool checkout
4. Verify the returned username or alias resolves in Salesforce CLI
5. Verify project root creation under the workspace `PROJECTS/{project}/`
6. Walk through Steps 5–9 with arbitrary picks
7. Confirm canonical state contains an approved, fingerprinted executable plan
8. From a new session, run `/org-builder` again, confirm the existing project is adopted and the project-state dependency floor is verified before state is read, paste the same username only if it was not found in state, and confirm the resume gate triggers
9. Pick `continue` and confirm hand-off to `demo-build-executor`
10. Confirm the saved plan includes a late `data_enrichment` stage that invokes `data-enrichment-customizer` after metadata/package dependencies and before final validation

### 5. Direct-continuation regression

For `/org-builder continue <completed-plan-id> plan`, verify project bootstrap/adoption and org connection happen before one additive-scope question. A `nothing` response must stop without discovery, `generate_plan`, Detective, planner/executor checks, or lifecycle planning. When additions are requested, verify the plan contains only those additions and excludes data enrichment unless the SE explicitly asks for new or refreshed data.

### 6. Regression tests for the destructive step

Step 2's QX signup is the only DESTRUCTIVE call. Manually verify:

- `org-builder` delegates demo org creation to `get-demo-org`
- `get-demo-org` runs `qx org signup pools list` before signup
- STORM appears only when QX is not installed
- `mcp__brix__checkout_org` is not called for normal demo org provisioning

---

<a id="change-scenarios"></a>

## Common change scenarios

### Adding a new question to Step 1 discovery

1. Edit `references/discovery-questions.md` — add the question to the appropriate batch
2. Update the `searchTerm` composition example to include the new field
3. Update the discovery → plan frontmatter mapping table at the bottom of the file
4. Re-test triggering: the new question should be asked but not break the one-shot scenario parser

### Changing org signup routing

1. Edit `get-demo-org` first; it owns QX signup, STORM fallback, scratch orgs, scratch feature inspection/search, and explicit pool-org requests
2. Update `references/org-pools.md` only for org-builder coordination notes, alias warnings, or brix-name compatibility
3. Add a regression case proving normal demo orgs do not call `mcp__brix__checkout_org`
4. Verify the brix-name compatibility decoder still resolves the selected org's typical brix

### Changing the §4 summary format

1. Edit `references/summary-format.md` — this is the single source of truth
2. Confirm both Step 4 (resume gate) and Step 9 (final confirm) still render correctly
3. Update Example 1 in `SKILL.md` if the visible output changes

### Adding a new orchestrated skill

1. Add a row to the "Skills you orchestrate" table in `SKILL.md`
2. Document the integration point in the right step
3. Update the [Companion skills](#dependencies) table in this README
4. Update the `compatibility` block in `SKILL.md` frontmatter if it's a new external dependency
5. Decide whether to bundle it in this repo or call it out as external

### Bumping the version

Two places must stay in sync (per AGENTS.md § Version Management):

1. `SKILL.md` frontmatter `metadata.demo-skills-version`
2. The "Version history" section in this `README.md`

---

<a id="gaps"></a>

## Known gaps and roadmap

| Gap | Why it matters | Tracked? |
| --- | -------------- | -------- |
| Companion skills remain external to npx-only installs | `demo-strategy-advisor`, `demo-build-planner`, and `demo-build-executor` are not bundled. Runtime preflight validates the planner/executor capability contract regardless of strategy version metadata; installer-level dependency declaration remains future work. | Mitigated |
| No automated triggering tests | The triggering test matrix above is run by hand. A CI harness that exercises the description against a labelled query corpus would catch description regressions. | Open |
| `mcp__brix__theme_generator` payload is not validated client-side | If the SE supplies a malformed URL, the failure surfaces inside the executor rather than at Step 6. Quick win: regex-validate the URL before storing. | Open |
| No telemetry on which step SEs abandon at | Useful for prioritising UX polish — currently inferred from anecdotal feedback only. | Future |

If you tackle any of these, please update this table and the Roadmap entry in the root [`README.md`](../../README.md).

---

<a id="version-history"></a>

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 2.1.9 | 2026-10-14 | Removed the retired skills-registry wording, confirm before changing the global sf default target, moved Example 1 into `references/example-edu-uk.md`, added a redirect to switching-org and the qx sandbox note. Replaced a real-looking record ID in examples with a placeholder and marked demo-strategy-advisor and searching-media as external companions. |
| 2.1.8   | 2026-09-09 | Made direct continuation from a completed QLABS plan bootstrap-and-connect first, then additive-only; completed data enrichment and configuration no longer replay without an explicit request. |
| 2.1.7   | 2026-09-05 | Applied the confirmed-project prerequisite consistently to BYO, QLABS, and shared authentication guidance before QX reconnect operations. |
| 2.1.6   | 2026-09-05 | Prevented BYO recovery from invoking QX before the confirmed project structure exists; pre-project recovery uses agent-started browser OAuth. |
| 2.1.5   | 2026-09-05 | Used the Salesforce CLI directly before project creation so no QX switch runs outside the required project structure. |
| 2.1.4   | 2026-09-05 | Required a confirmed project containing both `sfdx-project.json` and `cumulusci.yml` before any QX operation, removing the stale workspace-root exception. |
| 2.1.3   | 2026-09-05 | Adds the direct project-state dependency guard, success-only BRIX wait gate, canonical data-stage dependencies, and technical-name recovery with reapproval. |
| 2.1.2   | 2026-09-05 | Removed the remaining resumed-org authentication ambiguity: the agent starts browser OAuth and the SE completes only the browser interaction. |
| 2.1.1   | 2026-09-05 | Standardized fresh and resumed org reconnects as plain QX connect, silent skeleton-user escalation if required, agent-started browser fallback, and agent-run display verification. |
| 2.1.0   | 2026-09-05 | Removed reciprocal strategy-version eligibility and current-release checks. Planner/executor compatibility now always validates the explicit capability contract; retained the independent `project-state-tracking 2.9.1+` runtime floor. |
| 2.0.31  | 2026-09-04 | Coordinated `project-state-tracking` 2.9.1 pre-fanout ownership validation and persisted phase-roster clarification with `sf-demo-strategy` 2.3.26 while preserving the external `2.0.26+` minimum. |
| 2.0.30  | 2026-09-04 | Coordinated `project-state-tracking` 2.9.0 aggregate-phase and exclusive artifact-ownership contract with `sf-demo-strategy` 2.3.25 while preserving the external `2.0.26+` minimum. |
| 2.0.29  | 2026-09-04 | Coordinated `project-state-tracking` 2.8.0 durable-report pointer policy and `sf-demo-strategy` 2.3.24 while preserving the external `2.0.26+` minimum. |
| 2.0.28  | 2026-09-04 | Coordinated `sf-demo-strategy` 2.3.23 sibling recommendation-envelope and status-only malformed-response rejection corrections. |
| 2.0.27  | 2026-09-04 | Coordinated `sf-demo-strategy` 2.3.22 compatibility for the exact atomic Solution Architect response envelope while preserving the external `2.0.26+` minimum. |
| 2.0.26  | 2026-09-04 | Coordinated the deterministic later Solution Architect recommendation pass in `sf-demo-strategy` 2.3.21. |
| 2.0.25  | 2026-09-04 | Coordinated `project-state-tracking` 2.7.2 rejection semantics and `sf-demo-strategy` 2.3.20. |
| 2.0.24  | 2026-09-04 | Coordinated the explicit conditional-specialist roster in `sf-demo-strategy` 2.3.19. |
| 2.0.23  | 2026-09-04 | Coordinated existing-artifact normalization with `project-state-tracking` 2.7.1 and `sf-demo-strategy` 2.3.18. |
| 2.0.22  | 2026-09-04 | Coordinated the artifact-path confinement contract with `project-state-tracking` 2.7.0 and `sf-demo-strategy` 2.3.17. |
| 2.0.21  | 2026-09-04 | Synchronized the delegated QX signup authentication contract: agent-run `qx org connect` first, conditional browser fallback on unavailable/failed QX connection, then explicit org-and-alias verification with no command homework. |
| 2.0.20  | 2026-09-03 | Coordinated the exact external compatibility floor with `sf-demo-strategy` 2.3.16. |
| 2.0.19  | 2026-09-03 | Coordinated the exact failed-pointer next-action format with `sf-demo-strategy` 2.3.15. |
| 2.0.18  | 2026-09-03 | Coordinated the canonical `project-state-tracking` 2.6.1 blocked-transition clarification with `sf-demo-strategy` 2.3.14. |
| 2.0.17  | 2026-09-03 | Coordinated the reviewed atomic pointer transition contract with `sf-demo-strategy` 2.3.13. |
| 2.0.16  | 2026-09-03 | Adopted the Issue 9 active-or-next-resumable pointer contract and coordinated `sf-demo-strategy` 2.3.12. |
| 2.0.15  | 2026-09-03 | Identified historical-floor correction release 2.3.11 as the current coordinated `sf-demo-strategy` release. |
| 2.0.14  | 2026-09-03 | Identified compaction-floor release 2.3.10 as the current coordinated `sf-demo-strategy` release. |
| 2.0.13  | 2026-09-03 | Identified atomic specialist-delta review release 2.3.9 as the current coordinated `sf-demo-strategy` release. |
| 2.0.12  | 2026-09-03 | Identified additive specialist-delta release 2.3.8 as the current coordinated `sf-demo-strategy` release. |
| 2.0.11  | 2026-09-03 | Identified corrected orchestrator-marker release 2.3.7 as the current coordinated `sf-demo-strategy` release. |
| 2.0.10  | 2026-09-03 | Identified lifecycle scope-advancement release 2.3.6 as the current coordinated `sf-demo-strategy` release. |
| 2.0.9   | 2026-09-02 | Preserved the `sf-demo-strategy 2.3.0+` compatibility floor while identifying specialist-resume fix release 2.3.5 as current. |
| 2.0.8   | 2026-09-02 | Preserved the `sf-demo-strategy 2.3.0+` compatibility floor while identifying review-fix release 2.3.4 as current. |
| 2.0.7   | 2026-09-02 | Preserved the `sf-demo-strategy 2.3.0+` compatibility floor while identifying 2.3.3 as the current coordinated local release. |
| 2.0.6   | 2026-09-02 | Preserved the `sf-demo-strategy 2.3.0+` compatibility floor while identifying 2.3.2 as the current coordinated local release. |
| 2.0.5   | 2026-09-02 | Preserved the `sf-demo-strategy 2.3.0+` compatibility floor while identifying 2.3.1 as the current coordinated local release. |
| 2.0.4   | 2026-09-02 | Raised the coordinated `sf-demo-strategy` planner/executor floor to 2.3.0 after the shared solution-context contract release. |
| 2.0.3   | 2026-09-01 | Made planner approval and exact execution binding explicit at Step 9, returned pending resumes to approval, standardised QLABS org strategy ownership, preserved raw BRIX recommendations while enriching selections, and changed fresh summaries to planned/pending markers. |
| 2.0.2   | 2026-09-01 | Required inspection and explicit reuse confirmation before adopting a fuzzy-matched project or invoking tracking, and clarified the current sf-demo-strategy 2.2.1 release and capability fallback. |
| 2.0.1   | 2026-08-27 | Corrected planner/executor schema terms, made fresh resumes return to discovery, kept new-flow preflight read-only until project scaffolding, and required planner and executor from sf-demo-strategy 2.2.1+. |
| 2.0.0   | 2026-08-27 | Breaking migration from plan/state sidecars to project-local `.solution_context/project-state.md`. Planner, summary, resume, and executor now share the versioned project/plan/execution/context contract with approval, revision, fingerprint, checkpoints, and stable IDs; legacy files are read-only imports. |
| 1.13.0  | 2026-08-13 | Replaced plain `sf project generate` scaffolding with the workspace Salesforce solution-template policy. Explicit Education/EDU/Higher Education/K12/K-12 projects use `SFDC-Assets-emu/sf-gps-edu-agentic-engineering` with xDO fallback; all other projects use live `sfdc-qbranch-emu/xDO-Template` with bundled-zip fallback. xDO scaffolds now rename both CumulusCI project/package names and all paths verify `sfdx-project.json` plus `cumulusci.yml` before QX, Detective, or BRIX operations. |
| 1.12.0  | 2026-08-12 | Added explicit parallel agent orchestration for direct QLABS continuation. After plan fetch, independent project inspection, org-access checks, plan mapping, and BRIX reconciliation run concurrently; after project/org gates, context, local baseline, and discovery-gap preparation can overlap; Detective runs in the background during planning. The parent agent retains all user prompts, write ownership, synchronization, and approval gates, preventing duplicate scans, context races, and concurrent file writes. |
| 1.11.0  | 2026-08-12 | Added the copy/paste QLABS terminal handoff contract: `/org-builder continue <15-or-18-character-plan-id> plan`. The skill detects the ID before orientation, auto-discovers the owner email from invocation/git/GitHub, fetches the owner-scoped plan directly without listing choices, resolves/scaffolds the customer project, verifies or reconnects `Org_Username__c`, restores persisted selections and completed orders, sets context/serviceability, and continues into Detective/planning/build handoff. |
| 1.10.0  | 2026-08-12 | Aligned QLABS intake with QX 2.12.10's `OrgBuilderPlanSummary` contract. Explicit scalar fields plus selected org/product/feature/BRIX/dataset/demo-guide/theme collections and resulting order items are now preserved as authoritative persisted selections. `Processed_Notes__c` and other advisory narrative remain excluded; completed order-item BRIX are not ordered again. |
| 1.9.0   | 2026-08-12 | Added an optional existing-org QX Detective baseline. The skill starts the 1–2 minute scan as a background job, pages through recent metadata changes and detected BRIX/package dependencies, and uses that evidence to avoid duplicate build work. Pulling the curated selection into the Brix project is a separate explicit-approval step because it writes metadata, a manifest, and potentially `cumulusci.yml`. Clarified that Detective is recent-change analysis, not a complete org inventory. |
| 1.8.0   | 2026-08-12 | Added completed QLABS Org Builder plan intake through qx-mcp. The skill lists/selects owner-scoped plans, binds a returned org username, and uses explicit `ORGBUILDER_PLAN_FIELDS` as its only plan source of truth. `Processed_Notes__c` is deliberately ignored because it contains recommendations shown during the Slack/web flow, not choices the user definitely selected. Missing discovery, products, BRIX, features, and story inputs are still asked explicitly. |
| 1.7.2   | 2026-06-05 | Hardening from a Microsoft/UK case-mgmt run (successful, but with friction). (a) Documented the **`generate_plan` add-on schema** (`{id, productId, product, brix, productDescription}` — label is `brix`, not `demoStoreName`/`brixName`) so the shortlist filter stops returning 0 hits, in `references/discovery-questions.md` § Parsing the generate_plan result. (b) **Resolve the validated `brixName` at Step 5 pick time** via `search_products_to_brix` (matching `demoStoreName`), preferring the org-segment + demo-store-eligible variant — so `selected_brix` carries the literal `QBrix-...` name and the executor doesn't re-resolve mid-build. (c) Noted the **Python-in-Bash heredoc bang-r trap** (zsh mangles `f"{x!r}"` style repr conversions; use `repr()`/`%r`) — hit in two runs. (d) Corrected `auto-run-policy.md`: **`sf` commands can also hit the sandbox** (`EPERM` on `~/.sf/sf-<date>.log`) — retry sandbox-disabled, don't read as an auth failure. Separately, added cd/mkdir/command -v/sf project generate/sf alias list/sf config get/sf org display user to the global permission allowlist. Requested by user. |
| 1.7.1   | 2026-06-05 | Coordinated the Step 3 brix `set_context` with switching-org's new context-reset (v1.1.0): switching-org may clear+set a basic context on the switch, but org-builder's set remains authoritative because it carries discovery metadata (customer, industry) — so org-builder always sets, overwriting whatever switching-org left. Doc-only clarification. |
| 1.7.0   | 2026-06-05 | **Scaffold the project directory before org signup** (Step 2), since the customer slug is known from discovery — so all later `sf`/`qx` commands run from inside the project dir, and Step 3 reuses it instead of scaffolding a second one. Documented the **BRIX-project caveat**: `qx org connect`/`qx org switch` drive CumulusCI and want a `cumulusci.yml` BRIX project, which `sf project generate` does not create — so the connect flow tries `qx org connect` first and falls back to `sf org login web` (no project context needed) when it fails. Step 3 default-org switch now expects `qx org switch` to fail pre-project and fall through to `sf config set target-org --global`. Step 3a re-auth gate and verification now trust `sf org display` over the salesforce-dx MCP `list_all_orgs` (which lagged and omitted a just-authenticated org in a real run). Root-caused from a JCB/Edinburgh EDU run. Requested by user. |
| 1.6.1   | 2026-06-05 | Added cross-tool guidance that **every `qx` command must bypass the agent command sandbox** (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). QX needs keyring access, `~/.qbrix/logs` writes, and network egress the default sandbox blocks; sandboxed it fails with `Unable to read secure setting Q__STOCKPILE_PRIVATE_KEY1`, `Cannot mint Unified Demos bearer token`, `Operation not permitted .qbrix/logs/qx.log`, and downstream `DomainNotFoundError` — which were being misread as org/DNS faults. Added a note that the post-connect `Failed to set CCI/SF default org` warnings are cosmetic (QX returns success regardless). Root-caused from a JCB SDO run that signed up fine but failed every `qx org connect`. `references/auto-run-policy.md` § QX-sandbox + SKILL Step 2/0c notes. Requested by user. |
| 1.6.0   | 2026-06-05 | Three changes. (a) **New-vs-resume orientation** — when triggered with no usable context (a bare `/org-builder`), the skill now introduces itself and asks whether this is a new demo solution or a continuation of an existing project *before* any discovery, signup, or org-resolution work, instead of silently adopting a single found project and auto-resuming it. Resume matches the named customer against **any token** in the `PROJECTS/` subdirectory names (`brix-<NN>-<customerslug>_<usecase>`, prefix not hard-coded). New Step 0a, updated `references/resume-flow.md`. (b) **Dropped the `hello_world` connectivity probe** — both MCP servers are now assumed connected; the abort-with-message behaviour fires only if a real MCP call later fails. (c) **Fixed the `mcp__brix__set_context` payload** — it must be wrapped in a `sessionContext` object (all keys required, `null` where unknown), not flat top-level fields, per the live MCP schema. (d) **Re-auth gate** — when an org fails to authenticate (typically on resume), the skill offers Browser login (recommended) / Attempt reconnection / Provision a new demo org; the skeleton-user auto-login is the silent mechanism behind "Attempt reconnection" and is never shown as an option label. Requested by user. |
| 1.5.0   | 2026-06-03 | Tracks the `get-demo-org` v1.9.0 connect-flow change. The agent-guided QX welcome flow now ends with an explicit connect step — `qx org connect --org <alias>` when `qx` is installed, falling back to `sf org login web` when it isn't — before verifying with `sf org display`, reversing the earlier "no post-reset connect" guidance. The `--skeleton_user` escalation is reframed as auto-login for when the SE says they can't log in (explicit statement only, never automatic). Updated Step 2 paragraph 4, Step 3a connect order, the §4 worked example, the gotchas-table homework row, and `references/resume-flow.md` and `references/summary-format.md`. Requested by user. |
| 1.4.0   | 2026-06-03 | Filter internal-only templates out of org recommendations. Any `generate_plan` result whose org/template name contains `GDO`, `EDO`, or `autoNTO` (case-insensitive) is internal/non-SE-facing and is now excluded before ranking — it never appears in the Step 2 top-5 or the "more" branch, and the skill never defaults to it. Updated Step 2 org-selection guidance, a new gotchas-table row, and `references/discovery-questions.md` § Top-5 result presentation (pre-filter + "more" reminder). If the SE names one directly, the skill explains it isn't an SE demo-org template and redirects to SDO/CDO/IDO. Requested by user. |
| 1.3.0   | 2026-06-02 | Two changes that follow the `get-demo-org` v1.7.0 contract. (a) Aliases are now unique by construction: Step 2.3 enforces `<kind>_<customer_slug>_<YYYYMM>_<seq>`, requires `sf alias list --json` collision detection before passing the alias to `get-demo-org`, and surfaces the chosen alias to the SE. References — `org-pools.md` (canonical convention), `resume-flow.md` (safe-alias hint), and the worked example — all updated. Triggered by a test run that generated `jcb_mfg`, which would silently overwrite a previous month's local credentials if the same customer was signed up twice. (b) Removed the post-reset `qx org connect` step from the QX-signup welcome flow. `qx org signup core` already attaches the alias to the local SF CLI keychain, so once the SE finishes the password-reset email, `sf org display` is the verification — no further QX command runs. Step 2 paragraph 4, Step 3a, the worked example, the §9 "auth incomplete" recovery prompt, the gotchas table, and `references/summary-format.md` and `references/resume-flow.md` all updated. `qx org connect --org <alias>` is now reserved for BYO orgs only. Triggered by user feedback that the previous flow chained signup → reset → connect, while the connect call was a no-op for QX-signup orgs. |
| 1.2.5   | 2026-06-02 | Hardened the Step 2 delegation to `get-demo-org` so the QX welcome flow is agent-guided end-to-end: the agent auto-runs `qx org signup core`, then `qx org password-reset`, then `qx org connect --org <alias>`, with single-step Gmail instructions to the SE between commands. Step 3a clarified that the alias should already authenticate by the time it runs (Step 2c handled the connect). Step 9 and `references/summary-format.md` now explicitly forbid appending a "Manual steps you need to do before /build-demo execute can run" block or any numbered QX-command checklist to the §4 summary; if auth is genuinely incomplete, the agent must offer to drive the remaining commands itself rather than handing the SE homework. Triggered by an `org-builder` run that ended its summary with `1. Open the email-change verification ... 2. qx org password-reset --alias jcb-mfg ... 4. qx org connect --org jcb-mfg` — the exact pattern this version forbids. Description updated so the rule lands at trigger time. |
| 1.2.4   | 2026-05-27 | Step 5 brix selection now captures **both** `demoStoreName` (display label) and `brixName` (technical identifier) for every recommendation, and the Step 8 handoff bundle's `selected_brix` is now an object array with both fields instead of a flat list. `mcp__brix__order_brix` and `mcp__brix__order_mulitple_brix` validate against `brixName` (e.g. `Brix-7-xDO-AF-B2C-Guided-Shopping`), not `demoStoreName` — passing the human-readable label fails with "BRIX name validation failed". Added a Gotcha row covering the failure mode and the recovery path (re-render Step 5 from the original `generate_plan` result, or re-run `generate_plan` with the original `searchTerm` if the result was lost). Triggered by an `order_brix` call that failed because the planner had recorded the display label. |
| 1.2.3   | 2026-05-27 | Rewrote Step 3a to follow `get-demo-org`'s three-tier auth order: (1) `qx org connect --org <alias>` as the default auto-auth, (2) `sf org login web --alias <alias>` as the browser fallback, (3) `qx org connect --org <alias> --skeleton_user <username>` only when the SE volunteers that the password has not been reset. Triggered by an `org-builder` test where the agent invented `qx org login --alias`, which fails (`qx org login` does not exist; `qx org connect` takes `--org`, not `--alias`). Cross-references `get-demo-org` SKILL § Step 2c for the canonical contract. |
| 1.2.2   | 2026-05-27 | Updated the routing-from-strategy invocation bullet to reflect the `nextgen-demos-ai-subagents` v2.0.0+ restructure: the retired `strategic-advisor` agent has been replaced by four role-specific pre-sale agents (Distinguished Solutions Engineer, Solutions Engineer, Industry Advisor, Value Engineer) in the new `sf-pre-sale` plugin. Pure documentation alignment — no behaviour change. |
| 1.2.1   | 2026-05-27 | Tightened description to explicitly route simple org acquisition (no discovery or planning) to `get-demo-org`, mirroring the reverse-routing line already in `get-demo-org`. Pure description edit — no behaviour change. |
| 1.2.0   | 2026-05-26 | Split BRIX installation into a fire-and-forget `brix-install` stage (between `org-init` and `branding`) plus a paired `brix-wait` polling stage (between `build` and `data`). Branding and local-metadata build now run in parallel with BRIX backend installation. Stages are emitted only when `selected_brix` is non-empty. Added Step 3a — when the SE explicitly says they have not yet reset the org password and `qx` is installed, offer the `qx org connect --skeleton_user` shortcut to skip the welcome-email password flow. Added Existing-directory confirm gate — both `cwd-is-sfdx-project` and `PROJECTS/<project>/ already exists` paths now require explicit SE confirmation before adoption, with a `yes / no / rename / archive / abort` choice and surfaced evidence (path, contents, last-modified). |
| 1.1.4   | 2026-05-21 | Added startup project-state preflight so root or project `project-state.md` can supply BYO org, active project, decisions, and resume context before discovery. |
| 1.1.3   | 2026-05-21 | Added explicit late-stage `data-enrichment-customizer` planning so generated org builds update Salesforce demo data after schema/package dependencies are ready. |
| 1.1.2   | 2026-05-21 | Changed project-root guidance to the active workspace `PROJECTS/{project}/` model and added `project-state.md` tracking for org-builder flows. |
| 1.1.1   | 2026-05-18 | Clarified that scratch-org acquisition is delegated to `get-demo-org`, including scratch definition feature inspection/search before org creation. |
| 1.1.0   | 2026-05-18 | Changed org acquisition to delegate to `get-demo-org` and QX signup for demo orgs; brix pool checkout is now explicit pool-org only. |
| 1.0.1   | 2026-05-14 | Shortened install-facing description to meet the Agent Skills 1024-character limit while preserving demo org provisioning triggers; aligned headings with CLAUDE.md skill structure. |
| 1.0.0   | 2026-05-11 | Initial release. 9-step flow, demo-build-planner / demo-build-executor integration, project root via the AI workspace projects directory or active `sfdx-project.json`, STORM fallback, alias safety convention, resume by username. |

Bumps should follow semver:

- **Patch (1.0.x)** — internal wording, doc fixes, references-only edits
- **Minor (1.x.0)** — new step, new orchestrated skill, new MCP tool integration that doesn't break existing flows
- **Major (x.0.0)** — flow restructure, alias convention change, breaking compatibility with existing `plan.md` schemas

Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.

---

## Related documentation

- [`SKILL.md`](SKILL.md) — agent-facing spec (the "what")
- [`references/discovery-questions.md`](references/discovery-questions.md) — Step 1 detail
- [`references/org-pools.md`](references/org-pools.md) — Step 2 detail
- [`references/resume-flow.md`](references/resume-flow.md) — Step 3 + 4 detail
- [`references/summary-format.md`](references/summary-format.md) — Step 9 detail
- [Root `AGENTS.md`](../../AGENTS.md) — repo-wide conventions for skill authoring
- [Root `README.md`](../../README.md) — public-facing skill index
- [Agent Skills specification](https://agentskills.io/specification) — the cross-agent standard this skill conforms to
