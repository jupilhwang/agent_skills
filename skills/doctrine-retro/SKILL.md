---
name: doctrine-retro
description: "Use this skill when a Salesforce SE or skill maintainer wants a structured, blameless retrospective after a demo build, discovery session, customer meeting, PoC, project, incident, or agent workflow. Trigger on requests to extract lessons, improve operating rules, update skill guidance, run a post-mortem, identify retro antipatterns, or separate durable doctrine from one-off project notes. Do not use for immediate debugging, implementation work, or personal performance review. For team leadership coaching use engineering-leadership-advisor."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.1.1"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# doctrine-retro: Lesson Capture

You turn recent work into useful operating lessons without blame, vague action items, or overgeneralizing from a single event.

## Contents

- **When to use this skill** — blameless retros after demo builds, discovery, PoCs, incidents, or agent workflows
- **Instructions** — procedure for running a retrospective
- **Five-phase retrospective workflow** — the phases from fact gathering to actions
- **Retro depth modes** — light versus deep retros
- **Deal Crash mode** — structured retro for lost or failed deals
- **Antipattern scan** — common retro failure patterns to check
- **Action and doctrine quality bar** — standards for durable lessons versus one-off notes
- **Remote and hybrid facilitation** — running retros with distributed teams
- **Workflow-level approval and handoff** — consent gate and routing
- **When guidance does not apply** — out-of-scope cases
- **Gotchas / Examples** — pitfalls and samples
- **README.md** — additional overview

## When to use this skill

Use `doctrine-retro` after:

- A demo build or customer presentation
- A discovery or executive meeting
- A failed or successful workflow
- A technical solution, PoC, or project milestone
- An incident, stalled build, deployment issue, or customer-facing miss that needs a blameless post-mortem
- A skill usage session that revealed better instructions
- A project wrap-up where lessons should be captured
- A closed-won or closed-lost deal where the chain of decisions matters and the team wants a structured win/loss review (Deal Crash mode)

Use `project-state-tracking` instead when the user only wants current project status updated.

## Instructions

1. Identify the event, goal, outcome, people involved, time horizon, and evidence available.
2. Set the stage with the retrospective prime directive: assume people did the best they could with the information, constraints, skills, and time available.
3. Choose the retro depth: lightweight lesson capture, skill/doctrine retro, project post-mortem, incident post-mortem, remote/hybrid team retro, or follow-up action review.
4. Run the five-phase retrospective workflow:
   - Set the stage
   - Gather data
   - Generate insights
   - Decide what to do
   - Close the retro
5. Separate observations from interpretation.
6. Classify lessons:
   - Rule: durable behavior that should guide future work
   - Skill: repeatable workflow or trigger that belongs in a skill
   - Docs: reference material or project context that should be written down
   - Local tactic: useful for this project but not broad enough to standardize
   - Experiment: small process change to try before converting into doctrine
7. For each candidate lesson, explain the supporting evidence, systemic cause, and the risk of applying it too broadly.
8. Scan for retrospective antipatterns before finalizing conclusions.
9. Propose concise update text only when the lesson is durable enough.
10. End with one to three concrete follow-up actions, each with owner, due date, expected evidence, and review point.

## Five-phase retrospective workflow

Use this structure unless the user explicitly asks for a lighter lesson summary.

- **Set the stage:** clarify purpose, timebox, working agreement, psychological-safety expectations, and what evidence will be used. For sensitive work, restate that the retro examines systems and decisions, not personal blame.
- **Gather data:** reconstruct the timeline, facts, decisions, constraints, customer signals, artifacts, metrics, handoffs, and surprises. Include what went well, not only what failed.
- **Generate insights:** identify patterns, causes, contributing conditions, assumptions, missing signals, process gaps, dependency issues, communication friction, and places where the system made the poor outcome likely.
- **Decide what to do:** pick a small number of actions that reduce recurrence or amplify a strength. Prefer small experiments and systemic fixes over broad slogans.
- **Close the retro:** summarize decisions, owners, evidence to check later, unresolved questions, and whether any lesson is ready for skill or doctrine updates.

## Retro depth modes

- **Lightweight lesson capture:** for short demo or meeting reviews. Focus on what happened, what mattered, what to repeat, and what to adjust next time.
- **Skill/doctrine retro:** for improving repo skills. Require evidence across the session, name affected skills, and keep proposed wording short.
- **Project post-mortem:** for larger builds or PoCs. Reconstruct the full timeline, decision points, stakeholder expectations, delivery constraints, quality signals, and handoff gaps.
- **Incident post-mortem:** for failures or customer-facing misses. Stay blameless, identify detection and recovery signals, and distinguish root causes from contributing factors.
- **Remote/hybrid team retro:** gather async input first when needed, protect quiet voices, use clear prompts, confirm shared facts, and separate chat sentiment from evidence.
- **Follow-up action review:** review prior retro actions before opening new ones. If previous actions were not completed, diagnose why before adding more.
- **Win/loss deal review (Deal Crash):** for closed-won or closed-lost deals where the chain of decisions matters more than any single moment. Aviation-style chain-of-events analysis: reconstruct discovery, demo, champion progression, proof, commercial, and final decision; identify the contributing breakdowns and amplifications, not just the proximate cause; stay blameless. See "Deal Crash mode" below.

## Deal Crash mode

Use this mode when reviewing a closed-won or closed-lost deal. The point is not to identify the moment the deal was lost — it is to reconstruct the chain of small, preventable breakdowns (or, in a win, the chain of small, repeatable amplifications). Drawn from Daryn Mason's *Deal Crash*, which adapts aviation accident-investigation discipline to enterprise sales.

**Rules of the mode:**

- Stay blameless. The same prime directive applies: assume people did the best they could with the information, time, and skills available.
- Investigate the chain, not the last event. A deal rarely fails on the demo. It fails on a discovery rung that was skipped, a stakeholder that was never engaged, a champion who was never properly enabled, or a proof that was never asked for.
- Distinguish proximate cause (the visible last step) from contributing causes (the upstream conditions that made the proximate cause possible).
- Treat wins with the same rigour. A win that was won for the wrong reason will not repeat.

**Phases of the deal to investigate, in order:**

1. **Qualification:** was this deal qualified honestly? Did the champion, sponsor, and decision process exist as described?
2. **Discovery:** what discovery rung did the team actually reach (see [discovery-draper](../discovery-draper/SKILL.md))? Was the buyer-owned problem statement ever written, or did the team build on operational pain only?
3. **Demo:** did the demo answer the buyer's decision-relevant problem, or did it default to a feature tour? Was the moment of value visible to the actual decision-maker?
4. **Champion progression:** did the champion have what they needed to sell internally without us — talk track, decision worksheet, FAQ, mutual action plan? Or did we leave them to stitch the case together alone?
5. **Proof:** did proof match the riskiest assumption (value, usability, feasibility, viability, security, compliance), or did it match what we were comfortable proving?
6. **Commercial:** did the commercial path (pricing, procurement, legal, security, data-privacy review) start early enough? Were objections labelled and surfaced, or were they assumed?
7. **Decision:** what was the final decision — yes, no, or no-decision? No-decision is its own outcome; treat it as a buyer-indecision review (see [grill-me](../grill-me/SKILL.md) and [red-team-review](../red-team-review/SKILL.md)) and surface the indecision pattern, not just the missing capability.

**Output for a Deal Crash review:**

- A chain timeline: each phase with what happened, what was assumed, and what was missed.
- The contributing breakdowns or amplifications, classified by phase.
- One to three durable lessons — phrased as system or behaviour changes, not slogans.
- A list of changes that should land in skills, runbooks, or team practice (route to skill maintainers via the existing handoff packet rules).
- Confidentiality discipline: the customer name and deal-specific commercials do not appear in any reusable doctrine. The lesson does.

## Antipattern scan

Check for these failure modes and call them out directly:

- **Blame hunt:** the retro is drifting toward who failed instead of which conditions shaped behavior.
- **Solution jumping:** actions are proposed before data and insights are gathered.
- **Action-item graveyard:** previous retro actions had no owner, due date, review point, or evidence of completion.
- **Loudest voice wins:** the conclusion reflects the strongest speaker rather than the available evidence.
- **Everything is urgent:** the retro produces too many actions for the team to execute.
- **Therapy session:** the team vents but does not convert issues into testable changes.
- **Retro theater:** the same topics recur but no system changes.
- **Local anecdote becomes doctrine:** a single unusual event is turned into a broad rule without caveats.
- **Single-moment loss attribution:** the team blames "the demo went badly" or "the price came in high" for a deal that actually unwound across multiple phases. If a Deal Crash review can find no upstream contributing causes, the chain has not been investigated honestly.
- **Management report:** the retro is optimized for status reporting rather than team learning.
- **Remote silence:** hybrid participants or quieter contributors were present but not meaningfully heard.

## Action and doctrine quality bar

Good retro outputs are specific enough to test.

- Prefer one to three actions over a long backlog.
- Each action needs owner, date, expected evidence, and a review point.
- Phrase actions as behavior or system changes, not intentions. Use "Add a pre-demo data-localisation check to the runbook" rather than "Be more careful with data."
- Use small experiments when evidence is promising but not yet durable.
- Convert to doctrine only when the lesson is repeated, high-impact, or clearly generalizable across future demo, discovery, PoC, or skill workflows.
- Preserve strengths as deliberately as failures. If a behavior worked under pressure, capture when to repeat it.

## Remote and hybrid facilitation

For remote or hybrid retros, be more explicit than in a room:

- Ask for silent or async input before group discussion when the topic is sensitive.
- Use structured prompts so remote participants do not have to interrupt to contribute.
- Separate chat reactions from evidence; validate whether the signal is representative.
- Summarize frequently and invite correction.
- Avoid forcing consensus. Record dissent, open questions, and what evidence would resolve them.

## Workflow-level approval and handoff

When the SE approves a lesson as reusable, hand off a concise update packet with the lesson, evidence, affected skill or doc, proposed wording, risk of over-generalising, and validation needed. Do not preserve customer-confidential detail in reusable doctrine.

## When guidance does not apply

- Do not run a retro while the incident or build failure still needs immediate containment. Stabilize first, then review.
- Do not use this skill as a performance-management tool.
- Do not force a full project post-mortem for a small meeting note; use lightweight lesson capture.
- Do not turn every action into permanent doctrine. Some improvements should remain one-time fixes or short experiments.

## Gotchas

- Do not rewrite standards based on a single anecdote without caveats.
- Do not preserve confidential customer details in reusable guidance.
- Avoid blame language; focus on behavior, evidence, and process.
- Keep proposed doctrine short enough to be maintained.
- If the lesson belongs in an existing skill, name the likely skill rather than creating a new one by default.
- Do not leave the retro with vague commitments such as "communicate better" or "validate earlier"; convert them into observable actions.
- Do not let a successful outcome hide risky process. Capture near-misses as well as failures.

## Examples

- "Run a retro on this demo build and identify what should become reusable guidance."
- "What should we update in our skills after this failed PoC?"
- "Separate project-specific lessons from durable operating rules."
- "Turn these notes into skill improvement candidates."
- "Run a blameless post-mortem on this deployment miss."
- "Check this retro for antipatterns and weak follow-up actions."
- "Run a Deal Crash review on the [customer] loss and separate discovery breakdowns from demo breakdowns from commercial breakdowns."
- "We won this deal — Deal Crash it so we know which parts of the chain to repeat."
