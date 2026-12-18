---
name: product-brief
description: "Creates a concise product brief capturing strategic vision, target audience, and success metrics, via a discovery interview, synthesis, refinement, and output steps. Use when starting a new feature or product, before PRD creation."
---

# Product Brief

## Contents

- Overview / When to Use / Inputs — purpose of the brief and what to gather
- Process Flow / The Process — Step 1 discovery interview, Step 2 brief synthesis, Step 3 refinement, Step 4 output
- PDCA Integration — how the brief fits the PDCA cycle
- Quick Reference / Common Mistakes — cheat sheet and pitfalls

## Overview

Create a concise product brief that captures the "why" before diving into the "what". This is the first artifact in the pre-implementation document chain.

**Core principle:** Understand the problem deeply before specifying the solution.

## When to Use

- Starting a new feature, product, or initiative
- User has an idea but hasn't formalized the problem, audience, or metrics
- Before invoking `create-prd` skill
- Referenced by @pm agent's PB capability

**When NOT to use:**

- Problem and audience are already well-documented (skip to PRD)
- Quick bug fixes or refactoring tasks
- User already has a complete product brief

## Inputs

| Input | Required | Description |
|-------|----------|-------------|
| `topic` | Yes | The feature, product, or idea to brief |
| `existing_context` | No | Prior research, brainstorming output, or user feedback |

## Process Flow

```dot
digraph product_brief {
    "Step 1: Discovery Interview" [shape=box];
    "HALT: Wait for answers" [shape=doubleoctagon];
    "Step 2: Brief Synthesis" [shape=box];
    "HALT: Wait for feedback" [shape=doubleoctagon];
    "Step 3: Refinement" [shape=box];
    "User approves?" [shape=diamond];
    "Step 4: Output" [shape=doublecircle];

    "Step 1: Discovery Interview" -> "HALT: Wait for answers";
    "HALT: Wait for answers" -> "Step 2: Brief Synthesis";
    "Step 2: Brief Synthesis" -> "HALT: Wait for feedback";
    "HALT: Wait for feedback" -> "Step 3: Refinement";
    "Step 3: Refinement" -> "User approves?";
    "User approves?" -> "Step 3: Refinement" [label="no, revise"];
    "User approves?" -> "Step 4: Output" [label="yes"];
}
```

## The Process

### Step 1: Discovery Interview

Ask 5-7 targeted questions to understand the problem space. Adapt based on `existing_context` if provided.

**Core questions to cover:**

1. **Problem**: What specific problem are we solving? Who experiences it most acutely?
2. **Alternatives**: What do people do today instead? Where do current solutions fall short?
3. **Impact**: What changes for users when this exists? How will we know it's working?
4. **Audience**: Who is the primary user? Are there secondary audiences?
5. **Constraints**: What technical, timeline, or resource constraints exist?
6. **Dependencies**: What must exist or be true before this can succeed?
7. **Scope**: What is explicitly NOT part of this effort?

Skip questions already answered by `existing_context`. Add follow-ups when answers reveal ambiguity.

<HALT>
Present questions and WAIT for user answers. Do not proceed until the user responds.

If the user cannot articulate the problem being solved, HALT and surface this explicitly. A brief without a clear problem statement is premature.
</HALT>

### Step 2: Brief Synthesis

Synthesize user answers into a structured product brief with these sections:

1. **Problem Statement** — 2-3 sentences: the problem, who has it, why it matters now
2. **Target Audience** — Specific personas or segments with characteristics and needs
3. **Core Value Proposition** — What makes this worth building, from the user's perspective
4. **Success Metrics** — 3-5 measurable indicators (quantitative where possible)
5. **Key Assumptions** — What must be true for this to succeed (testable beliefs)
6. **Scope Boundaries** — What this effort explicitly excludes
7. **Dependencies & Risks** — External factors, technical prerequisites, identified risks

**Write synthesized content, not templates.** Each section must contain specific, actionable information from the discovery interview — never placeholder text.

<HALT>
Present the draft brief to the user. WAIT for review and feedback before proceeding.
</HALT>

### Step 3: Refinement

Apply user feedback to the draft. For each round:

1. Acknowledge specific feedback points
2. Revise affected sections
3. Present the updated brief
4. Ask if further changes are needed

Repeat until the user explicitly approves the brief.

### Step 4: Output

Save the approved brief to `docs/planning/product-brief.md`.

**Report:**

```
Product brief created: docs/planning/product-brief.md
- Success metrics defined: [N]
- Key risks identified: [N]
- Assumptions to validate: [N]

Next step: Use `create-prd` skill to develop detailed requirements.
```

## PDCA Integration

This skill produces the **first artifact** in the document chain:

```
product-brief → create-prd → create-architecture → create-epics → implementation-readiness
```

- The product brief feeds into PRD creation (via `create-prd` skill)
- Referenced by @pm agent's PB capability
- Stored in `docs/planning/` alongside other planning artifacts

## Quick Reference

| Step | Action | Gate |
|------|--------|------|
| 1. Discovery | Ask 5-7 targeted questions | HALT: wait for answers |
| 2. Synthesis | Create structured brief | HALT: wait for feedback |
| 3. Refinement | Iterate on feedback | Loop until approved |
| 4. Output | Save to `docs/planning/product-brief.md` | Done |

## Common Mistakes

**Skipping discovery to write a brief from assumptions**
- Problem: Brief doesn't reflect actual user needs
- Fix: Always conduct Step 1, even when you think you understand the topic

**Template-style output with placeholder text**
- Problem: "[Insert audience here]" is useless
- Fix: Write synthesized, specific content drawn from actual answers

**Too many success metrics**
- Problem: 10+ metrics dilute focus
- Fix: Limit to 3-5 metrics that directly indicate the problem is being solved

**Missing scope boundaries**
- Problem: Scope creep starts before implementation begins
- Fix: Always include explicit "this is NOT" statements

**Proceeding without a clear problem statement**
- Problem: Building solutions for undefined problems
- Fix: HALT if user cannot articulate the problem — a brief without a clear problem is premature
