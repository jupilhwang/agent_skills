---
name: demo-localisation
description: "Use this skill when a Salesforce SE is adapting a demo for a region, locale, language, currency, or data-residency concern. Covers org locale/language/currency settings, Translation Workbench, ICU/CLDR formatting, regional demo data, multi-currency and ACM demo modeling, Hyperforce region/residency talking points, RTL considerations, and demo-safe privacy/compliance posture for regimes such as GDPR, LGPD, APPI, DPDP, PIPL, CCPA, and HIPAA. Do not use for general Salesforce setup unrelated to locale/regional demo context or for production legal/compliance advice."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and an authenticated target org when acting on a live org. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.5.7"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-planning"
---

# demo-localisation: Regional Demo Configuration & Guidance

Use this skill when the user needs **regional demo configuration**: adapting demos for different countries, locales, currencies, or regional data conventions.

## Contents

- **When to use this skill** — regional, locale, language, currency, and residency adaptation of demos
- **Reference Map** — which reference file covers each topic
- **Instructions** — step-by-step localisation procedure
- **Localisation depth model** — levels from light to full localisation
- **Cultural adaptation lens** — tone and content considerations
- **Geography and international business lens** — regional business context
- **Story and content handoff guidance** — passing results to the story skill
- **Workflow-level approval and specialist handoff** — consent gate and routing
- **Project state tracking** — recording decisions
- **When guidance does not apply** — out-of-scope situations
- **Gotchas / Examples** — pitfalls and sample requests
- **README.md and references/** — currency formats, Hyperforce residency, locale codes, multi-currency, compliance, translation rollout

## When to use this skill

Use `demo-localisation` when the work involves:
- Changing org locale, language, or currency settings for demos
- Adapting demo data for specific regions (UK, EMEA, APAC, etc.)
- Understanding regional field differences (e.g., National Insurance vs SSN)
- Configuring timezone settings for regional demos
- Setting up multi-currency demos
- Translating or localising demo content
- Understanding ICU/CLDR format standards
- Configuring Translation Workbench for custom objects/fields
- Working with end-user or platform-only languages
- Adapting demo tone, proof points, data, and scenario framing for regional business culture
- Considering regional operating realities such as geography, supply chains, data sovereignty, market structure, ethics, or sustainability

Delegate elsewhere when the user is:
- Building demo story or script → [demo-story-advisor](../demo-story-advisor/SKILL.md)
- Selecting tools for demo building → [tooling-advisor](../tooling-advisor/SKILL.md)
- Looking for BRIX packages → [brix-advisor](../brix-advisor/SKILL.md)

---

## Reference Map

Load only the reference that matches the user's question.

| Need | Reference |
| ---- | --------- |
| Hyperforce regions, data residency, SPARC talking points | [`references/hyperforce-residency.md`](references/hyperforce-residency.md) |
| Multi-currency vs ACM design | [`references/multi-currency-model.md`](references/multi-currency-model.md) |
| Translation Workbench rollout | [`references/translation-rollout.md`](references/translation-rollout.md) |
| Demo-safe privacy/compliance posture | [`references/regional-compliance.md`](references/regional-compliance.md) |
| Full locale list and exact formats | [`references/salesforce-locales-complete.md`](references/salesforce-locales-complete.md) |
| Locale API codes | [`references/locale-codes.md`](references/locale-codes.md) |
| Currency formats | [`references/currency-formats.md`](references/currency-formats.md) |
| Regional fake data examples | [`references/regional-data-examples.md`](references/regional-data-examples.md) |
| Platform-only languages | [`references/platform-only-languages.md`](references/platform-only-languages.md) |

## Instructions

1. Check whether an org is connected before giving org-specific commands.

```bash
sf org display --target-org <alias>
sf data query --target-org <alias> -q "SELECT Id, Name, DefaultLocaleSidKey, LanguageLocaleKey, TimeZoneSidKey FROM Organization"
```

2. Gather or infer the locale requirements: region, language, currency, timezone, industry, audience, company culture, decision-maker roles, and whether the customer expects regional data residency.
3. Decide whether this is a visual localisation task (formats/data), a Salesforce configuration task (locale/language/currency/translation), a cultural localisation task (tone, hierarchy, trust, proof style), or a globalisation task (residency, multi-currency model, compliance posture, cross-border operations).
4. Load the matching reference file above and answer from that reference plus current org facts.
5. Use `--target-org` on every `sf` command. Never assume the default org is the customer's demo org.

## Localisation depth model

Localising a demo is not just translating labels or swapping currency symbols. Choose the depth that matches the customer and the meeting.

- **Surface localisation:** locale, date/time/number formats, currency, timezone, language, names, phone numbers, addresses, tax IDs, and regional fake data.
- **Business-practice localisation:** local sales, service, procurement, compliance, payment, tax, reporting, or approval conventions.
- **Cultural localisation:** communication style, formality, hierarchy, trust-building, disagreement norms, decision process, and the level of detail expected before commitment.
- **Geographic and geopolitical localisation:** supply routes, energy or resource constraints, data sovereignty, public-sector concerns, cross-border operations, sanctions/export-control sensitivity, or region-specific market risk.
- **Company-culture localisation:** the customer's actual operating style, brand, risk appetite, governance model, and decision-making culture. Prefer this evidence over generic country assumptions.

Use the lightest layer that makes the demo credible. Do not add cultural or geopolitical material when the user only needs a simple locale setting.

Before handing work downstream, run a five-part business-culture check: country or region, company culture, communication style, customer conventions, and compliance constraints.

## Cultural adaptation lens

Use cultural frameworks as discovery prompts, not stereotypes. Validate with the account team, local SEs, partner teams, or customer-provided context when possible.

- **Communication:** adjust directness, context, and detail level. Some audiences expect explicit recommendations; others expect more background before the point.
- **Persuasion and proof:** decide whether to lead with principles, data, peer examples, risk reduction, or a concrete workflow. Regional executive audiences may differ in how much proof they expect before seeing product.
- **Hierarchy and decision-making:** tune personas, approval flows, and meeting flow for executive-led, consensus-led, relationship-led, or expert-led decisions.
- **Trust:** decide whether credibility comes mainly from product proof, relationship context, local references, governance posture, partner ecosystem, or long-term support.
- **Formality and identity:** adapt names, titles, greetings, role labels, visuals, and tone. Use local naming order and honorifics only when you are confident.
- **Time and planning:** adapt scenarios for strict sequencing, flexible scheduling, fiscal calendars, public holidays, SLAs, or multi-country operating windows.
- **Individual vs collective value:** frame benefits as personal productivity, team coordination, customer experience, community impact, governance, or enterprise resilience depending on the audience.
- **Risk and disagreement:** choose whether to surface risks directly, through mitigations, or as structured options. Never hide material risks such as residency, irreversible currency settings, or compliance caveats.

## Geography and international business lens

Apply this only when geography, international operations, or global trade materially affects the demo.

- For supply chain, manufacturing, retail, energy, public sector, high tech, or logistics demos, consider ports, borders, shipping lanes, regional inventory, energy availability, tariffs, localization requirements, and resilience.
- For high tech and semiconductor-adjacent stories, be careful with claims around supply assurance, export controls, trusted suppliers, production geography, and strategic dependency. Keep claims evidence-led and demo-safe.
- For public sector, financial services, healthcare, and regulated industries, foreground sovereignty, privacy, auditability, data controls, and local compliance posture without giving legal advice.
- For multi-country companies, show regional variation deliberately: currencies, languages, approvals, tax/VAT, reporting, service hours, and local customer expectations.
- For sustainability or ethics-sensitive contexts, avoid generic green claims. Use only evidence-backed metrics or frame sustainability as a discovery question.

## Story and content handoff guidance

When handing off to story, pitch, documentation, or content skills, include the localisation context they need:

- target region, language, locale, currency, timezone, and data conventions
- formality level, decision style, trust signals, and proof style
- sensitive geopolitical, compliance, or data-residency caveats
- local terminology, titles, naming conventions, and examples to use or avoid
- whether local review, translation review, legal/compliance review, or accessibility/RTL review is needed

### Common org settings commands

```bash
sf data query --target-org <alias> -q "SELECT Id, Name, LocaleSidKey, LanguageLocaleKey, TimeZoneSidKey FROM User WHERE IsActive = true LIMIT 10"
sf data update record --target-org <alias> -s User -i <UserId> -v "LanguageLocaleKey=en_GB LocaleSidKey=en_GB TimeZoneSidKey=Europe/London"
sf data query --target-org <alias> -q "SELECT IsoCode, ConversionRate, DecimalPlaces, IsActive FROM CurrencyType ORDER BY IsoCode"
```

Use Metadata API or Setup for org-wide settings that Salesforce CLI data commands cannot update safely.

## Workflow-level approval and specialist handoff

When the SE confirms a locale strategy, hand downstream data, metadata, story, content, and build specialists a localisation packet with target region, language, locale, currency, address/phone conventions, cultural tone, decision style, proof style, data residency notes, translation needs, geopolitical sensitivities, and compliance caveats. Re-ask before enabling irreversible org settings such as multi-currency, changing target org, mutating data, deploying, committing, or pushing.

## Project state tracking

Use `project-state-tracking` whenever localisation guidance leads to org settings, data changes, metadata, generated content, deployments, commits, or pushes. Read or create `<project-root>/.solution_context/project-state.md` through that skill, and record what was asked for, what was agreed, locale decisions, target org, artifacts or settings touched, validation, current state, and next actions before handoff.

## When guidance does not apply

- Do not stereotype a customer based on country. Use cultural dimensions as prompts to ask better questions, not as facts about people.
- Do not override explicit customer, account-team, or local-SE guidance with generic country guidance.
- Do not add geopolitical context unless it affects the buyer's business, risk posture, operating model, or demo scenario.
- Do not present legal, sanctions, export-control, privacy, or compliance conclusions as advice. Escalate or frame as demo-safe considerations.
- Do not over-localise a global-standard demo when the customer wants one consistent process across regions.

## Gotchas

- Compliance content is demo-safety guidance only, not legal advice.
- Multi-currency is hard to undo. Confirm it is required before enabling it in a demo org.
- ACM affects dated exchange rates and Opportunity reporting; validate dashboard totals after enabling it.
- End-user languages do not translate Setup or all admin labels.
- Platform-only languages leave standard Salesforce labels in English unless translated by the app.
- RTL languages need visual testing, especially custom LWCs and formatted numbers.
- Most pooled demo orgs are US-resident unless the SE deliberately requests a regional pool.
- Some Einstein or GenAI services may run on different infrastructure from the core org; escalate residency-sensitive questions.
- A translated demo can still feel foreign if the scenario, hierarchy, proof, names, fiscal calendar, or operating model are wrong.
- Cultural and geopolitical references can distract or offend if they are shallow, outdated, or irrelevant.

## Examples

**UK demo from a US org**

1. Confirm connected org and current user locale.
2. Set demo users to `en_GB`, `Europe/London`, and GBP if multi-currency is already enabled.
3. Use UK-safe fake data: postcodes, mobile numbers, National Insurance style identifiers only when relevant.
4. Load `regional-data-examples.md` for sample data and `hyperforce-residency.md` if the customer asks where data is hosted.

**France demo with translation**

1. Confirm whether the audience needs French UI, French data, or both.
2. Use `fr`, `fr_FR`, `Europe/Paris`, and EUR.
3. Load `translation-rollout.md` before changing custom labels, picklists, Experience Cloud navigation, or email templates.

**EMEA multi-currency demo**

1. Ask whether the demo needs real multi-currency behavior or only visual currency examples.
2. Load `multi-currency-model.md`.
3. If multi-currency is enabled, verify `CurrencyType`, reporting totals, and Opportunity currency fields before the customer session.

## Resources

Salesforce uses ICU/CLDR standards for date, time, number, and currency formatting in modern orgs. Exact supported locale/language/currency tables live in `references/` and should not be duplicated inline.
