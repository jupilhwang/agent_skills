# POC Charter Template

The charter is authoritative for approved scope, success metrics, and exit criteria for a Salesforce **Proof of Concept (POC)**. It is produced by the **Solutions Engineer**, reviewed by the **Forward Development Engineer (FDE)** and **Technical Architect (TA)**, and confirmed in writing by the customer's executive sponsor and the **Account Executive** *before* any build work begins. The charter does not provide operational continuity: canonical state is authoritative for current status, gates, blockers, ownership, handoff, and resume.

A POC without a signed (or email-confirmed) charter is not a POC — it is an open-ended free build. Do not start work without it.

Keep every signed charter revision as a legitimate deliverable. Record its path, version, and sign-off status in `<project-root>/.solution_context/project-state.md`; do not copy the charter into canonical state.

---

## Charter sections

### 1. Title and metadata

| Field | Description |
|---|---|
| **Title** | Short, hypothesis-anchored. Example: *"Validate Agentforce-driven case deflection for ACME's Tier-1 service queue"* |
| **Customer** | Account name, primary geography, industry vertical |
| **Customer executive sponsor** | Name, title, role in decision (typically Chief Customer Officer, Chief Information Officer, Chief Revenue Officer, or VP-level functional leader) |
| **Salesforce Account Executive** | Named owner of the commercial relationship |
| **Salesforce sponsor — Solutions Engineer** | Named SE — owns customer alignment and exit-gate facilitation |
| **Salesforce sponsor — Forward Development Engineer (FDE)** | Named FDE — owns the build |
| **Salesforce sponsor — Technical Architect (TA)** | Named TA — owns architecture validation and deployment-readiness signal |
| **Value Engineer** | Named — owns the Value-Realization baseline and re-scoring |
| **Charter version / date** | Versioned; any change to scope, time-box, or success metrics produces a new version |

---

### 2. Hypothesis

**One sentence. Testable. Specific.**

> *"With Agentforce deployed against ACME's existing knowledge corpus and Service Cloud case-history data, an agent can deflect at least 40% of Tier-1 password-reset and order-status cases within 60 seconds, without escalation."*

A hypothesis is testable when:
- The capability is named (Agentforce, Data Cloud, MuleSoft, etc.)
- The customer's data is named (existing knowledge corpus, Service Cloud cases)
- The outcome is quantified (40% deflection, 60-second resolution)
- The exclusion is named (without escalation)

If the hypothesis cannot fit in one sentence with all four elements, it is not yet testable. Run **discovery-draper** until it is.

---

### 3. Entry criteria (must-haves before kickoff)

The POC does not start until *all* of these are confirmed in writing:

- [ ] **Signed scoping document** (this charter, confirmed by the customer's executive sponsor)
- [ ] **Data access** — the customer has provisioned access to the data subset required by the hypothesis (read-only is acceptable; access to production-shaped data is non-negotiable)
- [ ] **Executive sponsor named and engaged** (will attend mid-point review and exit-gate review)
- [ ] **Value Engineer baseline** — the projected business value is documented; the metrics in the success-metrics section have a *current-state* baseline against which POC results will be compared
- [ ] **Exit criteria agreed in writing** — both sides agree what each of the four exit gates (Go-to-pilot, Go-to-design, Pause, No-go) means in this specific context
- [ ] **Communication cadence agreed** (see Section 9)
- [ ] **Time-box agreed and explicitly bounded** (see Section 7)
- [ ] **Customer technical contact named** — the FDE has a named, responsive counterpart on the customer side for data, access, and validation questions

If any entry criterion is missing, the POC start date moves. Do not start with gaps.

---

### 4. Success metrics

**3–5 metrics. Quantifiable. Time-boxed. With thresholds.**

Each metric has:
- **Metric name** (e.g., "Tier-1 case deflection rate")
- **Current-state baseline** (from Value Engineer pre-POC measurement)
- **POC target threshold** (the number that triggers a "metric met" signal)
- **Stretch target** (the number that strengthens the case to executive sponsor)
- **Measurement method** (how the metric is calculated; what data sources feed it; who validates)
- **Measurement window** (over what period — e.g., "final two weeks of POC")

**Example:**

| Metric | Baseline | Target | Stretch | Method | Window |
|---|---|---|---|---|---|
| Tier-1 deflection rate | 12% (current automated deflection) | 40% | 55% | Cases closed by agent / cases routed to agent | Final 14 days |
| Time-to-resolution | 14 minutes (current human-handled) | 60 seconds | 30 seconds | Agent timestamp delta | Same window |
| Customer Satisfaction (CSAT) on agent-handled cases | n/a (new) | 4.0 / 5.0 | 4.5 / 5.0 | Post-resolution one-question survey | Same window |
| Escalation rate from agent to human | n/a (new) | < 25% | < 15% | Cases with `is_escalated = true` after agent close | Same window |

If a metric cannot be measured with the data the customer has provisioned, the metric is wrong — fix the metric, do not improvise the measurement.

---

### 5. Exit gates

The four exit decisions, defined in this customer's specific context:

| Gate | What it means here | Next step on this gate |
|---|---|---|
| **Go-to-pilot** | All success metrics met or exceeded; technical posture validated by TA; executive sponsor confirms business case still holds | Pilot scoping with Customer Success Manager and Solution Architect; Statement of Work drafted by Account Executive |
| **Go-to-design** | Hypothesis is plausible but not yet conclusively proven; specific gaps (named) require design-stage work before pilot | Design engagement with Solution Architect and Technical Architect; design Statement of Work scoped |
| **Pause** | External factors (customer reorganization, budget freeze, missing data access) prevent meaningful conclusion; not a "no" but not a "yes" | Restart criteria agreed in writing; named trigger event and review date |
| **No-go** | Hypothesis disproven, or success metrics missed by margin large enough that further work cannot close the gap | Debrief with customer (jointly produced); field signal captured for Distinguished Solutions Engineer; relationship preserved |

The exit gate is selected at the exit-gate meeting using the [exit-gate-scorecard](exit-gate-scorecard.md). Salesforce does not select the gate unilaterally — the customer co-scores.

---

### 6. Time-box

| Duration | When |
|---|---|
| **4–8 weeks** | Typical. Default. Most Salesforce POCs prove or disprove their hypothesis in this window. |
| **12 weeks** | Maximum. Requires explicit written justification (e.g., genuinely complex integration, multi-system data harmonization). The justification is reviewed by the Technical Architect and Account Executive before agreeing. |
| **> 12 weeks** | Not a POC. Either it is a paid services engagement or a pilot. Reframe and rescope. |

The time-box is calendar time, not effort time. A 6-week POC that goes 8 weeks because the FDE was double-booked is still a 6-week POC that ran over — not a "naturally 8-week POC." Track to calendar.

---

### 7. Team

| Role | Named individual | Allocation |
|---|---|---|
| Solutions Engineer | [Name] | Lead — [%] allocation |
| Forward Development Engineer (FDE) | [Name] | Build owner — [%] allocation |
| Technical Architect (TA) | [Name] | Architecture and deployment-readiness — [%] allocation |
| Value Engineer | [Name] | Baseline and re-scoring — engaged at start, midpoint, exit |
| Account Executive | [Name] | Executive engagement — engaged at start, exit |
| Customer executive sponsor | [Name] | Customer side — start, midpoint, exit |
| Customer technical contact | [Name] | Customer side — daily availability for FDE |

If any of the named individuals cannot commit the listed allocation, the charter does not start — escalate to staffing, do not improvise.

---

### 8. Out-of-scope (explicit)

What is *not* in the POC. List by name. This is the most-revisited section of the charter — every "just one more thing" request gets routed back to it.

**Example out-of-scope items:**

- Integration with the customer's billing system (out — not required to test deflection hypothesis)
- Multi-language support (out — POC is English-only)
- Mobile experience (out — POC is desktop browser only)
- Production-grade security review (out — POC org has demo-grade controls; production review is a pilot-stage activity)
- Single Sign-On integration (out — POC uses Salesforce-native authentication)
- Performance testing at production scale (out — POC validates functional fit, not scale)
- Custom branding beyond Salesforce defaults (out — branding is a pilot-stage activity)

A scope addition requires:
1. Written request from customer
2. Impact assessment from FDE and TA (effort, time-box implication, risk)
3. Mutual written agreement (new charter version)

If a scope addition cannot meet all three, it does not enter the POC. It is captured as a follow-up item for the design or pilot stage.

---

### 9. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Customer data access delayed | Medium | High (blocks build) | Confirm access in entry criteria; escalate to executive sponsor at week 1 if not received | Solutions Engineer |
| Executive sponsor disengages mid-POC | Low | High | Mid-point review forces re-engagement; Account Executive holds the relationship | Account Executive |
| Hypothesis proves too narrow | Medium | Medium | Charter v2 process; do not silently expand | Solutions Engineer |
| Hypothesis proves too broad | Medium | Medium | Trim during weekly check-in; re-baseline metrics | Solutions Engineer |
| Architecture validation surfaces non-functional risk | Medium | High | TA escalation path to Distinguished Solutions Engineer (see [role-split](role-split.md)) | Technical Architect |
| FDE blocked by customer environment issues | Medium | Medium | Named customer technical contact (entry criterion) | Forward Development Engineer |

This table captures approved risk assumptions and mitigations at sign-off. Track current risks, mitigations, owners, and closures in `<project-root>/.solution_context/project-state.md` at every recurring checkpoint. Do not mutate the charter for operational risk movement. Revise it only when approved charter-controlled term changes affect scope, success metrics, exit criteria, time-box, or other signed commitments, and preserve every signed charter revision as a substantive artifact.

---

### 10. Communication cadence

| Touchpoint | Frequency | Attendees | Output |
|---|---|---|---|
| **Weekly check-in** | Every week | SE, FDE, TA, customer technical contact | Status, blockers, weekly burn-down against time-box, risks |
| **Mid-point review** | Once, halfway through time-box | All POC team plus customer executive sponsor and Account Executive | Mid-point assessment: are success metrics tracking? Is exit gate becoming visible? Any charter-version-2 needed? |
| **Exit-gate review** | Final week | All POC team plus customer executive sponsor and Account Executive plus Value Engineer | Joint scoring against [exit-gate-scorecard](exit-gate-scorecard.md); exit gate selected; hand-off owners named |

If a customer skips the mid-point review, the POC is at risk. Solutions Engineer escalates to Account Executive same day.

---

## Charter sign-off

The charter is "signed" when the customer executive sponsor and Account Executive confirm in writing (email is sufficient) that:

1. They have read the charter.
2. They agree the hypothesis, success metrics, exit gates, and out-of-scope list reflect the engagement they want.
3. They will personally attend the mid-point review and exit-gate review.

Until that confirmation lands, the FDE does not start. The Solutions Engineer holds the line.
