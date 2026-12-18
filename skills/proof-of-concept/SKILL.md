---
name: proof-of-concept
description: "Disciplined proof-of-concept method for Solutions Engineers, Forward Development Engineers, and Technical Architects: time-boxed builds that prove one hypothesis with entry criteria, success metrics, and exit gates. Use when a customer needs technical validation beyond a demo but short of a pilot, or on questions like \"should we run a POC\", \"how do we scope a proof-of-concept\", \"exit criteria for POC\", \"POC vs pilot vs demo\"."
trigger: TRIGGER when a user asks about scoping, planning, executing, or exiting a proof-of-concept; or when an engagement is moving past demo and toward technical validation
examples:
  - "Should we run a POC for this customer?"
  - "How do we scope a proof-of-concept for the data integration?"
  - "What are the exit criteria for this POC?"
  - "When does a POC become a pilot?"
  - "Customer is asking for a POC, what should we ask before saying yes?"
  - "Our POC has been running for 6 months, what do we do?"
  - "What's the difference between a POC and a demo?"
---

# Proof-of-Concept Skill

## Contents

- Artifact dependency guard — project-state-tracking prerequisite
- What this skill does / Core principles — purpose and rules
- Decision: should this be a POC? — go/no-go test
- Canonical POC checkpoints — before FDE work, recurring, closeout
- POC charter / POC vs demo vs pilot / Roles and ownership — definition and responsibilities
- Exit-gate scorecard — scoring the outcome
- Anti-patterns — common failures
- Hand-offs / Skill cross-references — next steps after go, closed-won, or no-go; related skills
- Files: `references/` (poc-charter-template, exit-gate-scorecard, poc-vs-demo-vs-pilot, role-split, poc-anti-patterns)

## Artifact dependency guard

Before the first file write or external mutation, require: required capability: `project-state-tracking`; minimum version: `2.9.2`; `verified_by_orchestrator: true|false`. Trust prior verification only when all three exact fields are present, the capability and minimum version match, and `verified_by_orchestrator: true`; otherwise independently verify `project-state-tracking 2.9.2+`. If unavailable or incompatible, read-only guidance remains available, but stop before creating artifacts, editing `.gitignore` or project instructions, changing canonical state, or mutating external state. Return exactly: `project-state-tracking 2.9.2+ is required before artifact or project-state writes. Read-only guidance remains available. No files or external state were changed.`

## What this skill does

This skill provides a disciplined, time-boxed method for scoping, executing, and exiting a Salesforce **Proof of Concept (POC)** — a technical validation vehicle used by Solutions Engineers, Forward Development Engineers (FDEs), and Technical Architects (TAs) when a customer needs more than a demo but is not yet ready for a pilot. It defines when a POC is the right vehicle, who owns which slice of the work, what entry and exit criteria look like, and how to score readiness for the next stage. Every recommendation it produces is built around the principle that a POC is a **hypothesis test**, not a free build.

---

## Core principles

- **A POC is a time-boxed hypothesis test.** It exists to prove or disprove one specific technical claim against the customer's data and constraints — not to build a working production system.
- **Exit criteria are defined *before* kickoff.** If you cannot agree exit criteria with the customer in writing before work begins, you do not have a POC — you have an open-ended build.
- **The Value Engineer is engaged before kickoff.** A POC without a Value Engineer baseline produces a working demo and no quantified business case — the customer cannot fund a pilot from that.
- **The role split is explicit.** Solutions Engineer owns customer alignment and exit-gate facilitation; Forward Development Engineer (FDE) owns the build; Technical Architect (TA) owns architecture validation and deployment-readiness signal. Ambiguity here is the leading cause of POC sprawl.
- **Perpetual POCs destroy customer trust.** A POC that drags past its time-box signals that Salesforce cannot decide whether the platform fits — the customer concludes it does not.
- **Demo first, POC second.** A POC is never the *first* technical conversation. The customer must have seen a tailored demo and identified a specific gap that requires customer-data validation.
- **Out-of-scope is a feature.** What is explicitly *not* in scope is as important as what is — it protects the time-box and prevents scope creep from masquerading as discovery.

---

## Decision: should this be a POC?

Run this decision tree before agreeing to a POC. If any answer is "no," do not start the POC — fix the gap first or escalate.

1. **Has the customer seen a tailored demo?**
   - If **no** → demo first. A POC built before the customer has seen a demo wastes both sides' time validating something they do not yet believe is plausible. Hand off to the **demo-build-advisor** skill or the Solutions Engineer agent for demo planning.

2. **Is the hypothesis specific and testable in one sentence?**
   - If **no** → discovery first. An untestable hypothesis ("will Salesforce work for us?") produces an untestable POC. Run the **discovery-draper** skill or the Solutions Engineer agent's diagnosis loop until the Critical Business Issue narrows to a single, testable claim.

3. **Is there an executive sponsor on the customer side?**
   - If **no** → escalate before POC. Without an executive sponsor, the POC has no path to a funded pilot — even if the hypothesis is proven. Solutions Engineer should escalate to the Account Executive to identify and qualify a sponsor.

4. **Is there a Value Engineer engagement (or a Value-Realization baseline)?**
   - If **no** → engage the Value Engineer before POC. The POC must validate not just *technical fit* but *projected value*. Without a baseline, exit-gate scoring cannot answer "is the value still there under real customer data?"

5. **Is the customer prepared to define exit criteria with us in writing?**
   - If **no** → no POC. A customer who will not agree exit criteria is signalling either (a) low commitment, or (b) intent to extract free engineering. Both are reasons to walk away from a POC and request a paid pilot or services engagement instead.

If all five answers are "yes," proceed to charter the POC.

---

## Canonical POC checkpoints

Use **project-state-tracking** for durable POC continuity. Resolve the Salesforce project root, then read or create `<project-root>/.solution_context/project-state.md` before producing artifacts or beginning POC work.

### Before FDE work

Before any FDE work begins, resolve the project root and use **project-state-tracking** to checkpoint the qualification outcome, hypothesis, scope proposal, approvals, owner, intended charter path, and next action in `<project-root>/.solution_context/project-state.md`. After approval, add the charter path, charter version, and sign-off status. Do not copy the charter contents into canonical state; point to the signed version as a substantive artifact.

When `/assemble-team` selects this skill, it runs in a serialized precondition lane rather than as an Agent-tool worker. Accept only `assemble-phase-0-proof-of-concept`, the approved `docs/poc/<customer-slug>-poc-charter.md` path, the exact artifact dependency marker, and the complete general specialist delta contract. Read canonical state but do not write it. Write only the assigned charter path, then return the supplied general delta envelope with the qualification outcome, charter sign-off validation, blockers, handoff, and proposed next action. Return `completed` only when all five qualification questions pass and the charter is approved; otherwise return `blocked` or `failed`. Do not begin or recommend concurrent FDE, Phase 2, or Phase 3 work before that completion.

### Recurring checkpoints

At each daily, weekly, midpoint, and final gate, update canonical state with the hypothesis and experiment status, gate status, evidence paths, validation, scope decisions, blockers, risks, owner, and next action. Record approved scope changes as decisions and point to the applicable signed charter revision rather than reproducing it.

### Closeout checkpoint

At closeout, record the scorecard path, axis scores and total, jointly agreed exit decision, rationale, handoff, and next action in canonical state. Each handoff points to the working build, test data, evidence captures, Architecture Decision Records, signed charter revisions, exit scorecard, and other substantive artifacts that the recipient needs.

The approved charter remains authoritative for approved scope, success metrics, and exit criteria. Canonical state is authoritative for current status, gates, blockers, ownership, handoff, and resume.

---

## POC charter

Before kickoff, produce a written charter covering hypothesis, entry criteria, success metrics, exit gates, time-box, team, out-of-scope, risks, and communication cadence. The charter is signed (or its equivalent — email-confirmed) by the customer's executive sponsor and the Salesforce Account Executive before any FDE work begins.

See [references/poc-charter-template.md](references/poc-charter-template.md) for the full template.

---

## POC vs demo vs pilot

These three vehicles are often conflated by customers and account teams alike. They are not interchangeable. A demo cannot replace a POC; a POC cannot replace a pilot; using one as another wastes time and damages trust.

See [references/poc-vs-demo-vs-pilot.md](references/poc-vs-demo-vs-pilot.md) for definitional clarity, comparison tables, and decision guidance.

---

## Roles and ownership

A POC is a three-role engagement on the Salesforce side: **Solutions Engineer**, **Forward Development Engineer (FDE)**, and **Technical Architect (TA)**. Each owns a non-overlapping slice of the work, with named hand-off points and accountability lines. Where the slice is non-obvious — for example, who owns integration plumbing when both FDE and TA are involved — the role split has been explicitly resolved in the reference.

See [references/role-split.md](references/role-split.md) for full role definitions, hand-off points, and escalation paths (including escalation to the Distinguished Solutions Engineer when architectural posture is at risk).

---

## Exit-gate scorecard

A POC ends — *every* POC ends — at an exit gate. The exit-gate scorecard scores four axes (technical fit, value validated, stakeholder buy-in, deployment-readiness) on a 0–10 scale each, producing a 0–40 total that maps to one of four exit decisions: **Go-to-pilot**, **Go-to-design**, **Pause**, or **No-go**.

The scorecard is reviewed jointly with the customer at the exit-gate meeting. Salesforce does not score in isolation.

See [references/exit-gate-scorecard.md](references/exit-gate-scorecard.md) for the scorecard, scoring rubric, and threshold guidance.

---

## Anti-patterns

POCs fail predictably. The most common failure modes — perpetual POCs, "just one more feature" scope creep, no exit criteria, no Value Engineer engagement, building production while calling it a POC, success metrics defined post-hoc, no executive sponsor, and no time-box — are documented as named anti-patterns with symptoms, why-they-fail explanations, and fixes.

See [references/poc-anti-patterns.md](references/poc-anti-patterns.md) before agreeing to any POC, and again at every weekly check-in.

---

## Hand-offs

A successful POC produces inputs for downstream roles. A failed POC still produces signal. In both cases, the POC team has explicit hand-offs:

### Into design-build (on Go-to-pilot or Go-to-design)

- **Solution Architect agent** inherits proven patterns, validated architecture decisions, and any Architecture Decision Records (ADRs) produced during the POC through the canonical handoff entry and its artifact pointers. The TA's deployment-readiness assessment is the starting point for the pilot architecture.
- **Business Analyst agent** inherits validated user stories — those that survived contact with real customer data — plus the explicit list of stories that did *not* survive and why. The "did not survive" list is as valuable as the survivor list.

### Into post-sale (on closed-won)

- **Customer Success Manager agent** inherits the **Value-Realization Framework** with POC-derived calibration. The Value Engineer's pre-POC projections are now grounded in actual customer-data results, giving the Customer Success Manager a defensible value baseline for the first 90 days.

### Into the next deal (on No-go or Pause)

- The Solutions Engineer captures the field signal — what was tested, what failed, why — and feeds it back to the Distinguished Solutions Engineer. A No-go POC is a learning event, not a wasted one.

---

## Skill cross-references

This skill orchestrates other agents and skills rather than duplicating their work:

- **solutions-engineer agent** — owns customer alignment, scope discipline, and exit-gate facilitation. The Solutions Engineer is the named owner of the POC charter on the Salesforce side.
- **solution-architect agent** — receives the design hand-off when a POC exits to design or pilot.
- **value-engineer agent** — engaged *before* POC kickoff to establish the Value-Realization baseline; re-engaged at exit-gate to re-score projected value under POC-derived data.
- **business-analyst agent** — validates user stories during the POC; receives the validated story set on hand-off.
- **customer-success-manager agent** — receives the Value-Realization Framework with POC calibration on closed-won.
- **discovery-draper** skill — used to sharpen the POC hypothesis when the testable claim is not yet specific enough.
- **demo-build-advisor** skill — used when the decision tree routes the engagement to "demo first, not POC."
- **brix-advisor** skill — used by the FDE to find pre-built components that accelerate the POC build without expanding scope.
