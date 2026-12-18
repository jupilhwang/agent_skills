---
name: implementation-readiness
description: "Validates that the PRD, architecture, and epics are complete and aligned before implementation begins. Use when running the final gate check before starting development or when the user requests a readiness validation."
---

# Implementation Readiness

## Contents

- Overview / When to Use / When NOT to Use — purpose and applicability
- Inputs — documents required
- Process Flow / Execution — validation steps and pass/fail outcome
- PDCA Integration — mapping to Plan/Do/Check/Act
- Common Mistakes — pitfalls

## Overview

Formal PASS/CONCERNS/FAIL gate check before implementation begins. Validates that all pre-implementation planning artifacts are complete, consistent, and aligned. Prevents premature implementation by catching gaps, contradictions, and missing requirements traceability.

Final gate in the pre-implementation document chain: `product-brief` -> `PRD` -> `architecture` -> `epics` -> **readiness check**.

**Core principle:** Never start coding until the plan is coherent. Finding a gap here costs minutes; finding it mid-implementation costs hours.

## When to Use

- All planning artifacts created and user wants to proceed to implementation
- User says "readiness check", "ready to implement?", "validate planning"
- Before transitioning from PLAN to DO phase in PDCA
- Referenced by @pm and @architect agents' IR (Implementation Readiness) capability

## When NOT to Use

- Planning artifacts are still being actively authored (run this after completion)
- Quick bug fixes or small changes without planning docs
- Retroactive validation of already-implemented features

## Inputs

| Parameter | Required | Description |
|-----------|----------|-------------|
| `docs_path` | No | Directory containing planning artifacts. Default: `docs/planning/` |
| `skip_artifacts` | No | List of artifacts to skip (e.g., `["architecture"]` for simple features) |

## Process Flow

```dot
digraph readiness {
    "Step 1: Document Discovery" [shape=box];
    "Missing PRD?" [shape=diamond];
    "FAIL: PRD Required" [shape=box, style=filled, fillcolor="#ffcccc"];
    "Step 2: Individual Validation" [shape=box];
    "Step 3: Cross-Artifact Alignment" [shape=box];
    "Step 4: Verdict" [shape=box];
    "HALT: Present verdict" [shape=doubleoctagon];
    "PASS" [shape=doublecircle];
    "CONCERNS" [shape=diamond];
    "User accepts?" [shape=diamond];
    "FAIL" [shape=box, style=filled, fillcolor="#ffcccc"];
    "Route to fix" [shape=box];

    "Step 1: Document Discovery" -> "Missing PRD?";
    "Missing PRD?" -> "FAIL: PRD Required" [label="yes"];
    "Missing PRD?" -> "Step 2: Individual Validation" [label="no"];
    "Step 2: Individual Validation" -> "Step 3: Cross-Artifact Alignment";
    "Step 3: Cross-Artifact Alignment" -> "Step 4: Verdict";
    "Step 4: Verdict" -> "HALT: Present verdict";
    "HALT: Present verdict" -> "PASS" [label="all clear"];
    "HALT: Present verdict" -> "CONCERNS" [label="minor gaps"];
    "HALT: Present verdict" -> "FAIL" [label="critical gaps"];
    "CONCERNS" -> "User accepts?" ;
    "User accepts?" -> "PASS" [label="accept risks"];
    "User accepts?" -> "Route to fix" [label="fix first"];
    "FAIL" -> "Route to fix";
}
```

## Execution

### Step 1: Document Discovery

Scan `docs/planning/` (or `docs_path`) for planning artifacts:

| Artifact | File | If Missing |
|----------|------|-----------|
| Product Brief | `product-brief.md` | WARNING — acceptable, brief is optional |
| PRD | `prd.md` | **FAIL** — PRD is mandatory for readiness |
| Architecture | `architecture.md` | CONCERN — may be OK for simple features |
| Epics | `epics.md` | CONCERN — may be OK if PRD is detailed enough |

Respect `skip_artifacts` parameter — skipped artifacts do not trigger FAIL or CONCERN.

**Report what was found:**

```
## Document Discovery
- Product Brief: [FOUND / MISSING (warning)]
- PRD: [FOUND / MISSING (FAIL)]
- Architecture: [FOUND / MISSING (concern) / SKIPPED]
- Epics: [FOUND / MISSING (concern) / SKIPPED]
```

If PRD is missing and not in `skip_artifacts`: **FAIL immediately** — no further validation needed.

### Step 2: Individual Artifact Validation

For each found artifact, validate completeness. Score each: **PASS** / **CONCERNS** / **FAIL**.

**PRD Checklist:**

- [ ] Functional Requirements present with unique IDs (FR-1, FR-2, ...)
- [ ] Each FR has testable acceptance criteria (Given/When/Then preferred)
- [ ] Non-Functional Requirements defined (NFR-1, NFR-2, ...)
- [ ] MoSCoW priorities assigned to all requirements
- [ ] No TBD, TODO, or placeholder text in requirements
- [ ] Out of Scope section exists

**Architecture Checklist** (if present):

- [ ] Architecture Decision Records (ADRs) exist for significant choices
- [ ] Component diagram or description with boundaries and responsibilities
- [ ] Data model defined (entities, relationships, types)
- [ ] API contracts or interface definitions present
- [ ] NFRs addressed in architecture decisions

**Epics Checklist** (if present):

- [ ] Stories have acceptance criteria (Given/When/Then format)
- [ ] All Must-have FRs from PRD are covered by at least one story
- [ ] Dependencies between stories or epics are mapped
- [ ] Stories are appropriately sized (not too large/vague)

**Scoring per artifact:**

| Score | Criteria |
|-------|----------|
| PASS | All checklist items satisfied |
| CONCERNS | 1-2 minor gaps (missing optional sections, minor TBDs) |
| FAIL | Missing required sections, unresolved TBDs in critical areas, no acceptance criteria |

### Step 3: Cross-Artifact Alignment

Check consistency across documents. Each check produces PASS, CONCERN, or FAIL.

**Requirements Traceability:**
- Every Must/Should FR in PRD maps to at least one epic story
- Flag any FR with no corresponding story as FAIL

**Architecture-Requirements Consistency:**
- NFRs referenced in architecture decisions
- Architecture components cover all major functional areas from PRD
- Flag contradictions between PRD constraints and architecture choices as FAIL

**Epic-Architecture Alignment:**
- Epic dependencies are consistent with architecture component boundaries
- Stories don't span multiple architecture components without explicit justification
- ADR decisions reflected in story technical notes

**Present alignment matrix:**

```
## Cross-Artifact Alignment
| Check                          | Status  | Details           |
|--------------------------------|---------|-------------------|
| FR -> Story coverage           | [status]| [N/M FRs covered] |
| NFR -> Architecture coverage   | [status]| [details]         |
| Epic deps vs component bounds  | [status]| [details]         |
| ADR -> Story consistency       | [status]| [details]         |
```

### Step 4: Verdict & Report

Aggregate all findings into an overall verdict.

**Overall Verdict Rules:**

| Condition | Verdict |
|-----------|---------|
| All artifacts PASS, all alignment checks PASS | **PASS** |
| No FAILs, but one or more CONCERNs | **CONCERNS** |
| Any artifact FAIL or any critical alignment FAIL | **FAIL** |

**Present full report:**

```
## Implementation Readiness Report

### Overall Verdict: [PASS / CONCERNS / FAIL]

### Artifact Scores
| Artifact     | Status   | Key Findings |
|--------------|----------|--------------|
| PRD          | [status] | [summary]    |
| Architecture | [status] | [summary]    |
| Epics        | [status] | [summary]    |

### Alignment
| Check                        | Status   | Gaps        |
|------------------------------|----------|-------------|
| FR -> Story traceability     | [status] | [details]   |
| NFR -> Architecture          | [status] | [details]   |
| Epic-Architecture alignment  | [status] | [details]   |

### Action Items (if CONCERNS or FAIL)
1. [Specific item to address]
2. [Specific item to address]

### Recommendation
- PASS: Proceed to implementation (DO phase)
- CONCERNS: [List concerns] — Accept and proceed, or fix first?
- FAIL: Fix these items before implementation:
  - [Item] → use `create-prd` / `create-architecture` / `create-epics` skill
```

<HARD-GATE>
HALT after presenting verdict. User must acknowledge before proceeding.
- On PASS: user confirms, proceed to DO phase
- On CONCERNS: user chooses to accept risks or fix first
- On FAIL: user must address items — do NOT proceed to implementation
</HARD-GATE>

## PDCA Integration

- **Document chain position**: Final gate (product-brief -> PRD -> architecture -> epics -> **readiness check**)
- **Gate function**: PLAN -> DO transition. This check must pass before implementation begins.
- **PASS**: Proceed to DO phase (TDD implementation)
- **CONCERNS**: User decides — proceed with documented risks, or fix first
- **FAIL**: Route back to the relevant skill (`create-prd`, `create-architecture`, `create-epics`)
- **Referenced by**: @pm and @architect agents' IR capability

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Running readiness check while still writing artifacts | Wait until all planned artifacts are complete |
| Treating CONCERNS as FAIL | CONCERNS are acceptable risks — user decides, not the tool |
| Skipping cross-artifact alignment | Individual artifact quality doesn't guarantee consistency |
| Auto-proceeding after FAIL | Always HALT on FAIL. User must explicitly address gaps |
| Requiring all artifacts for simple features | Use `skip_artifacts` for lightweight plans |
| Ignoring traceability (FRs without stories) | Unmapped requirements will be forgotten during implementation |
