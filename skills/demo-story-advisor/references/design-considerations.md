# Key Design Considerations (What Elevates the Story)

Read this when you have an A–E story drafted and want to pressure-test or elevate it before delivery. Nine considerations that separate a competent demo from a compelling one.

## 1. Don't Just Lift & Shift

**Avoid**:

- Recreating legacy UI/processes
- Preserving inefficiencies
- Mirroring old workflows in new tech

**Instead**:

- Challenge assumptions about "how things are done"
- Simplify workflows by removing unnecessary steps
- Remove steps entirely when automation can replace them

## 2. Show "Before vs After" (Implicitly)

Even without showing old systems, call out improvements clearly:

- "Instead of manually updating 3 systems…"
- "Now automatically triggered when…"
- "Previously took 2 hours, now takes 5 minutes…"

## 3. Embed Intelligence, Not Just Automation

**Go beyond**: "This field auto-populates"

**Include**:

- **Recommendations**: "Einstein suggests the next best action…"
- **Predictions**: "Based on historical data, this lead has an 85% likelihood to close…"
- **Next best actions**: "The system recommends reaching out to this customer today because…"

Show AI adding intelligence, not just automation adding speed.

## 4. Cross-Cloud Thinking

**Demonstrate platform value** by showing multiple clouds working together:

- Sales + Service + Marketing + Data Cloud
- Commerce + Experience + Service
- Industries + Core Platform

**Example journey**:

Lead (Marketing Cloud) → Opportunity (Sales Cloud) → Case (Service Cloud) → Renewal (CPQ) → Marketing journey (Marketing Cloud)

Show the **cohesive platform story**, not just isolated products.

## 5. Localisation & Industry Relevance

**Make it feel like their system.**

**Industry**:

- Use their terminology (e.g. "policy" not "opportunity" in insurance context)
- Reflect real workflows and processes
- Show industry-specific compliance or regulatory steps

**Localisation**:

- Currency, date formats, tax logic
- Regulatory steps (e.g. GDPR consent, audit trail)
- Cultural tone and formality
- Region-specific features (e.g. UK National Insurance numbers, German tax IDs)
- Communication style, proof style, decision hierarchy, trust signals, and how directly risks should be surfaced
- Geographic or geopolitical realities when relevant to the story: cross-border operations, supply routes, data sovereignty, local service coverage, public-sector sensitivities, or supply-chain resilience

Use country and culture models as hypotheses, not stereotypes. Prefer customer-specific evidence, account-team guidance, and local SE review over generic national assumptions.

Reference: [demo-localisation skill](../../demo-localisation/SKILL.md) for detailed guidance.

## 6. Realistic Data & Signals

**Create believable history**:

- Activity history (calls, emails, meetings)
- Notes and comments from multiple users
- Email threads
- Tasks and follow-ups
- Reports with believable trends (not perfectly linear)

**Avoid**:

- Generic "Test Account" or "Sample Data"
- Perfect data with no history
- Unrealistic activity patterns

## 7. Visual & Emotional Alignment

**Match their brand and culture**:

- Branding that feels like their company
- Personas that feel authentic to their industry
- Tone that matches their culture (formal vs modern, conservative vs innovative)
- Colour schemes and design that resonate
- Role titles, names, greetings, fiscal periods, approval paths, and value framing that fit the region and company culture

**Create emotional connection** through relatable scenarios and realistic challenges.

## 8. Exception Handling & Edge Cases

**Show how Salesforce handles the unexpected** (often overlooked):

- What happens when a deal stalls?
- How do you handle a customer complaint that escalates?
- What if data is missing or incomplete?
- How does the system adapt to unusual scenarios?

**Demonstrating resilience** builds confidence.

## 9. Avoid Feature Dumping

**Don't showcase specific features unless asked.** This maps to the Demo2Win Harbor Tour crime: feature-by-feature walkthrough with no structure or narrative. Use [`pitch-advisor`](../../pitch-advisor/references/demo2win-framework.md#demo-crimes) for a formal demo crime audit.

Two related Demo2Win crimes also kill demos that drift into feature-dumping:

- **"So What?"** — feature shown with no value connection; audience goes silent. Fix: every capability must immediately answer "and this means for you…"
- **"I Love This Part"** — scope creep mid-demo; "also" and "that reminds me" tangents. Fix: lock scope in the Visual Roadmap; redirect tangents to post-meeting.

**Exception**: Demonstrating the ability to **add a new field** or **create a new object** can be powerful:

- Shows Salesforce customisation capabilities
- Demonstrates platform flexibility
- Highlights a key USP of Salesforce

But keep it in context of the story — don't break the narrative to show off features.
