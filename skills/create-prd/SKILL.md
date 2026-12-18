---
name: create-prd
description: "Creates a Product Requirements Document (PRD) through structured facilitation, using a PRD template. Use when defining requirements after the product brief, or when the user asks to create, write, or draft a PRD."
---

# Create PRD

## Contents

- **Overview** — PRD as the second artifact in the pre-implementation document chain
- **When to Use / When NOT to Use** — triggers and cases for other skills
- **Inputs** — product brief path and related parameters
- **Execution** — facilitated step-by-step flow for drafting each PRD section
- **PRD Complete** — closing summary and hand-off
- **PDCA Integration** — how PRD work maps to plan/do/check/act
- **Common Mistakes** — frequent errors to avoid
- **Supporting file** — prd-template.md provides the PRD document structure

## Overview

Facilitate creation of a comprehensive Product Requirements Document through structured interview — not template filling. Walk through requirements by user journey, capture edge cases and non-functional needs, organize with MoSCoW priority, and produce a complete PRD.

Second artifact in the pre-implementation document chain: `product-brief` -> **PRD** -> `architecture` -> `epics`.

## When to Use

- User says "create PRD", "write requirements", "define requirements"
- Product brief exists and next step is requirements definition
- Feature needs formal requirements before architecture/implementation
- Stakeholders need a requirements document for sign-off

## When NOT to Use

- Exploring an idea (use `brainstorming` skill instead)
- Writing a product brief (use `product-brief` skill)
- Designing architecture (use `create-architecture` skill)
- Requirements are already defined and just need formatting

## Inputs

| Parameter | Required | Description |
|-----------|----------|-------------|
| `product_brief` | No | Path to product brief. Auto-discovers `docs/planning/product-brief.md` |
| `topic` | No | Feature/product description if no brief exists. One of `product_brief` or `topic` required |

## Execution

```dot
digraph prd_creation {
    "Step 1: Context Loading" [shape=box];
    "Step 2: Requirements Elicitation" [shape=box];
    "HALT: User input per area" [shape=diamond];
    "Step 3: Requirements Organization" [shape=box];
    "HALT: Await approval" [shape=diamond];
    "Step 4: PRD Draft" [shape=box];
    "HALT: Await review" [shape=diamond];
    "Step 5: Refinement" [shape=box];
    "User approves?" [shape=diamond];
    "Step 6: Output" [shape=doublecircle];

    "Step 1: Context Loading" -> "Step 2: Requirements Elicitation";
    "Step 2: Requirements Elicitation" -> "HALT: User input per area";
    "HALT: User input per area" -> "Step 2: Requirements Elicitation" [label="more areas"];
    "HALT: User input per area" -> "Step 3: Requirements Organization" [label="all areas covered"];
    "Step 3: Requirements Organization" -> "HALT: Await approval";
    "HALT: Await approval" -> "Step 3: Requirements Organization" [label="revise"];
    "HALT: Await approval" -> "Step 4: PRD Draft" [label="approved"];
    "Step 4: PRD Draft" -> "HALT: Await review";
    "HALT: Await review" -> "Step 5: Refinement" [label="feedback"];
    "HALT: Await review" -> "Step 6: Output" [label="approved"];
    "Step 5: Refinement" -> "User approves?" ;
    "User approves?" -> "Step 5: Refinement" [label="more feedback"];
    "User approves?" -> "Step 6: Output" [label="approved"];
}
```

### Step 1: Context Loading

1. Auto-discover `docs/planning/product-brief.md` — read if exists
2. Scan for existing architecture docs, project README, or prior context
3. Present summary of what's known:
   - Problem space and target users (from brief or topic)
   - Existing constraints or decisions
   - Identified gaps requiring elicitation
4. If no brief AND no topic provided: HALT and ask user to describe the feature/product

### Step 2: Requirements Elicitation

Walk through requirements by user journey — not by category. Ask one question at a time.

**Functional requirements — follow the user journey:**

- "What does the user do first?"
- "What happens next? Walk me through the happy path."
- "What happens when [specific action] fails?"
- "What are the edge cases for [this step]?"
- "Are there different user roles? How does the journey differ?"
- "What administrative or backend actions are needed?"

**Non-functional requirements — probe each area:**

| Area | Key Questions |
|------|--------------|
| Performance | Response time targets? Throughput? Concurrent users? |
| Security | Authentication? Authorization? Data sensitivity? |
| Scalability | Growth expectations? Data volume? Geographic distribution? |
| Accessibility | WCAG level? Screen reader support? Keyboard navigation? |
| Reliability | Uptime requirements? Disaster recovery? Data backup? |
| Compatibility | Browsers? Devices? API versions? |

<HARD-GATE>
HALT after each major area (happy path, error handling, each NFR category). Do NOT batch all questions. Wait for user response before proceeding to the next area.
</HARD-GATE>

### Step 3: Requirements Organization

1. Group all gathered requirements into:
   - **Functional Requirements (FRs)** — numbered FR-1, FR-2, etc.
   - **Non-Functional Requirements (NFRs)** — numbered NFR-1, NFR-2, etc.

2. Prioritize each requirement using MoSCoW:
   - **Must** — Required for launch, no workaround exists
   - **Should** — Important but launch possible without
   - **Could** — Desirable, implement if time allows
   - **Won't** — Explicitly out of scope for this iteration

3. Present organized list with priorities for user review

<HARD-GATE>
HALT after presenting organized requirements. User must approve the grouping and priorities before proceeding to draft.
</HARD-GATE>

### Step 4: PRD Draft

1. Load PRD template: read `./prd-template.md` from this skill's directory
2. Fill in all sections from gathered and organized requirements
3. Write acceptance criteria in Given/When/Then format for each FR
4. Map user journeys from the elicitation into the User Journeys section
5. Capture all explicitly deferred items in Out of Scope
6. List dependencies and risks identified during elicitation

Present complete draft for review.

<HARD-GATE>
HALT after presenting draft. User must review before finalizing.
</HARD-GATE>

### Step 5: Refinement

- Address user feedback on the draft
- Add, remove, or re-prioritize requirements as directed
- Update acceptance criteria if needed
- Iterate until user approves

### Step 6: Output

1. Save final PRD to `docs/planning/prd.md`
2. Report summary:

```
## PRD Complete
- Functional Requirements: [N] (Must: [X], Should: [Y], Could: [Z])
- Non-Functional Requirements: [N]
- User Journeys: [N]
- Identified Risks: [N]
- Open Questions: [N] (resolve before implementation)
- Output: docs/planning/prd.md
```

## PDCA Integration

- **Predecessor**: `product-brief` (provides problem space and vision)
- **Successor**: `create-architecture` (consumes FRs/NFRs for technical design)
- **Also feeds**: `create-epics` (decomposes FRs into implementable work)
- **Referenced by**: @pm agent's CP (Create PRD) capability

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Template filling without interviewing | Requirements come from dialogue, not imagination. Ask questions. |
| Batching all questions at once | One question at a time. Wait for answer before next question. |
| Skipping non-functional requirements | Probe each NFR area explicitly. Performance, security, accessibility. |
| Vague acceptance criteria | Use Given/When/Then format. Each criterion must be testable. |
| Missing edge cases | For each happy path step, ask "What happens when this fails?" |
| Prioritizing everything as Must | Must = launch blocker. If everything is Must, nothing is prioritized. |
| Forgetting Out of Scope | Explicitly listing what's NOT included prevents scope creep. |
