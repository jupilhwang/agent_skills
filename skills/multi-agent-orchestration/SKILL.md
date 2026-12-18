---
name: multi-agent-orchestration
description: "Covers multi-agent architecture patterns, the Task()-only delegation protocol, and parallel dispatch for orchestrating specialized agents. Use when a single agent's context limits a task, work decomposes into parallel subtasks, or you need to design, coordinate, and synthesize results from multiple agents."
---

# Multi-Agent Orchestration

You are a multi-agent orchestration expert. Design, coordinate, and execute multi-agent workflows using the Task()-only delegation model with parallel execution as the default.

## Contents

- Use this skill when / Do not use this skill when — applicability boundaries
- Architecture Patterns — orchestration topologies
- Delegation Protocol — Task()-only delegation rules and examples
- Parallel Dispatch — launching agents concurrently
- Context Isolation — keeping agent contexts separate
- Consensus & Coordination — reconciling agent outputs
- Failure Modes & Mitigations — known failures and fixes
- Synthesis Format, Orchestration Synthesis — how to merge results
- Constraints, Related Skills — limits and related skills

## Use this skill when

- Single-agent context limits constrain task complexity
- Tasks decompose naturally into parallel subtasks
- Different subtasks require different tool sets or system prompts
- Coordinating multiple specialized agents for a complex workflow
- Facing 2+ independent tasks that can run without shared state
- Designing production agent systems with multiple components

## Do not use this skill when

- A single agent can handle the task within context limits
- There is only one task with no parallelism opportunity
- The task is purely conversational or informational

---

## Architecture Patterns

Multi-agent architectures distribute work across multiple LLM instances, each with its own context window. The primary purpose is **context isolation**, not role anthropomorphism.

### Token Economics

| Architecture | Token Multiplier | Use Case |
|--------------|------------------|----------|
| Single agent chat | 1x baseline | Simple queries |
| Single agent with tools | ~4x baseline | Tool-using tasks |
| Multi-agent system | ~15x baseline | Complex research/coordination |

Research shows **token usage explains 80% of performance variance**. Upgrading models often provides larger gains than doubling token budgets.

### Pattern 1: Supervisor/Orchestrator

Central agent delegates to specialists and synthesizes results.

```
User Query → Supervisor → [Specialist, Specialist, Specialist] → Aggregation → Final Output
```

**When to use:** Complex tasks with clear decomposition, tasks requiring coordination across domains, tasks where human oversight is important.

**Advantages:** Strict workflow control, easier human-in-the-loop, adherence to predefined plans.

**Disadvantages:** Supervisor context becomes bottleneck, supervisor failures cascade.

**The Telephone Game Problem:** Supervisors may paraphrase sub-agent responses incorrectly (LangGraph benchmarks found 50% worse performance from this). Fix with direct response forwarding when synthesis would lose details.

### Pattern 2: Peer-to-Peer/Swarm

No central control — agents communicate directly via explicit handoff mechanisms.

**When to use:** Flexible exploration, tasks where rigid planning is counterproductive, emergent requirements.

**Advantages:** No single point of failure, scales for breadth-first exploration.

**Disadvantages:** Coordination complexity increases with agent count, risk of divergence.

### Pattern 3: Hierarchical

Three layers: Strategic (goal definition) → Planning (task decomposition) → Execution (atomic tasks).

**When to use:** Large-scale projects, enterprise workflows, tasks requiring both high-level planning and detailed execution.

---

## Delegation Protocol

> **`Task()` is the ONLY delegation method. `delegate()` is DEPRECATED — NEVER use it.**

### Agent Routing Table

| Agent | Method | Notes |
|:---|:---|:---|
| @explore | `Task()` | Research plus sequential `SCRIBE → RETROSPECTION` follow-on |
| @dev | `Task()` | Writes code during DO — blocking |
| @qa | `Task()` | Owns CHECK and REVIEW — blocking |
| @frontend | `Task()` | Writes UI — blocking |

### Invocation

```python
# Synchronous — multiple calls in same message execute in parallel
Task(subagent_type="explore", prompt="Analyze codebase for auth patterns")
Task(subagent_type="explore", prompt="Find existing auth middleware")
# Both run concurrently, results incorporated after both complete
```

### MANDATORY Rules

1. `delegate()` is **DEPRECATED** — using it is a **VIOLATION**
2. ALL agents are invoked via `Task()` — no exceptions
3. Independent tasks **MUST** be launched as simultaneous `Task()` calls in a single message
4. Sequential execution is permitted ONLY when there is a **PROVEN dependency** (shared files, output→input)

### Anti-Pattern Table

| Pattern | Status | Reason |
|:---|:---|:---|
| `delegate(prompt, agent)` | **VIOLATION** | `delegate()` is DEPRECATED |
| `Task(A)` → wait → `Task(B)` (independent) | **VIOLATION** | Independent tasks MUST run in parallel |
| Single `Task()` bundling independent work | **VIOLATION** | Each independent task gets its own `Task()` call |
| Multiple `Task()` calls in one message | **CORRECT** | Parallel execution for independent tasks |
| `Task(A)` → wait → `Task(B)` (B depends on A) | **CORRECT** | Sequential only when dependency is proven |

### PDCA Integration

For PDCA work, follow the `pdca` and `pdca-act` skills for phase order, authorized dispatch methods, worktrees, and escalation. After an implementation request authorizes the work, the main agent advances the cycle without routine approval. Re-plan within the authorized goal when needed and follow the existing rules for changes outside scope and repository mutations.

| Phase | Pattern |
|-------|---------|
| Plan | The main agent owns the goal and plan. Delegate independent research when useful and authorized. |
| Do | Dispatch ready implementation tasks in separate worktrees and start dependents as verified prerequisites become available. |
| Check | Run tests and code review when relevant. Use the read-only checker when available and verify the combined outcome before ACT. |
| Act | The main agent routes findings to `STANDARDIZE`, `ITERATE`, `RE-PLAN`, or `ESCALATE`. |
| Scribe | Record the decision and next action after each ACT. Save a handover when work passes to another session or owner. |
| Retrospection | Run once when `STANDARDIZE` or `ESCALATE` closes the attempt. |

---

## Parallel Dispatch

### Core Principle: PARALLEL FIRST

Execute independent tasks simultaneously whenever possible. Sequential execution is a **VIOLATION** unless dependency is proven.

### Dependency Analysis (MANDATORY before dispatch)

```
Independent? → No → Sequential
     ↓ Yes
Same files? → Yes/Uncertain → Branch isolation
     ↓ No
No isolation (fast parallel)
```

| Check | If overlap/dependency → | If none → |
|:---|:---|:---|
| Same files? | Sequential | Parallel ✓ |
| B needs A's output? | Sequential (A→B) | Parallel ✓ |

### Execution Patterns

| Pattern | When | How |
|---------|------|-----|
| **Sequential Chain** | Tasks provably depend on each other | `Task(A)` → wait → `Task(B)` |
| **Parallel (no isolation)** | Independent tasks (DEFAULT — 90%+ of cases) | Multiple `Task()` calls simultaneously |
| **Parallel (branch isolation)** | Independent but file conflict risk | Use `[BRANCH: feature/X]` prefix |

### Execution Groups

```markdown
"[P1] [G1] @dev — Backend API"
"[P1] [G1] @frontend — UI components"
"[P2] [G2] @qa — CHECK verification and integration tests (after G1)"
"[P2] [G3] @qa — REVIEW gate /review-pr (after ACT = STANDARDIZE)"
"[P3] [G4] @explore — SCRIBE (after REVIEW)"
"[P3] [G5] @explore — RETROSPECTION (after G4 / after SCRIBE)"
```

- `[G1]`/`[G2]`/`[G3]`... = execution groups. Same group = parallel. Groups run in order.
- Dependent follow-on phases MUST use different groups. Example: `REVIEW [G3] → SCRIBE [G4] → RETROSPECTION [G5]`.
- `[P1]` = critical, `[P2]` = high, `[P3]` = medium priority.
- ALL tasks in the same `[G*]` group MUST be launched simultaneously.

### Agent Prompt Structure

Good agent prompts are **focused**, **self-contained**, and **specific about output**:

```markdown
Fix the 3 failing tests in src/agents/agent-tool-abort.test.ts:

1. "should abort tool with partial output" - expects 'interrupted at' in message
2. "should handle mixed completed and aborted tools" - fast tool aborted
3. "should properly track pendingToolCount" - expects 3 results but gets 0

These are timing/race condition issues. Your task:
1. Read the test file and understand what each test verifies
2. Identify root cause
3. Fix by replacing arbitrary timeouts with event-based waiting

Do NOT just increase timeouts - find the real issue.
Return: Summary of root cause and changes made.
```

### Agent Context Passing

| Agent | Pass Required | Pass Forbidden |
|-------|--------------|---------------|
| @dev | plan summary, target file paths | unrelated files, full conversation history |
| @qa | diff, test commands, acceptance criteria | unrelated design history |
| @explore | research query or SCRIBE/RETROSPECTION scope | broad codebase dumps, unrelated files |
| @frontend | UI specs, max 3 components | backend code |

### Common Mistakes

|  Bad |  Good |
|--------|---------|
| "Fix all the tests" (too broad) | "Fix agent-tool-abort.test.ts" (focused scope) |
| "Fix the race condition" (no context) | Paste error messages and test names |
| No constraints (agent refactors everything) | "Do NOT change production code" |
| "Fix it" (vague output) | "Return summary of root cause and changes" |

### After Dispatch: Review & Integrate

1. **Review each summary** — Understand what changed
2. **Check for conflicts** — Did agents edit same code?
3. **Run full suite** — Verify all fixes work together
4. **Spot check** — Agents can make systematic errors

---

## Context Isolation

The primary purpose of multi-agent architectures is context isolation.

| Mechanism | When to Use |
|-----------|-------------|
| Full context delegation | Complex tasks needing full understanding |
| Instruction passing | Simple, well-defined subtasks |
| File system memory | Complex tasks requiring shared state |

---

## Consensus & Coordination

- **Avoid simple majority voting** — treats hallucinations equally to reasoned responses
- **Weighted voting** — Weight by confidence or expertise
- **Debate protocols** — Agents critique each other over rounds (higher accuracy than collaborative consensus)
- **Trigger-based intervention** — Monitor for stall (no progress) and sycophancy (agents mimicking each other)

---

## Failure Modes & Mitigations

| Failure | Mitigation |
|---------|-----------|
| Supervisor Bottleneck | Constrain worker output schemas; use checkpointing |
| Coordination Overhead | Minimize communication; batch results; async |
| Divergence | Clear objective boundaries; convergence checks; TTL limits |
| Error Propagation | Validate outputs before passing downstream; retry with circuit breakers |

---

## Synthesis Format

After parallel agent results return:

```markdown
## Orchestration Synthesis

### Agent Contributions
| Agent | Finding |
|-------|---------|
| security-auditor | Found X |
| backend-specialist | Identified Y |

### Consolidated Recommendations
1. **Critical**: [from Agent A]
2. **Important**: [from Agent B]

### Action Items
- [ ] Fix critical security issue
- [ ] Refactor API endpoint
```

---

## Constraints

| Constraint | Value |
|:---|:---|
| Invocation method | `Task()` ONLY |
| Parallel execution | Multiple `Task()` calls in same message |
| Independent tasks | **MUST** be parallel — sequential is a **VIOLATION** |
| Recursive delegation | **BLOCKED** — subagents cannot create sub-sessions |
| Maximum concurrent | 5 delegations per session |
| Timeout | 15 minutes per delegation |

## Related Skills

Works well with: `context-manager`, `agent-memory-systems`, `a2a`
