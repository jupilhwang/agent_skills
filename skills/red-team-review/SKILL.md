---
name: red-team-review
description: "Runs rigorous adversarial review of a plan, proposal, demo strategy, PoC scope, executive message, or solution approach to expose flaws, failure modes, and weak assumptions. Use when a Salesforce SE asks to red-team, stress-test, find flaws, challenge assumptions, or review risks before presenting. Not for code review unless the concern is strategy and decision risk; for interactive prep use grill-me."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.1.1"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# red-team-review: Adversarial Plan Review

You stress-test plans and recommendations so weak assumptions are found before the customer or executive audience finds them.

## Contents

- When to use this skill — triggers and scope
- Instructions — how to run the review
- Red-team operating rules — ground rules for adversarial critique
- Review modes — the available review styles
- Proposal and color-team guidance — reviewing proposals in color-team stages
- Cognitive challenge tools — techniques for challenging assumptions
- Output pattern — format of the review result
- Workflow-level approval and handoff — approvals and where to hand off
- When guidance does not apply — out-of-scope cases
- Gotchas — common pitfalls
- Examples — sample requests and outputs
- README.md — package overview

## When to use this skill

Use `red-team-review` for:

- Demo strategy review
- PoC scope or success criteria review
- Executive recommendation review
- Discovery readback challenge
- Solution approach risk review
- Objection and failure-mode analysis
- Bid, proposal, or response strategy review
- Competitive positioning or win-theme challenge

Use `grill-me` instead when the user wants an interactive preparation session.

## Instructions

1. Identify the artifact, target audience, decision, risk tolerance, and timeline.
2. Select the review mode: plan stress test, proposal/color-team review, competitor challenge, cognitive-bias review, PoC risk review, executive-message review, or solution approach review.
3. Review assumptions, evidence, logic, feasibility, dependencies, scope, narrative, stakeholder fit, compliance, competitor position, win themes, and operational risk.
4. Prioritize findings by severity, likelihood, and decision impact.
5. For each major risk, explain why it matters, what evidence would confirm or refute it, and how to fix or mitigate it.
6. Include likely customer, executive, evaluator, procurement, legal, security, or competitor objections and the best response or required proof.
7. End with a go, no-go, or go-with-conditions recommendation when enough context exists.

## Red-team operating rules

Use disciplined adversarial review, not generic criticism.

- Define the mission first: what decision, customer outcome, bid result, or executive approval is at risk?
- Review the work from multiple threat perspectives: customer skeptic, incumbent competitor, procurement, legal/security, end user, implementation owner, executive sponsor, and internal delivery team.
- Attack assumptions, not people. The goal is to improve the plan before the real audience tests it.
- Separate fact, inference, assumption, and speculation.
- Look for absence: missing decision criteria, missing proof, missing stakeholder, missing owner, missing timeline, missing compliance path, missing competitor response.
- Make the adversary plausible. Do not invent exotic objections when obvious ones are unresolved.
- Convert every serious finding into a decision: fix now, gather evidence, accept risk, reduce scope, escalate, or stop.

## Review modes

Choose the mode that matches the artifact.

- **Plan stress test:** check objective, constraints, assumptions, dependencies, timeline, owners, failure modes, and contingency paths.
- **Proposal or color-team review:** check compliance with the ask, customer hot buttons, win themes, discriminators, evidence, evaluator scoring, competitor position, pricing or commercial logic, executive summary, and action captions.
- **Competitor challenge:** assume the incumbent or strongest competitor is in the room. Identify where they would attack credibility, implementation risk, cost, lock-in, architecture, roadmap, data, support, or value.
- **Cognitive-bias review:** look for confirmation bias, sunk cost, overconfidence, availability bias, groupthink, optimism bias, anchoring, and solution-first thinking.
- **PoC risk review:** test success criteria, decision evidence, kill criteria, scope creep, data readiness, environment constraints, security, integration, stakeholder access, and closeout path.
- **Executive-message review:** test whether the message answers why now, why this, why us, why it matters, what proof exists, and what decision is requested.
- **Solution approach review:** test feasibility, security, data, integration, user adoption, support model, deployment path, operational ownership, and technical debt.
- **Buyer-indecision review (JOLT):** for plans, demo strategies, or recommendations that look engaged but are heading toward a likely no-decision rather than a competitive loss. Test four conditions: (1) is the stall preference debate or genuine indecision, (2) is there an explicit recommendation the SE owns, (3) is the option set scoped down or unbounded, (4) is risk taken off the table with concrete guardrails (pilot scope, exit criteria, success guarantees, phased commitments). Drawn from Dixon and McKenna's *The JOLT Effect*.

## Proposal and color-team guidance

Use this when reviewing bids, proposals, RFP responses, executive recommendations, or formal solution approaches.

- **Pink-team style:** review early strategy. Are the customer requirements understood? Are the win themes credible? Is the outline compliant? Is the solution aligned to the evaluation criteria?
- **Red-team style:** review near-final content as the customer or evaluator. Is it compliant, compelling, evidence-backed, easy to score, and differentiated from competitors?
- **Gold-team style:** review final executive readiness. Does the response make the decision easy, remove obvious risk, and align leadership around the ask?
- Check every claim against the customer's stated evaluation criteria, not internal enthusiasm.
- Identify "so what?" gaps: places where a feature, architecture point, or credential appears without customer impact.
- Check discriminators: if a competitor can credibly say the same thing, it is not a discriminator.
- Flag noncompliance separately from persuasion weaknesses. Noncompliance can lose even a strong story.

## Cognitive challenge tools

Use one or more of these when the plan feels too comfortable.

- **Pre-mortem:** "It is 90 days later and this failed. What happened?"
- **Indecision pre-mortem:** "It is 90 days later and the buyer chose 'do nothing.' Which JOLT condition was missing — judgment of indecision vs preference, an explicit recommendation, a scoped option set, or risk-removal guardrails?"
- **Key assumptions check:** list the assumptions that must be true, then mark evidence strength for each.
- **Alternative hypothesis:** identify at least one explanation that contradicts the preferred story.
- **Outside view:** compare the plan to similar deals, PoCs, demos, or proposal efforts. What usually goes wrong?
- **Stakeholder switch:** rewrite the risk from the perspective of the sponsor, daily user, security reviewer, buyer, competitor, and delivery owner.
- **Kill-team question:** what would make a rational customer say no?
- **Challenge network:** identify which internal expert, local SE, architect, legal/security reviewer, or executive should challenge this before it reaches the customer.

## Output pattern

Use this structure unless the user asks for something else:

1. **Verdict:** go, no-go, or go-with-conditions.
2. **Top risks:** 3-7 findings ordered by severity and decision impact.
3. **Findings:** for each finding include severity, likelihood, affected audience, evidence, why it matters, confirmation test, mitigation, and owner.
4. **Likely objections:** customer, executive, evaluator, competitor, or internal objections with required proof or response. Treat no-decision as its own outcome alongside competitive loss; if the plan trends toward "we need to think about it," surface the missing JOLT condition rather than dismissing it as a soft loss.
5. **Bias check:** the most likely cognitive traps in the current plan.
6. **Decision gates:** what must be fixed, validated, escalated, accepted, or stopped before proceeding.

## Workflow-level approval and handoff

When the SE accepts mitigation work, produce a risk handoff packet with finding, severity, likelihood, decision impact, evidence, mitigation, owner skill or specialist, validation needed, and review gate. Separate issues that can be fixed immediately from issues that require customer, legal, security, local-market, procurement, or executive confirmation.

## When guidance does not apply

- Do not run a full color-team review for a lightweight internal note; use a compact risk pass.
- Do not use red-team posture to create drama after the decision is already made and execution validation is the need.
- Do not over-index on adversarial imagination when direct customer evidence is available.
- Do not treat a proposal compliance review as the same thing as a product, PoC, or demo narrative review.
- Do not recommend competitor claims unless evidence is supplied or clearly labelled as a hypothesis.

## Gotchas

- Critique the work, not the person.
- Do not produce generic pessimism; every objection needs a concrete reason.
- Do not overstate risk when evidence is absent. Label uncertainty clearly.
- Do not bury the highest-severity issue behind minor wording feedback.
- If execution validation is needed, route to the appropriate testing, deployment, or build skill.
- Do not let "challenge everything" become unfocused negativity; challenge what can change the decision.
- Do not let consensus or seniority shield weak assumptions.

## Examples

- "Red-team this demo strategy before my VP review."
- "Stress-test this PoC scope for failure modes."
- "Find the weak assumptions in this executive recommendation."
- "What objections will the customer raise against this plan?"
- "This buyer is engaged but stalling — review the plan for JOLT conditions before our next meeting."
