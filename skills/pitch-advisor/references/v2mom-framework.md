# V2MOM Framework

Read this when:

- The customer is a Salesforce user or partner whose internal planning is V2MOM-shaped (most are — V2MOM is the Salesforce-internal planning artifact and customers exposed to Salesforce often adopt it).
- You want to read a customer's strategy through the same lens their executives use.
- A pitch's "why now" needs to be ladder-mapped onto a published or stated strategic plan.
- An executive briefing needs a structural sanity check that mirrors how senior Salesforce stakeholders think.

Drawn from Marc Benioff and Carlye Adler's *Behind the Cloud* (2009), where V2MOM is documented as the planning system Marc has used since founding Salesforce, and reinforced in *Trailblazer* (2019).

V2MOM stands for **Vision, Values, Methods, Obstacles, Measures.** It is a five-line answer to "what are we doing, why, how, what's in the way, and how will we know it's working?" It is brutally compact when used well — every Salesforce team is expected to fit theirs on a single page.

This skill uses V2MOM in two modes:

- **Read mode:** infer the customer's V2MOM from public statements, annual reports, exec town-halls, or supplied discovery — and pitch into it.
- **Write mode:** when the customer's strategy is fuzzy and they ask for help shaping it, walk them through the five lenses to surface the gaps.

## The five lenses

### Vision

The aspirational outcome. What the company wants to be true. Usually one or two sentences. Written in *future tense*, not as a goal statement.

- **Strong example:** "Be the trusted advisor every UK retail bank's loan officer turns to first."
- **Weak example:** "Drive growth and innovation in financial services" — generic, not falsifiable, not differentiated.

A pitch tied to a customer's Vision lands at the right altitude for executives. A pitch that pretends to be at Vision altitude but is actually at Methods altitude is the most common cause of a polite "thanks for the demo, we'll be in touch."

### Values

The non-negotiables — what the customer will and will not do to reach the Vision. These reveal what the customer cares about *under pressure*, not just under sunshine.

- Examples: customer trust, regulatory integrity, employee wellbeing, data sovereignty, sustainability, partner-ecosystem health, speed-to-market.
- Use Values to test whether your proposed approach is actually compatible with the customer. A speed-to-market pitch lands badly with a customer whose top Value is regulatory caution. The capability is the same; the framing must change.

### Methods

The actions — the *how*. Usually three to five at the corporate level, more at the team level. Each Method should be a verb-led commitment.

- Examples: "Consolidate from 14 CRMs to one." "Automate underwriter handoffs end-to-end." "Move customer service to AI-first triage."
- Methods are where Salesforce capabilities most often map. The trap is mapping a feature to a Method and stopping there — you also have to ladder up to Vision and across to Values for the pitch to land.

### Obstacles

The honestly-named blockers. The most diagnostic part of a V2MOM, because most companies refuse to write them down.

- Examples: "Legacy claims platform contract runs to 2027." "No unified customer ID across business units." "Board-mandated zero-incident year on cyber." "Regulator review pending."
- If you know a customer's real Obstacles, you know what proof they actually need. A demo that addresses an unstated Obstacle is the demo the room remembers.
- If you cannot guess at least one of the customer's Obstacles after discovery, discovery is not finished.

### Measures

The countable outcomes — what numbers will prove the V2MOM is working. The discipline V2MOM forces is *quantifiable* commitment, not aspirational hand-waving.

- Examples: "$200M loan book in priority SME segment by FY27." "First-call resolution >85% on 80% of service interactions." "Time-to-decision under 24 hours on 95% of standard underwriting."
- Measures are where a value-pyramid close (see [`demo2win-framework.md`](demo2win-framework.md#value-pyramid)) earns its keep — name the customer's Measure, not a generic Salesforce metric.

## Read-mode workflow: pitching into a customer's V2MOM

When the customer is Salesforce-aware or has a public strategy, infer their V2MOM before the pitch:

1. **Vision:** scan the CEO letter in the most recent annual report, the investor-day deck, or the public corporate strategy page. Pull one or two sentences.
2. **Values:** read the regulatory disclosures, the careers page, the sustainability or trust report. The Values are usually published explicitly.
3. **Methods:** look for the three to five strategic priorities the CEO or business-unit leader has committed to publicly. Investor-day decks lay these out cleanly.
4. **Obstacles:** infer from earnings-call Q&A, regulator filings, recent leadership changes, public restructuring, system-of-record commentary in investor reports. Mark inferred Obstacles as inferred, not stated.
5. **Measures:** the public targets — revenue, margin, NPS, regulatory milestones, sustainability commitments. Often timed to a fiscal-year horizon.

Then write the pitch *into* their V2MOM:

- The pitch's positioning spine (see [`advanced-pitch-guidance.md`](advanced-pitch-guidance.md#positioning-check)) maps Vision and Methods.
- The pitch's "why now" maps Obstacles.
- The pitch's value close maps Measures.
- The pitch's risk-removal language (see champion-enablement section) maps Values.

A pitch that hits four of the five lenses is executive-ready. A pitch that hits two is a demo with a deck.

## Write-mode workflow: walking a customer through their own V2MOM

When the customer's strategy is fuzzy and they invite help, do not impose Salesforce's framing. Walk them through the five lenses with calibrated questions and let them write their own answers in their own language.

1. **Vision:** "If this is working a year from now, what is true about your customers, your team, or your business that is not true today?"
2. **Values:** "When you have to choose between speed and one of your other priorities, which one are you not willing to trade away?"
3. **Methods:** "Of the things you will do this year to move toward that vision, which three matter most?"
4. **Obstacles:** "What is the single biggest thing standing between today and that vision — that you would name if a regulator, a board member, or your CEO asked you privately?"
5. **Measures:** "How will you and your team know, by [end of fiscal year], whether this is working?"

Three rules:

- Do not write their V2MOM for them — capture it as they say it, in their language.
- Mark inferred items as inferred. A V2MOM with assumed Obstacles is more dangerous than no V2MOM.
- Do not extend write mode into a multi-week consulting engagement. The point is to surface alignment for the deal in front of you. If the customer wants V2MOM facilitation as a service, route to professional services or the partner ecosystem.

## V2MOM as an executive briefing audit

Use V2MOM as a closing audit for a senior pitch — does the executive briefing answer all five lenses?

- [ ] **Vision:** does the briefing speak at the altitude of the customer's stated Vision, or is it stuck at Methods altitude?
- [ ] **Values:** does the proposed approach respect what the customer has said they will not trade away?
- [ ] **Methods:** is the Salesforce mechanism named once, in the customer's terms, and laddered to a strategic Method — not as a feature list?
- [ ] **Obstacles:** is at least one named Obstacle (stated or credibly inferred) addressed by the demo proof?
- [ ] **Measures:** does the close land on a customer-owned Measure, with a way to attribute progress?

A briefing that passes this audit feels native to the customer's executive layer because it is shaped like the artifact they themselves use. A briefing that fails this audit feels like another vendor pitch — even if the content is good.

## When V2MOM does not apply

- The customer is not Salesforce-exposed and a five-letter acronym in the briefing reads as vendor language. Use the lenses internally to shape the pitch but do not name the framework to the room.
- The room is technical and the right altitude is *implementation* not *strategy*. V2MOM is for executive and strategic conversations, not technical PoC kickoffs.
- The customer has an alternative strategic framework (OKRs, North Star metrics, OGSM, Hoshin Kanri) and uses it consistently. Use their framework's vocabulary, not Salesforce's. The five lenses still apply; the labels change.

## Connecting to other pitch references

- For positioning that ladders into Methods, use [`advanced-pitch-guidance.md`](advanced-pitch-guidance.md#positioning-check)'s positioning spine alongside V2MOM.
- For value close that maps to Measures, use the Value Pyramid in [`demo2win-framework.md`](demo2win-framework.md#value-pyramid).
- For executive-readiness audits that pair structurally with V2MOM, route to [`exec-ready-review`](../../exec-ready-review/SKILL.md).
- For champion enablement that translates the V2MOM-shaped pitch into a leave-behind the champion can re-tell internally, use the champion-enablement section in [`advanced-pitch-guidance.md`](advanced-pitch-guidance.md#champion-enablement-and-selling-with).
