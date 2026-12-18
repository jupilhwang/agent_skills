# se-leadership-advisor

Leadership and coaching guidance for Salesforce Sales Engineers and SE managers — the 3+1 Rules of SE Leadership, Trusted Advisor behaviours, and the Six Habits coaching vocabulary.

## Quick Start

```
/se-leadership-advisor
```

Ask questions like:

- "I'm a brand-new SE manager. Help me build my first 90 days."
- "Diagnose this team — losses are up, demos look fine, what is actually wrong?"
- "Coach me on a one-on-one with [SE]. Habit 3 keeps slipping."
- "I am technically the strongest SE on my team, but customers ask for my AE in escalations. What is going on?"

## What This Skill Does

1. Diagnoses SE leadership issues against the **3+1 Rules** — Talent, Operating Cadence, Customer Coverage, plus Leader Health.
2. Provides **Trusted Advisor** behaviours and the trust equation (Credibility × Reliability × Intimacy ÷ Self-Orientation) for SEs whose problem is influence rather than delivery.
3. Provides a **Six Habits coaching vocabulary** so feedback can name a specific habit instead of "be more proactive."
4. Routes work into one of five **coaching modes**: new-manager first 90 days, senior-IC stepping up, team performance review, individual SE coaching, or Trusted Advisor self-assessment.
5. Hands off to other skills (`linkedin-profile-advisor`, `demo-story-advisor`, `pitch-advisor`, `discovery-draper`, `grill-me`, `red-team-review`, `doctrine-retro`) when the request is not a leadership question.

## Sources

- John Care and Chris Daly, *The Sales Engineer Manager's Handbook* (2020) — 3+1 Rules of SE Leadership.
- John Care, *The Trusted Advisor Sales Engineer* (2020) — trust equation and behaviours.
- Chris White, *The Six Habits of Highly Effective Sales Engineers* (2019) — coaching vocabulary.
- Marc Benioff and Monica Langley, *Trailblazer* (2019) — values-first leadership under conflict.
- Marty Cagan, *Inspired* (2017) and *Empowered* (2020) — missionaries-not-mercenaries team building.
- L. David Marquet, *Turn the Ship Around!* (2013) — intent-based leadership and the "I intend to" pattern.
- Ray Dalio, *Principles* (2017) — leading talented individuals through stated principles rather than orders.
- Kim Scott, *Radical Candor* (2017) — challenge plus care as the operating mode for coaching feedback.
- Richard Rumelt, *Good Strategy / Bad Strategy* (2011) — the strategy kernel (diagnosis, guiding policy, coherent actions) and bad-strategy tells.
- Don Gause and Gerald Weinberg, *Are Your Lights On?* (1990) — defining the problem before solving it.
- Bill Carr and Colin Bryar, *Working Backwards* (2021) — PR/FAQ, single-threaded leadership, and Bar Raiser hiring.
- Daniel Kahneman, *Thinking, Fast and Slow* (2011) — cognitive biases in coverage, hiring, and calibration calls.

## Boundaries

This skill is for the leadership *system* — hiring, coaching, allocating, steering — for **SE teams** (Salesforce Sales Engineers). It is not:

- Personal LinkedIn or thought-leadership presence — use [`linkedin-profile-advisor`](../linkedin-profile-advisor/README.md).
- Personal preparation for one specific meeting — use [`grill-me`](../grill-me/README.md).
- Demo story / pitch authoring — use [`demo-story-advisor`](../demo-story-advisor/README.md) and [`pitch-advisor`](../pitch-advisor/README.md).
- HR or performance documents — recommendations from this skill route to the manager's HR and legal channels for anything formal.
- Internal **engineering team** leadership — software engineers who build Salesforce demo solutions and PoCs in 2-week sprints with Q Projects backlogs, CI/CD, Python/C#/JavaScript stacks. Use [`engineering-leadership-advisor`](../engineering-leadership-advisor/README.md) for that audience.

## Version history

| Version | Date       | Highlights                                                                                                                                                |
| ------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.2.1 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Moved eight supporting frameworks into `references/leadership-frameworks.md` and rewrote the description around user intent (it was within 24 characters of the limit). |
| 1.2.0   | 2026-06-01 | Added eight new sections drawn from the Practical Engineering Management reading list, all framed for SE leadership: **Missionaries, not mercenaries** (Cagan, *Inspired*/*Empowered*); **Intent-based leadership** with the "I intend to" pattern (Marquet, *Turn the Ship Around!*); **Principles-based management** for talented opinionated SEs (Dalio, *Principles*); **Radical Candor in coaching** with the four-quadrant calibration (Scott); **Strategy kernel for SE teams** with Rumelt's diagnosis / guiding policy / coherent actions and the four bad-strategy tells; **Defining the problem before solving it** (Gause/Weinberg, *Are Your Lights On?*); **Working Backwards** with PR/FAQ discipline, single-threaded leadership, and Bar Raiser hiring (Carr/Bryar); **Cognitive biases** in coverage, hiring, and calibration with explicit slow-down triggers (Kahneman, *Thinking, Fast and Slow*). New gotchas and seven new example prompts. Routes engineering-team leadership work (Salesforce demo-engineering team building demos and PoCs) to the new `engineering-leadership-advisor` skill. |
| 1.1.0   | 2026-05-28 | Added a **Values-first leadership** section between Trusted Advisor and Six Habits. Covers three concrete moves — leading with trust as a committed behaviour, beginner's mind, and naming the divergence between right and expedient under conflict — plus four anti-patterns (values theatre, selective principle, punishing the messenger, confusing tone for substance). Drawn from Marc Benioff and Monica Langley's *Trailblazer* (2019). New Gotcha and example prompt. |
| 1.0.0   | 2026-05-28 | Initial release. 3+1 Rules of SE Leadership (Talent, Operating Cadence, Customer Coverage, Leader Health) with diagnostic questions and failure modes per rule. Trust equation and Trusted Advisor behaviours. Six Habits coaching vocabulary. Five coaching modes (new-manager first 90 days, senior-IC stepping up, team performance review, individual SE coaching, Trusted Advisor self-assessment). Drawn from Care/Daly, Care, and White. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
