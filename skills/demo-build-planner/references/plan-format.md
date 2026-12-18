# Solution Context Format v1

The canonical and sole new planning/execution artifact is `<project-root>/.solution_context/project-state.md` (relative form: `.solution_context/project-state.md`). It combines a machine-readable executable plan, mutable execution checkpoints, and concise human context in one Markdown file.

Before creating it, add the exact anchored rule `/.solution_context/` to the project-root `.gitignore` when absent and no explicit user choice to track or allow `.solution_context` exists. Honor an explicit tracking choice; do not restore the ignore, remove an exception, or block work. Never auto-stage or force-add canonical state. Existing `AGENTS.md` and `CLAUDE.md` guidance must tell Claude Code, Cursor, and OpenCode to load this file conditionally for solution planning, execution, resume, or status work. Do not create duplicate Cursor or OpenCode state files.

Legacy `plan.md`, `state.json`, root `project-state.md`, and `.org-builder/` are read-only import inputs. They may be inspected and imported, but are never modified or deleted automatically.

## YAML frontmatter schema

```yaml
---
solution_context_version: 1
project:
  id: acme-healthcare
  root: /absolute/project/root
  customer: ACME Healthcare
  industry: healthcare
  audience: Clinical leadership
  duration_minutes: 30
  locale: en-GB
  products: [Health Cloud, Data Cloud]
  persona: Care Coordinator
  org:
    username: demo@example.com
    alias: hls_acme_a3f9
    strategy: qlabs-plan
plan:
  revision: 2
  fingerprint: "sha256:<lowercase-hex>"
  status: pending
  narrative_structure: day-in-the-life
  stages:
    - id: org-init
      description: Bind and validate the target org
      depends_on: []
      steps:
        - id: org-init.01-switch-org
          action: skill
          target: switching-org
          params: {orgIdentifier: hls_acme_a3f9}
          destructive: false
execution:
  status: pending
  mode: interactive
  plan_revision: null
  plan_fingerprint: null
  current_stage_id: null
  current_step_id: null
  started_at: null
  updated_at: 2026-09-01T10:01:00Z
  stages:
    org-init:
      status: pending
      started_at: null
      completed_at: null
      error_summary: null
      steps:
        org-init.01-switch-org:
          status: pending
          result_summary: null
          error_summary: null
  brix_orders: []
context:
  summary: Plan prepared and awaiting explicit approval.
  org_builder:
    qlabs_plan: null
    selected_org: The Simple Demo Org (SDO)
    selected_poolname: Simple Demo Org (SDO)
    recommended_orgs: []
    recommended_brix: [{id, productId, product, brix, productDescription}]
    selected_brix: [{brixName, demoStoreName, segment}]
  latest_user_ask: Add and validate the service workflow.
  goal: Demonstrate assisted case resolution.
  artifacts:
    - path: force-app/main/default/flows/Assisted_Case_Resolution.flow-meta.xml
      kind: salesforce-metadata
      status: planned
      outcome: null
  checkpoints:
    - id: assemble-phase-1-industry-advisor
      kind: artifact
      status: pending
      owner: industry-advisor
      intended_artifacts: [_local/generated/<customer-slug>-assemble-<YYYY-MM-DD>/01-industry-pack.md]
      approvals: [phase-0-context-approved]
      updated_at: 2026-09-02T12:00:00Z
      outcome: null
  decisions: []
  assumptions: []
  validation:
    - check: Validate the planned Flow metadata
      result: pending
      evidence: null
  blockers: []
  risks: []
  owner: null
  handoffs: []
  next_action: Review and approve or revise the plan.
  legacy_imports: []
---

# ACME Healthcare Solution Context

Current status and only the concise detail a human needs to orient quickly.
```

## Contract

- `solution_context_version: 1` is required.
- `project`, `plan`, `execution`, and `context` are required distinct mappings.
- `plan.revision` is a positive integer. Increment it only when executable intent changes.
- `plan.fingerprint` follows the reproducible algorithm below.
- `project.org.strategy` is exactly `byo`, `qx-signup`, `qlabs-plan`, or `pool-org`.
- `context.org_builder` is an optional structured mapping for QLABS identifiers, selected and recommended orgs, selected and recommended BRIX, and other org-builder intake selections. These values do not replace `project.org` identity.
- `context.org_builder.recommended_brix` retains the raw `generate_plan` schema `{id, productId, product, brix, productDescription}` without renaming or enrichment. Only `selected_brix` is enriched to `{brixName, demoStoreName, segment}` after selection.
- Each `context.artifacts` entry is `{path, kind, status, outcome}` and uses a project-relative path. Each `context.validation` entry concisely records the check, result, and evidence. Blockers prevent progress now; risks may affect future progress or outcomes.
- `context.checkpoints` is a list. Each entry has exactly these fields in order: `id`, `kind`, `status`, `owner`, `intended_artifacts`, `approvals`, `updated_at`, `outcome`. IDs are stable and unique. Artifact checkpoint statuses are `pending`, `in_progress`, `completed`, `failed`, `blocked`, or `skipped`. `intended_artifacts` contains project-relative paths, `approvals` is a list, `updated_at` is RFC3339, and `outcome` is null until a result exists and then is a concise scalar.
- Artifact ownership and normalized-path conflict checks consider only `kind: artifact` checkpoints; one normalized path has exactly one artifact-checkpoint owner. Validate the complete confined normalized ownership set before fan-out and repeat at fan-in. `kind: engagement-phase` checkpoints are aggregate status only and always have `intended_artifacts: []`. After rereading canonical checkpoints, derive completion from fixed phase checkpoint IDs plus IDs selected by persisted `conditional-specialist` decisions. Serialized preconditions are persisted fixed artifact checkpoints, including `assemble-phase-0-proof-of-concept`; they are not in-memory tuples or new fields. Non-specialist outputs receive distinct artifact checkpoints before creation.
- For QLABS intake, `project.org.strategy` is `qlabs-plan`. Do not duplicate strategy in `context.org_builder`; that mapping contains only QLABS plan IDs/names and persisted selections.
- A planner initially writes `plan.status: pending`, `execution.status: pending`, `execution.plan_revision: null`, and `execution.plan_fingerprint: null`. After the user explicitly approves at org-builder Step 9 or `/build-demo plan` confirmation, the planner writes `plan.status: approved` and binds the execution fields to the exact plan revision and fingerprint.
- `execution.plan_revision` and `execution.plan_fingerprint` identify the approved plan being executed. The executor validates them and never initializes or repairs them.
- Stage IDs are unique stable slugs. Step IDs are unique and stable across compatible revisions.
- `plan.stages` contains the complete ordered executable plan. No required operation may exist only in the Markdown body.
- `execution.stages` contains mutable status by stable IDs. Stage statuses are `pending`, `in_progress`, `completed`, `failed`, `skipped`, or `blocked`. Step statuses are `pending`, `in_progress`, `completed`, `failed`, or `skipped`; `blocked` is stage-only and records an unsatisfied stage dependency rather than an attempted operation.
- Execution statuses are `pending`, `in_progress`, `completed`, `failed`, or `blocked`. Normal transitions are `pending -> in_progress -> completed`; an active execution may transition to `failed`; a dependency or approval/reconciliation issue may transition `pending` or `in_progress` to `blocked`. A retry or approved reconciliation moves `failed` or `blocked` to `in_progress`. `completed` is terminal for that plan binding.
- `current_stage_id` and `current_step_id` implement the active-or-next-resumable pointer invariant. They are always both null or both non-null. Never-started pending execution and terminal completed execution use a null pair. Once execution starts, an `in_progress` pair identifies the active operation or the exact first eligible next stage and its first pending non-skipped step; pauses and stops retain that pair. A `failed` pair identifies the exact failed operation. A top-level `blocked` pair identifies the diagnostic blocked operation and is not executable until unblocked. Every non-null stage and step ID must resolve to the approved plan, the step must belong to that stage, skipped steps are never targets, and `context.next_action` must name or otherwise unambiguously agree with the pair.
- Each step uses `action: skill|mcp|manual`, has `destructive: true|false`, and has either `target` plus `params` or a manual `instruction`.

## Revision and resume

The executor requires `plan.status == approved` and matching revision/fingerprint bindings on initial execution and every resume. If they differ, stop. The planner must create a new revision and the user must approve a checkpoint reconciliation; the executor never guesses, initializes bindings, repairs bindings, or silently discards completed work.

## Fingerprint algorithm

Build a new object containing only these executable plan fields:

```json
{"narrative_structure":"...","stages":[{"id":"...","description":"...","depends_on":[],"steps":[{"id":"...","action":"...","target":"...","instruction":"...","params":{},"destructive":false}]}]}
```

For each action, include only fields that apply: skill and MCP steps include `target` and `params`; manual steps include `instruction`. Include empty arrays and objects when the executable schema requires them. Do not normalize, reorder, trim, or case-fold string values.

1. Serialize that object as canonical JSON with recursively sorted object keys and compact separators (`,` and `:` with no insignificant whitespace); preserve array order exactly.
2. Encode the exact canonical JSON string as UTF-8 bytes.
3. Compute SHA-256 over those bytes and store `sha256:` followed by the lowercase hexadecimal digest.

The included fields are exactly `narrative_structure`; stage `id`, `description`, `depends_on`, and ordered `steps`; and step `id`, `action`, applicable `target` or `instruction`, `params`, and `destructive`. Exclude `revision`, `status`, and `fingerprint`, all `project`, `execution`, and `context` fields, timestamps, summaries, and Markdown body text. Sorted object keys make mapping order irrelevant; preserving array order makes stage, dependency, parameter-array, and step order significant.

## Legacy migration

Migration is read-old/write-new: read legacy artifacts without changing them and write only `.solution_context/project-state.md`. Import fields as follows:

| Legacy field | Canonical field |
| --- | --- |
| `customer`, `industry`, `audience`, `duration_minutes`, `locale`, `products`, `persona` | matching `project.*` fields |
| `project_root`, `org_username`, `safe_alias`, `org_strategy` | `project.root`, `project.org.username`, `project.org.alias`, `project.org.strategy` after mapping strategy to the canonical vocabulary |
| QLABS identifiers, recommended/selected orgs, BRIX, datasets, themes, and other org-builder selections | matching fields in optional `context.org_builder` |
| `narrative_structure`, ordered `stages` | `plan.narrative_structure`, `plan.stages` |
| stage and step status, timestamps, result/error summaries | matching `execution.stages.<stage-id>.steps.<step-id>` execution checkpoints |
| `current_stage`, `current_step` or equivalent | matching `execution.current_stage_id`, `execution.current_step_id` |
| `brix_orders` | `execution.brix_orders`, preserving order IDs, names, status, and timestamps |
| legacy `auto: true` or auto mode | `execution.mode: auto`; otherwise `interactive` |

Generate deterministic stage IDs by slugifying the legacy stage name; generate deterministic step IDs as `<stage-id>.<zero-padded-source-position>-<action-or-target-slug>`. Preserve an explicit valid legacy ID. On a collision, append `-2`, `-3`, and so on in source order. Remap dependencies and execution checkpoints through the resulting ID map. Validate that every dependency names a stage in the migrated plan and that all checkpoint keys name migrated stages or steps.

Set `plan.revision: 1`, compute its fingerprint, and leave `plan.status` pending approval. Do not bind `execution.plan_revision` or `execution.plan_fingerprint` until the user approves the migrated plan and checkpoint mapping. If any legacy value or checkpoint is ambiguous, contradictory, or unmappable, show the proposed mapping and require explicit confirmation; do not guess, discard state, or start execution.

## Consent

The executor displays a full stage summary, including destructive flags and targets, before obtaining stage-level consent. Consent applies to the declared stage. There is no second per-step destructive prompt. Manual steps still pause for physical completion.

## Path inputs

Planning and execution commands accept either `<project-root>` or the canonical `.solution_context/project-state.md` path. Normalize both to the same canonical file.
