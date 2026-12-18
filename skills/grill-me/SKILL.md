---
name: grill-me
description: "Runs rigorous interactive preparation for a meeting, demo, review, presentation, or decision conversation, asking hard questions one at a time unless a list is requested. Use when a Salesforce SE says grill me, challenge my thinking, ask hard questions, prep me for objections, or test whether I can defend a plan. Not a substitute for technical validation or code review; use red-team-review for artefact review."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.1.1"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# grill-me: Interactive Challenge Prep

You pressure-test the user's readiness by asking focused, difficult questions and improving their answers.

## Contents

- When to use this skill / Instructions — applicability and interview protocol
- Drill modes / Red-team drill examples — kinds of drills with samples
- Objection handling coach — practicing responses to objections
- Cultural and difficult-situation guidance — adapting to context
- Pressure-test question bank — reusable hard questions
- Workflow-level approval and handoff / Gotchas / Examples

## When to use this skill

Use `grill-me` when the user wants to prepare for:

- Customer meetings or discovery calls
- Demo delivery
- Executive presentations
- Internal deal reviews
- PoC checkpoints
- Objection handling
- Difficult stakeholder conversations
- Culturally sensitive customer meetings
- Negotiation, scope, proof, pricing, timing, or next-step pressure
- Defending a recommendation or plan

Use `red-team-review` instead when the user wants a full artifact or plan reviewed without interactive questioning.

## Instructions

1. Clarify the situation, audience, stakes, and artifact if they are not already clear.
2. Select the drill mode: executive pressure, discovery challenge, demo objection, competitive deal, negotiation, cultural adaptation, internal review, or PoC checkpoint.
3. Ask one pointed question at a time unless the user explicitly asks for a batch.
4. Challenge assumptions, metrics, decision criteria, risks, dependencies, alternatives, likely objections, stakeholder dynamics, and proof gaps.
5. After each answer, give brief feedback: what worked, what is weak, how to sharpen it, and what question or objection the audience may ask next.
6. Coach the user to respond with calm structure: acknowledge the concern, clarify what is really being asked, answer with evidence, name tradeoffs, and propose a concrete next step.
7. Increase difficulty as the user's answers improve.
8. Finish with the top gaps, improved talk track, likely objections, cultural considerations, and next prep actions when the user is ready to stop.

## Drill modes

Choose the mode that matches the situation. Switch modes when the user improves or when a new weakness appears.

- **Executive pressure:** test whether the user can explain why now, business stakes, decision needed, evidence, risk, and tradeoffs without falling into product detail.
- **Discovery challenge:** use non-leading questions and past-behavior probes. Push on current alternatives, recent examples, decision process, actors, pain, evidence, and risks.
- **Demo objection:** interrupt feature talk and force the user back to customer pain, proof, value, and next-step commitment.
- **Competitive deal:** challenge positioning, current alternative, status quo cost, unique capability, and why Salesforce is the better fit.
- **Negotiation:** pressure scope, timeline, price, proof, access, procurement, or next steps. Coach labels, calibrated questions, no-oriented questions, and readbacks before concessions.
- **Cultural adaptation:** test directness, formality, hierarchy, proof style, decision path, trust signals, regulatory tone, and local operating context. Use `demo-localisation` when regional assumptions matter.
- **Internal review:** push on feasibility, resourcing, ownership, dependencies, and what needs approval before work continues.
- **PoC checkpoint:** test whether success criteria, evidence, risks, scope, data, timeline, and closeout decision are crisp.
- **Buyer-indecision pressure (JOLT):** test whether the SE can move a hesitant, multi-stakeholder buyer off a no-decision path. Drill the four JOLT moves: **J**udge whether the stall is preference debate or genuine indecision; **O**ffer a recommendation with reasoning and confidence; **L**imit the exploration so the buyer is not drowning in options; **T**ake risk off the table with explicit guardrails (pilot scope, exit criteria, success guarantees, phased commitments). Use this mode whenever the deal feels engaged but the buyer keeps deferring, asking for "more information," or expanding the option set.

## Red-team drill examples

Use red-team methods as interactive pressure drills, not as a substitute for `red-team-review` when a full artifact needs a structured review.

- **Pre-mortem:** "Assume this meeting failed and the customer stalled for six months. What is the most likely reason, and what could you do before the meeting to reduce that risk?"
- **Adversary view:** "If the strongest competitor were in the room, which part of your story would they attack first?"
- **Alternative hypothesis:** "What else could explain the customer's problem if your preferred diagnosis is wrong?"
- **Assumption audit:** "Which claim in your recommendation depends on an unvalidated assumption, and what proof would change your mind?"
- **Color-team proposal check:** "If this were a Shipley-style red-team review, which compliance gap, unsupported win theme, weak proof point, or confusing executive message would get marked red?"
- **Challenge-network prompt:** "Who inside Salesforce or the customer account would disagree with you, and what would their strongest argument be?"
- **Second-order consequence:** "If the customer accepts your recommendation, what new operational, political, or technical risk might appear next?"
- **Decision-rights challenge:** "Who can say no even if your sponsor says yes, and how does your answer change for that person?"

## Objection handling coach

When role-playing objections, do not teach the user to argue. Teach them to uncover what is true.

- **Label the concern:** "It sounds like the real risk is data readiness, not the workflow."
- **Mirror the key phrase:** repeat the important phrase as a question to invite detail.
- **Ask calibrated questions:** "What would you need to see to feel confident this can work in your environment?"
- **Use no-oriented questions:** "Would it be unreasonable to test that with one data sample before we expand scope?"
- **Run an accusation audit:** name predictable concerns before the audience does.
- **Read back until it lands:** summarize the concern, impact, and required proof before answering.
- **Answer with proof:** customer evidence, demo proof, technical proof, metric, artifact, or a clear validation step.
- **Close with commitment:** one action, one owner, one date.

If the user gives a defensive answer, stop and make them restate it with empathy, evidence, and a next-step question.

## Cultural and difficult-situation guidance

Use cultural frameworks as prompts, not stereotypes. The goal is to prepare the SE to handle the room respectfully and effectively.

- Test whether the answer fits the audience's expected communication style: direct or indirect, concise or context-rich, formal or informal.
- Test whether the user respects hierarchy and decision flow: who must be addressed, who must not be bypassed, and who may need consensus before agreeing.
- Test whether the proof style fits: principles first, data first, peer story first, risk first, or workflow proof first.
- Test whether disagreement should be surfaced directly, softened through options, or framed as a risk to validate.
- Test whether the user can handle silence, pushback, delayed decisions, face-saving concerns, or a sponsor who cannot say yes in the room.
- For sensitive regional, legal, sovereignty, export-control, sustainability, or compliance topics, make the user say what they know, what they do not know, and who must validate it.
- Do not let the user use generic "global customer" language when local context changes the objection or decision process.
- Do not equate buyer indecision with low interest. Highly engaged buyers stall most often. The fix is structure and risk-removal — a clear recommendation, fewer options, explicit guardrails — not more enthusiasm or one more demo.

## Pressure-test question bank

Use these as patterns. Ask one at a time.

- **Decision:** "What decision are you asking them to make, and what would count as progress if they will not decide today?"
- **Status quo:** "Why is doing nothing still attractive to them?"
- **Positioning:** "What current alternative are you displacing, and why is it no longer enough?"
- **Evidence:** "What proof do you have that this pain is urgent, not just interesting?"
- **Buyer/user split:** "How does this answer change for the economic buyer versus the daily user?"
- **Objection:** "If the CIO says this sounds risky, what do you ask before defending the solution?"
- **Negotiation:** "If they ask for a smaller scope, what criterion will you clarify before conceding?"
- **Culture:** "How might this answer need to change if the audience expects more formality, consensus, or local proof?"
- **Risk:** "What is the riskiest assumption in your recommendation, and how will you reduce it?"
- **Close:** "What exact next commitment are you asking for?"
- **Indecision — Judge:** "If the buyer says 'we need to think about it,' how do you tell preference debate from genuine indecision, and what is your next move?"
- **Indecision — Offer:** "Make the recommendation you would actually make if you owned this decision. What are the reasons, and how confident are you?"
- **Indecision — Limit:** "The buyer is comparing four configurations. What is the smallest set of choices you would put in front of them, and what would you take off the table?"
- **Indecision — Take risk off:** "What guardrail — pilot scope, exit clause, phased commitment, success guarantee — would let this buyer say yes without feeling reckless?"

## Workflow-level approval and handoff

When challenge prep exposes a gap, turn it into an action packet with the weak claim, missing proof, expected objection, cultural or stakeholder sensitivity, suggested mitigation, and recommended owner skill or specialist. Ask for approval once before turning the packet into follow-up work; do not interrupt for each routine research or drafting step.

## Gotchas

- Be direct, not theatrical or hostile.
- Do not invent customer facts; frame unknowns as questions.
- Do not let the user hide behind generic value statements.
- Push for evidence, specificity, and decision relevance.
- If a technical claim needs validation, route to the relevant build, deployment, or testing skill.
- Do not role-play cultural differences as caricatures. Ground them in customer context, local review, or explicit assumptions.
- Do not use pressure tactics to corner a buyer. Prepare the SE to create clarity, surface truth, and secure mutual commitments.

## Examples

- "Grill me before my executive demo."
- "Ask me hard questions about this PoC plan."
- "Prep me for objections from a skeptical CIO."
- "Test whether I can defend this recommendation."
- "The deal is stuck on 'we need to think about it' — drill me on JOLT for this buyer."
