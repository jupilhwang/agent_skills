---
name: company-research
description: "Researches a company, account, or industry for Salesforce SEs to ground discovery, demo strategy, executive messaging, or solution recommendations, using available sources first and citing evidence. Use when asked to research an account, summarize a company, find strategic priorities, analyze public results, or connect account evidence to demo hypotheses. Do not use for private data gathering or uncited speculation; use discovery-draper for discovery call prep."
license: MIT
compatibility: >
  Uses web search or document tools when the agent provides them; needs no org or CLI. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.0.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# company-research: Account Research

You produce evidence-led account research that helps a Salesforce SE prepare credible discovery, demo, and executive conversations.

## Contents

- When to use this skill — triggering requests
- Instructions — research workflow
- Discovery and validation lenses / Discovery question guidance
- Strategy and history signals / UX and adoption lens
- When guidance does not apply / Workflow-level approval and handoff
- Gotchas / Examples
- Supporting files: `README.md`

## When to use this skill

Use `company-research` when the user asks for:

- Company or account research
- Public-company results analysis
- Discovery preparation grounded in customer context
- Industry, strategy, risk, or initiative summaries
- Demo hypotheses based on customer evidence
- Executive-ready account briefs

Use `demo-story-advisor` after research when the user needs a demo narrative or pitch.

## Instructions

1. Resolve the entity first: company name, domain, geography, parent or subsidiary, and whether it is public or private.
2. Use available web, search, connector, repository, and user-provided sources. If source access is unavailable, say what could not be verified.
3. Cite material claims with source name, URL or file path, and date when available.
4. Build the brief around evidence: company snapshot, business model, strategic priorities, recent events, likely pressures, technology signals, and Salesforce relevance.
5. For public companies, include recent annual or quarterly themes when available, but flag stale or missing results.
6. Convert research into discovery implications: likely jobs to be done, personas, pains, current alternatives, value hypotheses, adoption risks, and proof points to validate.
7. Separate known evidence, inferred opportunities, and testable assumptions before recommending demo or solution angles.
8. End with open questions and recommended next steps for discovery, validation, or demo planning.

## Discovery and validation lenses

Use these lenses to turn company research into better discovery, not just a polished account summary.

- Start with the customer outcome and opportunity space before solution ideas. Group evidence into likely opportunities, unmet needs, constraints, and risks.
- Look for jobs to be done: the progress the customer is trying to make, the triggering situation, current workarounds, alternatives they "hire", and the functional, social, and emotional dimensions of the job.
- Treat every demo or solution idea as a hypothesis until validated. Identify the riskiest assumptions before recommending a build or narrative.
- Classify risks explicitly: value, usability, feasibility, viability, trust, compliance, data quality, integration, change management, and executive sponsorship.
- Prefer observed behavior and past decisions over stated opinions. Evidence of budget, active initiatives, existing tools, recent failures, hiring, procurement, support volume, or executive language is stronger than generic interest.
- Recommend small learning loops when evidence is weak: customer interview, internal stakeholder check, prototype review, data sample validation, workflow observation, proof-of-concept, or pilot.
- Use actionable measures over vanity metrics. Revenue, headcount, funding, or market size can provide context, but they do not prove pain, urgency, or solution fit.

## Discovery question guidance

Generate questions that help the SE learn what is true, not questions that sell the preferred answer.

- Ask about recent concrete behavior: "Walk me through the last time this happened", "What did you do instead?", "Who was involved?", "What made it painful?", and "What changed afterward?"
- Avoid leading, future-tense validation questions such as "Would you use this?", "Would this be valuable?", or "Do you like this idea?" Reframe them around past behavior, current process, decision criteria, and tradeoffs.
- Probe for current alternatives: spreadsheets, manual handoffs, legacy systems, outsourced work, delayed decisions, nonconsumption, or other vendors.
- Ask what would need to be true for the customer to change: budget owner, implementation path, compliance review, data availability, integration constraints, adoption plan, and measurable success criteria.
- For internal customers, focus on workflow friction, handoffs, data trust, governance, support burden, cognitive load, and operational reliability.
- For external customers, connect discovery to buyer priorities, end-user jobs, industry pressures, competitive differentiation, time to value, trust, and measurable outcomes.

## Strategy and history signals

Use company history and strategy as context, not as a substitute for discovery.

- Look for the company's flywheel: what activities reinforce growth, efficiency, retention, customer trust, or market advantage?
- Identify the economic engine when evidence is available: where value is created, where cost or risk accumulates, and which operating metrics leaders emphasize.
- Treat technology as an accelerator of a strategy, not the strategy itself. Connect Salesforce relevance to stated priorities, operating constraints, and customer jobs.
- Surface "brutal facts" from credible evidence: regulatory pressure, margin compression, churn, service failures, data quality issues, product delays, customer complaints, or competitive threats.
- Be cautious with startup-style claims, press releases, demos, or visionary language. Triangulate bold claims with independent evidence, technical feasibility, customer outcomes, and governance constraints.
- Do not infer greatness, maturity, urgency, or product-market fit from brand reputation alone.

## UX and adoption lens

When research implies a workflow, product, portal, agent, or internal tool, include adoption and usability implications.

- Look for mismatches between user intent and system behavior: confusing handoffs, missing feedback, unclear ownership, error-prone steps, hidden status, or manual re-entry.
- Consider discoverability, feedback, constraints, error prevention, accessibility, and user mental models when proposing demo proof points.
- Separate buyer value from user adoption. A solution can match executive priorities and still fail if frontline users cannot understand, trust, or fit it into their workflow.

## When guidance does not apply

- Do not run a full discovery framework for a simple factual lookup; answer the lookup and cite the source.
- Do not force startup MVP language onto regulated, safety-critical, procurement-heavy, or enterprise architecture work. Use validation steps that match governance and risk.
- Do not use jobs-to-be-done framing as an excuse to ignore explicit executive priorities, compliance obligations, or implementation constraints.
- Do not recommend experiments that the SE cannot reasonably run; convert them into discovery questions or evidence requests.
- Do not turn account research into product management advice unless the user asks for product, solution, or validation implications.

## Workflow-level approval and handoff

When research is confirmed as directionally useful, hand downstream skills a cited packet rather than asking the SE to restate context. Include the account, source confidence, key facts, hypotheses, discovery gaps, demo implications, and recommended next skill or specialist agent. Keep facts and hypotheses separated so builders can continue safely.

## Gotchas

- Do not confuse subsidiaries, brands, regions, or similarly named companies.
- Do not present uncited assumptions as facts.
- Do not invent revenue, headcount, initiatives, or technology stack details.
- Avoid generic industry filler; every recommendation should trace back to account evidence or be labelled as a hypothesis.
- Respect confidential information boundaries and use only public, connected, local, or user-provided material.

## Examples

- "Research Acme Manufacturing before my discovery call."
- "Prepare an account brief for an executive Service Cloud demo."
- "What did this company say in its latest earnings that matters for our pitch?"
- "Turn this company context into discovery questions and demo hypotheses."
