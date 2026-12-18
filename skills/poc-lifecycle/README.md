# poc-lifecycle

Lightweight proof-of-concept lifecycle planning for Salesforce technical evaluations.

## Quick Start

```
/poc-lifecycle
```

Ask questions like:

- "Define success criteria for this PoC."
- "Create a kickoff plan for a technical evaluation."
- "Review this PoC for scope creep."
- "Turn these results into a decision readout."

## What This Skill Does

1. Defines the decision the PoC must support.
2. Structures the PoC through qualify/charter, kickoff, execute/learn, and closeout stages.
3. Converts outcomes into measurable success criteria, evidence sources, thresholds, and kill criteria.
4. Designs minimum-proof experiments around riskiest assumptions.
5. Captures scope, stakeholders, timeline, risks, dependencies, and change-control rules.
6. Keeps build work tied to proof requirements and prevents build-trap scope creep.
7. Creates or updates `docs/POC_PLAN.md` when requested.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.2.1 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Added build-skill redirects to the description. |
| 1.2.0   | 2026-09-01 | Added canonical pre-write and pre-handoff PoC checkpoints, while keeping `docs/POC_PLAN.md` as the durable plan artifact and defining approval packets as state plus referenced deliverables. |
| 1.1.0   | 2026-05-28 | Added a **Buyer enablement at closeout** section (recorded clip, decision worksheet, FAQ, value/ROI placeholder, jointly-written mutual action plan), extended the `docs/POC_PLAN.md` outline, added a Gotcha, and one example prompt. Drawn from Hess's *Selling Is Hard. Buying Is Harder.* (2020) and Nasralla's *Selling With* (2023). |
| 1.0.2   | 2026-05-20 | Added PoC lifecycle stages, minimum-proof experiment design, Build-Measure-Learn checkpoints, evidence-strength ratings, customer-feedback discipline, build-trap prevention, change-control rules, and a richer `docs/POC_PLAN.md` artifact outline. |
| 1.0.1   | 2026-05-20 | Added PoC checkpoint, workflow-level approval, and specialist handoff guidance for confirmed technical evaluation plans. |
| 1.0.0   | 2026-05-15 | Initial import adapted from the Soma poc-lifecycle skill; added scope-control guidance and local skill handoffs. |
