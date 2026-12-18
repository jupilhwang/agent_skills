# POC vs Demo vs Pilot — Definitional Clarity

Customers, Account Executives, and even Salesforce field teams routinely conflate these three vehicles. The conflation is the root cause of many of the anti-patterns documented in [poc-anti-patterns](poc-anti-patterns.md) — most prominently "building production while calling it a POC."

This reference exists to settle the definitions and provide decision guidance for choosing the right vehicle for the engagement's actual stage.

---

## The three vehicles

### Demo

A **demo** is a tailored presentation of platform capability, structured as a story, designed to move a buying committee from "we have a problem" to "this platform plausibly solves it." The Solutions Engineer builds and delivers the demo. The customer watches.

Demos use synthetic or pre-built data. They prove *capability*, not *fit*. A demo answers: *"can the platform do this kind of thing?"*

### Proof of Concept (POC)

A **POC** is a time-boxed, hypothesis-driven build using a subset of the customer's own data, designed to prove or disprove a specific technical claim. The Forward Development Engineer (FDE) builds; the Solutions Engineer aligns scope; the Technical Architect (TA) validates posture. The customer participates — provides data, validates results, co-scores the exit gate.

POCs use customer data (subset). They prove *fit against this customer's reality*, not just *capability*. A POC answers: *"does the platform do this thing for **us**, with **our** data, against **our** specific success criteria?"*

### Pilot

A **pilot** is a production-shaped deployment to a constrained user population, designed to validate operational readiness — performance at scale, change management, support model, integration with the customer's full stack. The customer's team operates the pilot; Salesforce supports.

Pilots use production data and production users (a subset). They prove *operational readiness*, not just *fit*. A pilot answers: *"can **our** team **run** this thing in production, at **our** scale, against **our** real workload?"*

---

## Comparison table

| Dimension | Demo | POC | Pilot |
|---|---|---|---|
| **Goal** | Show capability | Test hypothesis with customer data | Operate at production scale |
| **Question answered** | "Can it do this?" | "Will it do this for us?" | "Can we run it?" |
| **Audience** | Buying committee, stakeholders | Buying committee + technical evaluators | Production users (subset) |
| **Data** | Synthetic / pre-built | Customer data subset | Production data |
| **Build owner** | Solutions Engineer (or Demo Engineer) | Forward Development Engineer (FDE) | Customer team, supported by Solutions Architect / Customer Success Manager |
| **Architecture validation** | Out of scope | Technical Architect (TA) signal | TA-validated, deployment-ready |
| **Success criteria** | Customer engaged, follow-up booked | Quantified success metrics, signed before kickoff | Production Service Level Agreements (SLAs) hit, change-management on track |
| **Duration** | Hours to days | 4–8 weeks (12 max with justification) | 3–6 months typical |
| **Salesforce cost** | Pre-sales investment (no customer charge) | Pre-sales investment (no customer charge) | Customer-paid (Statement of Work) |
| **Customer cost** | Their time | Their time + data access + executive sponsorship | Licensing + their team's operational effort |
| **Exit signal** | Customer says "show me with our data" → POC | Exit-gate scorecard → pilot, design, pause, or no-go | Production cutover decision |
| **Visible polish** | High (designed to inspire) | Medium (designed to validate) | Production-grade |
| **Out-of-scope discipline** | Loose (the demo is the demo) | Strict (charter-controlled) | Strict (Statement-of-Work-controlled) |
| **Sponsor** | Champion | Executive sponsor | Executive sponsor + funded program |
| **Value Engineer involvement** | Optional | Mandatory (baseline + re-score) | Mandatory (Value-Realization Framework) |

---

## When each is the right vehicle

### Choose a **demo** when:

- The customer has not yet seen the platform
- The customer is exploring the category, not yet evaluating vendors
- The hypothesis is still vague ("we have a service problem")
- There is no executive sponsor yet
- The buying committee is still forming
- The customer cannot articulate what data validation would look like
- You are showing a *new* capability the customer has not asked about

If you find yourself building a POC under any of these conditions, stop. The right vehicle is a demo. A POC at this stage will produce a working build that the customer cannot fund into pilot — wasted effort.

### Choose a **POC** when:

- The customer has seen a tailored demo
- The hypothesis is specific and testable in one sentence
- There is an executive sponsor
- A Value Engineer is engaged with a baseline
- The customer can provision a meaningful data subset
- The customer is willing to agree exit criteria in writing
- The customer's specific data, scale, or integration shape is genuinely the open question — i.e., the demo proved capability, but customer-specific fit is unproven

If you find yourself running a demo when all of these are true, you are leaving validation on the table. The customer is ready for a POC. Run the [POC decision tree](../SKILL.md#decision-should-this-be-a-poc).

### Choose a **pilot** when:

- The POC's hypothesis was proven (Go-to-pilot exit)
- The customer has funded a pilot Statement of Work
- The architecture is validated and the TA has signalled deployment-readiness
- The customer has identified a real user population for the pilot
- A change-management plan is in place
- A Customer Success Manager is engaged
- Operational SLAs are defined

If you find yourself running a POC under these conditions, you are over-investing pre-sales effort and under-charging the customer. The right vehicle is a paid pilot.

---

## Common conflations and how to fix them

### "Customer wants a POC, but they have not seen a demo"

**Likely root cause:** the Account Executive accepted "POC" as the customer's preferred word for "show me what you can do." The customer means demo.

**Fix:** Solutions Engineer reframes — *"To get the most out of validating against your data, we should first walk through a tailored demo so you can see the shape of the solution. Then we will scope a POC that focuses on the specific question your data needs to answer. Otherwise we risk validating the wrong thing."*

### "Customer wants a POC, but the hypothesis is 'will Salesforce work for us?'"

**Likely root cause:** discovery is incomplete. The Critical Business Issue has not narrowed to a testable claim.

**Fix:** Run **discovery-draper** (or the Solutions Engineer agent's diagnosis loop) until the Critical Business Issue produces a single-sentence testable hypothesis. Then re-decide: demo or POC?

### "Customer wants a 6-month POC"

**Likely root cause:** the customer is asking for a free pilot.

**Fix:** Solutions Engineer reframes — *"What you are describing is closer to a pilot. A POC is time-boxed at 4–8 weeks because its job is to prove a specific hypothesis. What you are describing — running this in production-shaped conditions for several months — is a pilot, and pilots are scoped under a Statement of Work because they require a different level of investment from both sides. Let us figure out which one you actually need."* Escalate to the Account Executive.

### "POC is going great, customer wants to add three more capabilities"

**Likely root cause:** scope creep. The POC is becoming a free pilot.

**Fix:** Run the charter-version-2 process. If the additions cannot be accommodated within the time-box without compromising the hypothesis, route them to the *next* stage (design or pilot) — do not absorb them into the current POC.

### "We are deploying the POC build to the customer's production org"

**Likely root cause:** building production while calling it a POC. See [poc-anti-patterns](poc-anti-patterns.md).

**Fix:** Stop. POC builds are not production-deployable. The POC has produced a positive signal — convert that signal to a pilot Statement of Work and rebuild for production with proper architecture, security, and operational controls. Reusing POC artifacts in production produces tech debt the Customer Success Manager will inherit and the customer will resent.

---

## Decision shorthand

> **Demo proves capability. POC proves fit. Pilot proves operability.**

If you can name which question you are answering, you can name which vehicle you need.
