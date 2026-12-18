# engineering-leadership-advisor

Leadership and coaching guidance for **Salesforce demo-engineering teams** — the software developers and engineers who build demo solutions and customer PoCs on the Salesforce platform. The team works in 2-week Scrum sprints, tracks work in Q Projects (the QLABs Asana-based system), runs CI/CD pipelines, and ships in Python, C#, and JavaScript.

## Quick Start

```
/engineering-leadership-advisor
```

Ask questions like:

- "I'm a brand-new EM taking over a 6-engineer demo-engineering team. Build me a first 90 days."
- "Our sprints produce tickets but our SEs say nothing is changing. Diagnose the team."
- "Plan a 9-month transformation from feature factory to product team for this group."
- "Demos keep breaking in front of customers and we find out from Slack. What's broken?"

## What This Skill Does

1. **Diagnoses sprint operating issues against the Three Ways** (flow, feedback, continuous learning) drawn from *The DevOps Handbook* — most "we are slow" requests resolve to a specific Way, not all three.
2. **Plans transformations** through Slowification → Simplification → Amplification (Kim and Spear, *Wiring the Winning Organization*) — in that order. Most failed transformations skip Slowification.
3. **Moves teams from feature factory to product team** through Cagan's three transformations (changing how products are built, how problems are solved, and how decisions are made about which problems to solve).
4. **Routes work into one of six leadership modes**: new-EM first 90 days, sprint cadence diagnosis, DevOps maturity check, transformation planning, incident post-mortem, senior IC growth.
5. **Anchors recommendations in the team's actual operating reality** — 2-week sprints, Q Projects backlog, CI/CD, Python / C# / JavaScript stack. Generic agile prescriptions are translated into sprint mechanics or rejected.
6. **Hands off to other skills** (`se-leadership-advisor`, `doctrine-retro`, `discovery-draper`, `red-team-review`, `poc-lifecycle`, `pitch-advisor`, `exec-ready-review`, `project-state-tracking`) when the request is not an engineering-leadership question.

## Audience

This skill is for **engineering managers and tech leads** of internal Salesforce demo-engineering teams. It is *not* for:

- Sales Engineer leadership — use [`se-leadership-advisor`](../se-leadership-advisor/README.md).
- Customer engineering org assessment — out of scope for this repo.
- Doing the engineering itself — use [`demo-build-advisor`](../demo-build-advisor/README.md) and the metadata skills.
- Specific incident facilitation — use [`doctrine-retro`](../doctrine-retro/README.md).

## Sources

- Gene Kim, Jez Humble, Patrick Debois, John Willis, *The DevOps Handbook* (2016, 2nd ed. 2021) — Three Ways: flow, feedback, continuous learning.
- Gene Kim and Steven Spear, *Wiring the Winning Organization* (2024) — Slowification, Simplification, Amplification, with the Simplification sub-moves of incrementalisation, modularisation, and linearisation.
- Marty Cagan, *Inspired* (2017) — product team vs feature factory, missionaries vs mercenaries.
- Marty Cagan, *Empowered* (2020) — coaching and team topology for product teams.
- Marty Cagan, *Transformed* (2024) — three transformations: how products are built, how problems are solved, and how decisions are made about which problems to solve.

## Boundaries

This skill is for the leadership *system* of a demo-engineering team — sprint cadence, transformation planning, post-mortem framing, hiring and growth, prioritisation policy. It is not:

- SE leadership or coaching — use [`se-leadership-advisor`](../se-leadership-advisor/README.md).
- Demo build planning or PoC scoping — use [`demo-build-advisor`](../demo-build-advisor/README.md), [`poc-lifecycle`](../poc-lifecycle/README.md).
- Incident-specific blameless retrospective facilitation — use [`doctrine-retro`](../doctrine-retro/README.md).
- HR or performance documents — recommendations from this skill route to the EM's HR and legal channels.

## Operating context this skill assumes

The skill treats the following as ground truth and translates recommendations to fit:

- 2-week Scrum sprints, with standups, sprint planning, sprint review, retro.
- Backlog in Q Projects (QLABs-hosted, Asana-based).
- CI/CD pipelines deploying to scratch orgs, demo orgs, and PoC orgs.
- Python and C# backend; JavaScript frontend; some Apex / LWC / Flow on the Salesforce surface.
- Output consumed by SEs (immediate downstream) and customers in PoCs (eventual downstream).

If a recommendation would change because of cadence, stack, or consumer model, the skill says so explicitly rather than handing back generic agile prescriptions.

## Version history

| Version | Date       | Highlights                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| ------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.0.4 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Labelled the hard-coded sprint cadence, tracker and stack as defaults to confirm with the user. |
| 1.0.3   | 2026-09-09 | Replaced a broken local link to a nonexistent Apex skill with an accurate handoff to installed Salesforce build skills. |
| 1.0.2   | 2026-08-27 | Replaced the stale workspace `PROJECTS/` criterion with explicit/current project-root tracking requirements. |
| 1.0.1   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.0   | 2026-06-01 | Initial release. Three Ways diagnosis (flow, feedback, continuous learning) drawn from *The DevOps Handbook*. Slowification / Simplification / Amplification transformation framework drawn from *Wiring the Winning Organization*, with Simplification's three sub-moves (incrementalisation, modularisation, linearisation). Cagan's three transformations from feature factory to product team. Six engineering-leadership modes. Audience and operating context anchored in 2-week sprints, Q Projects backlog, CI/CD, and the Python / C# / JavaScript stack. Routes SE leadership work to `se-leadership-advisor`. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
