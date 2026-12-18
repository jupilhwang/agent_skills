---
name: code-review
description: "Reviews code for quality, security, performance, and architecture issues, and handles refactor and optimize requests, with review triage (CURRENT/INCIDENTAL findings), parallel review layers (adversarial, edge-case, acceptance), fix mode, and guidance on receiving and requesting reviews. Use when the user asks for a review: the /review command, pre-merge checks, or code quality assessment. Do not invoke it uninvited, including on edits you just made."
---

# Code Review

Integrated 6-dimension code review with `[CURRENT]`/`[INCIDENTAL]` triage and parallel review layers. Analyzes quality, bugs, security, performance, structure, and architecture. Weighted scoring where only `[CURRENT]` findings affect verdicts. Also covers receiving feedback and requesting reviews.

## Contents

- When to Use / When NOT to Use — scope
- Command Syntax — /review options
- Execution Protocol — step-by-step review procedure
- Review Triage Protocol — classifying CURRENT versus INCIDENTAL findings
- 6 Panels Overview / Parallel Review Layers — panel and layer structure
- Fix Mode Protocol (--fix) — applying fixes
- MCP Tools Integration / PDCA Integration
- Receiving Feedback — responding to review comments
- Requesting Review — preparing a review request
- Related Skills
- Supporting files: `resources/` (reviewer prompt, panel checklists, report template, scoring rubric)

## When to Use

- When a code review is requested (`/review [target]`)
- When refactoring or optimization is requested
- Pre-merge quality checks
- After ACT chooses STANDARDIZE and the workflow needs the mandatory 4-step REVIEW gate (code-review → refactor → optimize → review-pr) before SCRIBE. This skill handles steps 1 (code-review) and 4 (review-pr); steps 2-3 are delegated to @dev by Alfred.
- Comprehensive quality assessment of specific files/directories
- When receiving code review feedback (before implementing suggestions)
- When completing tasks or features (to request review)

## When NOT to Use

- When only simple formatting/linting is needed (run linter directly)
- When only test execution is needed
- Code writing/implementation requests (this skill is analysis-only)

---

## Command Syntax

| Command | Description | Example |
|---------|-------------|---------|
| `/review [target]` | Full 6-panel analysis + English report | `/review src/auth/` |
| `/review --quick [target]` | Executive Summary + Critical issues only | `/review --quick src/api.ts` |
| `/review --panel P1,P2 [target]` | Analyze specified panels only | `/review --panel security,perf src/` |
| `/review --diff RANGE [target]` | Review a Git diff range | `/review --diff HEAD~3..HEAD` |
| `/review --fix [target]` | Analysis + auto-fix (HIGH+ issues) | `/review --fix src/auth/` |

### Panel Abbreviations

| Abbreviation | Panel |
|--------------|-------|
| `refactor` | Code Refactor |
| `bug` | Bug Hunter |
| `security` | Security Auditor |
| `perf` | Performance Analyst |
| `structure` | Structure Critic |
| `arch` | Architecture Reviewer |

---

## Execution Protocol

### REVIEW Gate Semantics

- `code-review` is the canonical review-analysis step. It performs the 6-panel review and produces the review findings/report.
- `/review-pr` is the canonical REVIEW-gate verdict step. It consumes the latest `code-review` output plus current test evidence and decides PASS / PASS WITH WARNINGS / FAIL.
- `/review-pr` does **not** rerun or embed the `code-review` analysis unless its own command specification is explicitly changed.
- This REVIEW gate checks quality before the SCRIBE phase automatically commits, merges to main, and cleans up.

> In the 4-step REVIEW gate, code-review is step 1 and review-pr is step 4. Steps 2 (refactor) and 3 (optimize) are delegated to @dev by Alfred between these two @qa steps.

### Phase 1: Target Collection

```
1. Collect file list from target path
2. --diff mode: Extract changed files via git diff
3. Collect symbol overview per target file: serena get_symbols_overview
4. Load file contents: Read tool or get_document
```

### Phase 2: 3-Group Parallel Analysis

```dot
digraph execution {
    rankdir=LR;
    node [shape=box];

    subgraph cluster_g1 {
        label="G1: @qa";
        refactor [label="Code Refactor"];
        structure [label="Structure Critic"];
    }

    subgraph cluster_g2 {
        label="G2: @qa";
        bug [label="Bug Hunter"];
        security [label="Security Auditor"];
    }

    subgraph cluster_g3 {
        label="G3: @qa";
        perf [label="Performance Analyst"];
        arch [label="Architecture Reviewer"];
    }

    collect [label="Target Collection" shape=ellipse];
    merge [label="Result Merge" shape=ellipse];

    collect -> refactor;
    collect -> bug;
    collect -> perf;
    refactor -> merge;
    structure -> merge;
    bug -> merge;
    security -> merge;
    perf -> merge;
    arch -> merge;
}
```

**Execution Groups:**

| Group | Agent | Panel | Rationale |
|-------|-------|-------|-----------|
| G1 | @qa | Code Refactor + Structure Critic | Code quality + SOLID — highly related |
| G2 | @qa | Bug Hunter + Security Auditor | Defects + vulnerabilities — highly related |
| G3 | @qa | Performance Analyst + Architecture Reviewer | System perspective — read-only analysis |

**Orchestration (MANDATORY PARALLEL EXECUTION):**

> ** HARD RULE: G1, G2, G3 MUST be dispatched simultaneously in a single response.**
> Sequential execution (dispatching one group, waiting, then dispatching the next) is a **PROTOCOL VIOLATION**.

1. Dispatch G1, G2, G3 as **3 separate `Task()` calls in one message** — this is NON-NEGOTIABLE
2. Each group analyzes its 2 panels **sequentially within itself** (e.g., G1 runs Refactor then Structure)
3. Wait for ALL groups to complete before proceeding to Phase 3
4. `--quick` mode: Still run all G1–G3 in parallel, but output only Executive Summary + Critical issues
5. `--panel` mode: Execute only the groups containing specified panels (still parallel if 2+ groups needed)

**Parallel Execution Red Flags — STOP if you catch yourself doing any of these:**

| Violation | Correct Approach |
|-----------|-----------------|
| Dispatching G1 first, then G2 after G1 completes | Dispatch G1 + G2 + G3 in ONE message |
| Running all 6 panels in a single sequential pass | Split into 3 groups, dispatch simultaneously |
| "I'll run security first since it's most important" | ALL panels have equal execution priority — parallel |
| Using `delegate()` instead of `Task()` | Always use `Task()` for blocking orchestration |
| Waiting for one group before starting others | Launch all groups in the same response |

### Phase 3: Score Calculation

**Detailed criteria:** See `resources/scoring-rubric.md`

Calculate 0–100 score per panel, then compute weighted average:

```
weighted_score = (
    refactor × 1.0 +
    bug × 1.3 +
    security × 1.5 +
    performance × 1.0 +
    structure × 1.0 +
    architecture × 1.2
) / 7.0
```

**Grades:** A(90+) / B(80+) / C(70+) / D(60+) / F(<60)

**Verdict:**
-  **APPROVE**: 0 CRITICAL issues AND grade B or above (≥80)
-  **REQUEST CHANGES**: 1+ CRITICAL issues OR grade C or below (<80) OR 3+ HIGH issues
-  **BLOCK**: Security CRITICAL exists OR score < 65

### Phase 4: Report Generation

**Template:** See `resources/report-template.md`

Generate English report at `docs/reports/review-{date}-{target}.md`.

Report structure:
1. **Executive Summary** — Overall grade, verdict, key summary (1–2 sentences)
2. **Score Dashboard** — Per-panel score table
3. **Critical Issues** — Detailed CRITICAL issues (with code)
4. **High Issues** — Detailed HIGH issues
5. **Medium Issues** — MEDIUM issue list
6. **Low Issues** — Condensed LOW issue table
7. **Cross-Dimension Insights** — Common root causes across panels
8. **Action Items** — Prioritized action items
9. **Incidental Findings** — `[INCIDENTAL]` issues for separate tracking

---

## Review Triage Protocol

| Tag | Meaning | Merge Impact |
|-----|---------|-------------|
| `[CURRENT]` | Introduced by this change | Must-fix before merge |
| `[INCIDENTAL]` | Pre-existing, not from this change | Track separately, does NOT block |

Default `[CURRENT]` when uncertain. `--diff` mode: only diff lines → `[CURRENT]`. `[INCIDENTAL]` → separate ticket, excluded from score/verdict.

---

## 6 Panels Overview

> Detailed checklists for each panel: See `resources/panel-checklists.md`

| # | Panel | Key Inspection Areas | Weight |
|---|-------|---------------------|--------|
| 1 | Code Refactor | Code smells, naming, DRY, magic numbers, function/file size | ×1.0 |
| 2 | Bug Hunter | Null access, off-by-one, race conditions, error handling, resource leaks | ×1.3 |
| 3 | Security Auditor | OWASP Top 10, hardcoded secrets, auth/authz, input validation | ×1.5 |
| 4 | Performance Analyst | N+1 queries, algorithm complexity, memory leaks, bundle size | ×1.0 |
| 5 | Structure Critic | SOLID violations, cohesion/coupling, testability | ×1.0 |
| 6 | Architecture Reviewer | Layer separation, circular dependencies, API contracts, scalability | ×1.2 |

---

## Parallel Review Layers

Three orthogonal perspectives run alongside the 6-panel analysis in Phase 2:

| Layer | Drive | Focus |
|-------|-------|-------|
| **Adversarial Hunter** | Attitude | Logical flaws, missing error handling, security gaps, wrong assumptions |
| **Edge Case Hunter** | Method | Enumerate branching paths, boundary conditions, null/empty/overflow |
| **Acceptance Auditor** | Requirements | All acceptance criteria from ticket/story implemented and tested |

Each produces independent findings. No ticket → validate against commit message and referenced issues.

### Findings Merge

After all panels + layers: **Collect** → **Deduplicate** (same root → highest severity) → **Triage** as `[CURRENT]`/`[INCIDENTAL]` → **Rank** by severity. Only `[CURRENT]` affects score/verdict; `[INCIDENTAL]` in report appendix.

---

## Fix Mode Protocol (`--fix`)

> Automatically fixes HIGH+ severity issues after analysis.

### Fix Target Filter

```
From the issue list:
1. Target only CRITICAL + HIGH issues
2. Select only issues with HIGH auto-fix confidence
3. Security CRITICAL issues recommend manual fix (excluded from auto-fix)
```

### Serena Tool Mapping

| Issue Type | Serena Tool | Description |
|------------|-------------|-------------|
| Unclear naming | `rename_symbol` | Rename symbol |
| Function implementation improvement | `replace_symbol_body` | Replace function body |
| Magic number removal | `rename_symbol` + Edit | Extract constant, update references |
| Duplicate code extraction | Edit (create new function) + `rename_symbol` | Extract common function |
| Unused code removal | Edit (delete) | Remove dead code |
| Type improvement | Edit | Change `any` → concrete type |
| Import cleanup | Edit | Remove unused imports |

### Fix Procedure

```
FOR EACH fixable_issue:
    1. Apply fix (Serena tool or Edit)
    2. Run related tests for the modified file
    3. If tests pass: Confirm fix, proceed to next issue
    4. If tests fail: Rollback fix, record "manual fix required" in report
    5. After batch complete: Run full test suite
```

### Additional Report Section

When Fix mode is executed, a "Fix Mode Results" section is added to the report:
- Fix summary table (issue, tool used, result, tests)
- Before/After diff
- Test execution results

---

## MCP Tools Integration

| Tool | Purpose | Phase |
|------|---------|-------|
| `serena get_symbols_overview` | Understand file structure, list functions/classes | Phase 1 |
| `serena find_referencing_symbols` | Analyze references, check coupling | Phase 2 (G1, G3) |
| `serena rename_symbol` | Fix naming | Fix mode |
| `serena replace_symbol_body` | Replace function body | Fix mode |
| `ast-grep find_code_by_rule` | Detect code patterns (smells, anti-patterns) | Phase 2 (all) |
| `search_bm25` / `search_hybrid` | Search similar code, detect duplicates | Phase 2 (G1) |
| `Read` / `get_document` | Load file contents | Phase 1–2 |

---

## PDCA Integration

- **Phases:** Check (quality verification) and Review (STANDARDIZE-path mandatory REVIEW gate)
- **Output:** `docs/reports/review-{date}-{target}.md`
- **Integration:**
  - CHECK can use the review findings as quality evidence for ACT
  - After ACT chooses STANDARDIZE, run the mandatory 4-step REVIEW gate (code-review → refactor → optimize → review-pr). This skill handles code-review (step 1) and review-pr (step 4). Steps 2-3 (refactor, optimize) are delegated to @dev by Alfred.
  - On REVIEW failure: REQUEST CHANGES → route fixes back through DO → CHECK → ACT
  - On BLOCK verdict: Immediate escalation
  - This REVIEW gate authorizes the SCRIBE phase to automatically merge changes to main

---

## Receiving Feedback

Code review requires technical evaluation, not emotional performance.

**Core principle:** Verify before implementing. Ask before assuming. Technical correctness over social comfort.

### The Response Pattern

```
WHEN receiving code review feedback:

1. READ: Complete feedback without reacting
2. UNDERSTAND: Restate requirement in own words (or ask)
3. VERIFY: Check against codebase reality
4. EVALUATE: Technically sound for THIS codebase?
5. RESPOND: Technical acknowledgment or reasoned pushback
6. IMPLEMENT: One item at a time, test each
```

### Forbidden Responses

**NEVER:**
- "You're absolutely right!" (performative)
- "Great point!" / "Excellent feedback!" (performative)
- "Let me implement that now" (before verification)

**INSTEAD:**
- Restate the technical requirement
- Ask clarifying questions
- Push back with technical reasoning if wrong
- Just start working (actions > words)

### Handling Unclear Feedback

```
IF any item is unclear:
  STOP - do not implement anything yet
  ASK for clarification on unclear items

WHY: Items may be related. Partial understanding = wrong implementation.
```

### Source-Specific Handling

**From your human partner:**
- Trusted — implement after understanding
- Still ask if scope unclear
- No performative agreement
- Skip to action or technical acknowledgment

**From External Reviewers:**
```
BEFORE implementing:
  1. Check: Technically correct for THIS codebase?
  2. Check: Breaks existing functionality?
  3. Check: Reason for current implementation?
  4. Check: Works on all platforms/versions?
  5. Check: Does reviewer understand full context?

IF suggestion seems wrong:
  Push back with technical reasoning

IF can't easily verify:
  Say so: "I can't verify this without [X]. Should I [investigate/ask/proceed]?"

IF conflicts with your human partner's prior decisions:
  Stop and discuss with your human partner first
```

### YAGNI Check for "Professional" Features

```
IF reviewer suggests "implementing properly":
  grep codebase for actual usage

  IF unused: "This endpoint isn't called. Remove it (YAGNI)?"
  IF used: Then implement properly
```

### Implementation Order

```
FOR multi-item feedback:
  1. Clarify anything unclear FIRST
  2. Then implement in this order:
     - Blocking issues (breaks, security)
     - Simple fixes (typos, imports)
     - Complex fixes (refactoring, logic)
  3. Test each fix individually
  4. Verify no regressions
```

### When To Push Back

Push back when:
- Suggestion breaks existing functionality
- Reviewer lacks full context
- Violates YAGNI (unused feature)
- Technically incorrect for this stack
- Legacy/compatibility reasons exist
- Conflicts with your human partner's architectural decisions

**How to push back:**
- Use technical reasoning, not defensiveness
- Ask specific questions
- Reference working tests/code
- Involve your human partner if architectural

### Acknowledging Correct Feedback

When feedback IS correct:
```
✅ "Fixed. [Brief description of what changed]"
✅ "Good catch - [specific issue]. Fixed in [location]."
✅ [Just fix it and show in the code]

❌ "You're absolutely right!"
❌ "Great point!"
❌ ANY gratitude expression
```

Actions speak. Just fix it. The code itself shows you heard the feedback.

### Gracefully Correcting Your Pushback

If you pushed back and were wrong:
```
✅ "You were right - I checked [X] and it does [Y]. Implementing now."
✅ "Verified this and you're correct. My initial understanding was wrong because [reason]. Fixing."

❌ Long apology
❌ Defending why you pushed back
```

State the correction factually and move on.

### Common Mistakes

| Mistake | Fix |
|---------|-----|
| Performative agreement | State requirement or just act |
| Blind implementation | Verify against codebase first |
| Batch without testing | One at a time, test each |
| Assuming reviewer is right | Check if breaks things |
| Avoiding pushback | Technical correctness > comfort |
| Partial implementation | Clarify all items first |
| Can't verify, proceed anyway | State limitation, ask for direction |

### GitHub Thread Replies

When replying to inline review comments on GitHub, reply in the comment thread (`gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies`), not as a top-level PR comment.

---

## Requesting Review

**Core principle:** Review early, review often.

### When to Request Review

**Mandatory:**
- After each task in subagent-driven development
- After completing major feature
- After ACT chooses STANDARDIZE and before SCRIBE, run the mandatory 4-step REVIEW gate (code-review → refactor → optimize → review-pr)
- Before merge to main

**Optional but valuable:**
- When stuck (fresh perspective)
- Before refactoring (baseline check)
- After fixing complex bug

### How to Request

**1. Get git SHAs:**
```bash
BASE_SHA=$(git rev-parse HEAD~1)  # or origin/main
HEAD_SHA=$(git rev-parse HEAD)
```

**2. Dispatch @qa review task:**

Use `Task()` with `subagent_type="qa"`, using the prompt template at `resources/code-reviewer.md`

For the PDCA STANDARDIZE path, run the mandatory 4-step REVIEW gate in this order:
1. `code-review` (@qa) — comprehensive review producing findings + refactor/optimize directives
2. `refactor` (@dev, delegated by Alfred) — apply refactoring recommendations
3. `optimize` (@dev, delegated by Alfred) — performance optimization pass
4. `review-pr` (@qa) — final PR review confirming refactor+optimize quality → PASS/FAIL verdict

**Placeholders:**
- `{WHAT_WAS_IMPLEMENTED}` - What you just built
- `{PLAN_OR_REQUIREMENTS}` - What it should do
- `{BASE_SHA}` - Starting commit
- `{HEAD_SHA}` - Ending commit
- `{DESCRIPTION}` - Brief summary

**3. Act on feedback:**
- Fix Critical issues immediately
- Fix Important issues before proceeding
- Note Minor issues for later
- Push back if reviewer is wrong (with reasoning)

### Integration with Workflows

**PDCA STANDARDIZE Path:**
- REVIEW happens after ACT chooses STANDARDIZE
- Use the mandatory 4-step REVIEW gate (code-review → refactor → optimize → review-pr) before SCRIBE. review-pr must return PASS before SCRIBE begins.
- This is not the same as the later merge-to-main approval gate

**Subagent-Driven Development:**
- Review after EACH task
- Catch issues before they compound
- Fix before moving to next task

**Executing Plans:**
- Review after each batch (3 tasks)
- Get feedback, apply, continue

**Ad-Hoc Development:**
- Review before merge
- Review when stuck

### Red Flags

**Never:**
- Skip review because "it's simple"
- Ignore Critical issues
- Proceed with unfixed Important issues
- Argue with valid technical feedback

**If reviewer wrong:**
- Push back with technical reasoning
- Show code/tests that prove it works
- Request clarification

---

## Related Skills

| Skill | Relationship |
|-------|-------------|
| `solid` | Detailed SOLID principles. Foundation for the Structure Critic panel |
| `architecture-guide` | Architecture patterns guide. Foundation for the Architecture Reviewer panel |
| `adversarial-review` | Adversarial review mindset. Foundation for the Adversarial Hunter layer |
| `edge-case-hunter` | Edge case enumeration method. Foundation for the Edge Case Hunter layer |
