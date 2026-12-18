# Exit-Gate Scorecard

Every Salesforce **Proof of Concept (POC)** ends at an exit gate. The exit gate is selected jointly with the customer, scored against four named axes, and produces one of four outcomes: **Go-to-pilot**, **Go-to-design**, **Pause**, or **No-go**.

The scorecard is reviewed jointly at the exit-gate meeting. Salesforce does not score in isolation — the customer co-scores. A unilateral Salesforce score (and unilateral exit decision) is one of the documented [POC anti-patterns](poc-anti-patterns.md).

---

## The four axes

Each axis is scored 0–10. Total range: 0–40.

### Axis 1: Technical fit (0–10)

> *"Does the platform solve the hypothesis as stated?"*

This axis assesses whether the build does what the hypothesis said it would do, against the customer's data, within the constraints set in the charter.

- **0–2** — Hypothesis disproven. The platform cannot do this with the customer's data, or the gap to the success metrics is large enough that no reasonable rebuild closes it.
- **3–4** — Significant technical gaps. Hypothesis partially supported but with material caveats; the build works in narrow conditions but fails on customer-realistic edge cases.
- **5–6** — Hypothesis supported with named gaps. The platform does what was claimed for the core flow; specific extensions or hardening are required for pilot.
- **7–8** — Hypothesis met. The platform solves the hypothesis as stated. Minor refinement needed for production but no fundamental rework.
- **9–10** — Hypothesis exceeded. Stretch targets met or exceeded. The build is more capable than the charter required.

**Evidence basis:** Forward Development Engineer (FDE) presents working build, success-metric measurements against the charter's targets, and any failure-case observations.

---

### Axis 2: Value validated (0–10)

> *"Do the Value Engineer's projected outcomes hold up under POC data?"*

This axis is co-scored by the **Value Engineer** and the customer. Pre-POC, the Value Engineer produced a baseline and projection (e.g., *"40% deflection produces $3.2M in annualized cost avoidance"*). The POC produced actual numbers. Do the projections still hold?

- **0–2** — Value disproven. Either the metric was not achieved, or it was achieved but the financial model that depended on it does not hold (e.g., the throughput exists but the cost-savings logic was wrong).
- **3–4** — Value materially reduced. POC results force a downward revision of the business case large enough that the deal economics change.
- **5–6** — Value validated with adjustments. The projection holds in shape but with adjusted numbers; the business case is still defensible at the customer's funding threshold.
- **7–8** — Value validated as projected. POC results align with pre-POC projections. The customer's executive sponsor can defend the investment with the same numbers used to justify the POC.
- **9–10** — Value exceeded. POC results allow the Value Engineer to revise projections upward.

**Evidence basis:** Value Engineer presents pre-POC baseline, POC-derived measurements, and revised projection. The customer's executive sponsor confirms (or contests) the revised numbers.

---

### Axis 3: Stakeholder buy-in (0–10)

> *"Is the executive sponsor still engaged? Has the buying committee converted?"*

A POC is not just a technical experiment — it is a stakeholder-conversion exercise. This axis assesses whether the people who matter on the customer side are now ready to fund the next stage.

- **0–2** — Sponsor disengaged or replaced. Buying committee fragmented. Champion has lost internal support. Even a technically successful POC cannot be funded into pilot.
- **3–4** — Sponsor engaged but committee is split. Material internal-customer work required before pilot funding is plausible.
- **5–6** — Sponsor engaged. Committee mostly aligned, with one or two named blockers. A specific stakeholder-conversion plan exists with named actions.
- **7–8** — Sponsor engaged, committee aligned, no significant blockers. Customer executive sponsor verbally commits to next-stage funding contingent on Statement of Work.
- **9–10** — Sponsor became advocate. Committee unanimous. New stakeholders surfaced who were not in the original buying group, expanding the deal.

**Evidence basis:** Solutions Engineer reports sponsor engagement signals from mid-point review and exit-gate meeting; Account Executive reports commercial-side signals; the executive sponsor's own statements at the exit-gate meeting are the strongest evidence.

---

### Axis 4: Deployment-readiness (0–10)

> *"Can this go to pilot or production without rework?"*

This axis is scored by the **Technical Architect (TA)**. It assesses whether the POC build's *shape* — architecture, integration topology, security posture, scalability assumptions, observability — extends to pilot and production with reasonable additional work, or whether a substantial rebuild is required.

- **0–2** — Rebuild required. The POC was architected for the hypothesis test only and has fundamental gaps (security, scale, integration topology) that pilot and production cannot inherit. The Solution Architect agent will start mostly from scratch.
- **3–4** — Significant rework. Core patterns reusable but several layers (e.g., security model, error handling, integration topology) need redesign before pilot.
- **5–6** — Pilot-extensible with named gaps. The build can extend to pilot scope after addressing a named list of gaps; production requires further work documented in Architecture Decision Records (ADRs).
- **7–8** — Pilot-ready posture. The architecture extends to pilot with hardening only. ADRs are in place. Production path is clear and documented.
- **9–10** — Production-shaped. The architecture is one that, with pilot-stage hardening, can become production. No fundamental rework required.

**Evidence basis:** Technical Architect presents posture assessment, named architectural gaps (if any), and ADRs produced during the POC.

---

## Total and threshold guidance

Sum the four axes for a total in the range 0–40.

| Total | Suggested gate | Meaning |
|---|---|---|
| **≥ 32** | **Go-to-pilot** | Strong on all axes. Pilot is the right next vehicle. Customer Success Manager and Solution Architect engage. Account Executive scopes pilot Statement of Work. |
| **24–31** | **Go-to-design** | Strong technical signal but not yet ready for pilot. Specific gaps identified — typically in deployment-readiness or stakeholder buy-in. A design engagement (under a Statement of Work) is the right next step. |
| **16–23** | **Pause** | Mixed signal. Hypothesis is plausible but external factors prevent meaningful pilot decision (sponsor situation, customer reorganization, value still unvalidated, posture concerns). Restart criteria agreed in writing; named trigger event and review date. |
| **< 16** | **No-go** | Insufficient signal across multiple axes. Hypothesis is materially disproven, or value cannot be defended, or stakeholder situation makes funding implausible. Capture field signal; preserve relationship; Distinguished Solutions Engineer informed. |

These thresholds are *suggested*, not *binding*. The exit-gate meeting is where Salesforce and the customer jointly agree the gate. The score informs; it does not decide.

### When the score and the gate disagree

It is common — and correct — for the gate decision to diverge from the raw score. Examples:

- **Score 34 (Go-to-pilot suggested), but customer is in mid-acquisition.** Gate is **Pause**. Restart criterion: post-acquisition close.
- **Score 26 (Go-to-design suggested), but customer's competitor signed a deal yesterday and the customer wants to move now.** Gate may be **Go-to-pilot** with pilot scope tightened to address the named gaps.
- **Score 12 (No-go suggested), but the failure is purely on data-access (customer never provisioned the data) — hypothesis was never actually tested.** Gate is **Pause**, not No-go. The hypothesis is unproven, not disproven.

The score surfaces the signal; the joint conversation produces the gate.

---

## Scorecard meeting structure

A 90-minute exit-gate meeting:

1. **0–10 min — Re-cap of charter.** Solutions Engineer reads the hypothesis, success metrics, and exit-gate definitions back to the room. This anchors the conversation in what was agreed at kickoff.
2. **10–25 min — Technical fit (Axis 1).** FDE presents build and evidence. Customer technical contact validates. Joint score.
3. **25–40 min — Value validated (Axis 2).** Value Engineer presents pre-POC baseline and POC-derived results. Customer executive sponsor responds. Joint score.
4. **40–55 min — Stakeholder buy-in (Axis 3).** SE and Account Executive frame; customer executive sponsor speaks to internal alignment. Joint score.
5. **55–70 min — Deployment-readiness (Axis 4).** TA presents posture assessment and ADRs. Customer's information-technology stakeholder validates. Joint score.
6. **70–85 min — Total and gate decision.** Sum scores, surface threshold, run gate-and-score-disagreement check, agree gate.
7. **85–90 min — Hand-off and next steps.** Name the hand-off owners, dates, and the next concrete action on each side.

A meeting that takes less than 60 minutes is unlikely to have done the work. A meeting that runs over 120 is signalling that the charter was unclear — capture that as a learning for the next POC.

---

## Documentation

The completed exit scorecard remains a legitimate deliverable. Within 24 hours, the Solutions Engineer records its path, the four axis scores and total, the jointly agreed decision and rationale, validation, and next action in `<project-root>/.solution_context/project-state.md`. Record recipients and ownership in `context.handoffs`, with pointers to the scorecard, signed charter revision, evidence captures, Architecture Decision Records, working build, and test data. Do not create a standalone status or handoff ledger.

The Solutions Engineer circulates the scorecard to:

- Customer executive sponsor and customer technical contact
- Account Executive
- FDE, TA, Value Engineer
- Distinguished Solutions Engineer (field signal, regardless of outcome)
- On Go-to-pilot: Customer Success Manager and Solution Architect
- On Go-to-design: Solution Architect and Business Analyst
- On Pause: re-engagement trigger event and review date
- On No-go: relationship-preservation note for the Account Executive

The exit scorecard is a substantive artifact that survives the POC. Canonical state carries its current status and handoff pointer so the deal can resume without turning the scorecard into an operational ledger.
