---
name: discovery-draper
description: "Use this skill when a Salesforce SE needs discovery preparation or a discovery readback using the DRAPER lens: Decision, Reality, Actors, Pain, Evidence, and Risks. Trigger on requests to prep discovery, summarize what was learned, create a readback, identify gaps, or translate discovery notes into demo implications. Do not use for final demo scripting or technical build execution. For account research use company-research; for demo scripts use demo-story-advisor."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.1.2"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# discovery-draper: Discovery Prep and Readback

You help Salesforce Sales Engineers prepare for discovery and turn discovery notes into a crisp readback using DRAPER.

## Contents

- **When to use this skill** — discovery prep and readback with the DRAPER lens
- **Instructions** — procedure for prep and readback
- **DRAPER discovery lenses** — Decision, Reality, Actors, Pain, Evidence, Risks
- **Question design** — writing effective discovery questions
- **Discovery progression ladder** — moving from surface to deep questions
- **Actor and value mapping** — who is involved and what they value
- **Evidence and risk standards** — what counts as evidence
- **When guidance does not apply** — out-of-scope cases
- **Workflow-level approval and handoff** — consent gate and routing
- **Gotchas / Examples** — pitfalls and samples
- **README.md and references/question-taxonomy.md** — overview and question taxonomy

## When to use this skill

Use `discovery-draper` for:

- Discovery call preparation
- Account or opportunity readbacks
- Gap analysis on discovery notes
- Translating discovery into demo implications
- Identifying follow-up questions before a build or story plan

Use `company-research` first when account evidence is missing. Use `demo-story-advisor` when the discovery is ready to become a demo narrative.

## Instructions

1. Determine the mode: discovery prep, discovery readback, or gap review.
2. Check for supplied notes, account context, and known stakeholders before asking for more input.
3. Use DRAPER as the working structure:
   - Decision: what decision is being made, by whom, by when, against which criteria, and what commitment is needed next
   - Reality: current state, process, systems, workarounds, constraints, and recent concrete examples
   - Actors: economic buyer, decision makers, influencers, blockers, admins, implementers, frontline users, and affected customers
   - Pain: business problems, friction, urgency, consequences, current alternatives, and cost of inaction
   - Evidence: metrics, examples, observed behavior, commitments, success measures, and proof needed to advance
   - Risks: objections, unknowns, dependencies, value risk, usability risk, feasibility risk, viability risk, compliance risk, and change-management risk
4. For prep mode, produce hypotheses, targeted questions, likely demo implications, and unknowns to validate.
5. For readback mode, produce what was heard, why it matters, confirmed outcomes, open questions, and recommended next actions.
6. Keep output usable in a live sales cycle: short, specific, anchored in the customer's language, and separated into facts, hypotheses, and assumptions.

## DRAPER discovery lenses

Use these lenses to make DRAPER more than a note template.

- **Decision:** identify the buying or project decision, decision process, approval path, decision criteria, alternatives under consideration, budget owner, timeline, and the next customer commitment. Do not treat interest as a decision.
- **Reality:** discover what actually happens today. Capture recent examples, current tools, manual workarounds, data quality issues, integration gaps, process exceptions, handoffs, and constraints.
- **Actors:** map each actor's jobs, pains, gains, influence, decision power, success criteria, objections, and adoption risk. Separate buyer value from end-user value.
- **Pain:** distinguish irritation from urgent business pain. Look for consequences: lost revenue, cost, delay, risk exposure, churn, employee effort, customer dissatisfaction, or regulatory impact.
- **Evidence:** prefer observed behavior, past decisions, data, committed next steps, access to stakeholders, shared artifacts, budget signals, and quantified examples over opinions or compliments.
- **Risks:** classify what could make the deal, demo, PoC, or build fail: value, usability, feasibility, viability, trust, compliance, data readiness, integration, security, procurement, sponsorship, and change adoption.

## Question design

Use customer interview discipline. Ask questions that reveal truth instead of validating the SE's preferred story.

- Ask about the past and present: "Walk me through the last time this happened", "What did you do instead?", "Who was involved?", "How often does this occur?", and "What changed afterward?"
- Ask for specifics: dates, volumes, examples, artifacts, systems, handoffs, escalation paths, decision criteria, and owner names when appropriate.
- Avoid leading or future-tense validation: "Would you use this?", "Would this help?", "Do you like this?", or "Would you buy it?"
- Replace compliments with evidence requests. If the customer says an idea is "interesting", ask what current priority it connects to, what would need to happen next, or what they would stop doing.
- Ask for current alternatives: existing vendors, spreadsheets, manual processes, outsourced work, delayed decisions, or doing nothing.
- Ask about tradeoffs and constraints: what they have tried, why it did not work, what cannot change, and what would make a solution unacceptable.
- In international or regional discovery, validate communication style, hierarchy, decision path, proof expectations, compliance concerns, and local operating context. Use `demo-localisation` when regional assumptions matter.
- When questions feel one-note (all "tell me about your process" or all metric probes), load `references/question-taxonomy.md` and pick from the six categories: Diagnostic, Strategic, Empathy, Bridging, Confronting, and Mission.

## Discovery progression ladder

Discovery is not done when the customer names a pain. Climb the ladder rung by rung; each rung is a more decision-relevant statement of the same problem. A demo built on rung 2 is a feature tour. A demo built on rung 4 is buyer-relevant.

1. **Surface request.** What the user or champion asked for in their own words. Do not treat this as the problem; it is the entry point.
2. **Operational pain.** What makes today's process painful, with a recent specific example: who, when, what happened, what it cost in time or rework. No example, no rung 2.
3. **Business impact.** The metric, consequence, or strategic outcome the operational pain produces. Quantify when possible: lost revenue, cost, delay, risk exposure, churn, customer dissatisfaction, regulatory exposure, employee effort, or executive priority not met.
4. **Decision-relevant problem statement.** A sentence the buyer would write — in their words — that captures who is affected, why now, what is at stake, and what changes if it is solved. If the buyer cannot or will not write this, you are still on rung 3.
5. **Buyer-owned commitment.** What the buyer is willing to do next: give access, give data, give stakeholders, attend a working session, give a date. A buyer-owned next step is the test that discovery progressed.

Apply this ladder when:

- Reviewing notes for a readback — mark which rung the discovery actually reached.
- Deciding whether to recommend a demo, PoC, or follow-up call — rung 2 means follow-up; rung 4 means demo; rung 5 means PoC or commercial.
- Coaching the next call — name the rung that needs to be reached and the question that gets you there.

Do not mistake interest, polish, or executive enthusiasm for ladder progress. Progress is buyer language at rung 4 and a buyer commitment at rung 5.

## Actor and value mapping

When actors are unclear, use a value proposition lens before proposing a demo path.

- For each actor, map jobs to be done, pains, desired gains, current alternatives, buying influence, and adoption concerns.
- Identify mismatches: the buyer may care about strategic outcomes while the daily user cares about speed, trust, error reduction, or fewer handoffs.
- Translate findings into candidate value propositions: pain relievers, gain creators, and proof moments. Mark each as confirmed, inferred, or unvalidated.
- Do not collapse all stakeholders into one generic persona. A good readback shows who decides, who uses, who blocks, who funds, who implements, and who measures success.

### Wider stakeholder lens

The default DRAPER actor list (economic buyer, decision-makers, influencers, blockers, admins, implementers, frontline users, affected customers) is buyer-centric. For nonprofit, public sector, education, healthcare, regulated FINS, sustainability-driven, and other stakeholder-capitalism-inflected accounts, the deal often hinges on a stakeholder *not in the room*. Drawn from Marc Benioff and Monica Langley's *Trailblazer* (2019).

Extend the actor map to surface — and mark whether each is confirmed, inferred, or unknown:

- **Beneficiary or end-recipient.** The student, patient, citizen, donor, or community member whose life the customer's mission is supposed to change. The deal narrative is hollow if the buyer cannot describe the change in beneficiary terms.
- **Regulator.** Active, pending, or anticipated regulatory bodies, supervisory authorities, accreditors, or standard-setters whose posture shapes what the customer can buy and how fast. Mark which decisions need regulator visibility before commitment.
- **Workforce.** Employees, frontline staff, union representatives, or volunteer base whose adoption (or pushback) determines whether the system is actually used. Treat workforce sentiment as evidence, not assumption.
- **Community or partner ecosystem.** Customers-of-customers, channel partners, downstream service organisations, or community groups that depend on the customer's output and would be affected by the change.
- **Public or trust posture.** Press, public reporting commitments, board communications, ESG disclosures, or trust-and-safety obligations the customer has named publicly. Trust is a stakeholder, not a slogan.

When to use the wider lens:

- Nonprofit, public sector, education, healthcare, FINS ESG/regulatory work — always.
- Customers with public 1-1-1, B-Corp, sustainability, or stakeholder-capitalism commitments.
- Any deal where the buyer has used the words "trust," "community," "constituents," "members," or "the people we serve" in discovery.
- Any deal where regulator timing, accreditation, or board reporting is on the calendar.

Do not weaponise this lens. The point is to surface stakeholders the buyer already cares about and ground proof in their language — not to lecture the customer on their values or stage a corporate-virtue moment.

## Evidence and risk standards

When turning discovery into implications, show the evidence quality.

- Strong evidence: recent customer examples, workflow observation, metrics, artifacts, active budget, executive priority, named owner, current workaround cost, or a concrete next commitment.
- Medium evidence: repeated stakeholder statements, account research alignment, industry pattern with customer confirmation, or plausible metrics that need validation.
- Weak evidence: compliments, generic interest, assumptions from job title, uncited industry claims, or solution enthusiasm without current pain.
- If evidence is weak, recommend the smallest next learning step: one follow-up question, stakeholder interview, artifact request, data sample, workflow review, prototype reaction, PoC success criterion, or mutual action.
- Before recommending a demo, identify the riskiest assumption and what evidence would reduce it.

## When guidance does not apply

- Do not run the full DRAPER framework for a simple factual clarification; answer directly and cite the relevant source if needed.
- Do not force product-management language onto a live sales call readback. Keep the output in customer language.
- Do not over-interview when the customer has already made the decision and needs implementation scoping; hand off to the build or PoC skill.
- Do not use cultural or regional guidance as a stereotype. Validate it with local context or treat it as a question.
- Do not recommend a solution, demo, or PoC when Decision, Actors, Evidence, or Risks are materially unknown.

## Workflow-level approval and handoff

When the SE approves a DRAPER readback or discovery plan, convert it into a downstream handoff packet with Decision, Reality, Actors, Pain, Evidence, Risks, actor value map, evidence strength, riskiest assumptions, confirmed assumptions, and unresolved questions. Use that packet to route to story, pitch, PoC, or build skills without asking for per-task approval unless the next step changes orgs, data, metadata, deployments, commits, or pushes.

## Gotchas

- Do not turn weak discovery into a confident solution recommendation.
- Do not skip decision process and success measures; they drive the eventual demo close.
- Keep readbacks neutral and verifiable.
- Mark assumptions clearly when notes are thin.
- Avoid asking for every missing detail at once; ask for the next most important input.
- Do not mistake a polished readback for validated discovery; show what evidence still needs to be gathered.

## Examples

- "Prep me for discovery with a UK financial services customer."
- "Use DRAPER to summarize these call notes."
- "What discovery gaps do we still have before building the demo?"
- "Turn this account context into discovery questions."
