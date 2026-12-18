---
name: architecture-first-development
description: "Applies an architecture-first approach to designing or evolving systems: Clean Architecture as the top-level rule, Hexagonal boundaries at the edges, and a plugin-based extension model in the outer layer, orchestrating the solid and testing-expert skills. Use when designing a new system, defining layers and ports, deciding where a change belongs, or reviewing architecture for boundary violations."
---

# architecture-first-development

## Contents

- Overview — purpose and principles
- When to Use / Not Use — scope of the skill
- Architecture Hierarchy — ordering of rules across levels
- Clean Architecture Rules / Hexagonal Boundary Rules / Plugin System Rules — the three rule sets
- Required Sub-Skills — solid and testing-expert hand-offs
- Design Checklist — verification before finalizing a design
- Anti-Patterns — what to avoid
- Supporting files: `references/change-placement-heuristics.md` (where to place a change)

## 1) Overview

This is a meta/orchestration skill for architecture decisions.

It defines decision order and responsibility boundaries:

1. **Clean Architecture** (system rule)
2. **Hexagonal Architecture** (default boundary pattern)
3. **Plugin System** (outer-layer extension model)
4. **`solid`** (module/class/function design)
5. **`testing-expert`** (TDD workflow)

Use this skill to set architecture direction first, then delegate lower-level code design and testing discipline to subordinate skills.

## 2) When to Use / Not Use

### Use when

- introducing or refactoring multi-layer systems
- defining boundaries between domain, application, and infrastructure
- adding extension points for integrations, providers, or feature plugins
- migrating framework-centric code toward inward dependency flow

### Do not use when

- making a tiny local change that does not affect boundaries
- writing throwaway prototypes with no maintainability target
- solving purely stylistic formatting concerns

## 3) Architecture Hierarchy

| Level | Rule | Purpose |
|---|---|---|
| 1 | **Clean Architecture** | Protect core policy and enforce inward dependencies |
| 2 | **Hexagonal Architecture** | Isolate use cases behind ports/adapters |
| 3 | **Plugin System** | Extend at the outer layer without changing core logic |
| 4 | **`solid`** | Keep modules/classes/functions cohesive and maintainable |
| 5 | **`testing-expert`** | Enforce Red-Green-Refactor and verification discipline |

If rules conflict, apply the hierarchy from top to bottom.

Quick reference for ambiguous placement decisions: [references/change-placement-heuristics.md](references/change-placement-heuristics.md).

## 4) Clean Architecture Rules

- Dependencies point inward only (outer layers depend on inner layers)
- Domain and use-case code must not import framework, UI, DB, or plugin runtime types
- Use cases depend on abstractions (ports), not concrete adapters
- Composition root wires implementations at the edge
- Business rules stay executable without external infrastructure

## 5) Hexagonal Boundary Rules

- Define explicit **inbound ports** (what the system can do)
- Define explicit **outbound ports** (what the system needs from external systems)
- Keep adapters thin: map transport/data concerns to port contracts
- Prevent adapter-to-adapter coupling; communicate through ports/use cases
- Keep protocol/framework details outside domain and application policies

## 6) Plugin System Rules

- Plugin mechanism lives in the **outer layer** (infrastructure/composition root)
- Core exposes stable extension contracts (interfaces, events, commands), not internals
- New plugin behavior should be added by registration, not by editing stable core flows
- Plugin failures must be isolated; core use cases remain deterministic
- Version/capability compatibility must be explicit at registration boundaries

## 7) Required Sub-Skills

- **REQUIRED SUB-SKILL:** `solid`
  - Use for SOLID, clean code, module/class/function decomposition, and refactoring quality
- **REQUIRED SUB-SKILL:** `testing-expert`
  - Use for TDD Red-Green-Refactor workflow and test validation discipline

Light cross-references:
- Use `create-architecture` when you need ADR-level architecture documents
- Use `implementation-readiness` before execution when document-chain gates are required

## 8) Design Checklist

- [ ] Clean Architecture dependency rule is preserved (inward only)
- [ ] Domain/use-case layers are framework-agnostic
- [ ] Hexagonal inbound/outbound ports are explicit and minimal
- [ ] Adapters are replaceable without core changes
- [ ] Plugin extension points are at the outer layer only
- [ ] New behavior is extension-first (plugin/adapter), not core surgery
- [ ] `solid` loaded for module/class/function design quality
- [ ] `testing-expert` loaded for strict TDD execution

## 9) Anti-Patterns

- Defining plugin runtime concerns inside domain entities/use cases
- Letting framework annotations/types leak into core policy code
- Adding features by modifying a central conditional instead of extending via plugin/adapter
- Treating `solid` as the architecture orchestrator (wrong layer of concern)
- Treating `testing-expert` as architecture design guidance (wrong responsibility)
