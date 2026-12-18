# Change Placement Heuristics

Use this quick reference when deciding **where** a change should live.

## Decision Table

| If the change mainly... | Put it in... | Why |
|---|---|---|
| changes business invariants, policies, or core rules | **Domain** | Core policy must remain framework-independent |
| orchestrates a user/system action across domain objects | **Use case / application layer** | Use cases coordinate behavior, not transport or persistence |
| maps transport protocols or storage formats | **Adapter (hexagonal edge)** | External details should be isolated behind ports |
| adds optional integration behavior without changing core policy | **Plugin (outer layer)** | Extension should happen by registration, not core edits |
| spans mixed scope across domain/use-case/edge layers | **Split by highest affected rule first** | Mixed-scope changes stay clearer when the dominant architectural concern leads |
| wires concrete implementations together | **Composition root / infrastructure** | Dependency binding belongs at the outermost boundary |

## Fast Checks

1. Can this code run without framework/runtime/plugin dependencies?
   - **Yes** → likely domain/use-case
   - **No** → likely adapter/plugin/infrastructure
2. If I replace the DB/transport/provider, should this code stay unchanged?
   - **Yes** → keep inward (domain/use-case)
   - **No** → keep at the edge (adapter/plugin)
3. Am I extending behavior by adding a new registration unit?
   - **Yes** → plugin path is preferred
   - **No** → confirm core modification is truly required

## Red Flags (Wrong Placement)

- domain/use-case imports framework SDKs directly
- plugin lifecycle code appears inside core policy modules
- adding a provider requires editing core conditional dispatch blocks
- adapter concerns (HTTP/SQL/event schema) leak into domain entities
