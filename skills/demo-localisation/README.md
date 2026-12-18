# demo-localisation

Expert advice for creating Salesforce demos for different regions, locales, cultures, and currencies. Includes ICU/CLDR format patterns for 200+ locales, three-tier language support, Translation Workbench guidance, currency formatting, Regional Data Packs, cultural adaptation, data-residency posture, and regional business context.

## Quick Start

```
/demo-localisation
```

Then ask questions like:

- "How do I set up a UK demo?"
- "What currency settings do I need for a European demo?"
- "How do I use Regional Data Packs?"
- "How do I change $ to € in my Opportunity names?"
- "Should I enable multi-currency for EMEA demos?"
- "Change my org to German locale"
- "What languages does Salesforce fully support?"
- "How do I translate custom objects with Translation Workbench?"
- "What's the difference between end-user and platform-only languages?"
- "How do Indian number formats work?"

**Important**: Most demo orgs start with **en_US locale and USD ($) currency** by default. You'll need to update currency symbols and data when localizing.

## What This Skill Does

This skill helps you:

1. **Understand Salesforce Locale Standards**
   - ICU 71.1 / CLDR 41 format standards (Winter '20+)
   - 200+ supported locales with formatting patterns
   - Three-tier language support (Fully Supported, End-User, Platform-Only)
   - Number format patterns (decimal/thousands separators)

2. **Use Regional Data Packs (Easiest Method)**
   - Access pre-built regional data sets
   - Location: Demo Wizard → Data → Regional Data Pack
   - Automatically configured with correct locale, currency, and formats
   - Available for UK, Germany, France, Japan, Australia, and more

3. **Configure Regional Settings**
   - Set org and user locales (200+ options)
   - Configure currencies (single or multi-currency)
   - Update currency symbols in existing data ($ → €, £, etc.)
   - Adjust timezone settings
   - Enable and configure languages

4. **Translation Workbench Setup**
   - Translate custom objects, fields, and labels
   - Support for 18 fully supported + 18 end-user languages
   - 100+ platform-only languages for custom apps
   - Export/import translation files (.stf format)
   - Programmatic translation via Metadata API

5. **Adapt Demo Data**
   - Replace currency symbols in Opportunity Names
   - Regional field mapping (SSN → NI Number)
   - Address format guidance (US/UK/Japan hierarchies)
   - Phone number formatting by region
   - Tax ID variations by region
   - Handle special cases (Indian grouping, zero-decimal currencies)

6. **Multi-Currency Best Practices**
   - Only enable if customer requests it
   - Common in EMEA (Euro and GBP)
   - Guidance on when to use single vs multi-currency
   - Advanced Currency Management for dated rates

7. **Provide Regional Context**
   - Data privacy considerations (GDPR, etc.)
   - Cultural customization tips
   - Regional business practices
   - Local regulatory requirements
   - Decision style, trust signals, formality, and proof expectations
   - Geography, supply chain, sovereignty, and cross-border operating context when relevant
   - RTL language considerations (Arabic, Hebrew, Urdu)

8. **Adapt Story and Content Handoffs**
   - Summarize local tone, terminology, and sensitive topics for story and pitch skills
   - Flag when translation, local SE, legal/compliance, accessibility, or RTL review is needed
   - Keep country-level culture guidance as a hypothesis until validated

9. **Execute Configuration Changes** (if org connected)
   - Update user locale and language via CLI
   - Query current settings
   - Import regional demo data
   - Verify currency configuration
   - Create test users with target locales

## Key Features

### Supported Regions

- 🇺🇸 United States (en_US, USD)
- 🇬🇧 United Kingdom (en_GB, GBP)
- 🇩🇪 Germany (de_DE, EUR)
- 🇫🇷 France (fr_FR, EUR)
- 🇯🇵 Japan (ja_JP, JPY)
- 🇦🇺 Australia (en_AU, AUD)
- 🇨🇦 Canada (en_CA/fr_CA, CAD)
- And more...

### Regional Considerations

| Region        | Key Fields                          | Special Considerations               |
| ------------- | ----------------------------------- | ------------------------------------ |
| **UK**        | National Insurance Number, Postcode | Different from US SSN/ZIP            |
| **Germany**   | Steuer-ID, PLZ                      | GDPR compliance, VAT format          |
| **Japan**     | Name order, Prefecture              | Family name first, address hierarchy |
| **Australia** | ABN, Postcode                       | Different from US formats            |

## Prerequisites

- Salesforce org (scratch org, sandbox, or demo org)
- `sf` CLI installed (optional, for automated configuration)
- Admin access to org settings

## Example Use Cases

### Use Case 1: Quick UK Demo Setup (Using Regional Data Pack)

```
"I need to set up a UK demo. My org is currently US. What do I need to change?"
```

The skill will guide you through:

- Using Regional Data Pack from Demo Wizard → Data → Regional Data Pack
- Setting locale to en_GB
- Changing currency from USD to GBP
- Replacing $ with £ in existing Opportunity Names
- Updating timezone to Europe/London

### Use Case 2: EMEA Multi-Currency Demo

```
"I'm demoing to a European company that operates in multiple countries. Should I enable multi-currency?"
```

The skill will advise:

- Confirm with customer if they want to see multi-currency
- Common for EMEA companies dealing with EUR and GBP
- How to enable and configure multiple currencies
- Setting exchange rates between Euro and Pound
- Creating opportunities in different currencies

### Use Case 3: Multi-Region Demo

```
"I want to demo Salesforce to audiences in US, UK, and Germany. How should I structure this?"
```

The skill will suggest:

- Multi-currency setup (if needed)
- Regional user accounts with different locales
- Regional Data Packs for each region
- Record types by region
- Region-specific page layouts

### Use Case 4: Currency Symbol Replacement

```
"I have existing Opportunity data with $ signs. I'm demoing to France. What do I do?"
```

The skill will guide you through:

- Changing corporate currency to EUR
- Using Data Editor (Demo Wizard → Customization → Data → Data Editor)
- Find and replace $ with € in Opportunity Names
- Checking other fields for currency symbols
- Verifying amount fields are updated

### Use Case 5: Data Field Adaptation

```
"I have US demo data with SSN fields. How do I adapt this for the UK market?"
```

The skill will explain:

- Using UK Regional Data Pack (easiest)
- UK National Insurance Number format
- Field relabeling strategies
- Validation rule adjustments
- Sample UK data generation

## File Structure

```
demo-localisation/
├── SKILL.md                           # Main skill content (read by Claude)
├── README.md                          # This file
└── references/                        # Reference documentation
    ├── salesforce-locales-complete.md # 200+ locales with ICU/CLDR patterns
    ├── currency-formats.md            # Currency symbols and formatting
    ├── platform-only-languages.md     # 100+ platform-only languages
    ├── locale-codes.md                # Quick locale code lookup
    └── regional-data-examples.md      # Sample Apex data by region
```

## CLI Commands This Skill Uses

When an org is connected, this skill may execute:

```bash
# Query settings
sf org display --verbose
sf data query -q "SELECT LocaleSidKey FROM User WHERE Username='demo@example.com'"

# Update settings
sf data update record -s User -w "Username='demo@example.com'" -v "LocaleSidKey='en_GB'"

# Import data
sf data import tree -p data/uk-accounts.json
```

## Best Practices

1. ✅ **Use Regional Data Packs first** - Easiest way to get region-appropriate data (Demo Wizard → Data → Regional Data Pack)
2. ✅ **Remember default is US** - Most orgs start as en_US with USD ($), so account for currency changes
3. ✅ **Update currency symbols** - Replace $ with appropriate symbol (€, £, etc.) in Opportunity Names and other text fields
4. ✅ **Multi-currency only if requested** - Don't enable unless customer asks; common in EMEA for EUR/GBP scenarios
5. ✅ **Plan before building** - Decide on target regions before creating demo data
6. ✅ **Test with target locale** - Log in as a user with the target locale to verify
7. ✅ **Use realistic data** - Use proper regional address and phone formats
8. ✅ **Document changes** - Keep track of regional customizations
9. ⚠️ **Multi-currency caution** - Cannot be disabled once enabled!
10. ⚠️ **Privacy compliance** - Consider GDPR and other regional requirements
11. ✅ **Adapt the business story** - Check tone, hierarchy, trust signals, proof style, fiscal calendar, and local operating realities before writing scripts or content
12. ⚠️ **Avoid stereotypes** - Use cultural models as discovery prompts, not assumptions about an individual customer

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.5.7 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Fixed the User and Organization queries (`LocaleSidKey`; no `CurrencyIsoCode` on Organization), added `--target-org` to reference commands, replaced a hard-coded Account ID, fixed dangling reference intros and spelling. Fixed the User and Organization queries (`LocaleSidKey`; no `CurrencyIsoCode` on Organization), added `--target-org` to reference commands, replaced a hard-coded Account ID, fixed dangling reference intros and spelling. |
| 1.5.6   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.5.5   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` when localisation leads to org, data, metadata, content, deployment, commit, or push changes. |
| 1.5.4   | 2026-05-20 | Added culture, geography, geopolitics, international-business, and cross-skill handoff guidance so localized demos adapt tone, proof, decision style, trust signals, operating context, and content review needs in addition to settings and data formats. |
| 1.5.3   | 2026-05-20 | Added workflow-level approval and localisation handoff guidance for downstream data, metadata, and build specialist work. |
| 1.5.2   | 2026-05-18 | Updated regional demo-org acquisition guidance to use `get-demo-org` and QX signup rather than brix pool checkout. |
| 1.5.1   | 2026-05-14 | Shortened install-facing description to meet the Agent Skills 1024-character limit; namespaced metadata keys and compacted SKILL.md under 500 lines with detailed locale/globalisation content routed to references/. |
| 1.5.0   | 2026-05-07 | Added **Globalisation Depth** — Hyperforce data residency (full SPARC region map across LATAM, EMEA, APAC, Israel/ME, Americas, Government Cloud with instance-prefix → AWS-region tables, three-AZ posture, first-party vs Hyperforce, mainland China escalation), multi-currency model design (single vs multi vs ACM, irreversibility warnings, conversion-rate refresh), Translation Workbench rollout beyond a quick switch (picklist API gotchas, Experience Cloud CMS, list views, email templates, SE-to-SE `.stf` handoff), and demo-safe regional compliance posture (GDPR, UK GDPR, LGPD, APPI, DPDP, PIPL, CCPA, HIPAA, MiFID II, DORA — guidance for demo safety, not legal advice). Added `hyperforce-residency.md`, `multi-currency-model.md`, `translation-rollout.md`, `regional-compliance.md`. |
| 1.4.0   | 2026-04-09 | Added org-connection check as critical first step; never assume which org to use; fallback to advisory mode when no org connected. Added Step 0 (mandatory). Provides advisory-only guidance when no org connected. Emphasised use of `--target-org` flag in all SF CLI commands. |
| 1.3.0   | 2026-03-30 | Added ICU/CLDR standards context and comprehensive Translation Workbench guidance. Documented Salesforce locale standards: ICU 71.1, CLDR 41 (adopted Winter '20). Added three-tier language support system: Fully Supported (18), End-User (18), Platform-Only (100+). Created Platform-Only Languages Reference. Expanded Translation Workbench section with online/export/import/API methods. Added RTL considerations for Arabic and Hebrew. Documented Translation metadata type for programmatic translation management. |
| 1.2.0   | 2026-03-30 | Major expansion with comprehensive locale and currency data from Salesforce documentation. Added Salesforce Locales Complete Reference (200+ locales), Currency Formats Reference (zero-decimal, three-decimal, Indian grouping), enhanced number format patterns and address format hierarchies. |
| 1.1.0   | 2026-03-30 | Added Regional Data Packs guidance (Demo Wizard → Data → Regional Data Pack), multi-currency best practices (only enable if requested, common in EMEA), and currency symbol replacement instructions for Opportunity Names and other fields. |
| 1.0.0   | 2026-03-30 | Initial release with UK, Germany, France, Japan, Australia, Canada regional guidance. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.

## Support

For issues or questions:

- Check the [references/](references/) directory for detailed guides
- Internal Slack: #nextgendemos-dev-external
- Repository issues: https://github.com/sfdc-qbranch-emu/nextgen-demos-ai-skills/issues
