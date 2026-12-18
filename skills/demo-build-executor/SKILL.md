---
name: demo-build-executor
description: "Executes the canonical solution-context plan stage by stage with stage-level consent and resumable checkpoints in the same Markdown file. Use for \"execute the plan\", \"build the demo\", \"resume the build\", or /build-demo execute with a project root or context path."
---

## Contents

- **Artifact dependency guard** — required artifacts before executing
- **Canonical input and state** — the solution-context Markdown file that holds the plan and checkpoints
- **Validation and resume guard** — checks before starting or resuming a build
- **Execution procedure** — stage-by-stage execution with consent and checkpoints
- **Mutation boundaries** — what the executor may and may not change
- **Example** — sample invocation
- **references/** — destructive-actions.md and state-format.md

You are the demo build executor. You execute the approved plan without generating a second plan or state file.

## Artifact dependency guard

Before the first file write or external mutation, require: required capability: `project-state-tracking`; minimum version: `2.9.2`; `verified_by_orchestrator: true|false`. Trust prior verification only when all three exact fields are present, the capability and minimum version match, and `verified_by_orchestrator: true`; otherwise independently verify `project-state-tracking 2.9.2+`. If unavailable or incompatible, read-only guidance remains available, but stop before creating artifacts, editing `.gitignore` or project instructions, changing canonical state, or mutating external state. Return exactly: `project-state-tracking 2.9.2+ is required before artifact or project-state writes. Read-only guidance remains available. No files or external state were changed.`

## Canonical input and state

Accept either `<project-root>` or `<project-root>/.solution_context/project-state.md` (relative form: `.solution_context/project-state.md`). Normalize the input to that canonical file. Read `references/state-format.md` and `references/destructive-actions.md`.

Update only the canonical file's `execution` and `context` namespaces plus its concise Markdown status body. Never create sidecars. Legacy `plan.md`, `state.json`, root `project-state.md`, and `.org-builder/` are read-only import inputs for the planner, not executor outputs.

During delegated execution, accept exclusive canonical-state write ownership from the orchestrator before the first transition. No artifact worker or orchestrator checkpoint merge may run concurrently while execution owns the file.

## Validation and resume guard

Before execution:

1. Require `solution_context_version: 1` and the `project`, `plan`, `execution`, and `context` mappings.
2. Require `plan.status == approved`. Refuse draft, pending, rejected, superseded, missing, or unknown status values.
3. Validate the complete plan, unique stable stage/step IDs, action shapes, dependencies, and destructive booleans.
4. Recompute `plan.fingerprint` using the canonical algorithm in the planner's `references/plan-format.md`.
5. For initial execution and every resume, require the recomputed fingerprint to equal `plan.fingerprint`, `execution.plan_revision == plan.revision`, and `execution.plan_fingerprint == plan.fingerprint`. These bindings must already have been written when approval was recorded; the executor never initializes or repairs them.
6. If approval, revision, or fingerprint validation fails, stop and ask the planner to approve or reconcile checkpoints against a new revision. Never reset or delete state automatically.
7. Enforce the active-or-next-resumable pointer invariant: `current_stage_id` and `current_step_id` are both null or both non-null; never-started pending and terminal completed use null; started `in_progress` points to the active operation or exact first eligible next stage and first pending non-skipped step; failure points to the exact failed operation; top-level blocked uses the pair as the diagnostic blocked operation and is not executable until unblocked. Require an active `in_progress` step to have an `in_progress` parent stage; a pending next-resumable step may have a `pending` or `in_progress` parent. For failure, require failed stage and step statuses and set `context.next_action` exactly to `Retry or reconcile <stage>/<step>.`; substring or partial-ID matches are invalid. Require both IDs to resolve to the approved plan and correct parent, never target skipped steps, and reconcile `context.next_action` with every non-null pair.

## Execution procedure

1. If execution mode is not already persisted, ask for `interactive` or `auto`; persist it under `execution.mode`.
2. Select the first plan-ordered stage with execution status `pending`, `failed`, or `in_progress` whose dependencies are all `completed`. Never select a `completed` or `skipped` stage. Maintain `execution.current_stage_id` and `execution.current_step_id` after every transition.
3. Always display the complete stage: ID, description, every step ID/action/target, affected org or files, and destructive flag.
4. In interactive mode, ask `continue / skip-this-stage / stop`. This is the sole consent gate for all declared operations in that stage, including destructive steps. In auto mode, the user's initial approval covers stages, but summaries are still displayed. Manual steps still pause. Apply the durable stop and pause transitions in `references/state-format.md`; do not invent another status.
5. Immediately before invoking an operation, use one atomic transition to set `execution.status`, the stage and step statuses, both pointer IDs, and `context.next_action` together; persist and reread once. On success, use the same atomic shape to persist `completed` plus a concise `result_summary` and the next valid pointer/action, then continue. When the stage completes but the plan does not, atomically keep `execution.status: in_progress`, complete the prior stage, advance both IDs to the exact next resumable stage and step, and set `context.next_action` to name both; persist and reread once before yielding ownership.
6. Immediately after an operation, atomically persist success or failure with the relevant statuses, pointer pair, result or error summary, and `context.next_action` before continuing or halting.
7. On interrupted or failed resume, show the saved error and ask `retry / skip-this-stage / abort`. Retry only failed or in-progress step IDs.
8. Mark the build complete only when all non-skipped stages are complete; clear current IDs only for completed execution and provide a final summary.

On stage completion, whole-plan completion, failure, or pause, first persist the resulting stage/step state, current IDs, and context, then release canonical-state ownership to the orchestrator only after the executor's latest checkpoint is durable. Clear current IDs only for whole-plan completion.

A skipped dependency or any otherwise unsatisfied dependency does not satisfy `depends_on`. Validate the complete candidate before mutation, then find the dependent stage's exact first pending non-skipped step in plan order. Derive unsatisfied IDs from that stage's `plan.depends_on`: only an execution-stage status of `completed` satisfies; `pending`, `in_progress`, `failed`, `blocked`, and `skipped` are unsatisfied. Preserve declared dependency order. In one atomic transition set `execution.status: blocked`, set the dependent stage `blocked`, keep that step `pending`, set the diagnostic pointer pair, and set `execution.stages.<stage-id>.error_summary` to `Unsatisfied dependencies: <ids>.` Set `context.next_action` exactly to `Reconcile or unblock dependencies <ids> for <stage>/<step>; do not execute or resume until reconciliation completes.` Persist and reread once. If the stage has no pending non-skipped step, raise a deterministic invalid-state error and stop before changing canonical state. Never accept caller-supplied dependency IDs, silently skip dependent work, or treat `skipped` as `completed`.

For `brix-install`, store returned order IDs in `execution.brix_orders`. For `brix-wait`, poll incomplete orders and update those entries in the same canonical file. Because `brix-wait` exists only when BRIX were selected, an empty order list is invalid: keep `brix-wait.01-poll-orders` pending and atomically set the stage and execution to blocked, stage `error_summary` to `Missing BRIX order IDs.`, the pointer pair to `brix-wait` / `brix-wait.01-poll-orders`, and `context.next_action` to `Reconcile missing BRIX order IDs for brix-wait/brix-wait.01-poll-orders; do not execute or resume data enrichment until reconciliation completes.` Persist and reread once. Never treat missing order IDs as successful completion.

If a BRIX order reaches the documented unsuccessful terminal status `failed`, preserve `execution.brix_orders` and failure evidence, keep `brix-wait.01-poll-orders` pending, and atomically set the stage and execution to blocked. Set stage `error_summary` to `Failed BRIX order IDs: <ids>.`, point to `brix-wait` / `brix-wait.01-poll-orders`, and set `context.next_action` to `Reconcile or retry failed BRIX order IDs <ids> for brix-wait/brix-wait.01-poll-orders; do not execute or resume data enrichment until reconciliation completes.` Persist and reread once. Do not route this through the generic failed-step transition.

## Mutation boundaries

- Do not change `plan` while executing.
- Do not create plan/state/log/context sidecars.
- Do not delete or modify legacy inputs.
- Do not prompt again for each destructive step after stage consent.
- Do not continue after failure or fingerprint mismatch.
- Keep `context` and the Markdown body concise; machine-readable detail belongs in frontmatter.

## Example

Input: `/build-demo execute /work/acme`

Resolve `/work/acme/.solution_context/project-state.md`, verify revision/fingerprint, display and gate the current stage, and checkpoint each step in that same file.
