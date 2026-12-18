# brix-advisor

Analyzes installed BRIX/QBrix components in your org via the xDO_Base_QBrix_Register__mdt custom metadata type and provides BRIX recommendations.

## Quick Start

```
/brix-advisor
```

Then ask questions like:
- "What QBrix components are installed in my org?"
- "What BRIX can I use to add Einstein features?"
- "Do I have any Financial Services QBrix?"
- "Show me all installed BRIX versions"

## What This Skill Does

1. **Discovers Installed QBrix** - Queries xDO_Base_QBrix_Register__mdt for installed BRIX components
2. **Maps Requirements** - Matches your needs to available BRIX/QBrix from Demo Store
3. **Provides Recommendations** - Suggests which BRIX to deploy for your use case
4. **Analyzes Capabilities** - Shows what BRIX functionality is already available

## Example Use Cases

### "What QBrix is in my org?"
Query xDO_Base_QBrix_Register__mdt for complete inventory of installed BRIX components.

### "I need to add Einstein features"
Check Demo Store for Einstein QBrix, verify what's installed, provide deployment guidance.

### "What BRIX can help with customer portals?"
Recommend Experience Cloud QBrix, check installed components, show Demo Store options.

## Key Commands

```bash
# List installed QBrix
sf data query -q "SELECT MasterLabel, xDO_Version__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"

# Count installed QBrix
sf data query -q "SELECT COUNT(Id) FROM xDO_Base_QBrix_Register__mdt"

# Get QBrix details with repository URLs
sf data query -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

## Prerequisites

- Salesforce org access with QBrix framework installed
- `sf` CLI connected to your org
- VPN access to Demo Store (internal tool)

## Resources

- **Demo Store**: https://www.solutionswork.space/demos/store
  - Browse available BRIX/QBrix
  - Deploy components to your org
  - Access documentation and setup guides

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.4.10 | 2026-10-15 | Added `checkout_org` to the confirm-before-use list. |
| 1.4.9 | 2026-10-14 | CSV fallback uses capped, skill-relative `rg` searches; stated the 2026-05-26 snapshot date. |
| 1.4.8 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). |
| 1.4.7   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.4.6   | 2026-06-29 | Added release-as-trigger handoff: description now explicitly excludes release-named requests (Spring/Summer/Winter + year) and redirects to release-notes-to-brix; body "Delegate elsewhere" section updated with same rule |
| 1.4.5   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for approved BRIX install paths, org mutations, generated plans, and deployments. |
| 1.4.4   | 2026-05-20 | Added workflow-level approval, mutation checkpoints, and specialist-agent handoff guidance for BRIX recommendation and deployment flows. |
| 1.4.3   | 2026-05-18 | Routed new demo org and pool-org acquisition requests to `get-demo-org` so QX signup is the demo-org default. |
| 1.4.2   | 2026-05-15 | Verified the BRIX MCP has `searchRecipes`; updated advisor flow to use MCP search first, keep CSV as no-search-tool fallback only, and added Field Service acceptance examples. |
| 1.4.1   | 2026-05-14 | Shortened install-facing description to meet the Agent Skills 1024-character limit; namespaced metadata keys and compacted SKILL.md under 500 lines with workflow detail moved to references/. |
| 1.4.0   | 2026-05-07 | Prefer the `brix` MCP server when connected — Path A / Path B tooling-selection, MCP tool mapping, ordering / upgrade / beacon flows, natural-language decomposition for composite scenarios like "agents that can work with MuleSoft". CSV + SOQL retained as fallback. |
| 1.2.0   | 2026-03-30 | Removed package analysis — focus exclusively on BRIX/QBrix via `xDO_Base_QBrix_Register__mdt` custom metadata type. |
| 1.1.0   | 2026-03-30 | Added QBrix custom metadata query, Demo Store integration, and QBrix deployment guidance.            |
| 1.0.0   | 2026-03-30 | Initial skeleton structure.                                                                          |

Bumps follow semver (patch / minor / major). Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
