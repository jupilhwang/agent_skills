---
name: sf-terminology
description: "Defines and disambiguates Salesforce-internal terms, acronyms, product names, programs, roles, teams, and demo tooling using a bundled terminology CSV. Use when the user asks what a Salesforce term or internal acronym means, whether an acronym has multiple meanings, or uses an unfamiliar term such as AELA, FDE, V2MOM, xDO, BRIX, or Q-Branch. Do not use for general dictionary or external terms, programming concepts, public API docs, or requests to build, configure, troubleshoot, or recommend something."
license: MIT
compatibility: >
  Guidance only: needs no CLI, MCP server, or org connection. Works in any Agent Skills client.
metadata:
  demo-skills-version: "1.1.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "reference"
---

# Salesforce Terminology Skill

## Contents

- When to use this skill — trigger conditions for term lookups
- Required Context to Gather First — what to clarify before answering
- Instructions — how to look up terms in the CSV and present definitions, including search commands
- Examples — sample lookups and responses
- Integration with Other Skills — handoffs to related skills
- Gotchas — pitfalls such as ambiguous acronyms and CSV quirks
- When NOT to Use This Skill — out-of-scope requests
- Tips for Effective Usage — getting better results
- File Structure — layout of the bundled files
- Common Term Categories — groups of terms in the dataset
- Additional Resources — further reading
- CLI Commands Reference — commands for querying the CSV
- Bundled files — README.md, references/terminology.csv (term data), references/acronym-reference.md (acronym lookup)

## When to use this skill

This skill should be used when:

1. **Direct Term Lookups**: User asks "What is [term]?", "Define [acronym]", "What does [abbreviation] mean?"
2. **Context During Demo Work**: User encounters unfamiliar product names, program names, or internal terminology while building demos
3. **Acronym Disambiguation**: User sees an acronym they don't recognize (e.g., "FDE", "xDO", "AELA")
4. **Cross-Referencing**: User needs to understand relationships between related terms
5. **Role Clarification**: User needs to understand internal role titles and responsibilities
6. **Product Navigation**: User needs to understand Salesforce product portfolio and naming

## Required Context to Gather First

Before looking up terminology:

1. **Exact Term**: Get the precise spelling/capitalization (many acronyms are case-sensitive)
2. **Context**: Where did they encounter the term? (documentation, conversation, code)
3. **Domain**: Is it related to products, roles, programs, or technical concepts?

## Instructions

### Quick Lookup: Top 50 Critical Terms

These terms are embedded for instant access without CSV lookup:

#### Demo & Tooling Terms

- **BRIX**: The fundamental unit of modular xDO components. A Brix is a container containing metadata, record data, references to other Brix & packages, suite of tests, and automation to auto-adapt deployments and self-heal. Stored on GitHub using adapted CumulusCI project format. Created by Q-Branch for reusable demo solutions.
- **QBrix** (Q Brix): Legacy name for Brix, still commonly used. Pre-built demo component library for Salesforce Industries solutions containing metadata, data, and configuration for specific industry use cases.
- **xDO** (Experience Design and Orchestration): OmniStudio base package containing core framework components. Required dependency for Industries Cloud solutions.
- **xDO Base**: See xDO (Experience Design and Orchestration)

#### Roles & Teams

- **SE**: Solutions Engineer (also called Sales Engineer). Technical pre-sales role responsible for demos, POCs, and technical discovery.
- **FDE**: Forward Deployed Engineer. Engineering role focused on customer-facing implementations and technical enablement.
- **AE**: Account Executive. Sales role responsible for taking opportunity pipeline to closed state.
- **PS**: Professional Services. Team that delivers implementations and consulting after the sale.
- **CSM**: Customer Success Manager. Post-sale role focused on customer adoption and renewal.
- **TAM**: Technical Account Manager. Premium support role providing architectural guidance to strategic customers.
- **SA**: Solutions Architect (or Solution Architect). Technical role designing enterprise solutions.
- **Q-Branch**: Internal Salesforce team responsible for creating demos and enabling the field. Named after James Bond's tech department.

#### Core Products & Platforms

- **Agentforce**: Salesforce's autonomous AI agent platform that powers conversational experiences and automated workflows. Formerly Einstein GPT/Einstein Copilot.
- **A1E**: Agentforce 1 Edition. Licensing tier for Agentforce.
- **AELA**: Agentic Enterprise License Agreement. Pricing model giving customers unlimited use of consumption products (Agentforce, Data Cloud) for a fixed fee.
- **Data Cloud**: Salesforce's real-time customer data platform (CDP). Formerly called Salesforce Genie. Unifies data across Customer 360.
- **Customer 360**: Umbrella term for Salesforce's connected suite of products providing a unified customer view.
- **Einstein**: Salesforce's brand for artificial intelligence products, including predictive and generative AI.
- **Einstein Platform**: Latest generation of Salesforce Platform (formerly Einstein 1 Platform). Built on metadata framework.
- **Einstein Copilot**: Conversational AI assistant built into Salesforce interface.
- **OmniStudio**: Digital engagement layer developed by Vlocity. Unifies Salesforce and external systems. Includes OmniScripts, FlexCards, Integration Procedures, DataRaptors.
- **Vlocity**: Company acquired by Salesforce (2020) that built industry cloud solutions and OmniStudio.
- **Industries Cloud**: Suite of industry-specific clouds (Healthcare, Financial Services, Communications, etc.).
- **Common Core**: Shared platform components for Industries Cloud solutions. Includes OmniStudio.

#### Other Key Products

- **Tableau**: Business intelligence and data visualization platform acquired by Salesforce (2019).
- **Slack**: Team collaboration platform acquired by Salesforce (2021).
- **MuleSoft**: Integration platform (APIs, connectors) acquired by Salesforce (2018).
- **Heroku**: Cloud platform for building and deploying apps. Acquired by Salesforce (2010).
- **FSL**: Field Service Lightning. Product for managing mobile workforce and field service operations.
- **CPQ**: Configure, Price, Quote. Product for complex pricing, quoting, and contract management.
- **Revenue Cloud**: Suite including CPQ, Billing, and revenue management capabilities.

#### Programs & Culture

- **1-1-1**: Salesforce's philanthropic model: 1% of equity, 1% of product, 1% of employee time donated to charity.
- **V2MOM**: Vision, Values, Methods, Obstacles, Measures. Salesforce's strategic planning framework used company-wide.
- **Ohana**: Hawaiian word meaning "family." Salesforce's cultural philosophy emphasizing community and inclusion.
- **Trailhead**: Salesforce's free online learning platform with guided tutorials and certifications.
- **Trailblazer**: Member of the Salesforce community (customer, partner, employee).
- **Dreamforce**: Salesforce's annual conference (largest software conference in the world).

#### Technical Terms

- **1GP**: First Generation Managed Packages. Legacy packaging model for ISV solutions.
- **2GP**: Second Generation Managed Packages. Modern packaging with unlocked packages and namespaces.
- **Namespace**: Unique prefix for managed package components (e.g., `vlocity_cmt`, `omnistudio`).
- **Metadata**: Salesforce's configuration-as-code. Everything from fields to workflows stored as XML.
- **Apex**: Salesforce's proprietary Java-like programming language for backend logic.
- **LWC**: Lightning Web Components. Modern JavaScript framework for building Salesforce UI.
- **SOQL**: Salesforce Object Query Language. SQL-like syntax for querying Salesforce data.
- **SFDX**: Salesforce Developer Experience. CLI and tooling for modern development workflows.
- **Scratch Org**: Temporary, configurable Salesforce environment for development and testing.
- **Dev Hub**: Org that manages scratch org creation and source tracking.

### Salesforce Acronym Reference

For acronym lookups, especially from transcripts, Slack messages, Gemini notes, or SE comments, check the cached acronym reference before guessing and before falling back to broader CSV search:

```bash
rg -n "^[-|].*\\b(ACRONYM|RELATED_TERM)\\b" references/acronym-reference.md
```

Use this reference for common sales, org structure, GTM segment, finance, deal process, product, platform, operations, shorthand, and geography acronyms. It also captures high-conflict disambiguation traps such as `PE`, `SAM`, `CES`, `MM`, `AP`, `CST`, `CTA`, `CSG`, `PO`, and `RCA`.

Source and cache metadata are stored at the top of `references/acronym-reference.md`.

### Full Terminology Database

The complete glossary is stored in: `references/terminology.csv`

**Database Stats**:

- **Total Terms**: 10,455+
- **Format**: CSV with columns: `Name, Full Name, Short Description`
- **Snapshot date**: 2026-05-20 (file date; refreshed roughly annually)
- **Update Frequency**: Approximately annual
- **Coverage**: Products, roles, programs, acronyms, technical terms, cultural terms, historical context

### Looking Up Terms from CSV

#### Method 1: Exact Match Lookup

Use `Grep` for exact term matches:

```bash
# Look up a specific term (case-insensitive)
rg -m 20 -i "^FDE," references/terminology.csv
```

Example result:

```
FDE,,Forward Deployed Engineer
```

#### Method 2: Partial Match Search

For fuzzy or partial matching:

```bash
# Find all terms containing "agentforce"
rg -m 20 -i "agentforce" references/terminology.csv

# Find terms starting with "Einstein"
rg -m 20 -i "^Einstein" references/terminology.csv
```

#### Method 3: Multi-Word Term Handling

Some terms contain commas or special characters. Use quotes for exact matching:

```bash
# Terms with commas in the name
rg -m 20 "\"1a, 1b, 2a, 2b" references/terminology.csv
```

#### Method 4: Bulk Lookup

To find multiple related terms:

```bash
# Get all Data Cloud related terms
rg -m 20 -i "(Data Cloud|Genie|CDP)" references/terminology.csv

# Get all role acronyms
rg -m 20 -i "^(SE|AE|CSM|TAM|SA|FDE)," references/terminology.csv
```

### CSV Format Details

**Column Structure**:

```
Name, Full Name, Short Description
```

**Examples**:

```csv
FDE,,Forward Deployed Engineer
Data Cloud,Salesforce Data Cloud,"FKA Salesforce Genie, this product brings..."
1-1-1,,"The Salesforce philanthropic model, in which 1% of sales..."
```

**Notes**:

- Many entries have empty `Full Name` column (just name and description)
- Descriptions may contain links to internal documentation (Quip, Confluence, etc.)
- Some terms reference other terms: "See: [related term]"
- Historical context often included (e.g., "Formerly known as...")

## Examples

### Example 1: Direct Acronym Lookup

**User**: "What is FDE?"

**Your Response**:

1. Check Top 50 list above: ✓ Found - "Forward Deployed Engineer"
2. Return definition with context: "FDE stands for Forward Deployed Engineer. This is an engineering role focused on customer-facing implementations and technical enablement."

### Example 2: Unfamiliar Product Term

**User**: "I keep seeing 'xDO Base' mentioned in this Industries demo. What is that?"

**Your Response**:

1. Check Top 50: ✓ Found
2. Provide context: "xDO (Experience Design and Orchestration) is the OmniStudio base package containing core framework components. It's a required dependency for Industries Cloud solutions. If you're working with Industries demos, xDO Base provides the foundational components like OmniScripts, FlexCards, and Integration Procedures."

### Example 3: Term Not in Top 50

**User**: "What does AELA mean?"

**Your Response**:

1. Check Top 50: ✓ Found - "Agentic Enterprise License Agreement"
2. If not found in Top 50, use Grep:
   ```bash
   rg -m 20 -i "^AELA," references/terminology.csv
   ```
3. Return result: "AELA stands for Agentic Enterprise License Agreement. It's a pricing model that gives customers unlimited use of consumption-based products such as Agentforce and Data 360/Data Cloud for a fixed fee over two or three years."

### Example 4: Related Terms Discovery

**User**: "Tell me about Einstein products"

**Your Response**:

1. Use bulk search:
   ```bash
   rg -m 20 -i "^Einstein" references/terminology.csv | head -20
   ```
2. Synthesize results showing Einstein Platform, Einstein Copilot, Einstein Vision, Einstein Voice, etc.
3. Cross-reference with Top 50 definitions

### Example 5: Historical/Renamed Products

**User**: "Someone mentioned Genie in this doc. Is that still a thing?"

**Your Response**:

1. Search CSV:
   ```bash
   rg -m 20 -i "genie" references/terminology.csv
   ```
2. Find: "Data Cloud... Formerly called Salesforce Genie"
3. Clarify: "Salesforce Genie was rebranded as Data Cloud. It's Salesforce's real-time customer data platform that unifies data across Customer 360."

## Integration with Other Skills

This terminology skill supports:

- **demo-build-advisor**: Provides context for internal terms during demo planning
- **brix-advisor**: Defines QBrix, BRIX, xDO Base, and component terminology

- **tooling-advisor**: Explains tool names and internal project references

## Gotchas

- Acronyms can have multiple meanings; use the user's domain or surrounding sentence to disambiguate.
- Do not answer public API syntax questions from the terminology CSV; use the relevant product or coding skill instead.
- If a term is not found, say so and suggest the closest known terms rather than inventing a definition.

## When NOT to Use This Skill

Do not trigger this skill for:

1. **Code Syntax**: "What is `async/await`?" → Use language documentation
2. **Public APIs**: "What does the REST API endpoint do?" → Use the official Salesforce documentation
3. **Standard Tech Terms**: "What is REST?" → General knowledge, not Salesforce-specific
4. **Customer-Facing Terms**: Use only for internal Salesforce terminology
5. **Troubleshooting**: "Why is this error happening?" → Use a debugging workflow

## Tips for Effective Usage

### Disambiguating Acronyms

Many acronyms have multiple meanings. Provide context:

- **AE**: Account Executive (sales role) OR Architecture & Engineering (technical org)
- **PS**: Professional Services (delivery team) OR Private Security (security context)
- **SA**: Solutions Architect OR Solution Architect OR Security Architect

When multiple meanings exist, ask user for context or provide all definitions.

### Handling Missing Terms

If a term is not found in the Top 50, acronym reference, or CSV:

1. **Check spelling**: Try variations (e.g., "DataCloud" vs "Data Cloud")
2. **Search partial**: Use `rg` with a partial match
3. **Check related terms**: Look for broader category
4. **Acknowledge gap**: "I don't have a definition for [term] in the terminology database. Could you provide context on where you saw this?"

### Updating Terminology

If users report:

- Missing critical terms
- Outdated definitions
- Incorrect information

Note: Terminology CSV is updated approximately annually. Report gaps to the Q-Branch team or documentation maintainers.

## File Structure

```
skills/sf-terminology/
├── SKILL.md                     # This file
├── README.md                    # User-facing quick start
└── references/
    ├── acronym-reference.md     # Cached Salesforce acronym reference and disambiguation traps
    └── terminology.csv          # Full 10,455+ term database
```

## Common Term Categories

While the CSV is a flat list, terms generally fall into these categories:

- **Products**: Agentforce, Data Cloud, Einstein, Industries Clouds, OmniStudio
- **Roles**: SE, AE, FDE, PS, CSM, TAM, SA
- **Programs**: V2MOM, 1-1-1, Ohana, Trailhead
- **Technical**: Metadata, Apex, LWC, SOQL, Namespaces, Packages
- **Tools**: QBrix, BRIX, xDO, Heroku, MuleSoft
- **Cultural**: Trailblazer, Dreamforce, Ohana
- **Licensing**: AELA, A1E, Editions
- **Historical**: Former product names, acquired companies, legacy terms
- **Internal**: Datacenter codes, program names, internal tools

## Additional Resources

- **Quip Documentation**: Terms often reference Quip docs with additional context
- **Confluence**: Technical terms may link to Confluence pages
- **Help.Salesforce.com**: Public product documentation for customer-facing terms

## CLI Commands Reference

`terminology.csv` is 1.1 MB. Never read it whole and never pipe it through `cat`, `cut` or `sort`. Search it with a match cap:

```bash
# Exact term (case-insensitive)
rg -m 5 -i "^TERM," references/terminology.csv

# Contains / multiple terms
rg -m 20 -i "keyword" references/terminology.csv
rg -m 20 -i "(term1|term2|term3)" references/terminology.csv

# Count matches
rg -c -i "keyword" references/terminology.csv
```

Quoted fields contain commas, so do not split rows with `awk -F','` or `cut -d','`.

For version history, see [`README.md`](README.md#version-history).
