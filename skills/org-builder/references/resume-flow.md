# Resume Flow

Every org-builder run converges on project-root resolution, the canonical
solution-context preflight, and one resume gate.

## Startup orientation

For a bare invocation with no QLABS ID, scenario, resolved project root, or
canonical state, ask whether this is a new solution, a QLABS plan, or an existing
project. On resume, fuzzy-match the named customer against immediate `PROJECTS/`
subdirectories. One match is convenient, but it is not consent: inspect it, show
the existing-directory evidence, and obtain explicit reuse confirmation before
adopting it, invoking `project-state-tracking`, or writing. Multiple matches
require a choice followed by the same inspection and confirmation.

## Canonical preflight

1. Resolve the project root only from an explicit project path or a marker in the
   current directory. Do not adopt an enclosing workspace Git repository. If no
   project root exists yet, keep preflight read-only and defer state writes until
   scaffolding establishes the root.
2. Read `<project-root>/.solution_context/project-state.md` when present.
3. Require `solution_context_version: 1`.
4. Recover customer and org identity from `project` and
   optional structured `context.org_builder`; recover the plan from `plan`; recover progress
   from `execution`.
5. Validate the active-or-next-resumable pointer pair before rendering resume:
   both IDs are null for never-started pending or terminal completed execution;
   otherwise both are non-null, resolve to the approved plan and correct parent,
   never target a skipped step, and agree with `context.next_action`. Treat a
   blocked pair as diagnostic only until reconciliation unblocks it.
6. Verify `plan.fingerprint` before resume. If executable content no longer
   matches it, stop for revision and approval rather than executing stale work.
7. Let `project-state-tracking` import legacy files as read-only migration
   inputs. Org-builder itself writes only canonical state.

## Project root resolution

Preserve the existing project-selection and scaffolding behavior:

1. If cwd contains `sfdx-project.json`, show the existing-directory evidence and
   ask before adopting it.
2. Otherwise resolve `PROJECTS/<project>/` from the explicit project, QLABS
   customer, discovery customer, or org username fallback.
3. If the directory exists, show its absolute path, project markers, most recent
   modification time, and a short top-level listing. Ask `reuse / rename /
   archive / abort`; never silently adopt it.
4. If it does not exist, scaffold it with the existing template policy:
   - Explicit Education, EDU, Higher Education, K12, or K-12 uses
     `SFDC-Assets-emu/sf-gps-edu-agentic-engineering`, with xDO fallback.
   - Other projects use `sfdc-qbranch-emu/xDO-Template`, with the bundled
     `<workspace>/TEMPLATES/xDO-Template.zip` fallback.
   - Move wrapper contents to the root, update both `project.name` and
     `project.package.name`, and verify `sfdx-project.json` plus `cumulusci.yml`.
   - For every new scaffold, do not use
             `sf project generate`; the managed solution template is required.
5. Preserve existing auth, alias, QX, Detective, and brix gates.
6. Run `project-state-tracking` before the first project write. When absent, add
   `/.solution_context/` to the project `.gitignore` unless the user explicitly
   chose to track or allow the directory. Never restore an ignore rule or remove
   an allow exception after that choice, and never auto-stage or force-add the
   directory. Create the canonical file and conditionally wire tracked
   `AGENTS.md`, `CLAUDE.md`, Cursor, and OpenCode instructions to read it.

## Resume gate

When canonical `plan.stages` exists:

1. Validate `plan.revision` and `plan.fingerprint`, then branch on canonical status.
2. If `plan.status == pending`, render the complete saved plan and return to org-builder Step 9 for explicit approval. Do not invoke `demo-build-executor`; only an approved plan with exact execution bindings may proceed to execution.
3. If `plan.status == approved`, render the summary from the plan and `execution` stable IDs.
4. Ask `Continue where you left off, or start fresh? [continue/fresh]`.
5. On `continue`, require a compatible `demo-build-executor` contract and pass
   `<project-root>/.solution_context/project-state.md` plus `plan.fingerprint`.
6. On `fresh`, first ask the user to confirm superseding the current approved
   plan, then return to Step 1 discovery. Reuse prior discovery only when
   canonical context has a complete reusable discovery payload and the user
   explicitly elects reuse. Never jump directly to Step 5. The compatible
   `demo-build-planner` writes `plan.status: pending`; compact canonical state to
   current truth, record one concise supersession decision and outcome, and use a
   local durable report pointer when historical detail matters. Render Step 9,
   obtain separate explicit approval, bind execution to the exact revision and
   fingerprint, and only then invoke the executor.
7. For any other plan status, surface it and stop for planner-led reconciliation.

Require `project-state-tracking 2.9.2+`, `demo-build-planner`, and
`demo-build-executor`. Always validate the required strategy capabilities from
SKILL.md Step 0c. Ignore strategy version metadata for eligibility: missing
capability rejects a newer release, while all capabilities accept an arbitrary
version. Planner and executor compatibility includes `solution_context_version:
1`, stable executable checkpoints and fingerprints, lane ownership, additive
deltas, roster selection, pointer integrity, scope advancement, path
confinement, and ownership separation. They must never write legacy sidecars.

## Legacy import

For migration only, `project-state-tracking` may read old root/workspace
`project-state.md`, `plan.md`, `state.json`, `.org-builder` files, and old
`PROJECTS/{project}/` state. These are read-only migration inputs. Canonical
values win, source paths are recorded in `context.legacy_imports`, no file is
deleted automatically, and all future writes go to
`.solution_context/project-state.md`.

## Cross-session example

```text
[Day 1]
SE: org builder for ACME Education
Skill: scaffolds PROJECTS/acme-education and writes the approved plan to
       PROJECTS/acme-education/.solution_context/project-state.md

[Day 2]
SE: continue ACME
Skill: reads .solution_context/project-state.md
       validates plan.fingerprint and execution IDs
       renders the summary
       Continue where you left off, or start fresh? [continue/fresh]
SE: continue
Skill: invokes demo-build-executor with the canonical path and fingerprint
```

## Username-first BYO UX

Ask for the Salesforce username first; accept an alias and resolve it through the
existing org-list flow. Warn on generic aliases. If it is not authenticated,
offer the established browser-login, reconnection, or new-org choices. The agent
starts browser login and the SE completes only the browser interaction. Attempt
reconnection runs plain QX connect only after a confirmed project contains both
`sfdx-project.json` and `cumulusci.yml`, then silently escalates to skeleton-user
if required, starts the browser fallback if both QX attempts fail, and verifies
with `sf org display`. The
canonical `project.org.username`, `project.org.alias`, and
`project.org.strategy` values retain the safe identifier and strategy for later
resume; optional structured `context.org_builder` retains QLABS and selection
details.
