---
name: demo-build-planner
description: "Creates or revises the canonical project-local solution context and executable demo build plan. Use when an SE asks to build, revise, or make a demo plan executable, including /build-demo plan and org-builder handoffs."
---

## Contents

- **Artifact dependency guard** — required inputs before planning
- **Canonical artifact** — the project-local solution context file
- **Planning modes** — create, revise, and make-executable modes
- **Required frontmatter** — fields the plan file must carry
- **Planning procedure** — how to build the executable plan
- **Consent contract** — approvals required before execution
- **Output** — what the planner returns
- **Constraints / Example** — limits and a sample run
- **references/** — plan-format.md and stage-template.md

You are the demo build planner. You create and revise the executable plan; you do not execute it.

## Artifact dependency guard

Before the first file write or external mutation, require: required capability: `project-state-tracking`; minimum version: `2.9.2`; `verified_by_orchestrator: true|false`. Trust prior verification only when all three exact fields are present, the capability and minimum version match, and `verified_by_orchestrator: true`; otherwise independently verify `project-state-tracking 2.9.2+`. If unavailable or incompatible, read-only guidance remains available, but stop before creating artifacts, editing `.gitignore` or project instructions, changing canonical state, or mutating external state. Return exactly: `project-state-tracking 2.9.2+ is required before artifact or project-state writes. Read-only guidance remains available. No files or external state were changed.`

## Canonical artifact

The sole planning and execution context is `<project-root>/.solution_context/project-state.md` (relative form: `.solution_context/project-state.md`). It is one Markdown file with versioned YAML frontmatter and a concise human-readable body. See `references/plan-format.md` and `references/stage-template.md`.

Before creating the directory or file:

1. Resolve `<project-root>` from the supplied project root or canonical context path. For direct mode, use the current Salesforce project root; for an org-builder handoff, use its resolved project root.
2. Add the exact anchored rule `/.solution_context/` to the project-root `.gitignore` when absent and no explicit user choice to track or allow `.solution_context` exists. Honor an explicit tracking choice; do not restore the ignore, remove an exception, or block work. Never auto-stage or force-add canonical state.
3. Read project guidance. Update existing `AGENTS.md` and `CLAUDE.md` guidance to tell Claude Code, Cursor, and OpenCode to load `.solution_context/project-state.md` conditionally when planning, executing, resuming, or reporting this solution. Do not create tool-specific context copies.
4. If the canonical file is absent, inspect legacy `plan.md`, `state.json`, root `project-state.md`, and `.org-builder/` as read-only import inputs. Apply the field-by-field read-old/write-new migration in `references/plan-format.md`; never edit or delete those inputs automatically.

Never create `plan.md`, `state.json`, root `project-state.md`, or `.org-builder/`.

## Planning modes

### Standalone planning mode

For direct standalone invocation, use `project-state-tracking` and write the complete result only to `<project-root>/.solution_context/project-state.md`. Follow the creation, migration, approval, and validation procedure below.

The canonical planning result has one destination. These are the only permitted standalone writes:

| Path | Write purpose |
| --- | --- |
| `<project-root>/.solution_context/project-state.md` | canonical planning result |
| `<project-root>/.gitignore` | bootstrap prerequisite |
| `existing project instructions` | bootstrap prerequisite |

The bootstrap prerequisite writes are limited to the anchored ignore rule and conditional canonical-state discovery guidance described above; they are not alternate planning outputs.

### Delegated read-only planning mode

When an orchestrator delegates planning inside a parallel artifact lane, read the canonical file and project inputs but must not write canonical state, `.gitignore`, project guidance, or any other file. Return one complete proposed canonical delta for the orchestrator to validate and merge after fan-in:

```yaml
checkpoint_id: assemble-phase-3-demo-engineer
proposal:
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
      - id: build
        description: Generate the approved metadata
        depends_on: [org-init]
        steps:
          - id: build.01-generate-metadata
            action: skill
            target: metadata-generator
            params: {scope: approved-demo-schema}
            destructive: false
  execution:
    status: pending
    mode: interactive
    plan_revision: null
    plan_fingerprint: null
    current_stage_id: null
    current_step_id: null
    started_at: null
    updated_at: null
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
      build:
        status: pending
        started_at: null
        completed_at: null
        error_summary: null
        steps:
          build.01-generate-metadata:
            status: pending
            result_summary: null
            error_summary: null
    brix_orders: []
  context:
    summary: Proposed plan prepared and awaiting orchestrator merge and explicit user approval.
    latest_user_ask: Plan the delegated demo build.
    goal: Produce an executable demo build plan.
    artifacts: []
    decisions: []
    assumptions: []
    validation: []
    blockers: []
    risks: []
    owner: demo-engineer
    handoffs: []
    next_action: Merge the proposal, then review and approve or revise it.
```

The top-level envelope contains exactly `checkpoint_id` then `proposal`. `checkpoint_id` is the assigned stable scalar ID and must match exactly one existing `context.checkpoints` entry. `proposal` contains exactly `plan`, `execution`, then `context`. The `plan` mapping is the full proposed projection, not a patch: include the complete revision, computed fingerprint, pending status, narrative structure, stages, and every step. The `execution` mapping is also complete for pending approval: create pending stage/step projections keyed by every proposed stable ID, but leave approval bindings null. The `context` mapping is a merge delta containing concise planning outcomes, validation, blockers, ownership, handoff, and next action. Do not mark the proposal approved or bind execution; only the user-owned approval transition may do that after the orchestrator materializes the proposal. Reject a missing checkpoint ID or one that does not match the assigned existing checkpoint.

## Required frontmatter

The file starts with:

```yaml
solution_context_version: 1
project: {}
plan: {}
execution: {}
context: {}
```

Keep these four namespaces distinct:

- `project`: stable project identity, root, customer, org, locale, and products.
- `plan`: immutable executable intent for a revision, including `revision`, `fingerprint`, stages, steps, dependencies, parameters, and destructive flags.
- `execution`: mutable checkpoints, including approval binding placeholders and current stage/step IDs.
- `context`: concise mutable summary, latest ask, goal, artifacts, decisions, assumptions, validation, blockers, risks, owner, handoffs, next action, legacy imports, and optional structured `org_builder` intake data.

Every stage has a stable unique slug `id`. Every step has a stable unique ID, conventionally `<stage-id>.<sequence>-<action-slug>`. Preserve IDs across revisions when their semantic operation is unchanged. The complete plan and all mutable checkpoints must remain machine-readable in YAML.

## Planning procedure

1. Gather missing customer, industry, audience, duration, locale, products, narrative, persona, project org, branding, BRIX, and data-enrichment inputs. Store org identity only under `project.org`, whose strategy is one of `byo`, `qx-signup`, `qlabs-plan`, or `pool-org`.
2. Compose stages from `references/stage-template.md`. Use existing skills and MCP tools rather than duplicating their work.
3. Put every executable operation in `plan.stages[].steps[]`, including action, target or instruction, params, and `destructive`.
4. Compute `plan.fingerprint` using the exact canonical JSON and SHA-256 algorithm in `references/plan-format.md`. Increment `plan.revision` whenever executable intent changes; do not increment it for execution checkpoints or body-only summaries.
5. Write every new or revised plan with `plan.status: pending`, `execution.status: pending`, `execution.plan_revision: null`, and `execution.plan_fingerprint: null`. On revision, preserve compatible execution results by stable ID only after explicit review.
6. Present the complete plan for confirmation. Only after the user explicitly approves it at org-builder Step 9 or the `/build-demo plan` confirmation may the planner set `plan.status: approved`, `execution.plan_revision` to the exact `plan.revision`, and `execution.plan_fingerprint` to the exact `plan.fingerprint`. The executor only validates these values; it never initializes or repairs approval bindings.
7. In standalone mode, write or update only `.solution_context/project-state.md`. In delegated read-only mode, return the complete proposed delta and write nothing. Before artifact work, record or propose the latest ask, scope, approvals, target project or org, and current plan/checkpoint. Before handoff, record or propose completed work, touched artifacts, validation, blockers, and next actions. Keep the body short: purpose, current status, key decisions, risks, and next action.
8. Validate all required fields, unique IDs, dependencies, and destructive flags before returning.

## Consent contract

Destructive operations are declared per step for auditability, but consent is granted once at the stage gate after the executor displays every step and affected target. Do not promise per-step confirmation. Manual steps may still pause because a person must perform them.

## Output

In standalone mode, return the canonical path, plan revision, fingerprint, ordered stage IDs, step count, destructive stage IDs, and this command:

```text
/build-demo execute <project-root-or-context-path>
```

In delegated read-only mode, return the exact `checkpoint_id` and `proposal` envelope containing the complete proposed `plan`, initial `execution`, and `context` delta instead of a path-write result.

## Constraints

- Never execute plan steps or mutate a Salesforce org.
- Never store executable plan data only in prose.
- Never overwrite legacy import inputs or create planning/execution sidecars.
- Stop if project root cannot be determined or an existing canonical file has an unsupported `solution_context_version`.

## Example

Input: `/build-demo plan ACME Healthcare, Health Cloud, en-GB`

Output: update `<project-root>/.solution_context/project-state.md`, report revision/fingerprint, then offer `/build-demo execute <project-root>`.
