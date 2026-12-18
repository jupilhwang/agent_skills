# SF Terminology

Comprehensive Salesforce internal terminology glossary with 10,000+ terms covering products, acronyms, programs, roles, and internal tooling, plus a cached Salesforce acronym reference for high-conflict internal shorthand.

## Overview

The SF Terminology skill provides instant definitions for internal Salesforce terminology encountered during demo building, planning, and customer engagements. Whether you're wondering "What is FDE?", "What does AELA mean?", or "What is xDO Base?", this skill has you covered.

**Database Size**: 10,460+ terms
**Coverage**: Products, roles, programs, acronyms, technical terms, cultural terminology, historical context
**Update Frequency**: Approximately annual

## When to Use

Use this skill when you:

- **Encounter unfamiliar acronyms** (e.g., FDE, AELA, xDO, A1E)
- **Need product definitions** (e.g., Agentforce, Data Cloud, OmniStudio)
- **Want role clarifications** (e.g., SE, AE, PS, CSM, TAM)
- **See internal program references** (e.g., V2MOM, 1-1-1, Ohana)
- **Find historical product names** (e.g., "What was Genie?" → Data Cloud)
- **Reference demo terminology** (e.g., BRIX, QBrix, Q-Branch)

## Quick Start

### Ask Direct Questions

Simply ask Claude Code:

```
What is FDE?
What does AELA mean?
Define xDO Base
```

Claude will automatically trigger the SF Terminology skill and provide the definition.

### Example Lookups

**Product Terms**:

- "What is Agentforce?" → Salesforce's autonomous AI agent platform
- "What is Data Cloud?" → Real-time customer data platform (formerly Salesforce Genie)
- "What is OmniStudio?" → Digital engagement layer (developed by Vlocity)

**Roles**:

- "What is FDE?" → Forward Deployed Engineer
- "What is SE?" → Solutions Engineer (Sales Engineer)
- "What is TAM?" → Technical Account Manager

**Demo Tools**:

- "What is BRIX?" → Fundamental unit of modular xDO components (container with metadata, tests, automation)
- "What is QBrix?" → Legacy name for Brix (pre-built demo components)
- "What is xDO?" → Experience Design and Orchestration (OmniStudio base)

**Licensing**:

- "What is AELA?" → Agentic Enterprise License Agreement

## What's Included

### Top 50 Critical Terms (Instant Access)

The most frequently used terms are embedded directly in the skill for instant lookup:

**Demo & Tooling**: BRIX, QBrix (legacy), xDO, xDO Base, Q-Branch
**Roles**: SE, FDE, AE, PS, CSM, TAM, SA
**Products**: Agentforce, Data Cloud, Einstein, OmniStudio, Customer 360
**Platforms**: Tableau, Slack, MuleSoft, Heroku
**Programs**: V2MOM, 1-1-1, Ohana, Trailhead, Dreamforce
**Technical**: 1GP, 2GP, Namespace, Metadata, Apex, LWC, SOQL

### Full Terminology Database

The complete glossary (10,460+ terms) is stored in `references/terminology.csv`:

**Format**: `Name, Full Name, Short Description`

**Example entries**:

```csv
FDE,,Forward Deployed Engineer
Data Cloud,Salesforce Data Cloud,"FKA Salesforce Genie..."
BRIX,,"The fundamental unit of modular xDO components..."
QBrix,Q Brix,"Legacy name for Brix..."
```

Claude Code can search this database for any term not in the Top 50.

### Cached Acronym Reference

`references/acronym-reference.md` stores the 2026-05-25 cached Salesforce acronym reference from the shared Google Sheet. It covers sales roles, org structure, GTM segments, deal process, finance metrics, product acronyms, platform shorthand, operations, geography, and high-conflict disambiguation traps such as `PE`, `SAM`, `CES`, `MM`, `AP`, `CTA`, `CST`, `CSG`, `PO`, and `RCA`.

For transcript, Slack, Gemini notes, or SE comment lookups, agents should check this acronym reference before guessing and before falling back to the larger CSV.

## Term Categories

While the database is a flat list, terms generally fall into:

- **Products**: Salesforce clouds, features, and capabilities
- **Roles**: Internal job titles and team structures
- **Programs**: Company initiatives and cultural programs
- **Technical**: Development terminology, architecture, tooling
- **Tools**: Internal utilities, CLIs, demo tools
- **Cultural**: Values, events, community terms
- **Licensing**: Pricing models, editions, agreements
- **Historical**: Former product names, acquisitions, legacy terms

## Integration with Other Skills

SF Terminology supports other demo skills:

- **demo-build-advisor**: Contextualizes internal terms during demo planning
- **brix-advisor**: Defines BRIX, QBrix (legacy), and component terminology
- **sf-ai-agentforce**: Clarifies Agentforce products and licensing
- **sf-datacloud**: Explains Data Cloud terminology
- **tooling-advisor**: Defines tool names and internal projects

## Common Use Cases

### Scenario 1: Understanding Demo Components

**Question**: "I keep seeing 'xDO Base' in this Industries demo. What is that?"

**Answer**: xDO (Experience Design and Orchestration) is the OmniStudio base package containing core framework components. Required dependency for Industries Cloud solutions.

### Scenario 2: Role Clarification

**Question**: "What's the difference between SE and FDE?"

**Answer**:

- **SE** (Solutions Engineer): Pre-sales technical role for demos and POCs
- **FDE** (Forward Deployed Engineer): Post-sales engineering role for implementations

### Scenario 3: Product Rebranding

**Question**: "Someone mentioned 'Genie' in this document. Is that still a thing?"

**Answer**: Salesforce Genie was rebranded as **Data Cloud**. It's Salesforce's real-time customer data platform.

### Scenario 4: Licensing Questions

**Question**: "What does AELA mean in this pricing doc?"

**Answer**: AELA (Agentic Enterprise License Agreement) is a pricing model giving unlimited use of consumption products (Agentforce, Data Cloud) for a fixed fee.

## Technical Details

### Search Methods

Claude Code uses multiple search strategies:

1. **Exact Match**: Looks up specific terms by name
2. **Partial Match**: Finds terms containing keywords
3. **Fuzzy Search**: Handles variations in spelling/capitalization
4. **Bulk Lookup**: Retrieves multiple related terms

### Data Source

**CSV Location**: `skills/sf-terminology/references/terminology.csv`
**Acronym Reference**: `skills/sf-terminology/references/acronym-reference.md`
**CSV Columns**: Name, Full Name, Short Description
**Encoding**: UTF-8
**CSV Line Count**: 10,460+

### Limitations

- **Update lag**: Database updated approximately annually
- **Internal only**: Focuses on internal Salesforce terminology, not public API docs
- **No code syntax**: Not for programming language definitions
- **Not exhaustive**: Some newer terms may be missing

## Missing a Term?

If you encounter an internal term not in the database:

1. **Check spelling**: Try variations (e.g., "DataCloud" vs "Data Cloud")
2. **Check acronym context**: If it is shorthand, search `references/acronym-reference.md`
3. **Search partial**: Claude can find terms containing your keyword
4. **Ask for context**: Where did you see the term?
5. **Report gaps**: Contact Q-Branch or documentation maintainers

Many definitions include links to internal resources (Quip, Confluence, Smartcatalog) for additional context.

## Additional Resources

- **Internal Smartcatalog**: https://smartcatalog.internal.salesforce.com (requires VPN)
- **Q Branch**: Internal team maintaining demo assets and terminology
- **Confluence**: Technical documentation and architectural details
- **Help.Salesforce.com**: Public product documentation

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.1.3 | 2026-10-14 | CSV lookups now use capped `rg` with skill-relative paths; removed the whole-file `awk`/`cut` analysis commands; stated the CSV snapshot date. Removed redirects to nonexistent skills and an internal catalogue URL from the agent-facing text. |
| 1.1.2 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). |
| 1.1.1   | 2026-09-09 | Narrowed activation to Salesforce-internal terminology and removed generic definition triggers that competed with product and documentation skills. |
| 1.1.0   | 2026-06-02 | Added cached Salesforce acronym reference with role, GTM, finance, product, platform, operations, geography, and high-conflict disambiguation coverage. |
| 1.0.1   | 2026-05-14 | Namespaced metadata keys for Cursor/Claude compatibility and aligned headings with CLAUDE.md skill structure. |
| 1.0.0   | 2026-04-09 | Initial release. Integrated existing terminology.csv (10,455+ terms). Added Top 50 critical terms for instant lookup. Created lookup workflow and CSV search patterns. Added integration points for demo-build-advisor and brix-advisor. Documented common categories and usage patterns. |

**Database Size**: 10,460+ terms
**Category**: Reference

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.

## Need Help?

For questions or issues with the SF Terminology skill:

1. Ask Claude Code: "How do I use the SF Terminology skill?"
2. Check SKILL.md for detailed usage examples
3. Report issues to the demo-skills repository maintainers

---

**License**: MIT
**Author**: Stewart Anderson
**Repository**: demo-skills
