# Project State: Delegation, Pointer Invariants and Legacy Mapping

Normative detail for `project-state-tracking`. Read the section you need.

## Contents

- Delegated specialist deltas
- Active-or-next-resumable pointer invariant
- Atomic blocked-dependency transition
- Legacy field mapping

## Delegated specialist deltas

In a parallel artifact lane, the orchestrator precreates specialist
checkpoints and remains the sole canonical-state writer. A non-planner worker
returns an additive envelope containing exactly `checkpoint_id`, `checkpoint_update`, `context_additions`, and `proposed_next_action`, in that
exact top-level and nested field order with no extras. `checkpoint_update`
contains only `status`, `updated_at`, and `outcome`; `context_additions`
contains only `artifacts`, `decisions`, `assumptions`, `validation`, `blockers`,
`risks`, and `handoffs`. Worker status is terminal: `completed`, `failed`, or `blocked`. Pending and in-progress transitions belong to the orchestrator.

Merge in deterministic delegation order and reread canonical state immediately before each merge. Require `checkpoint_id` to match exactly one existing
precreated checkpoint of `kind: artifact` whose `owner` exactly matches the delegated worker, and persist and reread after each accepted merge. A checkpoint
update may change only `status`, `updated_at`, and `outcome`; preserve immutable
`id`, `kind`, `owner`, `intended_artifacts`, and `approvals`. If no checkpoint
exists for the returned ID, or the ID is duplicated, reject the unregistered
delta with zero canonical-state mutation: do not add a blocker, validation
record, artifact, context addition, proposed action, or synthetic checkpoint.
Report the validation failure outside canonical state for phase reconciliation.
If exactly one checkpoint exists but its owner or kind is wrong, reject the
complete delta and persist only that known checkpoint's status-only `blocked`
update; do not merge any context addition or proposed action. A worker-declared
failed result marks it failed. A malformed or conflicting delta marks it
blocked. Persist and reread that terminal result, then continue or stop under
phase reconciliation. A rejected later delta does not roll back prior successful merges.

For every accepted merge and every status-only rejection on a known checkpoint,
persist and reread after each merge operation. An unregistered rejection is not
a merge operation and performs no persistence because canonical state is
unchanged.

Make each merge atomic. Fully validate and canonicalize the entire delta into
isolated candidate additions before mutating canonical state, including all
artifacts, scalar lists, validation records, and the proposed action. Apply and
persist the candidate only after every check succeeds. On malformed or
conflicting input, discard the complete candidate so none of its artifacts,
context additions, or proposed action enter state. Starting from the unmodified
canonical reread, persist only the known checkpoint's blocked status, or the
applicable valid worker-declared failed status. Never persist an intermediate
partially merged state.

Before fan-out, reread the complete canonical checkpoint collection, normalize
and validate every `kind: artifact` checkpoint `intended_artifacts` path, and
require globally unique normalized ownership. Ignore engagement-phase empty
lists. An absolute,
URI-like, or root-escaping path makes the complete delta invalid: discard every
candidate addition and proposed action, preserve prior successful merges, and
persist only the corresponding known checkpoint as blocked under the existing
rejection semantics.

Pre-fanout validation occurs after required checkpoints are durable and before
any worker dispatch or artifact write. A duplicate path, normalized alias
collision, invalid path, or root escape stops for reconciliation with no
fan-out and no artifact write. Fan-in repeats path confinement and global
artifact-checkpoint ownership validation as defense in depth.

On every canonical reread, validate and normalize all existing `context.artifacts`
into isolated candidate state before artifact lookup. Keep
the original list order. When two existing entries normalize to the same path
and are structurally identical after path normalization, deduplicate them while
preserving the first position. If normalized aliases conflict, or any existing
path is invalid, stop for reconciliation before processing the worker delta.
Discard the candidate normalization, keep existing artifacts untouched, and
persist only a status-only block for the known checkpoint under the existing
rejection semantics. For a valid removable-dot alias, use its normalized path
in the accepted candidate; an incoming artifact with that normalized path is
then the same idempotent or same-owner update lookup, not a second artifact.

Treat every context list as additions, never snapshots or replacements. For
decisions, assumptions, blockers, risks, and handoffs, accept scalars only;
trim outer whitespace and collapse internal whitespace, compare case-sensitive
normalized values, append in deterministic order, and ignore exact normalized
duplicates. Validation entries contain exactly `check`, `result`, and
`evidence`; append exact records and ignore exact structural duplicates, with
no partial-field dedupe.

Key artifacts by project-relative `path`. Ownership checks consider only `kind: artifact` checkpoints, and require each normalized path to occur in
exactly one artifact checkpoint. Insert a new path or update the same
path only when the same checkpoint owns it. The artifact checkpoint's
`intended_artifacts` is the machine-readable ownership association even though
the artifact schema has no owner field. Reject paths outside that list and
paths claimed by another artifact checkpoint. Engagement-phase checkpoints never own or reference artifact paths and do not participate in ownership or
conflict checks. An exact identical artifact duplicate is idempotent.

`proposed_next_action` is advisory and must not write global `context.next_action` directly. Only after all deltas are durably merged, the
orchestrator synthesizes one global next action from accepted proposals and
phase reconciliation, persists it, and rereads canonical state. Demo Engineer planning is excluded from this general envelope and retains its special
`checkpoint_id` and `proposal` envelope; Demo Engineer non-planning artifacts
use the general envelope.

Define `context.checkpoints` as a list whose entries contain exactly these
fields in this order: `id`, `kind`, `status`, `owner`, `intended_artifacts`,
`approvals`, `updated_at`, `outcome`. IDs are stable and unique. For artifact
checkpoints, status is `pending`, `in_progress`, `completed`, `failed`, `blocked`, or `skipped`.
`intended_artifacts` is a list of normalized project-relative paths confined to
`project.root` under the same artifact-path rule;
`approvals` is a list; `updated_at` is RFC3339; and `outcome` is null until a
result exists, then a concise scalar. Use `skipped` only for deliberately
excluded work and set a concise scalar outcome explaining the exclusion.
`intended_artifacts` identifies genuine project deliverables and must not point beneath `.solution_context/`; an empty list is valid when a checkpoint produces
only a canonical state merge.

For `/assemble-team`, engagement phases use `kind: engagement-phase`,
`owner: assemble-team`, and exactly six stable IDs: `assemble-phase-0` through `assemble-phase-5`. Fresh initialization creates all six in phase order. The
stage matrix is: `pre-sale` phases 0-1; `design-build` phases 0, 2, 3, and 4;
`post-sale` phase 5; and `full` phases 0-5. In-scope phases start pending and
excluded phases start skipped with a concise scalar reason. Resume first
validates the complete unique set, kinds, and statuses, then preserve status, outcome, and `updated_at`. A selected phase may be reset only with explicit
explicit user approval; reset that phase and its relevant specialist checkpoints, leave
all others unchanged, and record the reset as a decision.

Treat lifecycle scope advancement as distinct from ordinary resume and an
approved rerun. On an existing engagement, an explicit stage flag may change
only newly included phases currently `skipped` using `skipped -> pending`;
preserve all other phase states and all specialist checkpoints. Derive previous
scope from non-skipped phase IDs, augmented by the latest valid scope decision,
and derive new scope as its union with the selected stage matrix. Do not add a
second scope field. Record exactly one scalar decision:
`scope-advance|previous=<ascending-comma-ids>|new=<ascending-comma-ids>|flag=<stage>|activated=<ascending-comma-ids>|at=<RFC3339>`.
For durability, persist and reread every changed phase record and then the decision before any
work. When an omitted stage defaults to `full` and would activate skipped
phases, preview the exact IDs and require explicit confirmation; decline changes
nothing. With no newly included skipped phase, use ordinary resume. Rerunning a
completed, failed, blocked, in-progress, or pending phase remains the separate
approved rerun path. These records are aggregate status only and always use `intended_artifacts: []`; reject a nonempty engagement-phase `intended_artifacts` list. Derive phase completion only after rereading canonical
checkpoints. Build the required roster from fixed phase checkpoint IDs plus IDs
selected by persisted `conditional-specialist` decisions. Represent every
serialized precondition as a persisted fixed `kind: artifact` checkpoint; do
not use an in-memory tuple or add a checkpoint field. The selected POC gate is
`assemble-phase-0-proof-of-concept`, whose status is required for Phases 2 and
3. Store a concise aggregate outcome only and never copy artifact paths or
specialist outcomes into the phase record. Before creating any non-specialist
phase output, such as an orchestrator-created engagement brief, create a
distinct `kind: artifact` checkpoint with its owner and normalized path.

## Active-or-next-resumable pointer invariant

Treat `execution.current_stage_id` and `execution.current_step_id` as one pair:
they are always both null or both non-null. Never-started pending execution and
terminal completed execution use a null pair. Once execution starts, an
`in_progress` pair identifies the active operation or the exact first eligible
next stage and its first pending non-skipped step. Pause or stop after start
retains `in_progress` and that exact pair. Stage completion with work remaining
advances the pair to the first eligible next stage and its first pending
non-skipped step. Failure points to the exact failed operation.

For an active target whose step status is `in_progress`, the parent stage must
also be `in_progress`. For a next-resumable target whose step remains `pending`,
the parent stage may be `pending` or `in_progress`. A failed pointer requires
the parent stage and step to be `failed`; `context.next_action` must identify
both IDs using the exact template `Retry or reconcile <stage>/<step>.` Exact
matching prevents one ID from satisfying the other through substring overlap.

Every non-null stage and step ID resolves to the approved plan, and the step
belongs to the named stage. Skipped steps are never targets. Reconcile
`context.next_action` so it names or otherwise unambiguously agrees with the
pair. For top-level `blocked`, keep a non-null pair as the diagnostic blocked
operation and reconcile `context.next_action` to the unblock or reconciliation
action; the pointed operation is not executable until unblocked.

## Atomic blocked-dependency transition

Validate the complete candidate transition before mutation. Resolve the
dependent stage in the approved plan, preserve plan order, and select its exact
first pending non-skipped step. Derive unsatisfied dependency IDs from the
stage's `plan.depends_on` list and current `execution.stages` statuses: only
`completed` satisfies a dependency; `pending`, `in_progress`, `failed`,
`blocked`, and `skipped` are unsatisfied. Preserve unsatisfied IDs in declared
`plan.depends_on` order. Set `execution.stages.<stage-id>.error_summary` to the
exact scalar template `Unsatisfied dependencies: <ids>.` In one atomic transition set `execution.status: blocked`, set
the dependent stage status to `blocked`, keep the selected step `pending`, set
the diagnostic pointer pair to that stage and step, and set
`context.next_action` using exactly:

`Reconcile or unblock dependencies <ids> for <stage>/<step>; do not execute or resume until reconciliation completes.`

After the complete atomic write, persist and reread once. If the stage or step
does not resolve, or there is no pending non-skipped diagnostic step, report the
deterministic invalid state and do not mutate canonical state.

## Legacy field mapping

| Legacy input | Canonical destination |
| --- | --- |
| project/customer/title/root | `project.id`, `project.customer`, `project.root`, Markdown title |
| industry/audience/duration/locale/products/persona | matching `project.*` fields |
| org username/alias/strategy | `project.org.username`, `project.org.alias`, `project.org.strategy`, mapping strategy to `byo`, `qx-signup`, `qlabs-plan`, or `pool-org` |
| QLABS identifiers and org-builder selections | matching fields under optional `context.org_builder` |
| goal/latest ask/scope | matching `context.*` fields or concise Markdown detail |
| plan frontmatter/body/workstreams | `plan`, preserving executable order and stable IDs |
| approved/revision/fingerprint | `plan.status`, `plan.revision`, `plan.fingerprint` |
| `state.json` stage/step status | matching `execution.stages.<stage-id>.steps.<step-id>` checkpoints |
| current stage/step | `execution.current_stage_id`, `execution.current_step_id` |
| BRIX order records | `execution.brix_orders` |
| decisions, risks, and handoffs | matching `context.*` fields |
| completed work/files/validation | execution result summaries and concise Markdown notes |
| blockers/next actions | execution status plus `context.next_action` |

Canonical values are never overwritten by imported values. Import only missing
fields; note material conflicts in the Markdown handoff section.
