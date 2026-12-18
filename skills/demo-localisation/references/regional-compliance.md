# Regional Compliance Posture for Demos

This reference covers Regional Compliance Posture. Read it before any demo for a regulated customer or a non-US region.

> **This is not legal advice.** It is demo-safety guidance. The goal is to keep the demo from accidentally undermining the customer's compliance conversation. For real compliance questions, route the customer to a Salesforce architect or their own legal / compliance team.

---

## The universal demo-safe data principles

Apply in every region, every regulation:

- **Synthetic everything**. Names, emails, phone numbers, addresses, IDs — all clearly fake.
- **Reserved test domains**: `@example.com`, `@example.org`, `@demo.test`. Never `@gmail.com`, `@<realcustomer>.com`.
- **No real customer logos** in screenshots, page layouts, dashboards, or attachments — unless you have explicit written permission.
- **Reset session cleanliness** before screen share: clear unrelated tabs, mute notifications (Slack, email, calendar), close unrelated browser windows.
- **Test on a fresh browser profile** if you suspect any chance of personal data leak.
- **Demo email addresses** route to nowhere or to your own inbox — never accidentally send a demo email to a real address.
- **Recordings** — assume every demo will be recorded and shared with people you don't know. Compose data accordingly.

---

## EMEA — GDPR (EU) and UK GDPR

### What the customer's compliance team cares about

- Lawful basis for processing
- Data minimisation
- Cross-border transfer (especially Schrems II SCCs for EU↔US)
- Data residency (where is the data at rest?)
- Right to Erasure (Article 17) and other data subject rights
- Sub-processor list and notification
- Article 28 processor terms in the contract
- Breach notification obligations (72 hours)

### Demo-safe posture

- **Use an EU-resident demo org** if at all possible. UK customers may accept UK or EU. Don't show a US-instance org to an EMEA customer who explicitly asked about residency.
- **No real PII**. Names, emails, phone numbers, addresses — all synthetic.
- **Don't demo features that send data outside the EU** without flagging it (some legacy email integrations, certain Einstein features that may hit US-resident infrastructure even when the org is EU-resident — confirm with the architect).
- **If asked about Schrems II / SCCs / Article 28**: don't bluff. Acknowledge it's a contract / architecture conversation and route to the architect or legal contact.

### Things you can confidently mention

- EU-resident Hyperforce regions (see `hyperforce-residency.md` for the current list)
- Right to Erasure tooling — Salesforce has data subject request workflows
- Customer-managed encryption keys via Shield Platform Encryption (BYOK)
- Field Audit Trail for data lineage
- GDPR-aligned sub-processor list (publicly available)

### Things to avoid mentioning unless certain

- Specific legal language (don't quote articles you haven't confirmed)
- Data export / cross-border behaviour of Einstein / GenAI / Data Cloud features — these evolve fast; confirm before claiming
- Schrems II workarounds — contract level, not demo level

---

## Brazil — LGPD

### What the customer cares about

- Lawful bases under LGPD (broader than GDPR)
- Data principal rights
- ANPD (data protection authority) reporting
- Cross-border transfer assessment

### Demo-safe posture

- **Synthetic CPF / CNPJ** — never real. Use clearly invalid checksum patterns or reserve test ranges.
- **Brazil-resident Hyperforce** is available — use it if the customer cares about residency.
- **No real personal data** of any Brazilian individual.

### Confident mentions

- Brazil-resident Hyperforce availability
- LGPD-aligned data subject right tooling
- ANPD-acceptable processor terms (high level only)

---

## Japan — APPI

### What the customer cares about

- 2022 APPI amendments tightening cross-border transfer rules
- Sensitive personal information handling
- Notification requirements

### Demo-safe posture

- **Japan-resident Hyperforce** is available (Tokyo + Osaka).
- **No real My Number IDs** — these are highly sensitive. Use clearly fake synthetic ranges.
- **Synthetic names** — Japanese names should look right (kanji + furigana) but be clearly fictional.

### Confident mentions

- Japan-resident Hyperforce
- APPI-aligned data handling
- Cross-border transfer controls

---

## India — DPDP Act 2023

### What the customer cares about

- Data principal consent
- Significant Data Fiduciary obligations
- Children's data
- Cross-border transfer (DPDP-permitted countries list)

### Demo-safe posture

- **India-resident Hyperforce** is available (Mumbai + Hyderabad).
- **No real Aadhaar, no real PAN** — both are sensitive identifiers. Use clearly synthetic.
- **Indian phone numbers** in demos: use 555-prefix style fake ranges, not real-looking +91 numbers.

### Confident mentions

- India-resident Hyperforce
- DPDP consent capture patterns
- Data principal request handling

---

## China — PIPL

China is special. Salesforce coverage in mainland China is limited and the regulatory landscape changes quickly.

- **Do not promise PIPL-specific deployment posture** without confirming with a Salesforce architect.
- For mainland China customers, default to "let me check with our architect on the exact deployment options" rather than guessing.
- For Hong Kong customers, separate regulations apply (PDPO).

---

## United States — CCPA / CPA / VCDPA / etc.

### What the customer cares about

- State-by-state opt-out rights ("Do Not Sell")
- Consumer access requests
- Children's data (COPPA)
- Sectoral regulations (HIPAA for health, GLBA for financial)

### Demo-safe posture

- **US-resident Hyperforce** is the default and usually appropriate.
- **Synthetic consumer data** — no real names, real addresses, real purchase history.
- **CCPA-style toggles** — Salesforce has fields and patterns for opt-out tracking; safe to demo.

### Confident mentions

- State-level opt-out workflows
- Consumer access request tooling
- US-resident Hyperforce

---

## Healthcare — HIPAA (US), NHS DSP (UK), similar elsewhere

### Universal rule

**No PHI. Ever.** Not even in screenshots. Not even masked. Synthetic only.

### What the customer cares about

- Business Associate Agreement (BAA) scope
- PHI access logging and audit
- Encryption at rest and in transit
- Minimum necessary access principles

### Demo-safe posture

- **Synthetic patient identifiers** — clearly fake MRNs, clearly synthetic names, clearly invented conditions.
- **Use Health Cloud's standard demo data** if available — it's designed for this.
- **No screenshots from a real EHR**, even partially obscured.
- **Regional Hyperforce** matching the customer's regulator (US for HIPAA, UK for NHS DSP).

### Confident mentions

- Shield Platform Encryption with customer-managed keys
- Field Audit Trail for PHI access logging
- BAA coverage scope (high level — refer detail to legal)
- Region-resident Hyperforce

### Never mention

- Real patient identifiers, real conditions, real provider names — even hypothetically
- Real EHR vendor integrations from a specific live customer

---

## Financial Services — SOX (US), MiFID II (EU), FFIEC, DORA, FINMA, etc.

### What the customer cares about

- Audit trail and data lineage
- Sub-processor visibility and control
- Operational resilience (DORA in EU)
- Customer data residency
- Encryption with customer-managed keys
- Regulatory reporting integrity

### Demo-safe posture

- **Synthetic account numbers** — never real bank account numbers, real SSN / NI / NIE / Steueridentifikationsnummer.
- **Fake but plausible financial data** — use round numbers and clearly demo-shaped patterns.
- **Regional Hyperforce** matching the customer's regulator.
- **Mention DORA** (EU financial services operational resilience regulation, applies from January 2025) if the customer is EU-financial — this is increasingly important and few SEs know about it.

### Confident mentions

- Field Audit Trail / Setup Audit Trail
- Shield Platform Encryption
- Regional Hyperforce
- Customer-controlled data export and deletion
- Sub-processor list (public)

### Avoid

- Specific regulatory claims you haven't confirmed (FFIEC certification scope, MiFID II Article references, etc.)
- Promises about DORA scope without architect input

---

## Quick decision checklist

For any demo, ask yourself before going live:

- [ ] Is the demo org in the right Hyperforce region for the customer?
- [ ] Is all visible data synthetic, with clearly fake identifiers and reserved domains?
- [ ] Are notifications muted, unrelated tabs closed, browser profile clean?
- [ ] Do I know which regulation the customer is going to ask about, and do I have a one-line response that doesn't bluff?
- [ ] Am I prepared to say "let me get the architect" when asked something I'm not certain about?
- [ ] If recorded, would the recording embarrass me, the customer, or another customer whose data might be visible?

If any answer is "no" or "not sure", fix it before the demo.

---

## When to escalate

You are an SE, not a compliance officer. Escalate to a Salesforce architect, legal, or the relevant security team when:

- The customer asks for specific regulatory certification scope (FedRAMP authorisation level, IRAP scope, BSI C5 attestation, etc.)
- The customer asks for a Schrems II SCC walkthrough or specific Article 28 contractual language
- The customer asks about cross-border transfer mechanisms in detail
- The customer asks about specific sub-processors and their geographies
- The customer asks about breach notification timelines and process
- The customer is mainland China based
- The customer is in a sector you don't know (e.g. defence, classified government work)

These are real questions deserving real answers, not demo improv. Setting expectations early ("I'll get our architect on the next call to walk through that") is more credible than guessing.
