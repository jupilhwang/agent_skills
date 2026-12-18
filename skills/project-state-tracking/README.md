# project-state-tracking

Concise workspace project state capture for active demo, PoC, and solution-planning work.

## Quick Start

```
/project-state-tracking
```

Ask questions like:

- "Update the project state."
- "What is the current state of this demo build?"
- "Create a resumable status file."
- "Summarize decisions and next actions from this session."

## What This Skill Does

1. Resolves the project root and uses `.solution_context/project-state.md` as the sole writable context file.
2. Adds anchored `/.solution_context/` ignore coverage before creating state.
3. Maintains the versioned project/plan/execution/context schema, including machine-readable artifact and engagement-phase `context.checkpoints`, used by the companion subagents contract.
4. Imports legacy state, plan, JSON, and `.org-builder` sidecars read-only; canonical values win conflicts.
5. Keeps tracked agent instructions aware of the context file, which is ignored by default unless explicitly tracked.
6. Captures durable plans, approvals, checkpoints, execution status, validation, blockers, and next actions.
7. Compacts superseded canonical entries before handoff while retaining durable history through local `docs/reports/` pointers and excluding temporary `.superpowers/sdd/` evidence.
8. Enforces the active-or-next-resumable stage/step pointer pair and reconciles it with the next action.
9. Defines the validate-first atomic blocked-dependency transition and exact reconciliation action.
10. Normalizes artifact paths and rejects absolute, URI-like, or root-escaping paths before state writes and delegated merges.
11. Rejects unregistered worker deltas with zero canonical mutation and limits wrong-owner or wrong-kind rejection to a status-only block on the known checkpoint.
12. Avoids secrets, transcript dumps, deletion, dual writes, and accidental staging.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 2.9.3 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Description now triggers on resume and status wording. Moved delegation, pointer-invariant, blocked-transition and legacy-mapping rules into `references/delegation-and-state-rules.md`; the schema, statuses and fingerprint algorithm stay in SKILL.md. The plan-approval wording now names `/build-demo plan` as a Claude Code example only. |
| 2.9.2   | 2026-09-04 | Adds the required stage-level `error_summary` field to the canonical execution schema. |
| 2.9.1   | 2026-09-04 | Requires global confined normalized artifact ownership validation before fan-out and derives phase preconditions from persisted fixed checkpoint IDs. |
| 2.9.0   | 2026-09-04 | Makes engagement phases aggregate-only with empty artifact lists, exclusive artifact-checkpoint path ownership, derived phase completion, and distinct checkpoints for orchestrator-created outputs. |
| 2.8.0   | 2026-09-04 | Defines owning-repository `docs/reports/` durability, immutable snapshots, supersession, local-only canonical artifact pointers, and temporary `.superpowers/sdd/` evidence. |
| 2.7.2   | 2026-09-04 | Defines exact registration rejection semantics: absent or duplicate checkpoint means zero canonical mutation; a known wrong-owner or wrong-kind checkpoint receives only a status-only block. |
| 2.7.1   | 2026-09-04 | Validates and normalizes existing canonical artifacts before merge lookup, deduplicates identical aliases, and blocks conflicting or invalid existing paths without rewriting artifacts. |
| 2.6.1   | 2026-09-03 | Clarified the atomic blocked-dependency transition, exact dependency error and next-action shapes, and no-mutation invalid-state rule. |
| 2.6.0   | 2026-09-03 | Defined the active-or-next-resumable pointer pair for pending, active, paused, stopped, completed-stage, failed, blocked, skipped, and completed transitions. |
| 2.5.0   | 2026-09-03 | Added current-truth compaction before handoff: one active floor and release, latest validation per logical check, resolved-blocker cleanup, and durable history through artifact pointers. |
| 2.4.0   | 2026-09-03 | Added lifecycle scope advancement plus the exact additive delegated-specialist delta, deterministic normalization, ownership checks, and persist-reread merge semantics. |
| 2.3.0   | 2026-09-02 | Added `skipped` to artifact checkpoint status and defined deterministic engagement-phase records consumed by coordinated lifecycle orchestration. |
| 2.2.0   | 2026-09-02 | Added the exact machine-readable `context.checkpoints` schema for stable artifact checkpoint identity, intended paths, approvals, timestamps, and concise outcomes. |
| 2.1.0   | 2026-09-01 | Added complete artifact checkpoints and made `project-state.md` the sole file permitted beneath `.solution_context/`, with artifact contents kept outside and temporary findings summarized canonically. |
| 2.0.3   | 2026-09-01 | Defined pending-to-approved ownership, exact execution bindings, canonical org strategies, optional structured org-builder context, execution transitions, and the full fingerprint projection. |
| 2.0.2   | 2026-09-01 | Matched the companion planner's project namespace exactly, including nested org identity, while retaining the current goal and latest ask in context. |
| 2.0.1   | 2026-08-27 | Aligned the canonical schema exactly with the planner/executor contract and restricted project-root resolution to explicit or current-project indicators. |
| 2.0.0   | 2026-08-27 | Breaking migration to one project-local `<project-root>/.solution_context/project-state.md` file with versioned project/plan/execution/context namespaces, executable-plan approval and fingerprint fields, stable IDs, anchored ignore and agent-instruction setup, and read-only legacy import. |
| 1.0.3   | 2026-05-21 | Added root `project-state.md` detection so state files in the workspace launch directory are read and carried forward into `PROJECTS/{project}/project-state.md`. |
| 1.0.2   | 2026-05-21 | Changed the canonical state location to workspace `PROJECTS/{project}/project-state.md`; added cross-skill recording rules for artifact-producing skills that create or change files, code, XML, metadata, org config, demo data, generated content, deployments, commits, or pushes. |
| 1.0.1   | 2026-05-20 | Added approval capture and resumable handoff guidance so agents can continue approved workflows without repeatedly re-confirming each task. |
| 1.0.0   | 2026-05-15 | Initial import adapted from the Soma project-state-tracking skill; added demo-skills metadata, safety guidance, and examples. |
