# Required Context + Slack Canvas Discovery → Story Mapping

Read this when you're starting a new demo story and need to (a) gather the foundational customer context before writing anything, or (b) translate a populated Slack Canvas into concrete story elements.

The Slack Canvas template lives in [demo-build-advisor](../../demo-build-advisor/SKILL.md) — it is the single source of truth for customer context. This reference shows what to extract and how to use it.

Think in layers: **business → process → user → technology**.

## Required context to gather first (Foundation of the Story)

### A. Business Context (from Slack Canvas: Vision, Mission, Strategy, Impact)

Reference the Slack Canvas sections:

- **Vision & Mission**: What is the organisation's purpose? (use their words)
- **Strategy**: Are they growing or consolidating? Which areas?
- **Strategic goals**: Growth, cost reduction, customer experience, compliance, impact
- **Key KPIs**: Conversion rate, case resolution time, retention, revenue per customer, impact metrics
- **Impact metrics**: Theory of Change, impact reports, attribution to IT/digital platforms
- **Competitive pressures**: Market dynamics, differentiation needs, peer awareness
- **Transformation maturity**: Incremental improvement vs disruptive change

**Story Implication**: Align your narrative to their vision/mission. Use their strategic language.

### B. Current State (from Slack Canvas: IT/Digital, Technology & Data, Pre-SE Engagement)

Reference the Slack Canvas sections:

- **Core processes**: Sales, service, onboarding, fulfilment, support (from Areas of Focus)
- **Pain points**:
  - Manual steps and data entry (operational challenges)
  - Data silos across systems (tools in place)
  - Poor visibility and reporting gaps (tech challenges)
  - Slow response times (process challenges)
- **Existing systems**: Current CRM, ERP, spreadsheets, legacy tools (IT architecture/estate)
- **IT capacity**: Dedicated IT staff? Product managers? Business analysts?
- **Digital maturity**: Is IT strategic or just "support"? Do they achieve targets via digital platforms?

**Story Implication**: Show understanding of their current pain. Reference their specific tools and challenges.

### C. Compelling Event & Success Metrics (from Slack Canvas: Pre-SE Engagement)

Reference the Slack Canvas section:

- **Why now?**: What's the compelling event driving this evaluation?
- **Key challenges**: What are the top 2-3 challenges they need to solve?
- **Success metrics**: What defines success for this investment in Salesforce?
- **Decision context**: RFP? Compete? Who's involved (IT only or IT + business)?
- **Budget status**: Exists? Needs to be built? Fundraised?

**Story Implication**: Your demo story MUST address the compelling event and directly demonstrate how you achieve their success metrics.

### D. Personas & Roles (from Slack Canvas: People, Areas of Focus)

Reference the Slack Canvas sections:

- **Who are the users?**: Sales reps, service agents, managers, executives, clients, donors
- **Key decision makers**: Level of engagement, digital understanding (low/high), sentiment towards SF (positive/negative)
- **Their goals**: What are they trying to achieve? (from Areas of Focus KPIs)
- **Their frustrations**: What slows them down? (operational challenges, cost in time/£)
- **Their day-to-day workflow**: What does a typical day look like? (process steps from discovery)
- **Key audiences**: Who do they serve? (clients, donors, partners)

**Story Implication**: Build personas that match real people in the organisation. Use their terminology and role titles.

### E. Scale & Services (from Slack Canvas: Scale, Services)

Reference the Slack Canvas sections:

- **Scale**: Volumes (supporters, donations, clients per year), offices/regions/countries, staff
- **Expansion/consolidation**: Which parts of the organisation are growing or shrinking?
- **Services offered**: Key services they provide (paste from discovery)
- **Current volumes**: Quantify their operations (from Areas of Focus)

**Story Implication**: Use realistic volumes in your demo. If they process 10K cases/year, don't show 100K in your demo.

### F. Funding & Budget Context (from Slack Canvas: Funding)

Reference the Slack Canvas section:

- **Funding model**: % restricted vs unrestricted funding
- **Tech funding source**: Which "bucket" funds technology?
- **IT spend**: What % of annual revenue is spent on IT currently?
- **Reserves**: Do they operate a reserves fund? (exclude from budgetary calculations)

**Story Implication**: Tailor ROI messaging to their funding model. Non-profits with restricted funding need different ROI framing than commercial entities.

### G. Data & Objects (from Slack Canvas: Areas of Focus, Technology & Data)

Reference the Slack Canvas sections:

- **Key entities**: Customers, policies, assets, cases, products, orders, donations, clients, programs
- **Data fragmentation issues**: Where is data scattered? (current tools in place)
- **Reporting gaps**: What insights are missing? (from discovery questions)
- **Data strategy**: Do they have a digital or IT strategy? A data strategy?

**Story Implication**: Use object names that match their terminology. Show data unification solving their fragmentation.

### H. Constraints (from Slack Canvas: IT/Digital, Technology & Data)

Reference the Slack Canvas sections:

- **Regulatory**: GDPR, industry-specific compliance (financial services, healthcare, non-profit)
- **Integration requirements**: Must-have system connections (current IT architecture/estate)
- **IT positioning**: Is IT strategic or support-only? Does IT link to strategic goals?
- **Budget/timeline sensitivity**: Decision urgency factors (from Process/Timelines)
- **Cultural expectations**: Formality, naming conventions, communication style
- **Capacity**: Other organisational projects? Competing priorities? Availability issues?

**Story Implication**: Address compliance visibly if they're in regulated industries. Show integration with their critical systems.

### I. Demo Parameters

- **Audience**: Who is the demo for? (Executives, Users, Technical) — reference "People" from Slack Canvas
- **Industry**: What industry/vertical? — reference "Organisation" from Slack Canvas
- **Products**: Which Salesforce products/clouds? — reference discovery areas of focus
- **Duration**: How long is the demo? (5 min, 30 min, 1 hour)
- **Goal**: What outcome do we want? — reference "What does success look like for a new solution?"
- **AI appetite**: Is the organisation ready for AI, or cautious? — reference IT/digital maturity from Slack Canvas

### Cross-Reference: Discovery Questions

For detailed discovery questions templates, see [demo-build-advisor](../../demo-build-advisor/SKILL.md) Slack Canvas template, which includes:

- **Pre-SE engagement questions** (compelling event, challenges, success metrics, RFP/compete, stakeholders, budget)
- **Areas of Focus discovery templates** (for Clients, Donors, etc.): key audiences, KPIs, current volumes, success definition, process flows, operational challenges, tools in place, tech challenges, payment solutions
- **Technology & Data questions**: Digital/IT strategy, data strategy, IT architecture/estate

**Use these discovery answers to inform every aspect of your demo story.** See also [`discovery-questions.md`](discovery-questions.md) in this skill for the 45-question structured set.

---

## Using Slack Canvas information to build your story

Once you have the Slack Canvas populated, use this mapping to translate discovery into story elements.

### Discovery → Story Mapping Table

| Slack Canvas Section | How to Use in Your Story |
|----------------------|--------------------------|
| **Vision/Mission** | Open with their purpose. "As an organisation committed to [their mission]..." |
| **Compelling Event** (Pre-SE) | This is your hook. "Right now, you're facing [compelling event]..." |
| **Key Challenges** (Pre-SE) | These become the pain points you demonstrate solving |
| **Success Metrics** (Pre-SE) | These are your demo outcomes. End with "You said success means [X], and we've shown..." |
| **People** (decision makers) | Build personas matching real roles. If "CFO, low digital understanding" → simple, business-focused narrative |
| **Scale** (volumes) | Use realistic volumes. If they have "5K clients/year" → demo with 5K records, not 100K |
| **Services** | Use their service names as objects/processes. "Client Onboarding" not "Account Setup" |
| **Impact Metrics** | If they have Theory of Change → show outcomes tracking. "This demonstrates impact on [their metric]" |
| **IT/Digital Maturity** | Low maturity → emphasise ease of use. High maturity → show technical depth |
| **Funding Model** | Non-profit with restricted funding → ROI = "free up 200 hours for mission work" not "£50K savings" |
| **Areas of Focus** (Clients, Donors) | Each area = a demo scenario. Map to their KPIs and process flows |
| **Operational Challenges** | Before state. "Currently you spend 4 hours/week on [challenge]..." |
| **Tools in Place** | Reference in story. "Instead of toggling between [their tools], now in one place..." |
| **Tech Challenges** | Show Salesforce solving these. "You mentioned data silos between [systems]..." |
| **Process Steps** (from discovery) | Follow their actual process flow in demo sequence |
| **IT Architecture/Estate** | Show integrations with their specific systems |
| **Timelines** | Creates urgency. "With your [timeline], this shows how quickly you can get value..." |
| **Competing Priorities** | Acknowledge constraints. "We know you have [other projects], so we've kept this simple..." |

### Quick Story Builder using Slack Canvas

1. **Hook** = Compelling Event + Key Challenge
   - "You're facing [compelling event from Pre-SE], which is creating [key challenge]..."

2. **Persona** = People + Services + Scale
   - "Meet [persona based on real role], who works on [service they provide] for [scale volume] of [their key audience]..."

3. **Current Pain** = Operational Challenges + Tech Challenges + Tools in Place
   - "Today, they spend [time/cost] doing [operational challenge] across [tools in place], creating [tech challenge]..."

4. **Vision for Future** = Success Metrics + What does success look like?
   - "Imagine if [success metric] improved, and you could [what success looks like]..."

5. **The Journey** = Process Steps + Salesforce Solutions
   - Walk through their actual process steps, showing Salesforce at each stage

6. **The Outcome** = Success Metrics + Impact Metrics + KPIs
   - "Now you've achieved [success metric], improved [KPI] by [amount], and demonstrated [impact metric]..."

### Example: Non-Profit Donor Management Story from Slack Canvas

**Slack Canvas inputs**:

- Vision: "Create lasting change for vulnerable families"
- Compelling Event: "Manual donor tracking in spreadsheets causing missed follow-ups"
- Key Challenge: "Can't track donor engagement history, missing renewal opportunities"
- Success Metrics: "Increase donor retention from 60% to 75%"
- Services: "Family support programs, emergency assistance"
- Scale: "10K donors, £2M annual donations"
- Funding: "80% restricted, tech funded from unrestricted"
- Operational Challenge: "4 hours/week updating donor spreadsheets"
- Tools in Place: "Excel, MailChimp, separate payment gateway"

**Story output**:

> **Hook**: "You're facing a critical challenge: manual donor tracking in spreadsheets is causing missed follow-ups and costing you renewal opportunities. With 10K donors generating £2M annually, every missed touchpoint impacts your ability to create lasting change for vulnerable families.
>
> **Persona**: Meet Sarah, your Donor Relations Manager. She manages relationships with individual donors who fund your family support programs and emergency assistance.
>
> **Current Pain**: Today, Sarah spends 4 hours every week updating donor spreadsheets, toggling between Excel, MailChimp, and a separate payment gateway. She has no visibility into donor engagement history, so she misses critical renewal opportunities.
>
> **Vision**: Imagine if you could increase donor retention from 60% to 75% — that's £300K more per year for your mission. That's what we're going to show you today.
>
> **[Demo Journey showing their process steps]**
>
> **Outcome**: Now Sarah has a complete view of every donor relationship. She's freed up 200 hours per year (4 hours/week) to spend on building relationships instead of updating spreadsheets. And with automated engagement tracking and renewal reminders, you're on track to hit that 75% retention target — delivering £300K more impact for vulnerable families."

Notice how **every element** comes directly from the Slack Canvas.

## Pitch handoff alignment

The mapping above can feed directly into `pitch-advisor` when the story needs to become a pitch, deck, or live meeting flow:

- **Hook** + **Vision** -> Statement of Intent, limbic opening, or empowerment promise
- **Persona** + **Current Pain** + **The Journey** -> Tell-Show-Tell cycles or proof moments
- **The Outcome** -> value close, value path, and contributions close
