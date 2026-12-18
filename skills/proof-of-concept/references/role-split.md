# Role Split — Solutions Engineer / Forward Development Engineer / Technical Architect

A Salesforce **Proof of Concept (POC)** is a three-role engagement on the Salesforce side. Each role owns a non-overlapping slice of the work. Where the slice could be ambiguous — for example, who owns integration plumbing when both **Forward Development Engineer (FDE)** and **Technical Architect (TA)** are involved — this reference resolves the ambiguity explicitly.

Role ambiguity is the leading cause of POC sprawl. When two roles believe they own the same work, both invest; when neither role believes they own it, neither invests. Both failure modes blow the time-box.

---

## Roles at a glance

| Role | Owns | Does *not* own |
|---|---|---|
| **Solutions Engineer (SE)** | Customer alignment, scope discipline, executive engagement, exit-gate facilitation | The build, architecture decisions, deployment-readiness signal |
| **Forward Development Engineer (FDE)** | The build (metadata, code, data load, integration plumbing, demo data, configuration) | Customer alignment, scope negotiations, architecture posture |
| **Technical Architect (TA)** | Architecture validation, non-functional posture, deployment-readiness signal, escalation when posture is at risk | The build, customer relationship, scope negotiation |

---

## Solutions Engineer (SE)

### Owns

- **Customer alignment.** The SE is the named owner of the POC charter on the Salesforce side. Every charter section — hypothesis, success metrics, exit gates, out-of-scope, time-box — is the SE's responsibility to land in writing.
- **Scope discipline.** Scope-creep requests come to the SE first. The SE runs the charter-version-2 process when scope changes are warranted; the SE refuses (and escalates) when they are not.
- **Executive engagement.** The SE owns the relationship with the customer's executive sponsor — preparing them for the mid-point review, surfacing risks early, ensuring the sponsor stays engaged.
- **Exit-gate facilitation.** The SE prepares the [exit-gate scorecard](exit-gate-scorecard.md) jointly with the customer, runs the exit-gate meeting, and documents the outcome.
- **Hand-off ownership.** On Go-to-pilot or Go-to-design, the SE owns the canonical handoff entry for the **Solution Architect agent**, **Business Analyst agent**, and **Customer Success Manager agent**. It points to substantive artifact paths for the signed charter revisions, working build, test data, evidence captures, Architecture Decision Records, and exit scorecard rather than duplicating their content. On No-go, the SE owns the field-signal capture for the **Distinguished Solutions Engineer**.

### Does not own

- Writing Apex, Lightning Web Components (LWC), Flows, or configuration. That is the FDE.
- Making architecture decisions or producing Architecture Decision Records (ADRs). That is the TA.
- Signalling deployment-readiness. That is the TA.

### Hand-off points

- **Charter v1 confirmed → FDE starts build.** The SE does not hand the charter to the FDE until entry criteria are met.
- **Mid-point review → joint review with FDE and TA.** The SE prepares the agenda; FDE reports build status; TA reports posture.
- **Exit-gate review → joint scoring with customer.** The SE facilitates; FDE provides evidence; TA provides posture assessment.

---

## Forward Development Engineer (FDE)

### Owns

- **The build.** All metadata, all code, all configuration, all data load, all integration plumbing within the POC scope. The FDE writes the Apex, builds the Flows, configures the objects, loads the demo data, wires up the MuleSoft connection, builds the Agentforce agent — whatever the hypothesis requires.
- **Build-to-scope adherence.** The FDE works within the charter's scope and out-of-scope lists. When a scope question arises, the FDE escalates to the SE — never silently expands.
- **Build evidence for exit gate.** The FDE produces the artifacts that demonstrate the success metrics: the working build, the test data, the result captures (screenshots, recordings, dashboards). This is the evidence the SE uses at the exit-gate meeting.
- **Customer technical-contact relationship.** The FDE works daily with the customer's named technical contact — for data, access, and validation questions. The FDE is the customer-side technical contact's counterpart.
- **Tactical architecture choices.** Within the architecture posture set by the TA, the FDE makes day-to-day implementation choices (which Apex pattern, which Flow shape, which integration construct). These are tactical, not strategic — the TA reviews at posture milestones, not every commit.

### Does not own

- Customer alignment, executive engagement, scope negotiation. Those go to the SE.
- Strategic architecture decisions or non-functional posture (security, scale, performance, deployment-readiness). Those go to the TA.
- The exit-gate scoring decision. The FDE provides evidence; the SE facilitates the joint score.

### Hand-off points

- **Charter v1 confirmed → FDE starts build.** Not before.
- **Weekly check-in → FDE reports build status, blockers, scope-pressure signals.**
- **Mid-point review → FDE shows working build to customer executive sponsor.** This is a credibility moment — the FDE prepares carefully.
- **Exit-gate review → FDE presents evidence against success metrics.** The FDE does not score; the FDE presents.
- **Pilot hand-off → FDE briefs the Solution Architect agent on what was built, what worked, and what is not production-ready.** Record the outcome in the canonical handoff entry and point to the working build and evidence captures. This prevents the Solution Architect from rebuilding from scratch (loss of velocity) or copying POC code into production (loss of quality).

---

## Technical Architect (TA)

### Owns

- **Architecture validation.** Does the architecture proposed in the POC actually work? Are the integration points sound? Are the data flows correct? Will this shape extend to pilot and production scale?
- **Non-functional posture.** Security, performance, scalability, observability, reliability. The POC is not production, but the *shape* of the build must be one that can become production with reasonable effort. The TA tracks whether that is true.
- **Deployment-readiness signal.** At the exit gate, the TA signals: *"this can extend to pilot/production with the following work,"* or *"this cannot extend without rebuild,"* or *"this is conditionally extendable contingent on these specific decisions."*
- **Architecture Decision Records (ADRs).** Where the POC surfaces an architecture decision that will affect the pilot or production architecture, the TA produces an ADR. The canonical handoff entry points the Solution Architect agent to each ADR.
- **Escalation to Distinguished Solutions Engineer.** When the architectural posture is at risk — for example, the customer's data shape forces an anti-pattern, or the integration topology cannot scale — the TA escalates to the **Distinguished Solutions Engineer** for strategic guidance and (if needed) executive-altitude conversation.

### Does not own

- The build. The FDE does that. The TA reviews; the TA does not type.
- The customer relationship. The SE owns that. The TA participates at posture milestones — mid-point review, exit-gate review — not daily.
- Scope negotiation. The SE owns that. The TA flags *technical* scope concerns to the SE, who runs them through the charter-version-2 process.

### Hand-off points

- **Charter v1 review → TA reviews architecture assumptions in the charter.** If the hypothesis is not architecturally testable as written, the TA flags before kickoff.
- **Weekly check-in → TA reviews FDE's tactical choices for posture drift.** Light-touch; not a code review.
- **Mid-point review → TA produces a posture assessment.** Green / yellow / red, with named risks.
- **Exit-gate review → TA produces the deployment-readiness signal.** This is one of the four scorecard axes (see [exit-gate-scorecard](exit-gate-scorecard.md)).
- **Pilot hand-off → TA hands ADRs and posture assessment to the Solution Architect agent.**

---

## Resolved ambiguities

These are the role-splits that are most often muddled. Each is resolved here.

### "Who owns integration plumbing — FDE or TA?"

**The FDE builds the integration. The TA validates the integration's shape.**

The FDE writes the named credential, configures the External Service or MuleSoft flow, sets up the field mapping, handles the error case. The TA reviews: is this integration topology one that extends to production? Is the authentication pattern reusable? Are the failure modes covered? The TA does not write the integration; the TA signals whether the integration's *shape* will hold up.

### "Who owns data-model decisions?"

**The TA owns the strategic data-model shape. The FDE owns the tactical configuration.**

If the POC requires a custom object, the TA confirms whether a custom object (vs. a standard object extension, vs. a Data Cloud Data Model Object) is the right call given the customer's broader data architecture. The FDE then builds it. If the FDE later discovers the data does not fit, the FDE escalates to the TA — not to the SE — because this is an architecture question, not a scope question.

### "Who owns 'this success metric is not measurable with the data we have'?"

**The FDE flags it. The SE fixes it.**

The FDE notices when measurement is not possible. The FDE escalates to the SE. The SE runs the charter-version-2 process to fix the metric (or replace it), then re-confirms with the customer executive sponsor. The TA participates only if the data limitation reflects an architecture issue (e.g., the customer's data architecture genuinely cannot produce the signal).

### "Who handles the customer's 'while you are in there' request?"

**The SE handles it. Always.**

When the customer technical contact asks the FDE *"can you also just add this one thing?"* — the FDE's answer is always *"let me bring that to the SE — we will look at the impact and come back to you."* The FDE does not say yes. The FDE does not say no. The FDE routes to the SE. The SE runs the charter-version-2 process.

### "Who decides whether the POC has succeeded?"

**Nobody alone. The exit-gate scorecard is scored jointly with the customer.**

The SE facilitates. The FDE presents evidence. The TA presents posture. The Value Engineer presents re-scored value. The customer co-scores. The exit gate is the *output* of the joint scoring — it is not a decision Salesforce makes and announces.

---

## Escalation paths

| Trigger | Escalates to | Why |
|---|---|---|
| Architecture posture at risk (anti-pattern forced, scale topology infeasible, security shape unworkable) | **Distinguished Solutions Engineer** (via TA) | Strategic-altitude guidance and, if needed, executive-altitude customer conversation |
| Scope-creep request that cannot be accommodated and customer is pushing | **Account Executive** (via SE) | Commercial decision — is this a free POC or a paid services engagement? |
| Customer executive sponsor disengaging | **Account Executive** (via SE) | Relationship-altitude intervention |
| FDE blocked by customer-environment issues for > 3 days | **Solutions Engineer** (immediately) | Time-box risk; SE escalates to customer technical contact's manager via Account Executive |
| Value Engineer's projections no longer hold under POC data | **Account Executive** (via SE) | Commercial conversation — is the deal still funded at this size? |
| TA signals "cannot extend to production" mid-POC | **Solutions Engineer** (immediately) | Decision: continue POC for learning, or stop early? Run jointly with customer. |

Record each escalation, its current risk, mitigation, owner, and closure in `<project-root>/.solution_context/project-state.md` when it occurs and update it at recurring checkpoints. Do not mutate the charter for operational escalation status. Revise it only when approved charter-controlled term changes affect signed commitments, and preserve every signed charter revision as a substantive artifact. Escalation is not a failure — it is the system working as designed.

---

## How the three roles collaborate

In practice, a healthy POC looks like:

- **Daily**: FDE works with customer technical contact. SE tracks blockers and customer signals. TA available on demand for tactical questions.
- **Weekly**: SE-FDE-TA check-in (30 minutes). Build status, blockers, posture concerns, scope pressure, risk register update.
- **Bi-weekly or mid-point**: Joint review with customer executive sponsor and Account Executive. Mid-point assessment. Are we tracking? Adjust.
- **Final week**: SE prepares scorecard. FDE consolidates evidence. TA consolidates posture assessment. Value Engineer re-scores. Exit-gate review.
- **Post-exit**: SE owns the canonical handoff entry and its substantive artifact paths. FDE briefs Solution Architect (on Go-to-pilot or Go-to-design). TA hands over ADRs. Field signal captured for Distinguished Solutions Engineer regardless of outcome.

When the three roles are working well, the customer experiences a single coherent Salesforce engagement — not three vendors with overlapping work. That coherence is the SE's job to architect and the team's job to execute.
