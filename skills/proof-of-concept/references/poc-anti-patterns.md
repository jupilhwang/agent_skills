# POC Anti-Patterns

Salesforce **Proof of Concept (POC)** engagements fail predictably. The same nine failure modes recur across industries, customer sizes, and product mixes. Each is documented here with **symptom**, **why it fails**, and **fix**.

Run this list before agreeing to a POC. Run it again at every weekly check-in. Most POCs that go wrong show one of these symptoms early — the cost of catching it in week 2 is small; the cost of catching it in week 8 is the engagement.

---

## 1. The Perpetual POC

**Symptom:** A POC has been running for more than 12 weeks. Calendar time has lost meaning. The team is still saying *"we are close"* week after week. The original time-box was forgotten weeks ago.

**Why it fails:**
- The customer concludes Salesforce cannot decide whether the platform fits — and concludes it does not.
- The Forward Development Engineer (FDE) is starved of capacity for the *next* deal.
- The Value Engineer's projections are stale; the financial model used at kickoff no longer matches the reality the customer is now in.
- Trust erodes: the customer's executive sponsor has had to explain a non-conclusion to their own leadership for weeks.

**Fix:**
- Hard time-box at 8 weeks (12 weeks maximum with explicit written justification, per the [charter](poc-charter-template.md)).
- Mid-point review at week 4 forces a re-baseline. If the POC is not on a glide path to the exit gate at the midpoint, run an early exit-gate review and select **Pause** or **No-go** rather than letting it drift.
- Solutions Engineer (SE) personally owns the time-box. The SE escalates to the Account Executive at week 6 of an 8-week POC if the trajectory is not visible.

---

## 2. "Just One More Feature"

**Symptom:** Customer asks for an addition mid-POC. *"Could you also just include X?"* — said multiple times across the engagement. Each addition feels small. Aggregated, they double the original scope.

**Why it fails:**
- The hypothesis becomes diffuse — what was a sharp testable claim is now a build of unclear shape.
- Time-box pressure forces the FDE to cut corners on either the additions or the original scope, undermining the evidence basis at the exit gate.
- The customer learns that scope creep is free. They will repeat the behavior in pilot — except now it is paid services time.
- The Technical Architect (TA) cannot produce a clean deployment-readiness signal when the architecture has been incrementally distorted by accreted scope.

**Fix:**
- Charter-version-2 process for *every* scope-change request. Every change requires written request, FDE-and-TA impact assessment, and mutual written agreement.
- The SE owns the conversation, not the FDE. When the FDE is asked, the FDE's only answer is *"let me bring that to the SE — we will look at the impact and come back to you."*
- A bias toward routing additions to the *next* stage (design or pilot), not absorbing them into the current POC. Frame additions as *"absolutely worth doing — let us scope that into the pilot Statement of Work so it gets the engineering attention it deserves."*

---

## 3. No Exit Criteria

**Symptom:** The POC charter has success metrics but no exit gates. Or the charter has neither — the team agreed to "build something and see." The exit-gate meeting becomes a debate about what *would* have constituted success.

**Why it fails:**
- Without exit criteria, the POC has no defined ending. See [Anti-Pattern #1: The Perpetual POC](#1-the-perpetual-poc).
- The customer can move the goalposts post-hoc: *"this is interesting but we expected more."* There is no anchor against which to defend the achievement.
- A successful technical result cannot be converted into a Go-to-pilot decision because the meaning of "successful" was never agreed.
- Salesforce loses the asymmetric advantage of having defined the test in advance.

**Fix:**
- No charter, no POC. The SE does not let the FDE start without a charter that defines all four exit gates ([Go-to-pilot, Go-to-design, Pause, No-go](exit-gate-scorecard.md)) in this customer's specific context.
- Exit criteria are confirmed in writing by the customer's executive sponsor — not just verbally agreed in a kickoff meeting.
- The exit-gate meeting agenda is set at kickoff. The customer knows in week 1 what week 8 will look like.

---

## 4. No Value Engineer Engagement

**Symptom:** The POC was scoped purely as a technical validation. The Value Engineer was never engaged. There is no pre-POC value baseline. At the exit gate, Salesforce can show that the platform technically works — but cannot show whether the business case still holds at the funding threshold the customer needs.

**Why it fails:**
- A POC that proves technical fit but cannot defend value cannot be funded into pilot. The customer's executive sponsor cannot take *"it works"* to the executive committee — they need *"it works **and** here is the revised business case based on what we learned."*
- The Customer Success Manager who inherits the deal post-close has no calibrated baseline for the Value-Realization Framework. Year-one value claims become guesses.
- Salesforce loses the strongest narrative at the exit-gate meeting: *"the projections we made before the POC have now been validated against your data."*

**Fix:**
- Value Engineer engagement is an **entry criterion** for the POC. No baseline, no kickoff.
- Value Engineer attends the mid-point review and exit-gate review.
- Value Engineer re-scores the projections against POC-derived data. The re-scored projection is one of the four exit-gate axes ([Axis 2: Value validated](exit-gate-scorecard.md)).
- The Value-Realization Framework hand-off to the Customer Success Manager on closed-won inherits POC-calibrated numbers.

---

## 5. Building Production While Calling It a POC

**Symptom:** The POC is being built in the customer's production org. Or in a sandbox that will be promoted to production. Or with production-grade security review, multi-language localization, and full Single Sign-On — none of which the hypothesis required. The FDE is working at production-quality bar.

**Why it fails:**
- The time-box becomes meaningless because production-quality work cannot be done in 8 weeks.
- The customer is getting paid services for free. The Account Executive cannot justify a pilot Statement of Work because the customer has already received pilot-shaped value.
- The architecture decisions made under POC time pressure become production architecture decisions — the Technical Architect cannot do the work properly under that pressure.
- Post-close, the Customer Success Manager inherits a production system built with POC discipline (i.e., insufficient discipline). The technical debt is real and the customer will resent it.

**Fix:**
- POC is built in a **non-production org** — typically a Salesforce-provisioned demo org (Simple Demo Org, Clean Demo Org) or a customer scratch org that is explicitly disposable.
- Out-of-scope list (see [charter](poc-charter-template.md)) explicitly names production-grade activities that are *not* in the POC: full security review, Single Sign-On integration, performance testing at production scale, multi-language, custom branding, full disaster-recovery posture.
- If the customer pushes for production-quality work, the SE reframes: *"What you are describing is a pilot. Pilots are scoped under a Statement of Work because they require a different level of investment from both sides."* Escalate to Account Executive.

---

## 6. Success Metrics Defined Post-Hoc

**Symptom:** At the exit-gate meeting, the team is constructing the success metrics from what the build happens to demonstrate. The original charter had vague metrics, or no metrics. The narrative is being assembled to fit the result.

**Why it fails:**
- Customer's executive sponsor (and the customer's own internal skeptics) recognize the post-hoc construction immediately. Credibility collapses.
- A metric that was not defined before the test has no baseline against which to compare. Even a strong number means nothing.
- The Value Engineer cannot defend projections against post-hoc metrics — the financial model was tied to *pre*-defined targets.
- The POC produces no transferable learning. The next POC for a similar customer cannot reuse the metric design because there was no design.

**Fix:**
- Success metrics are an entry criterion (per the [charter](poc-charter-template.md)). All metrics defined, baselined, target-set, stretch-set, measurement-method-named *before* kickoff.
- Metrics are confirmed in writing by the customer's executive sponsor. If the sponsor will not confirm metrics in writing, the POC does not start.
- Mid-point review re-validates that metrics are still meaningful. If a metric has become irrelevant, run the charter-version-2 process to update it — do not silently change.

---

## 7. No Executive Sponsor

**Symptom:** The POC is being run with a customer technical contact as the sole customer-side stakeholder. There is no executive sponsor, or the named sponsor has not engaged since kickoff. The customer technical contact is enthusiastic; nobody above them has a stake.

**Why it fails:**
- A POC produces a recommendation that requires executive funding to convert to pilot. Without a sponsor, even a strong technical result cannot be converted.
- Mid-engagement risks (data access delays, scope-creep pressure, reorganizations) cannot be escalated effectively because the escalation path tops out below the level that can resolve them.
- The customer technical contact may be acting outside the buying committee's awareness — building enthusiasm that the rest of the customer organization will neutralize.
- At the exit gate, there is no sponsor in the room to co-score Axis 3 (Stakeholder buy-in). The score is unanchored.

**Fix:**
- Executive sponsor identification and engagement is an **entry criterion**. The sponsor is named in the charter, attends the mid-point review, attends the exit-gate review.
- If a sponsor cannot be identified, the engagement is not yet ready for a POC. Escalate to the Account Executive to qualify the buying committee further. The right next vehicle may be additional discovery or executive briefing — not a POC.
- During the POC, the SE has a relationship with the sponsor (not just the technical contact). If the sponsor has not had a conversation with the SE in 14 days, that is a red flag — surface it at weekly check-in.

---

## 8. No Time-Box

**Symptom:** The charter says "we will run the POC until we have validated the hypothesis." Or the charter has a target end date but no agreed consequence for missing it. Calendar time is treated as elastic.

**Why it fails:**
- See [Anti-Pattern #1: The Perpetual POC](#1-the-perpetual-poc). Without a hard time-box, the POC becomes one.
- FDEs cannot plan their next engagement. The TA cannot plan their next engagement. The Salesforce side accumulates opportunity cost the customer never sees.
- The customer learns that Salesforce engineering time is unbounded. They calibrate future expectations accordingly.

**Fix:**
- Hard time-box at 4–8 weeks (12 weeks max with written justification). The time-box is calendar time, not effort time.
- The exit-gate meeting is scheduled in the calendar at kickoff. Everyone (Salesforce and customer) holds the date.
- If the POC is not on a glide path at mid-point, the action is to *adjust scope* (run charter v2 to remove items), not to extend time.
- "We need two more weeks" is a charter-version-2 decision, not a tactical choice. The SE runs the process; the executive sponsor confirms.

---

## 9. Salesforce Scores Unilaterally at Exit Gate

**Symptom:** The exit-gate scorecard is filled in by the Salesforce team and presented to the customer as a result. The customer is asked to validate, not to co-score. The exit gate is announced rather than agreed.

**Why it fails:**
- The customer has not been brought into the assessment of *their own* engagement. They will not internalize the result.
- A Go-to-pilot announced by Salesforce lands as a sales pitch — not a joint conclusion. The customer's executive sponsor cannot defend a Salesforce-announced result internally.
- A No-go announced by Salesforce damages the relationship — the customer's executive sponsor feels judged. A jointly-scored No-go preserves the relationship because both sides reached it together.
- Field signal is corrupted: the Distinguished Solutions Engineer receives a Salesforce-flavored read of an outcome the customer would have characterized differently.

**Fix:**
- The scorecard is **co-scored** at the exit-gate meeting (see [exit-gate-scorecard](exit-gate-scorecard.md)). Salesforce presents evidence per axis; the customer responds; both sides agree the score.
- The customer's executive sponsor speaks to Axis 3 (Stakeholder buy-in) — not the SE. The customer's technical contact validates Axis 1 (Technical fit). The customer's information-technology stakeholder validates Axis 4 (Deployment-readiness). The Value Engineer and customer executive sponsor jointly speak to Axis 2 (Value validated).
- The exit-gate document records the *joint* score, attributing the conclusion to both sides.

---

## 10. The "Successful" POC With Nowhere to Go

**Symptom:** The POC technically succeeded. All metrics met. Strong scorecard. But no pilot Statement of Work materializes. The deal stalls. Six months later, nothing has happened.

**Why it fails:**
- The pilot was not pre-scoped during the POC. Nobody planned the *next* engagement while running the current one.
- The Customer Success Manager was not engaged in the final two weeks of the POC, so post-POC continuity is starting from cold.
- The customer's funding cycle was not aligned to POC outcomes. The exit-gate meeting happened in November; the customer's budget process is February.
- The Account Executive was treating the POC as the close — not as the technical-win event that *enables* the close.

**Fix:**
- During the final two weeks of the POC, the SE engages the Customer Success Manager and pre-drafts the pilot scope. On Go-to-pilot, the Statement of Work is hours away, not weeks away.
- The Account Executive aligns POC timing with the customer's funding cycle at *kickoff*, not at exit. If the customer's budget process is February, the exit gate happens before December — and the SE plans for that.
- Hand-offs to Solution Architect agent, Business Analyst agent, and Customer Success Manager agent are **named in the charter** so the customer knows who they will be working with next. The transition is engineered, not improvised.

---

## How to use this list

1. **Before agreeing to a POC**, walk through all ten anti-patterns. If the engagement shows symptoms of any of them at scoping, fix the scoping — do not start the POC.
2. **At every weekly check-in**, name any anti-pattern symptoms surfacing. Address them in the same meeting.
3. **At the mid-point review**, run the list jointly with the customer if appropriate (some anti-patterns are diplomatic to discuss with the customer; others are internal-only).
4. **In the post-POC field-signal capture for the Distinguished Solutions Engineer**, note which anti-patterns nearly happened and how they were caught. That signal compounds across the SE community.

A POC that avoids these ten failure modes is not guaranteed to succeed — but it is guaranteed to produce signal worth having, regardless of outcome.
