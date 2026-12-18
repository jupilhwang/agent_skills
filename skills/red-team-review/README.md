# red-team-review

Adversarial review for plans, proposals, demo strategies, PoC scopes, and executive recommendations.

## Quick Start

```
/red-team-review
```

Ask questions like:

- "Red-team this demo strategy."
- "Stress-test this PoC scope."
- "Find weak assumptions in this recommendation."
- "What objections will the customer raise?"

## What This Skill Does

1. Reviews assumptions, evidence, logic, feasibility, dependencies, and narrative fit.
2. Selects the right adversarial mode: plan stress test, proposal/color-team review, competitor challenge, cognitive-bias review, PoC risk review, executive-message review, or solution approach review.
3. Prioritizes findings by severity, likelihood, and decision impact.
4. Explains confirmation evidence and mitigation for each major risk.
5. Identifies likely customer, evaluator, competitor, executive, procurement, legal, security, or internal objections.
6. Flags cognitive traps and missing challenge-network reviewers.
7. Ends with a go, no-go, or go-with-conditions recommendation when supported.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.1.1 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Added a grill-me redirect to the description. |
| 1.1.0   | 2026-05-28 | Added **buyer-indecision review mode (JOLT)** for plans heading toward no-decision (tests judgment, explicit recommendation, scoped options, risk-removal), an indecision pre-mortem prompt, a strengthened "Likely objections" note, and one example prompt. Drawn from Dixon & McKenna's *The JOLT Effect* (2022). |
| 1.0.2   | 2026-05-20 | Added professional red-team operating rules, proposal/color-team review modes, competitor challenge, cognitive-bias checks, challenge-network guidance, a formal output pattern, and stronger decision-gate handling. |
| 1.0.1   | 2026-05-20 | Added risk handoff guidance for converting red-team findings into approved mitigation work for specialist agents. |
| 1.0.0   | 2026-05-15 | Initial import adapted from the Soma red-team-review skill; removed subagent assumptions and aligned output to repo skill standards. |
