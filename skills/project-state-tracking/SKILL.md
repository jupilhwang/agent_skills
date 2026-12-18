---
name: project-state-tracking
description: "Creates, updates, imports, reads, and resumes the project-local .solution_context/project-state.md file so demo, PoC, solution-planning, or org-builder work stays resumable across Claude, Codex, Cursor, OpenCode, and compatible agents. Use when a Salesforce SE wants to save or restore project state, e.g. \"pick up where we left off\". Not for source-control status alone or broad project management outside the current project."
license: MIT
compatibility: >
  File-based: reads and writes .solution_context/project-state.md in the project root. Needs no CLI or MCP server. Works in any Agent Skills client.
metadata:
  demo-skills-version: "2.9.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# project-state-tracking: Unified Solution Context

Maintain one structured context file per project, ignored by default unless the
user explicitly chooses to track it:

## Contents

- When to use this skill / Instructions — triggers and the create/update/import/read/resume procedure
- Canonical schema — fields of project-state.md, with details in references
- Fingerprint algorithm — detecting stale or changed context
- Legacy field mapping — mapping older state fields
- Cross-skill contract — how other skills read and write the file
- Gotchas / Examples — pitfalls and sample flows
- Files: `README.md`, `references/delegation-and-state-rules.md` (delegation and state rules)

```text
<project-root>/.solution_context/project-state.md
```

`project-state.md` is the only file allowed beneath `.solution_context/`. It is
the only state, plan, approval, checkpoint, or execution-context file written by
this workflow. Artifact contents remain outside `.solution_context/` in their
normal project paths. Always summarize temporary operational findings in the
canonical file rather than writing sidecars.

## When to use this skill

Use it to capture status, decisions, approvals, executable plans, blockers, next
actions, org-builder context, and handoffs, or to resume that work later. Other
artifact-producing skills invoke this workflow rather than maintaining their own
state sidecars.

## Instructions

1. Resolve the project root only from an explicit project directory supplied by
   the user or a current-directory marker that identifies the current directory
   itself as the project: `sfdx-project.json`, `cumulusci.yml`, or an existing
   `.solution_context/project-state.md` whose `project.root` equals the current
   directory. A Git repository, `AGENTS.md`, or `CLAUDE.md` in an enclosing
   workspace is not a project-root indicator. Do not walk upward to the nearest
   Git repository. If no explicit or current project root is established, ask
   for it and defer every write, including `.gitignore` and state creation.
2. After the project root is established and before creating state, add the exact anchored line `/.solution_context/` to
   `<project-root>/.gitignore` if absent. Preserve all existing content and do
   not add duplicate or unanchored variants. If the end user has explicitly chosen to track or allow `.solution_context`, do not re-add the ignore,
   remove their exception, or block activity. Continue after a concise warning
   that canonical context may contain project, customer, or org details, and
   record that explicit decision in `.solution_context/project-state.md` when the canonical file is writable.
3. The context is ignored by default unless explicitly tracked. Make it
   discoverable through tracked project instructions:
   - In `AGENTS.md`, add a conditional instruction to read
     `.solution_context/project-state.md` when it exists.
   - In `CLAUDE.md`, preserve `@./AGENTS.md` when used and add the same
     conditional read when it is not already inherited.
   - Add equivalent conditional guidance only when project-local Cursor rules
     or OpenCode instructions already exist. Do not create tool-specific files
     merely to advertise state.
4. Read the canonical file first when it exists. It wins every conflict.
5. Treat old root/workspace `project-state.md`, `plan.md`, `state.json`, and
   `.org-builder` files as read-only migration inputs. Also inspect directly
   associated legacy `PROJECTS/{project}/` files when resolving an old workspace.
   Never delete or modify them automatically.
6. Import useful non-conflicting values using the field mapping below. Record
   imported paths in `context.legacy_imports`. After import, write only
   `<project-root>/.solution_context/project-state.md`.
7. Before artifact work, record the latest ask, scope, approvals, target project
   or org, and current plan/checkpoint. Before handoff, record completed work,
   touched artifacts, validation, blockers, and next actions.
8. Compact canonical state before every handoff. Canonical state contains
   current truth, not append-only audit history. Replace superseded decisions
   and keep exactly one current dependency floor, one current release claim,
   and the latest result for each logical check. Remove resolved blockers and
   stale handoffs. Preserve useful implementation history through concise
   artifact pointers and outcomes; do not copy report detail into canonical
   state or add a separate history field. Durable reports live in
   `docs/reports/` in their owning repository. Canonical `context.artifacts`
   must not reference `.superpowers/sdd/`, which is temporary ignored execution
   evidence. sibling repository reports may be named in scalar decisions or
   handoffs but must not be stored in `context.artifacts`; only local durable
   report pointers belong there.

## Canonical schema

Use YAML frontmatter followed by concise Markdown detail:

```markdown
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
    strategy: qx-signup
plan:
  revision: 3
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
  updated_at: 2026-09-01T12:01:00Z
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
    recommended_brix: []
    selected_brix: []
  latest_user_ask: Add and validate the service workflow.
  goal: Demonstrate assisted case resolution.
  artifacts: []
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
  validation: []
  blockers: []
  risks: []
  owner: null
  handoffs: []
  next_action: Review and approve or revise the plan.
  legacy_imports: []
---

# Project State

Add concise human-readable rationale, evidence, and handoff notes here.
```

Treat `project` and `plan` as immutable during execution. The canonical
strategy vocabulary is `byo | qx-signup | qlabs-plan | pool-org`, stored in
`project.org.strategy`. The
`context.org_builder` field is an optional structured object for QLABS plan
identity and org-builder recommended/selected org, BRIX, dataset, theme, and
other selection data; it never replaces `project.org`. Stage IDs are unique
stable slugs and step IDs remain stable across compatible revisions. The
executor mutates only `execution`, `context`, and the concise Markdown body.
Increment `plan.revision` only when executable intent changes. The planner first
writes `plan.status: pending`, `execution.status: pending`,
`execution.plan_revision: null`, and `execution.plan_fingerprint: null`. Only
after the user explicitly approves at org-builder Step 9 or the equivalent
plan-approval confirmation in the client (in Claude Code, `/build-demo plan`) does the planner write `plan.status: approved` and bind both
execution fields to the exact plan values; the executor never initializes or repairs
these bindings and only validates them before initial execution or resume.

Define each `context.artifacts` entry as `{path, kind, status, outcome}`. Before
accepting or storing any artifact path, normalize `.` segments and separators,
then require a non-empty project-relative path confined to `project.root`.
Reject Unix absolute paths, Windows drive or UNC paths, URI schemes such as
`file:` or `http:`, and any path whose normalized `..` segments escape the
project root. Ordinary nested relative paths are valid. Apply the same rule to
every `context.checkpoints[].intended_artifacts` entry. Define each
`context.validation` entry as a concise
record of check, result, and evidence. Keep blockers distinct from risks:
blockers prevent progress now, while risks may affect future progress or
outcomes.

### Detail in references

Read `references/delegation-and-state-rules.md` before handling a delegated specialist envelope, advancing or validating `execution.current_stage_id` and `execution.current_step_id`, or moving a step to blocked. Its rules are normative.

Top-level execution statuses are `pending`, `in_progress`, `completed`,
`failed`, or `blocked`. Normal transitions are `pending -> in_progress ->
completed`; an operation failure produces `failed`; approval or dependency
reconciliation produces `blocked`; retry or approved reconciliation moves
`failed` or `blocked` to `in_progress`. `completed` is terminal for the bound
plan.

## Fingerprint algorithm

Build exactly this projection, omitting non-applicable step keys:

```json
{"narrative_structure":"...","stages":[{"id":"...","description":"...","depends_on":[],"steps":[{"id":"...","action":"...","target":"...","instruction":"...","params":{},"destructive":false}]}]}
```

Include exactly `narrative_structure`; stage `id`, `description`, `depends_on`,
and ordered `steps`; and step `id`, `action`, applicable `target` plus `params`
or `instruction`, and `destructive`. Include required empty arrays and objects.
Do not normalise strings. Serialize as canonical JSON with recursively sorted object keys
and compact separators, preserve array order exactly, encode as
UTF-8, compute SHA-256, and prefix the lowercase hexadecimal digest with
`sha256:`. Exclude revision, status, fingerprint, project, execution, context,
timestamps, summaries, and Markdown body text.

## Legacy field mapping

Read the "Legacy field mapping" section of `references/delegation-and-state-rules.md` before importing legacy state files.

## Cross-skill contract

Any skill that creates or changes files, code, XML, Salesforce metadata, org
configuration, demo data, generated content, deployments, commits, or pushes
must use this workflow. Legacy `project-state.md`, `plan.md`, `state.json`, and
`.org-builder` files are import-only and must never receive future writes.

## Gotchas

- Do not record secrets, credentials, private personal data, or unnecessary
  customer-confidential data.
- Never auto-stage or force-add `.solution_context`, whether ignored or
  explicitly tracked. A user may stage tracked canonical state themselves.
- Do not confuse the project root with the parent workspace.
- Do not dual-write during migration. Legacy files stay read-only.
- Do not delete historical inputs automatically.
- Do not retain superseded floors, releases, validation runs, resolved blockers,
  or stale handoffs during compaction. Keep local durable reports in
  `docs/reports/` and point to them from `context.artifacts` when useful.
  Historical reports are immutable snapshots; supersede them with a newer
  report and current pointer rather than rewriting old versions.

## Examples

- "Update the project state before we stop."
- "Resume the approved org-builder plan."
- "Import this project's old plan and state into unified solution context."
