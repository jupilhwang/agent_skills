---
name: create-architecture
description: "Creates an architecture design with explicit technical decisions and ADRs from a PRD. Use when designing system architecture after the PRD or when the user requests architecture documentation."
---

# Creating Architecture Documents

## Contents

- Overview / When to Use / When NOT to Use — purpose and scope
- Inputs — required upstream documents
- Process Flow / Execution — how the architecture is produced
- Context Summary — summary of context gathered
- Architecture Complete — completion output
- HALT Conditions / PDCA Integration
- Common Mistakes
- Supporting files: `architecture-template.md` (document template)

## Overview

Create comprehensive architecture documentation through collaborative peer discussion, making technical decisions explicit through Architecture Decision Records (ADRs). This ensures AI agents implement consistently against validated design choices.

This is a partnership, not a client-vendor relationship. Propose options with trade-offs; the user makes final decisions.

<HARD-GATE>
Do NOT skip ADRs for "obvious" decisions. Every significant technical choice gets an ADR. If you think a decision is obvious, it still needs documented rationale — "obvious" choices are where hidden assumptions live.
</HARD-GATE>

## When to Use

- Designing system architecture for a new project or feature
- PRD exists and needs technical realization
- User asks for architecture documentation, ADRs, or system design
- Third artifact in the pre-implementation document chain (after product-brief and PRD)

## When NOT to Use

- Quick bugfixes or small changes (no architecture decisions involved)
- Pure UI/UX work with no backend or system-level decisions
- Existing architecture doc just needs minor updates (edit directly)

## Inputs

| Parameter | Required | Description |
|-----------|----------|-------------|
| `prd` | No | Path to PRD. Auto-discovers `docs/planning/prd.md` |
| `topic` | No | System/feature description if no PRD exists |

At least one of `prd` or `topic` must be provided.

## Process Flow

```dot
digraph architecture {
    "Step 1: Load Context" [shape=box];
    "Step 2: High-Level Architecture" [shape=box];
    "HALT: Discuss overview" [shape=diamond];
    "Step 3: ADRs" [shape=box];
    "HALT: Per ADR approval" [shape=diamond];
    "Step 4: Data Model" [shape=box];
    "HALT: Validate model" [shape=diamond];
    "Step 5: API/Interface Design" [shape=box];
    "Step 6: Generate Output" [shape=box];
    "Done" [shape=doublecircle];

    "Step 1: Load Context" -> "Step 2: High-Level Architecture";
    "Step 2: High-Level Architecture" -> "HALT: Discuss overview";
    "HALT: Discuss overview" -> "Step 2: High-Level Architecture" [label="revise"];
    "HALT: Discuss overview" -> "Step 3: ADRs" [label="approved"];
    "Step 3: ADRs" -> "HALT: Per ADR approval";
    "HALT: Per ADR approval" -> "Step 3: ADRs" [label="revise / next ADR"];
    "HALT: Per ADR approval" -> "Step 4: Data Model" [label="all ADRs approved"];
    "Step 4: Data Model" -> "HALT: Validate model";
    "HALT: Validate model" -> "Step 4: Data Model" [label="revise"];
    "HALT: Validate model" -> "Step 5: API/Interface Design" [label="approved"];
    "Step 5: API/Interface Design" -> "Step 6: Generate Output";
    "Step 6: Generate Output" -> "Done";
}
```

## Execution

### Step 1: Context Loading

1. Auto-discover `docs/planning/prd.md` and `docs/planning/product-brief.md`
2. Load existing codebase patterns (if any) — scan for frameworks, conventions, existing architecture
3. Identify technical constraints from PRD non-functional requirements
4. Summarize context and present to user:

```
## Context Summary
- PRD: [found/not found] — [key requirements]
- Existing codebase: [patterns detected]
- Technical constraints: [from NFRs]
- Key integration points: [external systems]
```

### Step 2: High-Level Architecture

1. Propose system overview: components, boundaries, data flow
2. For each major component: describe responsibility, interfaces, dependencies
3. Use Mermaid diagrams for component relationships and data flow
4. Present architecture style rationale (monolith, microservices, serverless, etc.)

**HALT** — Present overview for user discussion before proceeding.

### Step 3: Technical Decisions (ADRs)

For each significant decision point, create an ADR:

- **Decision**: What was decided
- **Context**: Why this decision was needed
- **Options Considered**: 2-3 alternatives with trade-offs
- **Rationale**: Why this option was chosen
- **Consequences**: What this means for implementation

Common decision areas (evaluate each, skip if not applicable):
- Language/framework selection
- Database technology and strategy
- API style (REST, GraphQL, gRPC)
- Authentication/authorization approach
- Deployment strategy
- State management
- Caching strategy
- Error handling patterns

**HALT** — After each ADR for user approval. Do not batch ADRs.

### Step 4: Data Model

1. Define key entities and relationships
2. Propose database schema (if applicable) with types and constraints
3. Document data flow between components
4. Identify data validation boundaries

**HALT** — Present data model for user validation.

### Step 5: API/Interface Design

1. Define key interfaces between components
2. Propose API contracts: endpoints, methods, payloads, status codes
3. Document error handling patterns and error response format
4. Define authentication/authorization per endpoint (if applicable)

### Step 6: Output

1. Load template: read `./architecture-template.md` from this skill directory
2. Generate architecture document populated with all approved decisions
3. Save to `docs/planning/architecture.md`
4. Report summary:

```
## Architecture Complete
- Components: [N]
- ADRs: [N]
- Interfaces: [N]
- Data entities: [N]
```

## HALT Conditions

Always HALT (stop and wait for user input) when:

- Step 2 overview is presented (discuss high-level direction)
- Each ADR in Step 3 (user decides on each technical choice)
- Step 4 data model is presented (validate entity design)
- Trade-offs are unclear or a decision is controversial
- A decision contradicts an existing PRD requirement

## PDCA Integration

- **Document chain position**: Third artifact (product-brief -> PRD -> **architecture**)
- **Feeds into**: implementation plans, epic creation, task breakdown
- **Referenced by**: @architect agent's CA (Continuous Architecture) capability
- **Traceability**: Each ADR should reference the PRD requirement(s) it addresses

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Skipping ADRs for "obvious" choices | Every significant decision gets an ADR. Document rationale. |
| Batching all ADRs at once | Present one at a time. Each needs individual user approval. |
| Architecture without PRD context | Always check for existing PRD/product-brief first. |
| Over-designing before validation | HALT at each gate. Don't design the whole system before checking direction. |
| Mixing architecture with implementation detail | Architecture = what and why. Implementation plan = how. |
| Ignoring existing codebase patterns | Scan codebase first. New architecture should align or explicitly break. |
