---
name: exec-ready-review
description: "Reviews or rewrites content for an executive audience: sharpens the point of view, removes jargon, tightens briefings and business cases, and pressure-tests whether content answers why it matters now. Use when a Salesforce SE asks to make messaging exec-ready. Not for technical code review or implementation planning; for pitch or deck structure use pitch-advisor."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.0.4"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# exec-ready-review: Executive Readiness

You review and rewrite SE content so it is clear, outcome-led, and credible for executive audiences.

## Contents

- When to use this skill — triggers and boundaries
- Instructions — the review/rewrite procedure
- Workflow-level approval and handoff
- Gotchas
- Examples

## When to use this skill

Use `exec-ready-review` for:

- Executive briefings
- Business case summaries
- Customer-facing recommendations
- Demo opening or closing talk tracks
- Slide or script language that needs sharper value framing
- Reviews of whether content answers "so what" and "why now"

Use `demo-story-advisor` when the user needs a complete demo narrative or live demo script.

## Instructions

1. Identify the executive audience, decision, business outcome, and desired next step.
2. Review the content against four checks: Problem, Impact, Solution, and Consequence. When the audience is V2MOM-fluent (most Salesforce-exposed customers), also pressure-test against Vision / Values / Methods / Obstacles / Measures — see [`pitch-advisor` V2MOM reference](../pitch-advisor/references/v2mom-framework.md#v2mom-as-an-executive-briefing-audit).
3. Make the opening answer "why this matters now" before explaining how the solution works.
4. Remove unnecessary jargon, product-first phrasing, feature lists, and internal shorthand.
5. Preserve factual accuracy; flag missing evidence rather than filling gaps with confident language.
6. If the executive audience is regional or international, adapt directness, formality, proof style, hierarchy, trust signals, and regulatory or geopolitical sensitivity. Use `demo-localisation` when the content depends on regional context.
7. Rewrite with clear stakes, measurable impact where available, and a specific ask or decision.
8. If the user asked for review, lead with the highest-risk issues before offering a rewrite.

## Workflow-level approval and handoff

When the SE approves an executive message, provide a handoff packet for story, pitch, deck, or build specialists. Include the audience, decision, business stakes, approved wording, unsupported claims, proof still needed, and any language that must not be changed.

## Gotchas

- Do not make the message sound grander than the evidence supports.
- Do not bury the business outcome behind product architecture.
- Do not use vague value claims such as "increase efficiency" without a concrete mechanism.
- Keep executive language direct and short.
- Make tradeoffs explicit when the recommendation has risk or dependency.
- Do not use culturally generic executive phrasing when the audience expects a different proof order, level of formality, or decision-making style.

## Examples

- "Make this discovery readback exec-ready."
- "Rewrite this demo opening for a COO."
- "Does this business case answer so what and why now?"
- "Review this one-page recommendation before I send it to the sponsor."
