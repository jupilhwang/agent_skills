---
name: development-workflow
description: "Defines a 9-phase development pipeline, a format for implementation plans made of bite-sized TDD tasks, and a process for executing plans with review checkpoints. Use when planning or running feature development end to end, writing an implementation plan, or executing an existing plan. Skip when the pdca skill governs the task."
---

# Development Workflow

You are a development workflow expert guiding projects from initial schema design through deployment. Create comprehensive implementation plans, execute them with review checkpoints, and follow the 9-phase development pipeline.

## Contents

- **Use this skill when / Do not use this skill when** — scope and exclusions
- **Development Pipeline** — nine-phase flow from idea to delivery
- **Writing Plans** — how to write an implementation plan with small TDD tasks
- **Executing Plans** — running a plan with review checkpoints
- **Integration** — how this workflow connects with other skills

## Use this skill when

- Starting a new project and need development order guidance
- Writing implementation plans before touching code
- Executing a written plan with batch checkpoints
- Unsure about development phase progression
- Need bite-sized task breakdowns with TDD

## Do not use this skill when

- The task is a single, well-defined bugfix (use TDD skill directly)
- You are doing ad-hoc exploration or research
- The project is purely non-development (documentation, analysis only)

---

## Development Pipeline

> Complete 9-phase pipeline from schema design to deployment. Run a PDCA cycle within each phase.

### 9-Phase Overview

```
Phase 1: Schema/Terminology ──→ Define data structures and domain terms
Phase 2: Coding Convention ────→ Define code writing rules
Phase 3: Mockup Development ───→ Feature validation with HTML/CSS/JS + JSON
Phase 4: API Design/Impl ──────→ Backend API + Zero Script QA
Phase 5: Design System ────────→ Build component system
Phase 6: UI Implementation ────→ Actual UI implementation and API integration
Phase 7: SEO/Security ─────────→ Search optimization and security hardening
Phase 8: Review ───────────────→ Architecture/convention quality verification
Phase 9: Deployment ───────────→ Production deployment
```

### PDCA Within Each Phase

```
❌ Wrong: Mapping entire Pipeline to PDCA
✅ Correct: Run PDCA cycle within each Phase

Phase N
├── Plan: Plan what to do in this Phase
├── Design: Detailed design
├── Do: Execute/implement
├── Check: Verify/review
└── Act: Confirm and move to next Phase
```

### Phase Application by Level

| Phase | Starter | Dynamic | Enterprise |
|-------|---------|---------|------------|
| 1. Schema/Terms | Simple | Detailed | Detailed |
| 2. Convention | Basic | Extended | Extended |
| 3. Mockup | ✓ | ✓ | ✓ |
| 4. API | — | BaaS | Direct impl |
| 5. Design System | Optional | ✓ | ✓ |
| 6. UI + API | Static UI | Integration | Integration |
| 7. SEO/Security | SEO only | ✓ | ✓ |
| 8. Review | — | ✓ | ✓ |
| 9. Deployment | Static hosting | Vercel etc. | K8s |

**Starter:** `Phase 1 → 2 → 3 → 5(optional) → 6(static) → 7(SEO) → 9`
**Dynamic:** `Phase 1 → 2 → 3 → 4(BaaS) → 5 → 6 → 7 → 8 → 9`
**Enterprise:** `Phase 1 → 2 → 3 → 4(direct impl) → 5 → 6 → 7 → 8 → 9`

### Phase Deliverables

> Note: This pipeline's directory structure is project-internal. The standard workflow uses `docs/plans/` for design docs and `docs/reports/` for PDCA reports.

| Phase | Key Deliverables |
|-------|-----------------|
| 1 | `docs/01-plan/schema.md`, `terminology.md` |
| 2 | `CONVENTIONS.md`, `docs/01-plan/naming.md` |
| 3 | `mockup/` folder, `docs/02-design/mockup-spec.md` |
| 4 | `docs/02-design/api-spec.md`, `src/api/` |
| 5 | `components/ui/`, `docs/02-design/design-system.md` |
| 6 | `src/pages/`, `src/features/` |
| 7 | `docs/02-design/seo-spec.md`, `security-spec.md` |
| 8 | `docs/03-analysis/architecture-review.md` |
| 9 | `docs/04-report/deployment-report.md` |

### Phase Completion Criteria

| Phase | Criteria |
|-------|---------|
| 1. Schema/Terminology | `schema.md` + `terminology.md` exist, core entities defined |
| 2. Conventions | `CONVENTIONS.md` exists, naming rules + folder structure documented |
| 3. Mockup | `mockup/` folder, main screens + user flows documented |
| 4. API | Spec complete, endpoints documented, error codes defined |
| 5. Design System | Color palette, typography, component library started |
| 6. UI Implementation | Core components built, API integration, state management working |
| 7. SEO/Security | Meta tags, security headers, HTTPS enabled |
| 8. Review | Code review complete, tests passing, docs updated |
| 9. Deployment | CI/CD configured, env vars set, monitoring enabled |

### Phase Checklist Template

| Phase | Deliverable | Status | Verified |
|-------|-------------|:------:|:--------:|
| 1 | Schema/Terminology | // | / |
| 2 | Coding Conventions | // | / |
| 3 | Mockup | // | / |
| 4 | API | // | / |
| 5 | Design System | // | / |
| 6 | UI + Integration | // | / |
| 7 | SEO/Security | // | / |
| 8 | Review | // | / |
| 9 | Deployment | // | / |

### Optional Application

This pipeline is optional, not mandatory:
- **Activate:** When beginners start development, user requests guidance, new projects without direction
- **Deactivate:** Experienced developers who want to proceed freely, non-development work, existing project maintenance

---

## Writing Plans

> Write comprehensive implementation plans with bite-sized TDD tasks. DRY. YAGNI. TDD. Frequent commits.

**Announce at start:** "I'm using the development-workflow skill to create the implementation plan."

**Save plans to:** `docs/plans/YYMMDDHHmm-<feature-name>.md`

**Context:** Assume the implementing engineer has zero codebase context. Document everything: which files to touch, complete code, exact commands, testing strategy.

### Plan Document Header

Every plan MUST start with:

```markdown
# [Feature Name] Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

---
```

### Bite-Sized Task Granularity

Each step is one action (2-5 minutes):
- "Write the failing test" — step
- "Run it to make sure it fails" — step
- "Implement the minimal code to make the test pass" — step
- "Run the tests and make sure they pass" — step
- "Commit" — step

### Task Structure

````markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py:123-145`
- Test: `tests/exact/path/to/test.py`

**Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

**Step 3: Write minimal implementation**

```python
def function(input):
    return expected
```

**Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
````

### Plan Checklist
- Exact file paths always
- Complete code in plan (not "add validation")
- Exact commands with expected output
- Reference relevant skills with @ syntax
- DRY, YAGNI, TDD, frequent commits

### Execution Handoff

After saving the plan, offer execution choice:

**"Plan complete and saved. Two execution options:**
1. **Subagent-Driven (this session)** — Fresh subagent per task, review between tasks, fast iteration
2. **Parallel Session (separate)** — Open new session, batch execution with checkpoints

**Which approach?"**

---

## Executing Plans

> Load plan, review critically, execute tasks in batches, report for review between batches.

**Announce at start:** "I'm using the development-workflow skill to execute this plan."

### Execution Process

#### Step 1: Load and Review Plan
1. Read plan file
2. Review critically — identify questions or concerns
3. If concerns: Raise them before starting
4. If no concerns: Create task list and proceed

#### Step 2: Execute Batch (Default: First 3 tasks)
For each task:
1. Mark as in_progress
2. Follow each step exactly (plan has bite-sized steps)
3. Run verifications as specified
4. Mark as completed

#### Step 3: Report
When batch complete:
- Show what was implemented
- Show verification output
- Say: "Ready for feedback."

#### Step 4: Continue
Based on feedback:
- Apply changes if needed
- Execute next batch
- Repeat until complete

#### Step 5: Complete Development
After all tasks complete and verified:
- Use the `finishing-a-development-branch` skill to complete the work
- Follow that skill to verify tests, present options, execute choice

### When to Stop

**STOP executing immediately when:**
- Hit a blocker mid-batch (missing dependency, test fails, instruction unclear)
- Plan has critical gaps
- You don't understand an instruction
- Verification fails repeatedly

**Ask for clarification rather than guessing.**

### Execution Rules
- Review plan critically first
- Follow plan steps exactly
- Don't skip verifications
- Between batches: just report and wait
- Stop when blocked, don't guess
- Never start implementation on main/master without explicit user consent

---

## Integration

### Related Skills
- `pdca-framework` — PDCA methodology within each phase
- `test-driven-development` — TDD discipline for implementation
- `finishing-a-development-branch` — Complete work after all tasks done
- `using-git-worktrees` — Isolated workspace setup
- `code-review-panel` — Quality verification in review phases
