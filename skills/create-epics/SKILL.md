---
name: create-epics
description: "Decomposes PRD requirements and architecture decisions into user-value epics and independently implementable user stories with acceptance criteria, dependency map, and quality gate. Use when breaking down requirements for sprint planning after the PRD and architecture exist, or when the user says \"create epics\", \"break down requirements\", or \"create stories\"."
---

# Creating Epics & User Stories

## Contents

- **Overview** — epics named by user value, fourth artifact in the brief -> PRD -> architecture -> epics chain
- **When to Use / When NOT to Use** — triggers (PRD and architecture ready) and cases for other skills instead
- **Inputs** — optional prd and architecture paths, auto-discovered under docs/planning
- **Process Flow** — step diagram from prerequisites to completion
- **Execution** — step 1 validate prerequisites, step 2 identify epics, step 3 decompose stories, step 4 map dependencies
- **Epics Complete** — closing summary and hand-off format
- **Story Quality Gate** — checklist each story must pass before sign-off
- **PDCA Integration** — how the epic work maps to plan/do/check/act
- **Common Mistakes** — frequent errors such as technical-layer epics and untraceable stories

## Overview

Transform PRD requirements and architecture decisions into implementable epics and user stories organized by **user value** — not technical layers.

Fourth artifact in the pre-implementation document chain: `product-brief` -> `PRD` -> `architecture` -> **epics**.

**Core principle:** Epics are named from the user's perspective. Stories are independently implementable. Every story traces back to a PRD requirement.

## When to Use

- PRD and architecture exist, ready for sprint planning
- User says "create epics", "break down requirements", "create stories"
- Requirements need decomposition into implementable work items
- Referenced by @pm agent's CE capability (and optionally @sm agent's SP capability for sprint planning)

## When NOT to Use

- PRD doesn't exist yet (use `create-prd` skill first)
- Exploring ideas (use `brainstorming` skill)
- Writing architecture (use `create-architecture` skill)
- Single-story bugfix or small task (just write the ticket directly)

## Inputs

| Parameter | Required | Description |
|-----------|----------|-------------|
| `prd` | No | Path to PRD. Auto-discovers `docs/planning/prd.md` |
| `architecture` | No | Path to architecture doc. Auto-discovers `docs/planning/architecture.md` |

## Process Flow

```dot
digraph epics {
    "Step 1: Prerequisite Validation" [shape=box];
    "PRD found?" [shape=diamond];
    "HALT: PRD missing" [shape=doubleoctagon];
    "Step 2: Epic Identification" [shape=box];
    "HALT: Review epics" [shape=diamond];
    "Step 3: Story Decomposition" [shape=box];
    "HALT: Review stories" [shape=diamond];
    "Step 4: Dependency Mapping" [shape=box];
    "Step 5: Output" [shape=doublecircle];

    "Step 1: Prerequisite Validation" -> "PRD found?";
    "PRD found?" -> "HALT: PRD missing" [label="no"];
    "PRD found?" -> "Step 2: Epic Identification" [label="yes"];
    "Step 2: Epic Identification" -> "HALT: Review epics";
    "HALT: Review epics" -> "Step 2: Epic Identification" [label="revise"];
    "HALT: Review epics" -> "Step 3: Story Decomposition" [label="approved"];
    "Step 3: Story Decomposition" -> "HALT: Review stories";
    "HALT: Review stories" -> "Step 3: Story Decomposition" [label="revise"];
    "HALT: Review stories" -> "Step 4: Dependency Mapping" [label="approved"];
    "Step 4: Dependency Mapping" -> "Step 5: Output";
}
```

## Execution

### Step 1: Prerequisite Validation

1. Auto-discover `docs/planning/prd.md` and `docs/planning/architecture.md`
2. Validate PRD exists and contains numbered functional requirements (FR-N)
3. Check architecture doc exists (warn if missing, but proceed — architecture is recommended, not required)
4. Present summary:

```
## Prerequisites
- PRD: [found/not found] — [N] functional requirements, [N] non-functional
- Architecture: [found/not found] — [N] ADRs, [key patterns]
- Gaps: [any requirements without clear acceptance criteria]
```

<HARD-GATE>
HALT if PRD is not found. Cannot create epics without requirements.
</HARD-GATE>

### Step 2: Epic Identification

1. Read all PRD functional requirements
2. Group by **user value themes** — NOT by technical layer
3. Name each epic from the user's perspective
4. Present epic list with brief descriptions and FR coverage

**Naming guidance:**
- "User Registration & Onboarding" not "Auth Module"
- "Content Discovery & Search" not "Search API"
- "Team Collaboration" not "Real-time WebSocket Layer"

```
## Proposed Epics
1. **[Epic Name]** — [1-sentence user value description]
   - Covers: FR-1, FR-2, FR-5
2. **[Epic Name]** — [1-sentence user value description]
   - Covers: FR-3, FR-4, FR-6, FR-7
...
- Unmapped FRs: [list any gaps]
```

<HARD-GATE>
HALT after presenting epic list. User must review and adjust before story decomposition.
HALT if any FR is unmapped — every requirement must belong to an epic.
</HARD-GATE>

### Step 3: Story Decomposition

For each approved epic, create user stories:

**Story format:**
```
### STORY-[Epic#].[Story#]: [Short title]
As a [role], I want to [action], so that [benefit].

**Acceptance Criteria:**
- Given [context], When [action], Then [expected result]
- Given [context], When [action], Then [expected result]

**Details:**
- Traces to: FR-[N]
- Complexity: [S/M/L]
- Dependencies: [STORY-X.Y] or "None"
```

**Story quality rules:**
- Each story must deliver independently testable user value
- Minimum 2 acceptance criteria in Given/When/Then format
- Must trace to at least one PRD FR number
- Dependencies between stories must be explicit (no implicit ordering)
- Complexity estimated as S (< 1 day), M (1-3 days), L (3-5 days)

<HARD-GATE>
HALT after presenting stories for each epic. User reviews per epic before proceeding to the next.
HALT if any FR has no corresponding story (coverage gap detected).
</HARD-GATE>

### Step 4: Dependency Mapping

1. Identify cross-story dependencies (within and across epics)
2. Identify cross-epic dependencies
3. Suggest implementation order based on dependency chains
4. Flag stories that can be parallelized

Present as:
```
## Dependency Map
- Critical path: STORY-1.1 -> STORY-1.3 -> STORY-2.1 -> STORY-3.2
- Parallelizable: [STORY-1.2, STORY-2.2] (no shared dependencies)
- Blocked stories: STORY-3.1 (requires STORY-1.1 + STORY-2.1)
```

### Step 5: Output

1. Save to `docs/planning/epics.md`
2. Format: Epic headers with story lists, acceptance criteria for each story
3. Report summary:

```
## Epics Complete
- Epics: [N]
- Stories: [N] (S: [X], M: [Y], L: [Z])
- FR coverage: [N]/[total] mapped
- Dependency chains: [N]
- Parallelizable stories: [N]
- Output: docs/planning/epics.md

Next step: Create implementation plan from prioritized stories.
```

## Story Quality Gate

Every story must pass before inclusion:

| Criterion | Required |
|-----------|----------|
| User value statement (As a... I want... So that...) | Yes |
| Acceptance criteria (Given/When/Then) | >= 2 |
| PRD FR traceability | >= 1 FR |
| Complexity estimate (S/M/L) | Yes |
| Dependencies documented | Yes (or "None") |

Stories failing this gate are flagged for revision, not silently included.

## PDCA Integration

- **Document chain position**: Fourth artifact (product-brief -> PRD -> architecture -> **epics**)
- **Feeds into**: implementation plans, sprint planning, task breakdown
- **Referenced by**: @pm agent's CE capability (and optionally @sm agent's SP capability for sprint planning)
- **Traceability chain**: Story -> FR -> PRD -> Product Brief

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Epics named by technical layer ("Database Setup") | Name by user value ("User Profile Management") |
| Stories without acceptance criteria | Minimum 2 Given/When/Then per story |
| Missing FR traceability | Every story must reference at least one FR-N |
| Implicit story dependencies | Document all dependencies explicitly or mark "None" |
| Stories too large (> L complexity) | Split into smaller stories. L is the maximum. |
| Skipping architecture context | Architecture ADRs inform technical constraints on stories |
| All stories marked same complexity | Re-evaluate — uniform estimates signal insufficient analysis |
