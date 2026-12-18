# Architecture: {title}

## 1. System Overview

- **Architecture Style**: {monolith | microservices | serverless | hybrid}
- **Key Constraints**: {from PRD NFRs and technical analysis}

### Component Diagram

```mermaid
graph TD
    subgraph "System Boundary"
        A[Component A] --> B[Component B]
        B --> C[Component C]
    end
    D[External System] --> A
```

## 2. Components

### {Component Name}

- **Responsibility**: {single responsibility description}
- **Interfaces**: {exposed APIs or events}
- **Dependencies**: {what this component depends on}
- **Technology**: {specific tech choice, reference ADR if applicable}

## 3. Architecture Decision Records

### ADR-1: {title}

- **Status**: Accepted | Proposed | Deprecated
- **Context**: {why this decision was needed}
- **Decision**: {what was decided}
- **Options Considered**:
  1. {option A} — Trade-offs: {pros/cons}
  2. {option B} — Trade-offs: {pros/cons}
  3. {option C} — Trade-offs: {pros/cons}
- **Rationale**: {why this option was chosen}
- **Consequences**: {what this means for implementation}
- **PRD Reference**: {requirement ID or section}

## 4. Data Model

### Entities

| Entity | Key Fields | Relationships |
|--------|-----------|---------------|
| {name} | {fields}  | {relations}   |

### Data Flow

```mermaid
flowchart LR
    Source --> Processing --> Storage --> Presentation
```

## 5. API/Interface Design

### {Interface Name}

- **Type**: REST | GraphQL | gRPC | Event
- **Contract**: {method, endpoint, request/response shape}
- **Authentication**: {auth requirement}
- **Error Handling**: {error response format and codes}

## 6. Cross-Cutting Concerns

- **Authentication**: {strategy and ADR reference}
- **Logging/Monitoring**: {approach}
- **Error Handling**: {global patterns}
- **Security**: {key considerations}

## 7. Deployment

- **Environment**: {dev, staging, production}
- **Infrastructure**: {cloud provider, services}
- **CI/CD**: {pipeline approach}

*Generated from PRD: {prd_path or "N/A"} | Date: {YYYY-MM-DD}*
