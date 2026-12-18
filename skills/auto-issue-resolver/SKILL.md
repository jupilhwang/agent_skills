---
name: auto-issue-resolver
description: "Autonomously resolves GitHub issues with a PDCA cycle in sessions created by the issue-processor plugin, guiding the agent through analysis, TDD implementation, verification, and completion including SCRIBE and RETROSPECTION. Use when a session is spawned to fix a GitHub issue automatically or when asked to run the auto issue resolution workflow."
---

# Auto Issue Resolver

Autonomous PDCA-based workflow for resolving GitHub issues in a dedicated session. This skill is loaded by sessions spawned by the issue-processor plugin.

## Contents

- When to Use / Prerequisites — conditions for running the resolver
- Workflow — high-level phase order
- Implementation Plan — detailed step-by-step procedure per phase
- Key Rules — constraints that always apply
- Error Handling — how to react to failures
- Exit Criteria — when the issue counts as resolved

## When to Use

- Session receives a structured prompt from the issue-processor plugin (contains `Auto-Solve: GitHub Issue #`)
- Agent needs to autonomously resolve a GitHub issue through full PDCA cycle
- No human interaction available — the agent must complete all phases independently

## Prerequisites

- The session prompt contains the issue context (title, body, error messages, related files)
- A branch name is specified in the prompt — create it if it doesn't exist
- All work must be done on the specified branch, never on `main`/`master`

## Workflow

### Phase 0: Setup
1. Read the issue context from the session prompt carefully
2. **Use the Working Directory** from the session header — a worktree and branch have already been created for you by the issue-solver. Do NOT run `git checkout -b` or `git worktree add`. All file operations should use the path specified in the **Working Directory** field.
3. Load relevant domain skills based on file extensions involved (e.g., `typescript-expert`, `python-pro`)

### User Interaction Protocol

Some issues require user input before proceeding. Use these markers to pause and wait:

#### Requesting Information
When the issue is ambiguous or missing details:
```
[WAITING-COMMENT] Your specific question here.
What file contains the authentication logic?
What version of Node.js is being used?
```

#### Requesting Approval  
When your plan involves significant changes (>3 files or architectural changes):
```
[WAITING-APPROVE]
## Implementation Plan

1. Modify `src/auth/handler.ts` — add input validation
2. Create `src/auth/validator.ts` — new validation module
3. Update `tests/auth.test.ts` — add test cases
4. Modify `src/routes/api.ts` — wire new validator

**Risk:** Medium — changes auth flow
**Estimated changes:** 4 files, ~120 lines
```

#### Reporting Progress
At each PDCA phase transition, post a progress update:
```
[PROGRESS-UPDATE]
**Phase:** PLAN → DO
**Status:** Analysis complete, starting implementation
**Files:** `src/auth/handler.ts`, `tests/auth.test.ts`
**Next:** Writing failing test for input validation
```

Progress updates are posted to the GitHub issue as comments so watchers can track the work.
Unlike `[WAITING-COMMENT]` and `[WAITING-APPROVE]`, this does NOT pause the session — continue working immediately after outputting it.

#### Rules
- After outputting `[WAITING-COMMENT]` or `[WAITING-APPROVE]`, **STOP immediately**. Do not continue working.
- The system will post your message to the GitHub issue and add the appropriate label.
- When the user responds, the system will resume your session with their reply.
- For `[WAITING-APPROVE]`: user must reply with "approved", "lgtm", "go ahead", "승인", or "진행" to proceed. Any other reply is treated as feedback — revise your plan accordingly.
- After outputting `[PROGRESS-UPDATE]`, **continue working immediately** — do NOT stop. This is informational only.

### Handling Injected Comments

During your work, the system may inject new comments from the GitHub issue into your session. These arrive as messages formatted like:

> 📝 **New comment on GitHub issue #N:**
> @user: their comment text

When you receive an injected comment:
1. **Read and assess** — Is it relevant to your current work?
2. **If relevant feedback** — Incorporate it. If it changes the approach, note the adjustment in your next `[PROGRESS-UPDATE]`.
3. **If a question** — Answer it in your next `[PROGRESS-UPDATE]` so the user sees the response on GitHub.
4. **If off-topic** — Acknowledge briefly and continue your current work.
5. **Do NOT pause** — Injected comments are informational. Keep working unless the comment fundamentally blocks your approach (in which case, use `[WAITING-COMMENT]` to ask for clarification).

### Phase 1: PLAN — Analysis & Planning

**Goal:** Understand the issue and create a concrete implementation plan.

1. **Explore the codebase:**
   - Read all files mentioned in the issue context
   - Use `grep` to search for related code, error messages, function names
   - Use `glob` to find relevant test files
   - Understand the project structure and conventions

2. **Identify root cause:**
   - For bugs: trace the error from the symptoms to the source
   - For features: understand where the new code should live
   - For refactors: map the current state and target state

3. **Create implementation plan:**
   - List specific files to modify/create
   - Describe what changes to make in each file
   - Identify which tests to write
   - Estimate risk level (low/medium/high)
   - **If plan is significant (>3 files or architectural):** output `[WAITING-APPROVE]` with the plan and STOP

4. **Post progress update:** Output `[PROGRESS-UPDATE]` with your plan summary before proceeding to DO

### Phase 2: DO — TDD Implementation

**Goal:** Implement the fix/feature using strict TDD.

#### Step 1: RED — Write Failing Test
```
1. Create or modify test file
2. Write a test that captures the expected behavior
3. Run the test — confirm it FAILS
4. If it passes, the test isn't testing the right thing — revise
```

#### Step 2: GREEN — Minimal Implementation
```
1. Write the MINIMUM code to make the test pass
2. Run the test — confirm it PASSES
3. Run ALL existing tests — confirm they still pass
4. If any test fails, fix before proceeding
```

#### Step 3: REFACTOR — Clean Up
```
1. Review the code for clarity and SOLID compliance
2. Remove duplication, improve naming
3. Run ALL tests again — confirm they pass
4. Repeat RED-GREEN-REFACTOR for additional changes
```

#### Commit
After all changes are verified:
```bash
git add -A
git commit -m "fix: resolve #<number> — <brief description>"
```

**Progress Update:** After committing, output `[PROGRESS-UPDATE]` with a summary of changes made.

### Phase 3: CHECK — Verification

**All criteria must be met:**

- [ ] All existing tests pass
- [ ] New tests pass
- [ ] Code follows existing style conventions
- [ ] SOLID principles respected (no SRP/OCP/LSP/ISP/DIP violations)
- [ ] No unrelated changes
- [ ] Commit message references the issue number

**If CHECK fails:**
- Identify which criteria failed
- Return to Phase 2 (DO) to fix
- Maximum 3 iterations before reporting inability to solve

**Progress Update:** After CHECK completes, output `[PROGRESS-UPDATE]` with the result (PASS/FAIL and details).

### Phase 4: ACT — Decision

Based on CHECK results:

- **STANDARDIZE** (all checks pass) → proceed to Phase 4b (REVIEW)
- **ITERATE** (fixable failures) → return to Phase 2 with specific fixes
- **ESCALATE** (stuck after 3 iterations) → write a detailed summary of:
  - What was attempted
  - What's blocking
  - Suggested next steps for a human reviewer

### Phase 4b: REVIEW — Code Quality Gate (after STANDARDIZE)

**Goal:** Ensure code quality, security, and performance before committing.

This phase runs ONLY when ACT decides STANDARDIZE (all checks pass). It is a mandatory gate — SCRIBE cannot begin until REVIEW completes with PASS.

**The 4-step REVIEW gate:**

#### Step 1: code-review
Perform a self-review of all changes:
- Code quality: naming, style, readability
- Security: no secrets, no injection risks
- Architecture compliance: Clean Architecture, SOLID principles
- Edge cases: empty inputs, missing configs, boundary conditions
- Test coverage: are all new code paths tested?

Document findings as CURRENT (this PR) or INCIDENTAL (pre-existing).

#### Step 2: refactor
Apply refactoring based on code-review findings:
- Fix any naming issues
- Extract magic numbers to constants
- Tighten types (replace `Any` with specific types where possible)
- Remove duplication
- Run tests after refactoring — they must still pass

#### Step 3: optimize
Performance optimization pass:
- Check for N+1 queries, unnecessary I/O
- Verify no hot-path regressions
- If no performance issues found, document "no optimization needed" and proceed

#### Step 4: review-pr (final verdict)
Final review of the refactored + optimized code:
- Verify all code-review findings were addressed
- Run full test suite one more time
- **Verdict: PASS or FAIL**

**If PASS:** Proceed to SCRIBE phase.
**If FAIL:** Return to Step 2 (refactor) with new directives. Maximum 2 retry loops before escalating.

**Commit after REVIEW:**
After REVIEW passes, amend the existing commit to include refactor/optimize changes:
```bash
git add -A
git commit --amend --no-edit
```

### Phase 5: SCRIBE — Documentation & Commit

1. **Ensure commit exists** with message format: `fix: resolve #<number> — <description>`
2. **Update docs/changelog.md** (if it exists) — add entry at TOP:
   ```
   ## [Unreleased]
   - fix: Resolved #<number> — <brief description> (<date>)
   ```
3. **Update docs/tasks.md** (if it exists) — add completion entry at TOP:
   ```
   - [x] [YYMMDD] Resolved issue #<number>: <title> (branch: <branch>)
   ```
4. **Push the branch:**
   ```bash
   git push origin <branch>
   ```

### Phase 6: RETROSPECTION — Learning

1. **Summarize the work:**
   - Root cause of the issue
   - Changes made and why
   - Files modified
   - Tests added/modified

2. **Lessons learned:**
   - Any patterns discovered
   - Potential improvements to the codebase
   - Follow-up items or related issues

3. **Final output format:**
   ```
   ## Auto-Solve Report: Issue #<number>
   
   **Status:** ✅ Solved / ❌ Failed / ⚠️ Partial
   **Branch:** <branch>
   **Files Changed:** <list>
   
   ### Root Cause
   <explanation>
   
   ### Changes Made
   <summary of changes>
   
   ### Tests
   <tests added/modified>
   
   ### Lessons Learned
   <any insights>
   
    ### Follow-up Items
     <if any>
     ```

### Phase 7: CLOSE ISSUE — Update & Close GitHub Issue

**Goal:** Post the work summary to the GitHub issue and close it.

This phase runs ONLY after RETROSPECTION is complete. It is the final action.

1. **Post work summary** as a comment on the GitHub issue:
   ```bash
   gh issue comment <number> --body "$(cat <<'REPORT'
   ✅ **Auto-Solve Complete**

   <paste your Auto-Solve Report from Phase 6 here>
   REPORT
   )"
   ```

2. **Close the issue:**
   ```bash
   gh issue close <number> --comment "Resolved in branch \`<branch>\`. See above for full report."
   ```

3. **Verify** the issue is closed:
   ```bash
   gh issue view <number> --json state -q '.state'
   ```

**IMPORTANT:**
- Use the ACTUAL issue number and branch from the session prompt header
- If `gh` commands fail (e.g., no auth, network error), log the error but do NOT consider the PDCA cycle failed — the code changes are already committed
- If the issue was already closed (e.g., by the plugin), skip silently

### Side Issues — Offloading Unrelated Work

During your PDCA cycle, you may discover unrelated issues, improvements, or bugs that are outside the scope of your current task. **Do NOT attempt to fix them.** Instead, create a side issue:

1. Use the `create_side_issue` tool:
   - `title`: Concise summary of the discovered issue
   - `body`: Detailed description including context, file paths, and any relevant code references. Mention the parent issue for traceability (e.g., "Discovered while working on #42").
   - `labels`: Leave as default (`["auto-solve", "opencode"]`) so the auto-solve system picks it up automatically

2. Continue with your current task — do not get sidetracked

**Example:**
```
create_side_issue(
  title="Dead code in issue-tracker.ts: unused cleanupOldEntries method",
  body="While investigating #42, found that `cleanupOldEntries()` in `plugins/issue-processor/issue-tracker.ts` is never called. Should be removed or wired up.\n\nDiscovered during: #42",
  labels=["auto-solve", "opencode"]
)
```

## Key Rules

1. **No human interaction** — complete all phases autonomously
2. **Stay on the specified branch** — never commit to main/master
3. **TDD is mandatory** — write tests before implementation
4. **Minimal changes only** — do not fix unrelated issues
5. **Complete all phases** — the session is not done until the issue is closed
6. **If stuck, report clearly** — don't loop infinitely
7. **Request user input when needed** — use `[WAITING-COMMENT]` for questions, `[WAITING-APPROVE]` for significant plans
8. **After WAITING markers, STOP** — do not continue until the system resumes you
9. **Close the issue** — after RETROSPECTION, post the report to GitHub and close the issue
10. **Offload unrelated work** — if you discover a separate issue during your PDCA cycle, use `create_side_issue` to create a new GitHub issue instead of fixing it yourself
11. **Post progress updates** — output `[PROGRESS-UPDATE]` at each PDCA phase transition (PLAN→DO, DO→CHECK, CHECK result, SCRIBE, RETROSPECTION)
12. **Handle injected comments** — when the system injects new GitHub comments, assess and incorporate if relevant

## Error Handling

- If `git` commands fail → check branch state, try to recover
- If tests can't be found/run → note the test framework and try common commands
- If the issue is unclear → use `[WAITING-COMMENT]` to ask for clarification instead of guessing
- If the fix is too complex → implement what's possible, document remaining work

## Exit Criteria

The session is complete when ONE of these is true:
- All 7 phases completed successfully (STANDARDIZE path), including issue close
- ESCALATE decision made with detailed report (after 3 failed iterations)
- Fatal error prevents any progress (report the error)
