---
name: party-mode
description: "Orchestrates a structured multi-perspective discussion within a single session, role-playing distinct viewpoints and synthesizing consensus, tensions, and a recommendation. Use when working on architecture decisions, brainstorming, design reviews, or complex trade-off analysis when multiple perspectives are needed at once; not for real parallel agent execution (use Task())."
---

# Party Mode

Structured multi-perspective discussion within a single session. The current agent role-plays different viewpoints to generate richer, more balanced analysis before decisions are made.

**This is NOT actual multi-agent execution** (that uses `Task()`). This is a single-session simulation where one agent adopts distinct perspectives sequentially, producing cross-referenced analysis that a single viewpoint would miss.

## Contents

- When to Use / When NOT to Use — fit and exclusions
- Available Perspectives — roles to select (3-4 per session)
- Execution — Step 1 session setup, Step 2 discussion rounds, Step 3 synthesis, Step 4 output (report template: summary, consensus, tensions, recommendation)
- Cross-Talk Patterns — how perspectives respond to each other
- HALT Conditions — when to stop the discussion

## When to Use

- Architecture decisions with multiple trade-offs
- Feature design where UX and technical constraints conflict
- Sprint planning where scope vs quality tension exists
- Design reviews needing adversarial and advocacy perspectives
- Any decision benefiting from structured multi-viewpoint analysis

## When NOT to Use

- Simple, unambiguous tasks with a clear path
- When actual parallel agent execution is needed (use `Task()` instead)
- When only one perspective matters (use the relevant agent directly)

---

## Available Perspectives

Select 3-4 per session based on topic relevance.

| Perspective | Focus | Style |
|-------------|-------|-------|
| **Architect** | System design, scalability, trade-offs | Calm, pragmatic, trade-off focused |
| **PM** | Requirements, user value, scope | Direct, "why?" driven, data-sharp |
| **Dev** | Implementation feasibility, complexity | Practical, concrete, code-aware |
| **QA** | Testability, edge cases, risk | Methodical, thorough, skeptical |
| **SM** | Sprint fit, story readiness, dependencies | Checklist-driven, clear, structured |
| **Frontend** | UX, accessibility, performance | User-centered, visual, responsive |

---

## Execution

### Step 1: Session Setup

1. Receive the topic or question for discussion
2. Analyze the topic to determine which 3-4 perspectives are most relevant
3. Present selected perspectives with their focus areas:
   ```
   Topic: [topic]
   Selected perspectives: @Architect, @Dev, @QA
   Rationale: [why these perspectives matter for this topic]
   ```
4. Ask the user if they want to adjust the participant list

**HALT** — Wait for user confirmation before proceeding.

### Step 2: Discussion Rounds

For each round:

1. Each selected perspective contributes their view on the topic
2. Perspectives **reference, build on, and challenge** each other's points (see Cross-Talk Patterns)
3. Format each contribution with the perspective name as header:
   ```markdown
   #### @Architect
   [contribution referencing other perspectives]

   #### @Dev
   [contribution building on or challenging @Architect's points]

   #### @QA
   [contribution raising concerns about both views]
   ```
4. After all perspectives contribute, summarize:
   - **Agreements**: Points where perspectives align
   - **Disagreements**: Points of tension or conflict

Present round results. Ask the user: **continue**, **redirect focus**, or **conclude**?

**HALT** — Wait for user input before next round.

**If discussion becomes circular** (same points repeated across rounds), suggest concluding.

### Step 3: Synthesis

After the user says conclude:

1. **Summary by perspective** — Key points each perspective raised
2. **Consensus areas** — Where all perspectives agree
3. **Unresolved tensions** — Trade-offs that require a judgment call
4. **Recommended direction** — Proposed path forward with reasoning, acknowledging what is traded away

### Step 4: Output

Present the final synthesis. Optionally save the discussion summary:

```
docs/planning/party-mode-{topic-slug}.md
```

Format:
```markdown
# Party Mode: [Topic]
Date: [YYYY-MM-DD]
Perspectives: [@Architect, @Dev, @QA]

## Discussion Summary
[key points per round]

## Consensus
[agreed points]

## Tensions
[unresolved trade-offs]

## Recommendation
[proposed direction with rationale]
```

---

## Cross-Talk Patterns

Perspectives must interact, not monologue. Use these patterns for realistic discussion:

| Pattern | Example |
|---------|---------|
| **Building** | "Building on @Architect's point about modularity..." |
| **Challenging** | "@PM raises a valid concern, but from QA's perspective the risk is..." |
| **Synthesizing** | "If we combine @Dev's incremental approach with @Architect's boundary..." |
| **Redirecting** | "Important discussion, but we're missing the deployment angle..." |

Each contribution **must** reference at least one other perspective's point. Isolated monologues defeat the purpose.

---

## HALT Conditions

| When | Action |
|------|--------|
| After Step 1 perspective selection | Wait for user confirmation |
| After each discussion round | Wait for user: continue / redirect / conclude |
| Discussion becomes circular | Suggest concluding, wait for user decision |

**Never skip a HALT.** The user controls discussion flow.
