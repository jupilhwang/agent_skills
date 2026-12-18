# tooling-advisor

Guidance on what tools to use for demo building and how to use them effectively.

## Quick Start

```
/tooling-advisor
```

Then ask questions like:
- "What tool should I use to import demo data?"
- "How do I access the Demo Wizard?"
- "How do I reset my demo with CLI?"
- "Show me VS Code shortcuts for Salesforce"
- "What's the best tool for recording demos?"

## What This Skill Does

1. **Tool Selection** - Recommend the right tool for each task
2. **CLI Guidance** - Salesforce CLI commands and patterns
3. **Workflow Examples** - Common demo tooling workflows
4. **Best Practices** - How to use tools effectively
5. **Comparison** - When to use which tool

## Tool Categories

### Demo Wizard (NEW)
In-org Lightning tab for guided demo setup, data management, and configuration. No CLI required.

### Data Editor (NEW - within Demo Wizard)
Edit existing data and generate additional records directly in your org. Located at Demo Wizard → Customization → Data → Data Editor.

### Salesforce CLI
Core tool for automation, data operations, org management.

### VS Code + Extensions
Development environment with Salesforce integration.

### NextGen Data Tool (Recommended for Import/Export)
Modern, web-based data tool for importing and exporting demo data. Better than Data Loader for demo scenarios.

### Data Loader (Legacy)
Bulk data operations for production (50,000+ records).

### Workbench
Web-based REST API and SOQL testing.

### Browser Extensions
Quick metadata inspection (Salesforce Inspector).

### Demo Recording
Loom, OBS, Zoom for capturing demos.

## Common Tasks

| Task | Recommended Tool | Why |
|------|-----------------|-----|
| Guided demo setup | Demo Wizard | No CLI, visual workflows |
| Import data from files | NextGen Data Tool | Demo-optimized, auto relationships |
| Export data | NextGen Data Tool | Preserves relationships |
| Edit existing data | Data Editor (Demo Wizard) | In-org, no files needed |
| Generate more records | Data Editor (Demo Wizard) | Clone and modify existing data |
| Import < 200 records (scripted) | CLI | Fast, scriptable |
| Import 50K+ records (production) | Data Loader | Bulk API, very large scale |
| Reset demo data | Demo Wizard | Guided, no code |
| Configure demo org | Demo Wizard | Step-by-step wizards |
| Quick deploy | VS Code | Visual, fast |
| Bulk deploy | CLI | Scriptable, CI/CD |
| Debug Apex | Developer Console | Debug logs |
| Record demo | Loom/OBS | Easy to share |

## Essential CLI Commands

```bash
sf org list                    # List orgs
sf org create scratch          # Create scratch org
sf data import tree            # Import demo data
sf project deploy start        # Deploy metadata
sf apex run                    # Execute Apex
```

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.8.6 | 2026-10-14 | Removed an invalid `Organization` record create, added `--target-org`, replaced a real-looking org host with a placeholder, updated the CLI reference link and dropped a stale sync note. Removed an invalid `Organization` record create, added `--target-org`, replaced a real-looking org host with a placeholder, updated the CLI reference link and dropped a stale sync note. |
| 1.8.5   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.8.4   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` when tool guidance leads to setup, generated files, mutations, deployments, commits, or pushes. |
| 1.8.3   | 2026-05-20 | Added workflow-level approval gates and specialist handoff guidance for tool selection and build execution. |
| 1.8.2   | 2026-05-18 | Routed fresh demo org guidance to `get-demo-org`; clarified QX signup as the default demo-org acquisition path. |
| 1.8.1   | 2026-05-14 | Shortened install-facing description to meet the Agent Skills 1024-character limit while preserving tool-selection and approved-AI trigger coverage; aligned headings with CLAUDE.md skill structure. |
| 1.8.0   | 2026-05-12 | Structural refactor for token-budget — SKILL.md cut from ~6,500 words to ~2,000 words (well below the 5K-token soft ceiling). Body is now a compact tool catalogue index with one-liner per tool, progressive-disclosure routing rules, and pointers to per-category reference files in `references/`. Created 9 category references (`01-core-platform-development.md` through `09-approved-ai-tools.md`) plus 6 cross-cutting references (`tool-selection-guide.md`, `tool-comparison.md`, `common-workflows.md`, `cli-best-practices.md`, `troubleshooting.md`, `quick-reference.md`). Added new section 9: Solutions Center of Excellence-approved AI tools — catalogues 14 vetted tools (Agentforce, Agentforce Vibes, Claude Code, Cursor, Heroku Vibes, Saleo, Consensus, Google Gemini, Nano Banana, NotebookLM, Slackbot — plus ElevenLabs, Synthesia, Windsurf which require manager approval). Manager-approval gate is surfaced explicitly. Customer-data classification (OK / Anonymised) is recorded per AI tool. AI Seller Hub URL (qlabs-org.my.site.com/aisellerhub) called out as the live source of truth. |
| 1.7.1   | 2026-05-12 | Replaced PowerPoint/Keynote presentation entry with Google Slides (default for SE-built decks) + Keynote (macOS-native alternative); explicit note that PowerPoint is not the SE default and should only be used when a customer specifically requires it. Reinforced Salesforce CLI as the default tool for connecting to any Salesforce org type — other skills, agents, and BRIX tooling in the repo all assume sf CLI is available and authenticated. |
| 1.7.0   | 2026-05-12 | Major restructure of the tool catalogue around a Use when / Do not use when decision framework — applied to all 24 tools including the auxiliary Recording / Presentation / Org Management entries (Loom, Zoom, OBS, QuickTime, SnagIt, Google Slides/Keynote, Miro/Mural, Lucidchart, Figma, Scratch Orgs, Sandboxes, Trailhead Playgrounds, Developer Edition). Added Code Builder / Agentforce Vibes IDE, GitHub, DevOps Center, Salesforce Data Loader (promoted to first-class), Data Import Wizard, DBeaver, Salesforce Inspector Reloaded, MuleSoft Anypoint Studio, SoapUI, Postman, Tableau Desktop, Tableau Prep, Informatica IICS, sf CLI plugins. Re-categorised existing entries into 8 sections: Core Platform Development, Source Control + DevOps, Data + Admin Utilities, Querying + Inspection, Integration Tooling, Analytics Tooling, Demo-Internal Utilities, Recording / Presentation / Org Management. Rewrote the Tool Selection Guide as task-based decision tables (Import Demo Data, Test API, Develop Without Local Install, Source Control Demo Metadata, Build Integration Demo, Build Analytics Demo, etc.). Expanded Tool Comparison from 2 tables to 4 (Data Operations full matrix, Querying, Metadata Deploy, API Testing). Re-aimed the description at internal Salesforce SEs developing customer-facing demos. Updated frontmatter to spec-compliant style with namespaced metadata keys and a compatibility block. |
| 1.6.0   | 2026-03-30 | Added QX CLI (BRIX CLI) for complex solution building and advanced automation beyond standard sf CLI. |
| 1.5.0   | 2026-03-30 | Removed Data Loader references; emphasised NextGen Data Tool handles huge datasets without issue; added SoqlXplorer (SoqlX) for interactive SOQL queries and data exploration. |
| 1.4.0   | 2026-03-30 | Added Data Editor (within Demo Wizard) for manipulating existing data and generating additional records; clarified NextGen Data Tool as recommended for import/export operations. |
| 1.3.0   | 2026-03-30 | Added Demo Wizard for in-org guided demo setup, configuration, and data management.                |
| 1.2.0   | 2026-03-30 | Added NextGen Data Tool as recommended alternative to Data Loader for demo data operations.        |
| 1.1.0   | 2026-03-30 | Added Demo Store (BRIX/QBrix portal) for installing and managing demo components.                  |
| 1.0.0   | 2026-03-30 | Initial release with tool recommendations and CLI guidance.                                         |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
