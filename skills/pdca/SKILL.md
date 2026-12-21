---
name: pdca
description: "Run an agent-led PDCA (Plan-Do-Check-Act) cycle from an authorized goal through planning, task dispatch, verification, iteration, and close-out. Use for non-trivial coding work, independent CHECK, recovery from context drift, or PDCA reporting. In plan-only mode, produce the plan and wait for execution authorization."
---

# PDCA Framework for AI-Assisted Code Generation

A disciplined approach to AI-assisted code generation that employs agile practices organized in the Plan-Do-Check-Act cycle. This framework occurs within individual code generation sessions as a nested loop, with full cycles taking 1-3 hours.

## Contents

- Core Philosophy and Working Agreements — why the framework exists and the commitments to the agent
- PDCA Cycle Overview — PLAN, DO, CHECK, ACT, STANDARDIZE, RETROSPECTION with typical durations
- Task Orchestration — task-scoped Git worktrees for work delegated from the active PDCA session
- When to Use Each Phase — phase selection guidance
- Context Drift Recovery — getting a session back on track
- MCP Tools Integration — tools to use in the cycle
- Report Generation — Simple mode (default) and Detailed mode (on request) templates
- Report Usage Patterns and Report Storage — how coordinators trigger and store reports

## Core Philosophy

This framework addresses the sustainability crisis in AI code generation where research shows:
- 10x increase in duplicated code blocks (GitClear 2024)
- 7.2% decrease in delivery stability per 25% AI adoption increase (Google DORA 2024)
- 19% slower development with AI tools vs. without (METR research)

The user supplies the goal and scope. The main agent owns the work from planning through verified delivery and close-out.

## Working Agreements

**Core principles:**
- Use Red–Green–Refactor for code when a practical behavior test exists. Use outcome checks for documentation and configuration.
- Respect existing architecture: work within established patterns
- Correct process violations and keep work within the authorized scope.
- Establish the method, scope, and observable acceptance criteria before coding.

## PDCA Cycle Overview

> **AUTO-FLOW**: `PLAN → DO → CHECK → ACT → SCRIBE`. When implementation is authorized, the main agent starts DO after PLAN, advances each phase, and returns from `ITERATE` to DO or `RE-PLAN` to PLAN without routine approval. Run RETROSPECTION at close-out after `STANDARDIZE` or `ESCALATE`.

Pause for the user's decision when the request is plan-only, required authorization is missing, or a material scope or outcome decision remains unresolved. Resolve conflicts with current code, tests, or docs within the user's stated intent when the expected outcome is clear. Use safe, reversible choices for routine uncertainties. Continue independent authorized work while a decision is pending. Commit, merge, push, tag, and version bump only when the user asks. Never push or merge to `main` on your own.

### 1. PLAN: Analyze & Plan (7-15 min)
- **Prior attempts**: Run openkb recall `before_task` and search the task signature. Avoid strategies recorded as `[FAILED]` unless the plan states what changed. Before dispatching workers, recall `before_delegate` and put the relevant lines in each brief.
- **Analysis**: Examine codebase, define achievable objectives, explore approaches
- **Planning**: Create detailed execution plan with numbered steps and checkpoints
- Create design document at `docs/plans/YYMMDDHHmm-<feature-name>.md` for complex features

### 2. DO: Code Generation (30 min - 2.5 hrs)
- **TDD Implementation**: Red-green-refactor with checklist-based guidance
- **Coordinate execution**: The main agent runs ready tasks, follows worker progress, and corrects recoverable failures within scope.

### 3. CHECK: Challenge and Verify
- **Intent and scope**: Derive acceptance criteria from the user's request and constraints. Compare PLAN and delivery to both. Require a criterion or concrete prerequisite for each material change. Flag unnecessary code, tests, docs, configuration, or process.
- **Counterexamples**: Check the normal user path and relevant edge, failure, and regression cases. Ask whether the check would still pass with missing, partial, or wrong delivery. Require exact counts for numerical goals and observable criteria for other goals. Separate wiring from outcome coverage. State the limits of sampling.
- **Independent review**: For every material change, give the read-only `pdca-checker` (fresh context, pinned to a different model from the builder) only the request, PLAN, and baseline, without the builder's completion report. The main agent audits its evidence and decides status. If skipped or unavailable, record why, check directly, and disclose the lack of independence.
- **Evidence**: Record the command or source, the path exercised, the expected and actual result, and relevant gaps. Preserve failing tests and distinguish outcome evidence from wiring checks.
- **Status**: Use `FAIL` for demonstrated material defects, unmet requirements, or unnecessary changes with meaningful cost or risk. Use `CHECK PARTIAL n/N` for missing or inconclusive evidence, or `CHECK PARTIAL` if coverage has no denominator. Use `CHECK ok` only with valid evidence for every required outcome, scope constraint, and relevant regression, and no open material finding.

### 4. ACT: Decision & Direction (2-5 min)
- **Decision Gate**: Analyze CHECK results and decide next path. ACT does NOT implement fixes.
- **STANDARDIZE**: CHECK proves the goal is met → run section 5
- **ITERATE**: CHECK PARTIAL or FAIL, bounded defect within scope → run openkb recall `on_failure`, prepare fix directives, and route to DO. Record changes in the evidence and avoid repeating an approach that has stalled.
- **RE-PLAN**: CHECK PARTIAL or FAIL reveals a design flaw or new dependency → revise PLAN, state the change, and continue within the authorized goal. Obtain user input when the change requires a material expansion of scope or other authorization.
- **ESCALATE**: if user input or authorization is needed, or no safe in-scope alternative remains, report the blocker, evidence, attempts, and decision needed. Keep independent work moving.
- **Scribe and handover**: Record each ACT decision and next action. On a session or task handover, save a checkpoint in `docs/handover.md` or OpenKB. Use `pdca-act` for the choice of medium and the resume checks.

### 5. STANDARDIZE: Close Out (2-5 min)
- **Follow-ups**: Review relevant CI and record follow-ups only when needed
- **Commit**: Conventional Commit on a feature branch, only when the user asks. Never force-push `main`, never `--no-verify`, never merge to `main` on your own.
- **Docs Update**: Update `docs/tasks.md` / `docs/changelog.md` only when they exist or the task calls for it. No version bump or tag unless the user asks.
- **Cleanup**: Remove merged branches and worktrees only with user authorization

### 6. RETROSPECTION: Learn & Record
- **Close-out**: Run the retrospective in `pdca-act` once when STANDARDIZE or ESCALATE closes the attempt. Record the goal versus the outcome, what helped or blocked progress, and a specific improvement when supported by evidence.
- **Lessons**: Promote reusable lessons to an existing `docs/lessons.md` or the configured knowledge store under its memory rules.
- **Reasoning trace**: Record one openkb `reasoning-trace` for the attempt, success or failure (`task_signature`, `strategy`, `success`, optional `tools`, `cost_ms`, `notes`). Check each memory write reply: on `Merged`, use the surviving label; on `possible duplicate`, resolve with `review`, then delete, `supersede`, or `dismiss`. Supersede a decision this task replaced.
- **Memory verification**: Run `openkb doctor` (or the configured memory engine's equivalent) and resolve due verification blocks with `openkb memory update --label <label> --outcome "<result>"`. Record any new checkable prediction or follow-up with `prediction`, `verify_by`, and an unset or `pending` `outcome`.
- **PDCA Report**: Keep the report inline unless the user or project requires a file.

## Task Orchestration

During PLAN, choose which tasks the active session can complete directly and which can run in separate sessions. When delegation is authorized and the host offers it, use native subagents or the installed `claude -p` or `codex exec` for requested cross-client work. If dispatch is unavailable, carry out the remaining authorized work in the main session and record any effect on independent verification. Record progress in the project's `docs/tasks.md`. The active session coordinates this loop and leaves a handover when it cannot remain active.

1. **PLAN — Assign work.** Keep the original `baseline_revision` and define each delegated task's ID, owner, prerequisites, allowed paths, deliverable, and acceptance checks. Group independent tasks for parallel execution. When tasks need the same files or one needs another's changes, order them and identify the Git ref or checkout that supplies the dependency. Give workers the relevant plan and constraints.
2. **DO — Run ready tasks in their checkouts.** Give each distinct delegated code task its own Git worktree. Reuse a worktree already assigned to the task by the host or a prior session. Otherwise use native isolation or `using-git-worktrees`. Verify and record the worktree, base revision, and session handle when available. Dispatch ready independent tasks, collect results as workers finish, and start successors when the prerequisite's acceptance checks pass and its changes are present in the dependent checkout. Use a verified Git ref when one exists. For uncommitted changes, check that a reviewed patch applies cleanly and explicitly listed new files do not overwrite existing files in the isolated checkout. Apply them, verify the result, and rerun the prerequisite checks before handing it off. If transfer fails, keep the dependency blocked and resolve it through DO or RE-PLAN while continuing other ready work. Review or retry a task in its existing worktree once the prior writer has stopped.
3. **CHECK — Verify task and combined outcomes.** Collect each worker's checkout, diff or commit, validation commands and results, and blockers. Treat a worker's completion report as input to CHECK. Pass the original request, PLAN, baseline, and the exact candidate state, but not the workers' completion reports, to the read-only `pdca-checker`. Validate the combined candidate against the original baseline and the user's normal workflow. Successful checks in separate worktrees do not establish combined behavior. If the combined state is unavailable, report the relevant criteria as unverified.
4. **ACT — Route findings.** Apply the existing decision gate. `ITERATE` sends a scoped fix and its check back to the task's existing worktree. `RE-PLAN` updates task dependencies and working refs before dispatch. Continue the loop until CHECK proves the original goal or a genuine blocker prevents more progress. Use the Scribe, handover, and resume steps in `pdca-act`. Apply the existing authorization rules for commits, merges, pushes, and worktree cleanup.

**Example:** Dispatch tasks A and B together when their changes are independent. Hold task C until A passes its acceptance checks and C's checkout contains A's verified changes. While B runs, collect A's evidence and start C when ready. If the combined CHECK exposes a defect in B, send the scoped fix to B's existing worktree and rerun CHECK on the combined candidate. Close out only after the goal is verified.

## When to Use Each Phase

**Start with PLAN when:**
- Beginning a new feature or significant change
- Scope is unclear or could expand
- Multiple approaches are possible

**Use DO iteratively:**
- After completing plan
- For each step in the implementation plan
- When context drift occurs, restart with updated plan

**CHECK after:**
- Completing all planned steps
- Before committing code
- When uncertain if work is complete

**ACT after every CHECK:**
- Analyze CHECK results and decide the next path
- STANDARDIZE if CHECK proves the goal → close out (section 5)
- ITERATE if fixable within scope → prepare directives and route to DO
- RE-PLAN if scope/design issue found → revise PLAN and route to DO
- ESCALATE when no safe approach remains or further progress needs the user's input or authorization

**RETROSPECTION at end of cycle:**
- After successful completion
- After encountering significant challenges
- To record learnings, error patterns, and generate PDCA report

## Context Drift Recovery

If agent makes sprawling edits, breaks TDD, or ignores working agreements:
1. Stop the thread immediately
2. Describe what you observe
3. Repost the relevant phase prompts
4. Direct agent to proceed with renewed focus

## MCP Tools Integration

Each PDCA phase benefits from specific MCP tools:

| Phase | MCP Tools | Purpose |
|-------|-----------|---------|
| Plan | Focused search and the project's configured knowledge store | Problem decomposition, find existing patterns |
| Do | `context7`, `Bash`, `Read`, `Write`, `Edit` | Implementation with API docs, code editing |
| Check | `pdca-checker` agent, `code-review` skill, `Bash` | Independent verification, test execution, code review |
| Act | `docs/tasks.md`, `docs/handover.md` or OpenKB | Analyze CHECK results, record the next phase, hand over when needed |
| Standardize | `Bash` (git, on user request), `Edit` | Follow-ups, commit on a feature branch, cleanup |
| Retrospection | Project close-out record and configured knowledge store | Record outcome, causes, and reusable lessons; verify due memory items |

---

# Report Generation

Generate structured completion reports for PDCA cycles with two operational modes.

## Report Modes

### 1. Simple Mode (Default)

**When to use:**

- Every task completion (automatic)
- Quick status updates
- Daily standups

**Output format:**

```markdown
## Completion Report: [Feature Name]

### Summary
[2-3 sentence overview of what was done]

### Changed Files
- `path/to/file1.ts` — [brief description]
- `path/to/file2.tsx` — [brief description]

### Test Results
- ✅ Unit tests: 15/15 passed
- ✅ Integration tests: 8/8 passed
- ⚠️ Coverage: 82% (target: 80%)

### Status
✅ COMPLETE | ⚠️ PARTIAL | ❌ BLOCKED

### Next Actions
- [ ] [if any follow-up needed]
```

**Generation time:** < 30 seconds

---

### 2. Detailed Mode (On Request)

**When to use:**

- User explicitly requests "detailed report" or "PDCA report"
- End of sprint/milestone
- Significant features requiring documentation
- Retrospective meetings

**Output format:**

```markdown
## PDCA Cycle Report: [Feature Name]

### 1. PLAN Phase

#### Initial Objectives
[Original goals from planning phase]

#### Final Scope
[What was actually delivered - note any scope changes]

#### Scope Delta Analysis
| Planned | Delivered | Reason for Change |
|---------|-----------|-------------------|
| ...     | ...       | ...               |

---

### 2. DO Phase

#### Implementation Timeline
- Started: [timestamp]
- Completed: [timestamp]
- Duration: [X hours/minutes]

#### Key Decisions Made
1. **[Decision topic]**
   - Context: [why this came up]
   - Chosen approach: [what was decided]
   - Rationale: [why this choice]

#### Technical Challenges
| Challenge | Impact | Resolution |
|-----------|--------|------------|
| ...       | H/M/L  | ...        |

#### Code Changes
- Total files modified: X
- Lines added: +XXX
- Lines removed: -XXX
- Net change: ±XXX

**Modified components:**
- `component/path` — [purpose of changes]

---

### 3. CHECK Phase

#### Quality Gates Status

**Testing:**
- Unit test coverage: XX%
- Integration tests: X/X passed
- E2E tests: X/X passed

**Security:**
- Dependency vulnerabilities: [None | X Critical, Y High]
- SAST findings: [None | X issues]
- Auth/authorization: [Verified | N/A]

**Performance:**
- Build time: [+/- % change]
- Bundle size: [+/- KB change]
- Load time: [measured metric]

**Design Compliance:**
- Design match rate: XX%
- Gap items: [list if any]

#### Issues Found & Fixed
1. **[Issue description]**
   - Detected by: [pdca-checker | code-review | manual]
   - Severity: Critical/High/Medium/Low
   - Resolution: [how it was fixed]

---

### 4. ACT Phase — Decision & Direction

#### Decision
- Path: STANDARDIZE / ITERATE / RE-PLAN / ESCALATE
- Rationale: [why this path was chosen]
- Iteration: N (checkpoint at every 3rd)

#### Fix Directives (if ITERATE)
| Issue from CHECK | Directive for next DO | Priority |
|------------------|----------------------|----------|
| ...              | ...                  | H/M/L    |

#### Iterations
- ACT decisions made: X total
- Final decision: STANDARDIZE / ESCALATED

---

### 5. STANDARDIZE Phase

#### Follow-ups
- [Follow-up items filed, CI status]

#### Git Commit (only if the user asked)
- Branch: `feat/...`
- Commit hash: `abc1234`
- Message: `feat: [description] Closes #XX`

#### Docs Updated
- [ ] `docs/tasks.md` — plan + progress updated (if the project keeps one)

---

### 6. RETROSPECTION Phase

#### Process Retrospective

**What Went Well:**
- [Specific practice that worked]
- [Tool/method that accelerated work]

**What Could Improve:**
- [Specific friction point]
- [Process gap identified]

#### Lessons Learned
1. **[Technical lesson]**
   - Context: [when this became clear]
   - Takeaway: [what to remember]
   - Apply to: [which future scenarios]

#### Error Patterns Recorded
- `ErrorPattern_YYMMDDHHmm_<desc>` — [brief description] (if any corrections occurred)

#### Memory Updated
- Journal: `memory(action="log")` removed — use `remem memory set --label "EventLog_..." --content "..." --tags '["event-log"]'` instead
- Lessons: `docs/lessons.md` updated
- PDCA report: [inline or authorized file path]

---

### 7. Metrics Summary

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| Test coverage | XX% | 80% | ✅/⚠️/❌ |
| Build time | Xs | <60s | ✅/⚠️/❌ |
| Security issues | X | 0 | ✅/⚠️/❌ |
| Design compliance | XX% | 90% | ✅/⚠️/❌ |

---

### 8. Artifacts

**Documentation Updated:**
- [ ] README.md
- [ ] API docs
- [ ] Architecture diagram
- [ ] CHANGELOG.md

**Deliverables:**
- Merged PR: #XXX (only if the user asked for a merge)
- Deployed to: [environment]
- Tagged version: vX.Y.Z (only if the user asked for a tag)

---

### 9. Completion Status

- **Developer:** [name]
- **Verification:** [independent pdca-checker evidence | direct verification by the main agent, disclosed]
- **Recorded:** [timestamp]
- **CHECK status:** `CHECK ok` | `CHECK PARTIAL [n/N]` | `FAIL`
- **ACT decision:** `STANDARDIZE` | `ESCALATE`
```

**Generation time:** 2-5 minutes

---

## Report Usage Patterns

### For the Main Agent

```markdown
# After task completion (automatic)
"Task complete. Generating report..."
→ Use Simple Mode
→ Present to user

# When user requests "/report"
"Generating detailed PDCA report..."
→ Use Detailed Mode
→ Analyze conversation history for PDCA phases
→ Extract decisions, challenges, metrics
→ Generate comprehensive retrospective
```

## Report Storage

**Simple reports:**

- Display inline (no file)

**Detailed reports (RETROSPECTION artifacts):**

- Display inline by default. Save or link a report only when the user or project requires it.

## Report Quality Checklist

Before delivering report, verify:

- [ ] All sections populated (no "[TODO]" placeholders)
- [ ] Metrics are actual measurements, not guesses
- [ ] Links to PRs/commits are valid
- [ ] Timestamps are accurate
- [ ] Action items are specific and actionable
- [ ] Lessons learned are concrete, not generic

## Integration Notes

This skill defines the PDCA framework and report structure. The main agent runs the phase flow and the ACT decision itself. The `pdca-checker` agent verifies independently during CHECK when available. The global CLAUDE.md / AGENTS.md rules take precedence over this skill.

**Advantage:** Clear phase boundaries — CHECK verifies with evidence, STANDARDIZE closes out, RETROSPECTION owns learning capture and the final PDCA report.
