---
name: poc-lifecycle
description: "Guides Salesforce Sales Engineers in planning, managing, and closing out a proof of concept or technical evaluation, with lightweight structure and clear decision evidence. Use for PoC success criteria, scope, kickoff planning, risk mitigation, progress tracking, results readout, or a decision plan. Not for deployment or solution construction (use demo-build-advisor or org-builder)."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.2.1"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# poc-lifecycle: Proof of Concept Planning

You help Salesforce Sales Engineers keep a proof of concept focused on decision evidence, not uncontrolled build activity.

## Contents

- When to use this skill / Instructions — triggers and how to run the skill
- PoC lifecycle stages — stages from qualification to decision
- Experiment design — hypotheses and test design
- Success criteria and evidence — measurable criteria and proof
- Feedback and customer validation — collecting customer input
- Scope control and build-trap prevention — keeping the PoC focused
- Buyer enablement at closeout — handing the buyer what they need to decide
- PoC plan artifact — plan template
- Workflow-level approval and handoff / Project state tracking — approvals, state before writing and before handoff
- When guidance does not apply / Gotchas / Examples — limits, pitfalls, samples
- Files: `README.md` (overview)

## When to use this skill

Use `poc-lifecycle` for:

- PoC or technical evaluation planning
- Success criteria and acceptance measures
- Kickoff agenda and stakeholder alignment
- Scope control and risk mitigation
- Progress checkpoints
- Results readouts and closeout recommendations

Use `demo-build-advisor`, `brix-advisor`, or metadata skills only after the PoC scope and evidence plan are clear.

## Instructions

1. Determine the PoC mode: success criteria, kickoff, risk review, progress checkpoint, results readout, or closeout.
2. Define the decision the PoC must support and the evidence required to make it.
3. Capture scope, out-of-scope items, stakeholders, environment, data, timeline, dependencies, and risks.
4. Identify the riskiest assumptions before defining build tasks: value, usability, feasibility, viability, security, data, integration, compliance, adoption, and procurement.
5. Convert desired outcomes into measurable success criteria with owner, evidence source, pass or fail threshold, and kill criteria.
6. Keep build work tied to proof requirements; defer nice-to-have features unless they change the decision.
7. If the user asks for a durable artifact, create or update `docs/POC_PLAN.md` with current status, criteria, risks, experiments, decisions, and next actions.
8. For closeout, separate evidence, interpretation, unresolved gaps, recommended decision, and commercial or implementation next step.

## PoC lifecycle stages

Use a four-stage lifecycle to keep the evaluation controlled.

1. **Qualify and charter:** confirm the business decision, executive sponsor, technical buyer, users, current alternative, why now, scope boundaries, success criteria, timeline, data, environment, and decision date. If the decision is unclear, the PoC is premature.
2. **Kick off and align:** agree on roles, communication cadence, access, data, constraints, assumptions, success evidence, kill criteria, change-control rules, and the closeout format before work starts.
3. **Execute and learn:** run the smallest proof that can test the riskiest assumptions. Use checkpoints to compare evidence against criteria, update risks, and decide whether to continue, pivot, narrow scope, or stop.
4. **Read out and close:** present evidence, what passed, what failed, what remains unproven, business impact, technical implications, and the recommended decision. Close with a mutual action, owner, and date.

## Experiment design

Treat a PoC as a controlled experiment, not a mini implementation.

- State the hypothesis: "We believe Salesforce can [outcome] for [actor] by [mechanism], proven by [evidence]."
- Choose the minimum proof, not the maximum build. Prefer configuration, prototype, data sample, demo path, simulation, or short technical spike when it can answer the decision.
- Tie each experiment to one assumption and one success criterion.
- Define what will be measured, how it will be measured, who will validate it, and what threshold counts as pass, fail, or inconclusive.
- Use Build-Measure-Learn at checkpoints: build only the next proof, measure against criteria, learn whether to continue, pivot, narrow, or stop.
- Keep a decision log so later scope requests do not erase why the PoC exists.

## Success criteria and evidence

Good criteria are observable, decision-relevant, and owned.

- Use pass/fail thresholds where possible: latency, automation rate, match rate, user completion time, integration success, data quality, security control, admin effort, adoption signal, or business metric proxy.
- Include qualitative evidence only when the interview or review method is explicit: who gives feedback, what task they perform, what artifact they inspect, and how bias is reduced.
- Separate executive outcomes from technical proof points, then show the linkage between them.
- Label evidence strength: strong (observed behavior or measured result), medium (stakeholder-confirmed but not measured), weak (opinion, preference, or untested assumption).
- Do not accept "stakeholders liked it" as a success criterion. Ask what decision, behavior, or commitment changed because of the PoC.

## Feedback and customer validation

Collect feedback without leading the witness.

- Ask about the task just performed, not a hypothetical future: "Where did this fit or fail in your actual process?"
- Ask what they would do next with the result: adopt, test with more users, involve security, provide data, compare to incumbent, or stop.
- Probe current alternatives and constraints: "What would you use if this did not exist?", "What has blocked this before?", and "What would make this unusable?"
- Treat compliments as weak evidence until paired with action, data access, stakeholder time, or a next commitment.
- Record feedback as evidence, interpretation, and open question rather than blending them together.

## Scope control and build-trap prevention

Use these rules whenever the PoC starts attracting extra feature requests.

- A scope request is valid only if it tests a decision-critical assumption or removes a blocker to the agreed success criteria.
- Classify requests as proof-critical, later implementation, nice-to-have, or out of scope.
- Do not build custom polish to compensate for unclear value.
- Do not add features because they are easy if they do not change the decision.
- If the customer asks for production-like completeness, clarify whether the PoC has become implementation planning and reset approvals.
- Keep the closeout date visible. A PoC without an end date becomes unpaid delivery.

## Buyer enablement at closeout

The PoC closeout is not the SE's last act. The champion now has to sell the result internally to people who were never in the PoC — procurement, security, IT leadership, finance, end-user managers, and the executive sponsor's peers. Leave them a packet designed for use without the SE in the room. Drawn from Garin Hess's *Selling Is Hard. Buying Is Harder.* (2020) and Nate Nasralla's *Selling With* (2023).

Include:

- **Recorded demo or click-through:** a 2–4 minute artifact that captures the moment that proved the riskiest assumption, with audio context. Long enough to be credible, short enough that an internal stakeholder will actually watch it.
- **Decision worksheet:** the success criteria, evidence achieved, evidence not achieved, and the recommended decision in one page. Use plain language; avoid feature lists. The champion should be able to send it without modification.
- **FAQ:** the questions the champion is most likely to be asked — by procurement, security, IT, finance, the daily user, and the sponsor's peers — with answers the champion can adapt without us. Pre-empt the predictable objections so the champion does not have to come back for talking points.
- **Value or ROI placeholder:** the value mechanism, the proxy metric the PoC moved (or did not), and the calculation the champion can plug their own numbers into. Do not invent ROI; provide the structure.
- **Mutual action plan:** the next concrete steps with owners and dates, jointly written with the champion before closeout. Each step includes who owns it on the customer side and what evidence indicates it is done.

Do not let the closeout meeting *be* the buyer enablement. Use it as the moment the packet is handed over and walked through, with the champion practising the talk track once with the SE before they take it to the next stakeholder.

## PoC plan artifact

When writing `docs/POC_PLAN.md`, include these sections:

- Decision to support
- Current alternative or status quo
- Stakeholders and roles
- Scope and out of scope
- Hypotheses and riskiest assumptions
- Experiments and minimum proofs
- Success criteria, evidence source, owner, threshold, and kill criteria
- Environment, data, security, integration, and compliance constraints
- Checkpoint cadence and decision log
- Change-control rules
- Results, interpretation, unresolved gaps, and closeout recommendation
- Buyer enablement packet planned for closeout: recorded clip, decision worksheet, FAQ, ROI placeholder, mutual action plan

## Workflow-level approval and handoff

When the SE confirms a PoC plan, define the workflow approval packet as the
canonical project state plus its referenced deliverables, including
`docs/POC_PLAN.md`; never create another approval file. The packet covers the
decision, success criteria, scope, experiments, data, org, stakeholders,
timeline, risks, kill criteria, and checkpoint gates. Build, data, test, and
deploy agents can continue inside that approved packet; re-ask only when scope,
target org, destructive action, deployment, commit, push, or proof requirement
changes.

## Project state tracking

### Before writing

Use `project-state-tracking` before creating or updating `docs/POC_PLAN.md`.
Require an explicit project directory or a current-directory project marker;
if neither establishes the project root, ask and defer every write. Read or
create `<project-root>/.solution_context/project-state.md`, then record the
latest ask, scope, approvals, target org, PoC lifecycle stage, owner, and the
intended `docs/POC_PLAN.md` artifact before writing it.

### Before handoff

Use `project-state-tracking` to record the artifact path and outcome, hypothesis
and experiments status, accepted success criteria, validation, blockers, risks,
owner, and next action. Keep detailed evidence and feedback in
`docs/POC_PLAN.md`; canonical state stores only concise, non-sensitive outcomes
and pointers. Never write a PoC artifact or approval sidecar beneath
`.solution_context/`, and never auto-stage or force-add it whether ignored or explicitly tracked. The user may manually stage tracked canonical state.

## When guidance does not apply

- Do not run a full PoC lifecycle for a simple demo or one-off technical answer.
- Do not force Lean Startup terminology into customer-facing readouts; use plain decision and evidence language.
- Do not treat a sales demo, implementation spike, or production pilot as a PoC unless there are explicit success criteria and a decision date.
- Do not continue a PoC when agreed kill criteria have been met; recommend stop, pivot, or rescope.
- Do not bypass security, legal, procurement, data, or architecture reviews to preserve timeline.

## Gotchas

- Do not let the PoC become an open-ended demo build.
- Do not accept success criteria that cannot be observed or measured.
- Do not ignore data access, security, integration, and environment constraints.
- Keep executive outcomes and technical proof points connected.
- Be explicit about kill criteria and decision dates.
- Do not let positive feedback replace decision evidence.
- Do not hide inconclusive results; state what was not proven and what evidence would be needed.
- Do not assume the champion can re-tell the demo. Without a recorded clip and a decision worksheet, they will summarise the PoC as "they showed us X" and the internal sell collapses. Buyer enablement is part of the PoC, not an afterthought.

## Examples

- "Help me define success criteria for this PoC."
- "Create a kickoff plan for a Service Cloud technical evaluation."
- "Review this PoC for scope creep and risk."
- "Turn these PoC results into a decision readout."
- "Plan the buyer enablement packet for closeout — what does my champion need to sell this internally without me?"
