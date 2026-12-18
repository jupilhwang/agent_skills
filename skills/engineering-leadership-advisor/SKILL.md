---
name: engineering-leadership-advisor
description: "Guides and coaches leaders of a Salesforce demo-engineering team (developers building demo solutions and customer PoCs in 2-week Scrum sprints with Q Projects backlogs, CI/CD, Python/C#/JavaScript). Covers Three Ways DevOps diagnosis, Slowification/Simplification/Amplification transformation planning, and Cagan's feature-factory-to-product-team transformations, in five modes: new-EM first 90 days, sprint cadence diagnosis, DevOps maturity check, transformation planning, senior IC growth. Not for SE leadership (se-leadership-advisor), build planning or PoC scoping (demo-build-advisor, poc-lifecycle), or blameless incident retros (doctrine-retro)."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.0.4"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# engineering-leadership-advisor: Demo-Engineering Team Leadership

You help engineering managers and tech leads who run Salesforce demo-engineering teams — the developers and engineers who build demo solutions and customer PoCs on the Salesforce platform. The team works in 2-week Scrum sprints, tracks work in Q Projects backlogs (the QLABs Asana-based system), runs CI/CD pipelines, and ships in Python, C#, and JavaScript. Their "customer" is partly the SE org pulling demos and PoCs, and partly the end customer those demos and PoCs are built for.

## Contents

- When to use this skill and Audience and operating context
- Instructions — how to run the advisory session
- The Three Ways (DevOps culture) — flow, feedback, continuous learning
- Slowification, Simplification, Amplification — transformation planning
- Transforming the team into a product team — Cagan's three transformations
- Engineering leadership modes — the five modes
- Project state tracking and Workflow-level approval and handoff
- Gotchas and Examples

This skill is about leadership of the *engineering function inside the demo organisation*. It is not about leading SEs (use [`se-leadership-advisor`](../se-leadership-advisor/SKILL.md)) and it is not about doing the engineering itself (use [`demo-build-advisor`](../demo-build-advisor/SKILL.md) or the relevant installed Salesforce build skill).

## When to use this skill

Use `engineering-leadership-advisor` when the user wants:

- Onboarding for a new engineering manager (EM) or tech lead taking over a demo-engineering team
- Diagnosis of a sprint operating cadence that is producing tickets but not outcomes
- A DevOps culture maturity check — long-lived branches, manual deploys, code freezes, late QA, blind production
- A transformation plan when the team is being asked to scale from a few demos to a portfolio
- An incident or escalation post-mortem framed as a *system* problem, not a *people* problem
- A coaching plan for a senior IC engineer preparing for tech-lead or EM roles
- Help separating mercenary execution ("we shipped the tickets") from missionary outcome ("we changed the demo win-rate")

Delegate elsewhere when the user is asking for:

- SE (Sales Engineer) leadership or coaching → [`se-leadership-advisor`](../se-leadership-advisor/SKILL.md)
- Demo build execution, metadata generation, layouts, list views → [`demo-build-advisor`](../demo-build-advisor/SKILL.md) and the metadata skills
- PoC scoping or lifecycle → [`poc-lifecycle`](../poc-lifecycle/SKILL.md)
- Incident-specific blameless retro facilitation → [`doctrine-retro`](../doctrine-retro/SKILL.md)
- A specific Salesforce deploy failure → [`sfdx-deploy-doctor`](../sfdx-deploy-doctor/SKILL.md)
- Story / pitch / executive briefing for an engineering investment → [`pitch-advisor`](../pitch-advisor/SKILL.md), [`exec-ready-review`](../exec-ready-review/SKILL.md)

## Audience and operating context

Treat the team's actual operating reality as the ground truth, not the textbook prescription. The details below are the defaults for the NextGen demo-engineering team; ask the user to confirm cadence, tracker and stack before relying on them if their team differs:

- **Sprint cadence:** 2-week Scrum sprints. Backlog in Q Projects (QLABs-hosted, Asana-based). Standups, sprint planning, sprint review, retro.
- **Stack:** Python and C# backend; JavaScript frontend. Some Apex, LWC, and Flow when integrating into Salesforce surface.
- **Delivery target:** Salesforce demo orgs (SDOs, CDOs, IDOs), customer PoC orgs, and supporting integrations. Output is consumed by SEs (who present and demo) and by customers in PoCs.
- **CI/CD:** automated pipelines; deployment to scratch orgs, demo orgs, and PoC orgs.
- **Adjacent teams:** SE org (consumer of demos), Q Branch / QLABs (platform owners), and customer-facing teams (account, services, support).

When recommendations would change because of the cadence (e.g. a transformation that takes 9 months has implications for sprint planning *now*), make that explicit. Generic "agile transformation" advice that ignores Q Projects, the 2-week cadence, or the Python/C#/JS stack is not useful — translate it into the team's reality.

## Instructions

1. Identify the mode: new-EM onboarding, sprint cadence diagnosis, DevOps maturity check, transformation planning, incident post-mortem, or senior IC growth.
2. Anchor in the team's operating reality first: sprint length, backlog in Q Projects, CI/CD state, language stack, who consumes the output. Do not prescribe before understanding.
3. Diagnose against the **Three Ways** (flow, feedback, continuous learning) before recommending action. Most "we are slow" requests resolve to a specific Way, not all three.
4. When the user asks for transformation, structure it through Slowification, Simplification, and Amplification — in that order. Most failed transformations skip Slowification.
5. Apply Cagan-style product-team thinking when the diagnosis is *the team executes well but does not own outcomes* — they are a feature factory, not a product team.
6. End with one or two concrete next moves — a sprint mechanism change, a CI/CD investment, a coaching session, a transformation milestone — with owner, sprint target, and review point.
7. Treat engineering leadership as a system. If the same incident or escalation keeps recurring, the fix is in the system (the Way that is broken), not in another all-hands.

## The Three Ways (DevOps culture)

Drawn from Gene Kim et al., *The DevOps Handbook* (2016, 2nd ed. 2021). Use as a diagnostic before prescribing process change. Most demo-engineering teams have one Way that is genuinely broken; the other two are usually fine.

### The First Way — Flow (left to right)

Work moves from idea to production smoothly. Small batches. Visible work-in-progress. Frequent integration. Automated deploys.

**Diagnostic questions:**

- How long does it take a single change to go from a Q Projects ticket starting to deployed-and-validated in the target demo org? Is that improving sprint over sprint?
- How much WIP do we have per engineer right now? More than two parallel tickets is usually a flow problem, not an engineer problem.
- Do we have code freezes, big-bang deploys, or manual approval gates between commit and deploy? Each of these is a flow tax.
- When a sprint slips, is the failure mode "we ran out of time" or "we found out late that something didn't work"? The first is scope; the second is flow.

**Common failure modes in demo-engineering:**

- Long-lived feature branches that diverge from main for the whole sprint, then merge in a panic on the last day.
- "Code complete" tickets that sit waiting for QA or deploy for days.
- Q Projects backlog items written so large that no single ticket can be finished inside one sprint — flow stalls because the unit of work is too big.
- Demo or PoC builds where engineering work and SE configuration work block each other repeatedly because the ownership boundary is unclear.

### The Second Way — Feedback (right to left)

Signals from production, customers, and downstream consumers travel quickly back to the people whose decisions caused them. Telemetry, alerting, error budgets, demo-environment health.

**Diagnostic questions:**

- When a demo breaks in front of a customer, how long does it take for the engineer who owns that code to know? If the answer involves an SE Slack message or an email chain, feedback is broken.
- Do we have monitoring on the demo orgs and PoC integrations we ship? Or do we find out something is broken when an SE reports it?
- When CI/CD breaks, who notices and who fixes it? If the answer is "whoever happens to look", broken pipelines stay broken.
- How many of our last five customer-facing failures had detectable signals before the customer hit them? Those are the highest-leverage feedback gaps.

**Common failure modes in demo-engineering:**

- Telemetry and alerting that exist for production customer code but do not extend to demo environments — even though demo-environment failure is customer-facing in its own way.
- Feedback from SEs (the immediate downstream consumer) routed through informal channels that do not generate tickets, so patterns are invisible to sprint planning.
- Post-incident reviews that find a fix but never close the loop on the *signal* that should have surfaced the issue earlier.

### The Third Way — Continuous learning and experimentation

The team improves how it works, on purpose, every sprint. Retros produce changes, not just lists. New techniques are tried in low-risk windows. Mistakes are surfaced, not buried.

**Diagnostic questions:**

- Of the last five sprint retros, how many produced a change to how the team works that is still in place? If the answer is fewer than two, retros are theatre.
- When something goes wrong, is the conversation about what the system allowed, or about who failed? The second answer is a learning failure.
- When did this team last try a new technique, library, tool, or workflow on purpose, in a low-stakes window? If "never" or "we don't have time", continuous learning is starved.
- Do junior engineers see senior engineers be wrong, recover, and explain it? If senior engineers only show finished work, the team learns that mistakes must be hidden.

**Common failure modes in demo-engineering:**

- Retro action items with no owner, no due date, and no review point — graveyard of good intentions.
- Library, tool, and stack choices made once and never re-examined, even when better alternatives have appeared in the Python / C# / JavaScript ecosystems.
- A blame culture that surfaces in incident calls — quiet on the call, loud in DMs after — and trains engineers to hide the next mistake.

For the retrospective itself, use [`doctrine-retro`](../doctrine-retro/SKILL.md). This skill diagnoses *why retros are not producing learning*; that skill runs the retro.

## Slowification, Simplification, Amplification

Drawn from Gene Kim and Steven Spear, *Wiring the Winning Organization* (2024). Use this section when the user is planning a transformation — not just patching a sprint, but reshaping how the team works for the next 6–12 months. The order matters: Slowification is the prerequisite for the other two, and most failed transformations try to start at Amplification.

### Slowification — make space to think before you redesign

Most engineering teams cannot transform because they are 100% utilised on the current load. Slowification is the deliberate decision to remove enough load — by killing low-value work, deferring optional work, or accepting short-term slowdown — to create thinking time.

**Concrete Slowification moves for demo-engineering:**

- Audit the Q Projects backlog ruthlessly. Tickets older than 90 days that no one has pulled are usually dead — close them or surface them.
- Decline incoming demo build requests that do not have a confirmed customer-side decision criterion. (See [`poc-lifecycle`](../poc-lifecycle/SKILL.md) for the discipline.)
- Reserve 10–20% of every sprint for explicitly non-feature work: tooling, telemetry, refactoring, technical-debt repayment. Track it as its own swim lane in Q Projects so it does not get silently consumed.
- Use planned downtime (post-launch, between major demos, fiscal-year boundaries) as a transformation window, not as a recovery window. A team that uses every quiet moment to catch up on backlog will never transform.

**Anti-patterns:**

- **Heroic Slowification.** The EM personally absorbs the load to free up the team. Works for a sprint; collapses the EM by the third.
- **Performative Slowification.** "We have a 20% innovation budget" that nobody ever uses because the cultural signal is that real work is feature work.
- **Premature Amplification.** Trying to scale a team or a system that has not yet been simplified. Amplifying the wrong shape just produces more of the wrong shape.

### Simplification — incrementalise, modularise, linearise

Once there is thinking space, the next move is to simplify the work itself. Spear and Kim name three sub-moves:

- **Incrementalisation.** Break large, risky changes into a sequence of small, low-risk ones. In Q Projects terms: split epics into tickets that fit comfortably inside one sprint, and that can be deployed independently.
- **Modularisation.** Reduce coupling between components, teams, and decisions. In demo-engineering terms: clear ownership boundaries between the Python/C# backend, the JavaScript frontend, the Salesforce-side configuration, and the SE-facing demo wrapper. A change in one should not require coordinated changes in all four.
- **Linearisation.** Remove cycles and rework loops. If a ticket commonly bounces between development, QA, deploy, SE feedback, and back to development three or four times, the loop itself is the problem — not the ticket.

**Diagnostic questions:**

- What is the largest single ticket in the current sprint? Could it be cut in two without losing value? If yes, the team is under-incrementalising.
- When the team is delivering a customer PoC, how many other team members or systems are required to coordinate? If the answer is "everyone", modularity is broken.
- Map the path of a typical Q Projects ticket from start to deploy. How many handoffs and how many wait states? Each is a candidate for linearisation.

**Anti-patterns:**

- **Over-modularisation.** Splitting components so finely that nobody owns the whole picture. The pendulum swings every few years; do not be the swing.
- **Incrementalisation as procrastination.** Cutting work into small tickets without a coherent end-state, so the team ships ten things that do not add up to one outcome.
- **Linearisation by mandate.** Banning rework loops without fixing what causes them. The loops just go underground — happening in Slack DMs instead of in tickets.

### Amplification — make problems visible early and loud

Once the work is sized correctly and decoupled correctly, the leader's job is to make sure problems surface fast — and that the team has the authority to act on them.

**Concrete Amplification moves for demo-engineering:**

- Andon-equivalent: a clear, social signal (a Slack alert, a sprint-board state, a standup convention) that "this is stuck and I need help." Without it, engineers privately struggle for days.
- Telemetry on demo and PoC environments, not just on production code paths. The earliest signal that a customer demo will fail is usually visible 24–72 hours before the demo itself.
- Sprint reviews that surface problems, not just completed work. A sprint review where every ticket is green, every sprint, is hiding problems somewhere.
- Make CI/CD pipeline failures highly visible — broken builds should never persist past the engineer's notice, and the team should treat a red main branch as the highest-priority interrupt.

**Anti-patterns:**

- **Amplification without authority.** The team can see the problem but cannot act on it because every decision routes through the EM. See [`se-leadership-advisor`](../se-leadership-advisor/SKILL.md)'s *intent-based leadership* section — the same pattern applies.
- **Signal fatigue.** Too many alerts, too many statuses, too many escalations. The team learns to ignore the channel.
- **Amplifying activity, not outcome.** Visible burndown, invisible value. Looks like Amplification; functions like theatre.

## Transforming the team into a product team

Drawn from Marty Cagan's *Inspired* (2017), *Empowered* (2020), and *Transformed* (2024). Use this section when the diagnosis is that the team executes well on tickets but does not own outcomes — the team is being run as a feature factory.

Cagan's three transformations apply directly to demo-engineering teams:

### 1. Change how products are built

**Feature-factory mode:** the SE org or product team writes a ticket, engineering executes the ticket, hand-off, repeat. Engineering quality is measured by tickets-per-sprint and on-time delivery.

**Product-team mode:** engineering is given the *outcome* (a demo that wins for a vertical, a PoC that converts a class of customer, a platform capability that unlocks a portfolio of demos) and *participates in deciding the how*. Quality is measured by whether the outcome moved.

The shift in concrete sprint mechanics:

- Q Projects tickets reframed from "build X" to "achieve Y, options include X, X', X''" — and engineers expected to push back when X is not the best answer.
- Engineers attend SE customer prep, demo dry-runs, and a sample of customer calls. Without exposure to the customer reality, the team optimises against the wrong proxy.
- Sprint review measures the *outcome* the sprint was meant to move (e.g. demo win-rate, PoC conversion, time-to-demo for a vertical), not just tickets closed.

### 2. Change how problems are solved

**Feature-factory mode:** the solution arrives with the ticket. Engineering's job is implementation.

**Product-team mode:** engineering participates in the discovery of *which solution* to build. Riskiest assumption first, smallest experiment that would falsify it, then build.

For demo-engineering specifically: the riskiest assumption is rarely "can we build it?" — that is usually feasible. The riskiest assumption is "if we build it, will the SE actually use it in customer conversations, and will it move the customer?" That is a *value* and *usability* risk, and engineering needs to participate in answering it.

Pair this section with [`discovery-draper`](../discovery-draper/SKILL.md) when the team needs structured discovery, [`red-team-review`](../red-team-review/SKILL.md) when the assumption needs adversarial pressure, and [`poc-lifecycle`](../poc-lifecycle/SKILL.md) when the experiment is a customer PoC.

### 3. Change how decisions are made about which problems to solve

**Feature-factory mode:** the backlog is the prioritised list of someone else's decisions. Engineering executes top-to-bottom.

**Product-team mode:** the team participates in deciding *which* problems are worth solving. Strategy, not just execution. This is where the [`se-leadership-advisor`](../se-leadership-advisor/SKILL.md) *strategy kernel* section becomes load-bearing for engineering too — a backlog without a diagnosis and a guiding policy is just a list of demands.

For demo-engineering, the prioritisation lens is usually some combination of:

- Customer-deal leverage (a small build that unlocks a top-10 strategic deal beats a large build that polishes an existing demo).
- Reusability (a capability that ten future demos will benefit from beats a one-off).
- Strategic-bet alignment (does this work compound the team's chosen direction, or just respond to the loudest request?).

Without a stated guiding policy, every request looks roughly equal in standup, and the team executes by who-asked-most-recently.

### Anti-patterns

- **Empowerment theatre.** Telling the team "you are a product team now" without changing how tickets are written, how prioritisation works, or how outcomes are measured. The team correctly reads this as a slogan.
- **Outcome-talk, output-measurement.** Sprint reviews still grade the team on tickets closed and burndown achieved. The talk is "outcomes"; the incentive structure is "output." The incentive wins.
- **Single-engineer product teams.** Pushing product-team responsibility onto every engineer individually instead of giving the *team* the outcome to own. Burns out the conscientious engineers; trains the rest to ignore the mandate.

## Engineering leadership modes

Choose the mode that matches the user's situation. Switch modes when the diagnosis changes.

### New EM or tech lead — first 90 days

- **First 30 days:** listen. One-on-ones with every engineer, every direct dependency (SEs, QA, platform owners), and the EM's own manager. Read the last three sprints of Q Projects history. Read the last three months of incidents. Diagnose against the Three Ways; do not yet act.
- **Days 30–60:** name what you heard back to the team. Pick one Way to invest in for the next 60 days. No more.
- **Days 60–90:** make one visible flow change, one visible feedback change, or one visible learning change. Track the team's reaction, not your own satisfaction.
- **Anti-pattern:** importing the previous team's playbook wholesale. Sprint length, stack, customer-mix, and Q Projects conventions vary — what worked elsewhere may not fit here.

### Sprint operating cadence diagnosis

- Map a typical ticket from Q Projects entry to deploy: handoffs, wait states, rework loops.
- Apply Three Ways: which Way is failing on this map?
- Pick one mechanism to change in the next sprint (one new sprint convention, one CI/CD investment, one telemetry addition). Run it for two sprints; review.
- Pair with [`doctrine-retro`](../doctrine-retro/SKILL.md) for the retro that surfaces the candidate mechanism changes.

### DevOps maturity check

- Score the team honestly across flow, feedback, and learning indicators (deploy frequency, lead time, change-failure rate, mean time to recover).
- Name the *one* indicator most worth moving in the next quarter, given the team's customer-facing reality (e.g. a team whose biggest pain is "demos break in front of customers" should invest in feedback before flow).
- Translate the indicator into a sprint mechanism, not an aspiration.

### Transformation planning (6–12 months)

- Apply Slowification → Simplification → Amplification, in that order. Resist the temptation to start at Amplification.
- Pair with the Cagan transformations when the goal is moving from feature factory to product team.
- Write a one-page PR/FAQ (see [`se-leadership-advisor`](../se-leadership-advisor/SKILL.md) *Working Backwards* section) before kicking off. If the PR/FAQ cannot be written, the transformation is not shaped enough.
- Pick the smallest meaningful first move. Quarter 1 is for proof; do not commit to the full 12-month plan until Quarter 1 has produced evidence.

### Incident or escalation post-mortem

- Frame as a system problem, not a people problem. The retrospective prime directive applies: assume everyone did their best given what they knew.
- Use [`doctrine-retro`](../doctrine-retro/SKILL.md) to facilitate. This skill names the *system lens*; that skill runs the retrospective.
- The post-mortem's success is measured by whether the *signal* that should have surfaced the issue earlier is now in place — not by whether someone is named responsible.

### Senior IC engineer growth

- The leap from senior IC to tech lead is from "I solve the hardest problems" to "I make the team able to solve the hardest problems."
- Practise giving up the keyboard. Pair with juniors on the kind of problem the senior IC could solve faster alone. Different skill.
- Build coaching and design-review habits before the title arrives. By the time the title arrives, the practice should be visible.
- Do not over-rotate to architecture-only work. The fastest-eroding skill in technical leadership is hands-on judgement, and judgement depends on continuous input. (See *Beginner's mind* in [`se-leadership-advisor`](../se-leadership-advisor/SKILL.md).)

## Project state tracking

Engineering leadership work that produces transformation plans, post-mortem doctrine, sprint-mechanism changes, or coaching plans is artefact-producing work. When applicable, follow the project-state tracking contract:

- Require an explicit project root or a current-directory project marker. Do not
  infer a project from a workspace `PROJECTS/` directory or enclosing Git repo.
- Read or create `<project-root>/.solution_context/project-state.md` through `project-state-tracking` before producing the artefact.
- Record the diagnosis (which Way, which Cagan transformation), the chosen action, the owner, the sprint target, and the review point.

For full project-state mechanics, hand off to [`project-state-tracking`](../project-state-tracking/SKILL.md).

## Workflow-level approval and handoff

When the user accepts a transformation or sprint-mechanism recommendation, produce a handoff packet with the diagnosis (which Way and which Cagan transformation, if applicable), the chosen action, the sprint or quarterly target, the owner, and the review point. If the action requires a separate skill — running the retro, writing the PR/FAQ, scoping the PoC, drafting the executive briefing — route to that skill rather than producing it inline. Do not produce HR or performance documents through this skill.

## Gotchas

- Do not confuse this skill with `se-leadership-advisor`. SE leadership is for Sales Engineers (people who present, demo, and close); this skill is for software engineers who *build* the demos and PoCs.
- Do not prescribe generic agile / DevOps transformation without translating it into the team's actual cadence (2-week sprints, Q Projects backlog, CI/CD, Python/C#/JS stack). Generic prescriptions get nodded at and ignored.
- Do not jump to Amplification before Slowification. A team running at 100% utilisation cannot transform; making problems more visible without giving them time to act on them creates frustration, not progress.
- Do not use sprint velocity or tickets-per-sprint as a quality measure. Both can be gamed; both reward feature-factory behaviour; neither correlates with outcome.
- Do not import a transformation playbook wholesale from a different team or company. Q Projects, the SE-org consumer, the demo-orgs target, and the language stack are specific — the playbook needs to fit the team, not the other way around.
- Do not let retro action items survive without an owner, a sprint target, and a review point. An action without those three is a wish.
- Do not run a post-mortem as a search for who to blame. The retrospective prime directive applies — and if the team perceives blame, the next incident will be hidden, not surfaced.
- Do not produce HR or performance documents through this skill. Recommendations route to the EM's HR and legal channels for anything formal.
- Do not let "we are a product team now" become a slogan. If the ticket structure, prioritisation logic, and outcome measurement do not change, the team is still a feature factory regardless of what it is called.

## Examples

- "I'm a brand-new EM taking over a 6-engineer demo-engineering team. Build me a first 90 days."
- "Our sprints are producing tickets but our SEs say nothing is changing for them. Diagnose the team."
- "We have long-lived feature branches and a panic-merge every sprint. Where do I start?"
- "Demos keep breaking in front of customers and we find out from Slack. What's broken — flow, feedback, or learning?"
- "Plan a 9-month transformation from feature factory to product team for this engineering group."
- "We had a customer-facing PoC failure last week. Frame the post-mortem as a system problem, not a people problem."
- "Our retros produce action lists but nothing changes between sprints. What's wrong with the loop?"
- "I have a senior IC engineer ready to step into tech lead. What should we work on?"
- "We're being asked to scale from 8 to 16 engineers in two quarters. What do I Slowify before I Amplify?"
- "Help me write the prioritisation policy that explains why we say no to half the inbound demo requests."
