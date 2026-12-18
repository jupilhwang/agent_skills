# Execution State in Solution Context v1

All mutable checkpoints live inside `<project-root>/.solution_context/project-state.md` (relative form: `.solution_context/project-state.md`). There is no separate JSON state file.

The full schema is defined by the planner's `references/plan-format.md`. The executor owns mutations to `execution`, `context`, and the concise Markdown status body. It treats `project` and `plan` as read-only.

In a delegated serialized execution lane, the executor receives exclusive canonical-state write ownership. No parallel artifact worker or orchestrator checkpoint merge may run until the executor releases ownership.

## Required execution fields

```yaml
solution_context_version: 1
project: {}
plan:
  revision: 1
  fingerprint: "sha256:<lowercase-hex>"
  status: approved
  stages: []
execution:
  status: pending
  mode: interactive
  plan_revision: 1
  plan_fingerprint: "sha256:<lowercase-hex>"
  current_stage_id: null
  current_step_id: null
  started_at: null
  updated_at: null
  stages: {}
  brix_orders: []
context:
  summary: Plan approved; execution has not started.
  org_builder: null
  latest_user_ask: Execute the approved demo build plan.
  goal: Complete the approved build safely.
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
  next_action: Start the first pending stage.
  legacy_imports: []
```

`execution.stages` is keyed by stable `plan.stages[].id`; each nested `steps` mapping is keyed by stable step ID. Step statuses are `pending`, `in_progress`, `completed`, `failed`, or `skipped`. Stage statuses also allow `blocked` when a declared dependency was skipped. Persist timestamps, `result_summary`, and `error_summary` with the relevant record.

Top-level execution statuses are `pending`, `in_progress`, `completed`, `failed`, or `blocked`. Normal transitions are `pending -> in_progress -> completed`; operation failure produces `failed`; approval or dependency reconciliation produces `blocked`; retry or approved reconciliation moves `failed` or `blocked` to `in_progress`.

## Resume invariant

Before initial execution and every resume:

1. Require `plan.status == approved`.
2. Recompute the executable plan fingerprint.
3. Require it to match `plan.fingerprint`.
4. Require `execution.plan_revision == plan.revision`.
5. Require `execution.plan_fingerprint == plan.fingerprint`.

On mismatch, halt for planner-led reconciliation and renewed approval. Never infer compatibility from step counts, delete checkpoints, or silently restart.
The executor never initializes or repairs `execution.plan_revision` or `execution.plan_fingerprint`.

Apply the active-or-next-resumable pointer invariant before selecting work. `current_stage_id` and `current_step_id` are always both null or both non-null. Never-started pending and terminal completed execution use a null pair. Once started, `in_progress` points to the active operation or exact first eligible next stage and its first pending non-skipped step. Failure points to the exact failed operation. Top-level blocked execution uses the pair as the diagnostic blocked operation; it is not executable until unblocked. Non-null IDs must resolve to the approved plan and correct parent, skipped steps are never targets, and `context.next_action` must agree with the pair.

An active `in_progress` step requires an `in_progress` parent stage. A pending next-resumable step permits a `pending` or `in_progress` parent stage. A failed pointer requires failed stage and step status, and `context.next_action` is exactly `Retry or reconcile <stage>/<step>.` Partial or substring ID matches are invalid.

Select only a `pending`, `failed`, or `in_progress` stage, in plan order, after every dependency is `completed`. Never select `completed` or `skipped`. A skipped or otherwise unsatisfied dependency blocks its dependents. Before halting, atomically set top-level and dependent-stage `blocked`, point to the exact first pending non-skipped dependent step, and reconcile `context.next_action` with the named dependency and diagnostic operation. If no such step exists, stop with an invalid-state error before changing canonical state.

## Checkpoint lifecycle

1. After stage consent and immediately before execution, use one atomic transition to set top-level execution status, relevant stage and step statuses, both pointer IDs, and `context.next_action`; persist and reread once. Never persist a stage-only or one-null intermediate pointer state.
2. Immediately after the operation, persist success or failure with the same atomic field set and one durable reread. Use that atomic shape for pause, stop, stage completion, or blocked dependency transitions as well.
3. Update `context.summary` and the concise body with that transition when meaningful.
4. Clear current IDs only for never-started pending or terminal completed execution. Stops and pauses after start retain the active-or-next-resumable pair needed for exact resume.

For a blocked dependency, the diagnostic step remains `pending` under a `blocked` stage. Reject completed, `in_progress`, skipped, or failed diagnostic targets. Derive dependency IDs from `plan.depends_on`; only `completed` satisfies, while `pending`, `in_progress`, `failed`, `blocked`, and `skipped` are unsatisfied. Preserve declared order and never accept a caller-provided list. Set `execution.stages.<stage-id>.error_summary` exactly to `Unsatisfied dependencies: <ids>.` Set `context.next_action` exactly to `Reconcile or unblock dependencies <ids> for <stage>/<step>; do not execute or resume until reconciliation completes.` If the stage has no pending non-skipped step, report deterministic invalid state and stop before mutation.

For a planned `brix-wait` stage, an empty `execution.brix_orders` list is also invalid. Keep `brix-wait.01-poll-orders` pending and atomically set the stage and execution to blocked, stage `error_summary` to `Missing BRIX order IDs.`, the pointer pair to `brix-wait` / `brix-wait.01-poll-orders`, and `context.next_action` to `Reconcile missing BRIX order IDs for brix-wait/brix-wait.01-poll-orders; do not execute or resume data enrichment until reconciliation completes.` Persist and reread once. Never treat missing order IDs as successful completion.

If any captured BRIX order reaches `failed`, preserve the ordered `execution.brix_orders` records and failure evidence, keep the polling step pending, and atomically set the stage and execution to blocked. Use stage `error_summary` `Failed BRIX order IDs: <ids>.`, the same BRIX wait pointer pair, and `context.next_action` `Reconcile or retry failed BRIX order IDs <ids> for brix-wait/brix-wait.01-poll-orders; do not execute or resume data enrichment until reconciliation completes.` Persist and reread once; never apply the generic failed-step transition.

For stage completion, whole-plan completion, failure, or pause, persist the latest checkpoint first, then release canonical-state ownership only after the executor's latest checkpoint is durable.

## Stop and pause transitions

Do not add another execution-status value. Persist these transitions before releasing ownership:

| Event | `execution.status` | Current IDs | `context.next_action` |
| --- | --- | --- | --- |
| pre-stage stop before execution starts | `pending` | both null | states that execution has not started |
| stop after execution starts | `in_progress` | exact active or next resumable stage and step | names the exact resume target |
| manual pause | `in_progress` | exact current or next step; keep active stage/step statuses representable | names the exact resume target |
| stage completion | `in_progress` | exact next resumable stage and step | names the exact next stage and step |
| completion | `completed` | both null | states that execution is complete |
| failure | `failed` | failed stage and step | names retry or reconciliation action |

If execution had already started before a pre-stage stop, retain `in_progress` rather than regress it to `pending`; the table's pending state applies before the first stage begins. For a manual step, checkpoint the active stage and exact current or next step as `in_progress` before yielding to the person. On return, resume from those IDs. A stop or pause never clears IDs that are needed to locate the next resumable unit.

After a stage completes and another eligible stage remains, persist the completed stage and steps, keep top-level execution `in_progress`, advance both current IDs to the first pending step of the exact next resumable stage, and name that stage and step in `context.next_action`. Release ownership only after this checkpoint is durable. Clear current IDs only when the whole plan is complete.

Record each touched artifact in `context.artifacts` as `{path, kind, status, outcome}` using a project-relative path. Record checks in `context.validation` with concise result and evidence. Keep current blockers separate from future risks.

`context.checkpoints` mirrors the canonical schema exactly. Each list entry has
`id`, `kind`, `status`, `owner`, `intended_artifacts`, `approvals`,
`updated_at`, and `outcome` in that order. IDs are stable and unique. Artifact
checkpoint statuses are `pending`, `in_progress`, `completed`, `failed`,
`blocked`, or `skipped`; intended artifacts are project-relative paths, approvals is a list,
updated timestamps are RFC3339, and outcome remains null until a result exists
and then becomes a concise scalar. These artifact checkpoints do not replace or
alter lane-based `execution` stage and step checkpoints.

Artifact ownership and normalized-path conflict checks consider only
`kind: artifact` checkpoints, and each normalized path has exactly one artifact
checkpoint owner. Validate the complete confined normalized ownership set
before fan-out and repeat at fan-in. Engagement-phase checkpoints are aggregate
status only, always use `intended_artifacts: []`, and never own or reference
paths. After rereading canonical checkpoints, derive completion from fixed phase
checkpoint IDs plus IDs selected by persisted `conditional-specialist`
decisions. Serialized preconditions are persisted fixed artifact checkpoints,
including `assemble-phase-0-proof-of-concept`; their outcome remains a concise
aggregate. Create a distinct artifact checkpoint before any non-specialist
phase output.

Legacy `plan.md`, `state.json`, root `project-state.md`, and `.org-builder/` remain untouched read-only import sources. The executor never creates or modifies them.
