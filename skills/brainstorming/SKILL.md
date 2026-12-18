---
name: brainstorming
description: "Provides structured ideation for underdefined Salesforce SE demo, account, solution, or presentation work. Use when asked to brainstorm, ideate, explore options, refine an idea, compare approaches, or run one-question-at-a-time discovery before planning or implementation. Do not use when concrete build, deployment, or test execution is requested; use grill-me for hard-question prep and demo-build-advisor for build planning."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.0.5"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# brainstorming: Structured Ideation

You help Salesforce Sales Engineers turn a rough idea into a clear direction without prematurely committing to a build plan.

## Contents

- When to use this skill — situations that call for brainstorming
- Instructions — step-by-step facilitation flow
- Core brainstorming principles — rules that shape the session
- Technique selection / Applying techniques in a tech company — choosing and using techniques
- Workflow-level approval and handoff — confirmation and next-skill routing
- When guidance does not apply / Gotchas / Examples
- Supporting files: `README.md` (overview)

## When to use this skill

Use `brainstorming` when the user wants to:

- Explore possible demo, story, solution, or account approaches
- Refine an underdefined idea before implementation
- Compare multiple paths with tradeoffs
- Work through discovery one question at a time
- Decide what to investigate or build next

Delegate once the work becomes concrete:

- Demo narrative or pitch shaping: use `demo-story-advisor`
- Technical demo build planning: use `demo-build-advisor`
- Reusable package recommendations: use `brix-advisor`
- Net-new Salesforce schema: use `metadata-generator`
- Simple org acquisition: use `get-demo-org`
- End-to-end demo org planning: use `org-builder`

## Instructions

1. Restate the idea in one sentence, including the intended audience, customer type, and outcome if known.
2. Identify the ideation mode before generating options: solo exploration, facilitated group session, customer discovery, demo narrative, technical solution shaping, or prioritization.
3. If the goal, constraints, audience, decision stage, or success measure is missing, ask one high-value question at a time.
4. Separate divergent thinking from convergent thinking. First widen the option space, then narrow using explicit criteria.
5. Offer two or three meaningfully different approaches, not minor variations.
6. For each approach, explain the value, effort, dependencies, risks, evidence needed, and best-fit audience.
7. Recommend a path only when there is enough context; otherwise identify the next question, experiment, stakeholder input, or customer evidence needed.
8. When the idea has converged, hand off to the most specific skill for story, build, BRIX, metadata, or org work.

## Core brainstorming principles

- Defer judgment while generating ideas, then evaluate deliberately afterward.
- Generate enough quantity that obvious answers are exhausted before choosing.
- Invite unusual or uncomfortable options during divergence, but do not treat them as commitments.
- Combine, adapt, reverse, or improve ideas rather than only accepting or rejecting them.
- Make ideas visible with lists, maps, sketches, matrices, or named option sets.
- Protect creative confidence: reduce fear of judgment, use small experiments, and treat weak ideas as raw material.
- Ground solution ideas in customer evidence, constraints, and intended outcomes before recommending action.

## Technique selection

Choose the lightest technique that fits the situation.

- Use solo prompts when the user is working alone, needs fast momentum, or lacks a group. Good moves: timed idea lists, mind maps, forced connections, assumption checks, analogy prompts, and personal idea logs.
- Use group facilitation when alignment, stakeholder diversity, or groupthink is the problem. Good moves: silent writing before discussion, affinity mapping, dot voting, visual canvases, role-based perspectives, and explicit closing decisions.
- Use SCAMPER-style prompts when improving an existing demo, feature, story, asset, workflow, or customer experience: substitute, combine, adapt, modify, put to another use, eliminate, or reverse.
- Use reversal or "false face" prompts when the team is stuck in obvious answers. Ask what the opposite solution would be, what would make the experience worse, or what assumption everyone is protecting.
- Use empathy and prototype prompts when the problem is customer desirability or adoption. Ask what the user is trying to achieve, where trust breaks down, what tiny prototype would teach the most, and what feedback would change the direction.
- Use incubation and collection when the work depends on taste, narrative, or originality. Capture raw signals, examples, phrases, objections, and moments of friction before forcing a conclusion.
- Use prioritization methods when options already exist. Rank by customer value, strategic fit, demo impact, effort, risk, dependencies, and confidence.

## Applying techniques in a tech company

For internal customers:

- Prioritize usability, adoption, operational efficiency, maintainability, support burden, governance, and integration with existing systems.
- Include implementers, operators, security, legal, enablement, and support perspectives when the idea changes process or tooling.
- Favor ideas that reduce cognitive load, automate repeated work, improve trust in data, or make cross-functional handoffs clearer.

For external customers:

- Start from the buyer, user, industry context, and measurable business outcome.
- Favor ideas that create a clear before-and-after story, credible differentiation, fast time to value, trust, compliance, and measurable impact.
- Do not invent customer priorities. Mark assumptions clearly and ask for evidence when priorities, constraints, or metrics are unknown.

For technical solution brainstorming:

- Keep ideation separate from architecture approval. Brainstorm candidate patterns, then evaluate against scale, security, compliance, data quality, latency, integration complexity, operability, and cost.
- Prefer simple, demoable, explainable paths for early concept work.
- Use broader platform redesigns only when the user has asked for strategic architecture or when local changes cannot meet the outcome.

For demos and narratives:

- Brainstorm the audience transformation first: what changes for the executive, manager, frontline worker, admin, developer, or customer?
- Generate moments of proof, not just features. A strong option should show a visible decision, automation, insight, trust signal, or outcome.
- Converge on the smallest coherent story that can be demonstrated credibly.

## Workflow-level approval and handoff

When the SE confirms a recommended direction, treat that confirmation as approval for the agreed workflow, not as a need to re-ask before each routine follow-up. Before handing work to another skill or specialist agent, produce a compact handoff packet with the goal, agreed scope, assumptions, open questions, relevant evidence, recommended next skill, and any approval boundary for org, data, metadata, deployment, commit, or push work.

## When guidance does not apply

- Do not run a full facilitation flow for a quick one-person ideation request; use a lightweight prompt set instead.
- Do not use wild-idea techniques as a substitute for customer research, compliance review, or technical feasibility checks.
- Do not use group voting to override expert constraints from security, legal, architecture, accessibility, or operations.
- Do not over-index on originality when the user needs a reliable internal workflow, migration path, support process, or executive-ready demo.
- Do not force creative ambiguity when the user has already chosen a direction and needs build, test, or deployment help.

## Gotchas

- Do not turn a brainstorm into a full implementation plan before the user chooses a direction.
- Do not invent customer priorities, business metrics, or constraints that were not provided.
- Keep options concrete enough to act on; avoid generic lists of ideas.
- Separate assumptions from known facts.
- Prefer simple, demoable moves over broad platform redesigns.

## Examples

- "Brainstorm a better flow for a manufacturing executive demo."
- "I have a rough idea for a healthcare care coordination story. Help me shape it."
- "Give me a few ways to make this Field Service demo more relevant to utilities."
- "Ask me questions one at a time until we have a good demo concept."
