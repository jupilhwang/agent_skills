---
name: pdca-act
description: "Use when CHECK phase completes and the main agent must decide the next PDCA path — standardize, iterate, re-plan, or escalate based on CHECK results."
---

# PDCA ACT Phase — Decision Gate

## Contents

- Overview — ACT is the decision gate after CHECK, not implementation
- When to Use — after the CHECK phase returns results
- Decision Matrix — CHECK result to STANDARDIZE / ITERATE / RE-PLAN / ESCALATE
- Decision Process — steps for deciding the next path
- Scribe and Handover — checkpoints, session transfer, and resume
- Retrospective — lessons at close-out
- Documentation Template — ACT decision record format
- Anti-Patterns (VIOLATIONS) — what ACT must never do
- Decision Flow — flow summary

## Overview

ACT is the **decision gate** after CHECK — NOT implementation. The main agent analyzes CHECK output and routes to the correct next phase.

**One principle: "ACT decides, DO implements."**

**STANDARDIZE means "goal proven, close out."** It never authorizes a commit, merge, or push on its own. Those happen only when the user asks.

The global CLAUDE.md / AGENTS.md rules take precedence over this skill.

## When to Use

- After CHECK returns results (including independent checker evidence when available)
- The main agent runs ACT itself. Do not delegate the decision.

## Decision Matrix

| CHECK Result | ACT Decision | Next Phase | User Input |
|---|---|---|---|
| `CHECK ok`: all required outcomes, scope constraints, and relevant regressions have valid evidence, with no open material finding | **STANDARDIZE** | Close out (below) | No |
| `PARTIAL` or `FAIL`, bounded defect or evidence gap within scope, including excess work that can be removed | **ITERATE** | DO (with fix directives) | No |
| `PARTIAL` or `FAIL`, design flaw, new dependency, or scope conflict | **RE-PLAN** | PLAN, then DO | Continue within scope. Ask when a material change needs user authorization. |
| No safe path remains, or further progress requires user input or authorization | **ESCALATE** | Record the blocker and continue independent work | When a user decision can unblock progress |

> **Iteration policy:** Use the evidence to stop repeating an approach that has stalled. Three unchanged results are a signal to reassess. If a different safe approach can satisfy the goal, RE-PLAN and continue. Otherwise record the blocker, what was tried, and any decision required. Continue independent work while the blocked task waits.

## STANDARDIZE Close-Out

1. Review relevant CI and record follow-ups only when needed.
2. Finalize the Scribe checkpoint and run the retrospective below.
3. Check memory verification: run `openkb doctor` and resolve due items with `openkb memory update --label <label> --outcome "<result>"`. Record the attempt's `reasoning-trace` and clear any `possible duplicate` this task created (openkb skill: Write outcomes).
4. Conventional Commit on a feature branch, only when the user asks. Never force-push `main`, never `--no-verify`, never merge to `main` on your own.
5. Clean up branches and worktrees only with user authorization.

## Decision Process

1. Receive CHECK results with per-item evidence
2. Audit the evidence against the user request and constraints. Check exact counts or observable criteria. Treat missing proof as PARTIAL and demonstrated material problems as FAIL. A passing test suite cannot override a scope finding.
3. If not `CHECK ok`: classify — within scope vs scope/design issue
4. If CHECK is incomplete or failed, run openkb recall `on_failure`, compare the current evidence with prior attempts and recorded `[FAILED]` traces, and identify an approach that could change the result.
5. Select path from matrix
6. Write the Scribe checkpoint before routing to the next phase.
7. Dispatch to next phase

## Scribe and Handover

After each ACT decision, record the latest CHECK evidence, decision and reason, blockers, and next action in the current `docs/tasks.md` entry. If the project has no task plan, include the checkpoint in the session output. On `ITERATE` or `RE-PLAN`, leave this checkpoint and continue the cycle. If work passes to another session or owner, or pauses with work pending, also leave a handover. For a pause before ACT, record the actual phase and latest available evidence.

A handover records the project and task ID, current phase and owner, worktree path and branch, original `baseline_revision`, current `HEAD` and uncommitted changes, completed work and CHECK evidence, blockers, and the next action. Link to `docs/tasks.md` and supporting evidence where available. Use one handover medium:

- Respect the user's or project's choice. Use an existing `docs/handover.md` for file-based handovers. Otherwise, use OpenKB when both sessions share it, or create `docs/handover.md` in the project when a portable file is needed or OpenKB is unavailable.
- In OpenKB, run `openkb memory handoff --label <project-and-task-label> --content <summary>` and give the receiver the label. In `docs/handover.md`, place the newest entry first. Keep credentials and secret values out of the note in either medium.
- If the selected medium cannot be written, report the gap and preserve the handover in the available medium or session reply.

On resume, read the handover from the selected medium and read the task plan. For OpenKB, start with `openkb memory recall --trigger session_start --project <project>` and open the supplied or matching label with `openkb get <label>`. Verify the worktree, current revision, uncommitted changes, and any live worker against current state before dispatching or resuming. If a prerequisite or the recorded checkout cannot be verified, record the mismatch and resolve it before starting dependent work.

## Retrospective

At `STANDARDIZE` or when an `ESCALATE` ends the current attempt, record a short retrospective once. Compare goal to actual outcome, identify what helped and what caused material rework or blocked progress, and record one actionable improvement when the evidence supports one. Keep the retrospective with the close-out record. Promote a reusable lesson to an existing `docs/lessons.md` or a configured knowledge store when applicable. If the retrospective produces a checkable prediction or follow-up, store it with `prediction`, `verify_by`, and an unset or `pending` `outcome`. Store the attempt as a `reasoning-trace` too, including failed strategies, so later `before_task` recall can skip them. A pause with unfinished work needs a handover. Do the retrospective when the attempt actually closes.

## Documentation Template

For each ACT decision:

```markdown
## ACT Decision — [YYMMDDHHmm] — Iteration N
- CHECK Result: ok / PARTIAL [n/N] / FAIL
- Decision: STANDARDIZE / ITERATE / RE-PLAN / ESCALATE
- Rationale: [why this path]
- Failures: [list from CHECK, or "none"]
- Progress vs prior iteration: [resolved / persisting / regressed]
- Next phase: CLOSE-OUT / DO / PLAN / USER
- Fix directives (if ITERATE): [specific items for next DO]
```

## Anti-Patterns (VIOLATIONS)

- ACT implementing fixes itself = **VIOLATION** (fixing is DO's job)
- ACT choosing STANDARDIZE with unverified evidence or an open material finding = **VIOLATION**
- ACT iterating without comparing failures to prior iterations = **VIOLATION**
- ACT committing, merging, or pushing without a user request = **VIOLATION**
- Requiring routine approval before ITERATE or an authorized RE-PLAN = **VIOLATION**
- ACT re-planning for simple bug fixes within scope = **VIOLATION** (should ITERATE)
- Deleting, skipping, or `xfail`-ing a failing test to reach STANDARDIZE = **VIOLATION**

## Decision Flow

```dot
digraph act_decision {
    "CHECK results received" [shape=doublecircle];
    "CHECK ok?" [shape=diamond];
    "Fixable within scope?" [shape=diamond];
    "Safe path within scope?" [shape=diamond];
    "STANDARDIZE" [shape=box, style=filled, fillcolor=lightgreen];
    "ITERATE → DO" [shape=box, style=filled, fillcolor=lightyellow];
    "RE-PLAN → PLAN → DO" [shape=box, style=filled, fillcolor=peachpuff];
    "ESCALATE" [shape=octagon, style=filled, fillcolor=lightcoral];

    "CHECK results received" -> "CHECK ok?";
    "CHECK ok?" -> "STANDARDIZE" [label="yes"];
    "CHECK ok?" -> "Safe path within scope?" [label="no"];
    "Safe path within scope?" -> "ESCALATE" [label="no"];
    "Safe path within scope?" -> "Fixable within scope?" [label="yes"];
    "Fixable within scope?" -> "ITERATE → DO" [label="yes"];
    "Fixable within scope?" -> "RE-PLAN → PLAN → DO" [label="no"];
}
```
