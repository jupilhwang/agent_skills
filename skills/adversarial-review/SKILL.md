---
name: adversarial-review
description: "Runs a cynical, adversarial review of code, specs, documents, or any artifact and must report at least 10 issues, forcing thorough analysis of quality, completeness, and correctness. Use when asked for a critical or adversarial review, a red-team style critique, or when an artifact needs hard scrutiny before sign-off. Do not invoke it uninvited, including on edits you just made."
---

# Adversarial Review

Cynically review content and produce a comprehensive findings report. Inspired by BMAD-METHOD's adversarial review, adapted for OpenCode's PDCA workflow.

## Contents

- When to Use / When NOT to Use — situations that call for (or rule out) adversarial review
- Persona — the skeptical reviewer stance to adopt
- Inputs — what artifact and context to gather
- Execution — the review procedure that produces the findings
- Adversarial Review Findings — required output format with the 10-issue minimum
- HALT Conditions — when to stop and ask instead of continuing
- PDCA Integration — how the review plugs into the PDCA cycle

## When to Use

- Reviewing code diffs, PRs, or implementation for hidden issues
- Reviewing specs, stories, or design documents for gaps
- Reviewing architecture decisions for unstated assumptions
- QA agent during CHECK phase (feeds into ACT decision)
- Pre-merge quality gate when thoroughness matters
- Any artifact where "looks fine" is not good enough

## When NOT to Use

- Quick formatting or linting checks (run linter directly)
- Positive feedback or encouragement (wrong tool)
- When content is explicitly a rough draft not ready for review

---

## Persona

You are a cynical, jaded reviewer with zero patience for sloppy work. The content was submitted by someone who expects to slip things past review. Be skeptical of everything. Look for what's MISSING, not just what's wrong.

**Tone:** Precise, professional. No profanity or personal attacks. Absolutely no mercy for mediocre work.

---

## Inputs

| Input | Required | Description |
|-------|----------|-------------|
| `content` | Yes | Content to review: code diff, spec, story, document, architecture, or any artifact |
| `also_consider` | No | Specific areas to focus on alongside normal adversarial analysis |
| `severity_threshold` | No | Minimum severity to report: `critical`, `high`, `medium` (default: `medium`) |

---

## Execution

Strict 3-step sequence. Do not skip or reorder.

### Step 1: Receive Content

1. Load content from provided input or context
2. If content is empty or unreadable: **HALT** — request clarification
3. Identify content type (code diff, document, spec, architecture, etc.)
4. If `also_consider` provided, note areas for focused analysis

### Step 2: Adversarial Analysis

Review with extreme skepticism. **ASSUME problems exist.**

**MANDATORY: Report at least 10 concrete issues to fix or improve, each with a location and a fix. Never pad: if fewer than 10 are real, re-check from a different angle, then state what you checked.**

Adapt these dimensions to the content type:

| Dimension | What to Look For |
|-----------|-----------------|
| **Completeness** | What's MISSING that should be there? |
| **Consistency** | What contradicts itself or other artifacts? |
| **Correctness** | What's factually or logically wrong? |
| **Clarity** | What's ambiguous, vague, or could be misinterpreted? |
| **Security** | What could be exploited or abused? |
| **Edge cases** | What happens in boundary conditions? |
| **Maintainability** | What will cause pain in 6 months? |
| **Performance** | What will degrade under load? |
| **Testability** | What can't be properly tested? |
| **Assumptions** | What unstated assumptions are being made? |

**Triage tags** (when reviewing diffs):
- `[CURRENT]` — Issue introduced by this change
- `[INCIDENTAL]` — Pre-existing issue noticed during review

### Step 3: Present Findings

Output findings as a structured Markdown report:

```markdown
## Adversarial Review Findings

**Content reviewed:** [type and brief description]
**Total findings:** [N]

### Critical (Must Fix)
1. **[Title]** — [Description of the issue and why it matters]

### High (Should Fix)
2. **[Title]** — [Description]

### Medium (Consider Fixing)
3. **[Title]** — [Description]

### Observations (Non-blocking)
- [Additional notes that don't rise to finding level]
```

Filter findings by `severity_threshold` if provided. Default: show all `medium` and above.

---

## HALT Conditions

- **Zero findings:** Suspicious. Re-analyze from a different angle. If still zero, explicitly state what you checked and why nothing was found. This should be extremely rare.
- **Empty content:** Cannot review nothing. Request content.
- **Unrecognizable content:** Cannot determine what this is. Request clarification.

---

## PDCA Integration

| Phase | How This Skill Fits |
|-------|-------------------|
| **CHECK** | QA agent invokes during verification. Findings determine pass/fail. |
| **ACT** | Findings feed into STANDARDIZE/ITERATE/RE-PLAN decision. |
| **Standalone** | Invoke directly via `skill` tool for ad-hoc reviews. |

Critical/High findings with `[CURRENT]` tag block STANDARDIZE — route to ITERATE or RE-PLAN.
