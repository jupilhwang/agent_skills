# metadata-generator

Plan a Salesforce demo data model from a natural-language brief. Generates custom objects, fields, tabs, and relationships, plus deployable sfdx metadata and a review document.

## Quick Start

Describe the demo and the skill picks it up automatically:

> "Build me a data model for a bank tracking loan applications against households."

Or invoke explicitly:

```
/metadata-generator
```

## What This Skill Does

- Inventories what's already in the target org and reuses where semantically equivalent
- Plans custom objects, custom fields (with types, picklist values, relationships), and custom tabs from a natural-language demo brief
- Anchors every net-new custom object to Account or Contact so it's reachable from the demo's main customer record
- Auto-emits Roll-Up Summary fields when a Master-Detail relationship implies aggregation
- Auto-emits narrow formula fields when the brief implies derivation (Days to Close, Full Name, etc.)
- Prefixes net-new API names with `AI_` (configurable per session)
- Emits `External_ID__c` on every net-new custom object (standard infrastructure)
- Generates System Admin access for every net-new artifact, using BRIX `qx utils access-checker` when available or a manual `profiles/Admin.profile-meta.xml` fragment otherwise
- Mirrors the project's API version from `sfdx-project.json`
- Writes a `review.md` summarising the proposed model and an ERD (`erd.mmd`)
- Delegates XML emission to forcedotcom/afv-library skills (`generating-custom-object`, `generating-custom-field`, `generating-custom-tab`)

## Prerequisites

- **Salesforce CLI v2** (`sf`) — for inventory and deploy
- **forcedotcom/afv-library** installed: `npx skills add forcedotcom/afv-library`
- **`sfdx-project.json`** with `sourceApiVersion` in the project root
- A schema source (live org alias, sfdx folder, or "this is a brand-new org")
- Optional for BRIX projects: **qx CLI** (`qx utils access-checker`) to auto-generate Admin profile access in `unpackaged/post`

## What This Skill Does Not Do

- Doesn't generate flows, triggers, Apex, LWC, validation rules, layouts, list views, reports, or dashboards — surfaces those as follow-up prompts when relevant
- Doesn't deploy, commit, or push automatically
- Doesn't modify standard objects beyond adding custom fields
- Doesn't modify existing custom metadata — only additive

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.1.7 | 2026-10-14 | Noted the qx sandbox requirement in compatibility. The afv-library check now asks whether the `generating-custom-field` skill is available in the current agent instead of probing `~/.claude/skills/`, which is wrong outside Claude Code. |
| 1.1.6   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.1.5   | 2026-06-30 | Added per-object ceiling Gotchas — custom fields per object (800 UE), relationship fields (30), Roll-Up Summaries (25), fields-to-track-history (50), spanning relationships (15), filtered lookups (15), and external IDs (5–800, edition-dependent). Tells the agent to inventory existing counts before generating additive metadata so the plan stays under the cap. Values sourced from `Limits.txt` fallback where the current Salesforce developer cheatsheet is silent on declarative platform-builder limits. |
| 1.1.4   | 2026-06-05 | Added cross-tool guidance that `qx utils access-checker` (and `command -v qx`) must run outside the agent command sandbox (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). Sandboxed QX keyring/log/network errors are sandbox symptoms — do not fall back to manual Admin profile XML on a false access-checker failure. Requested by user. |
| 1.1.3   | 2026-05-27 | Tightened install-facing description with explicit reverse routing to `picklist-generator` (for retroactive picklist value updates) and `help-text-writer` (for retroactive help text/description updates), making the boundary between generators bidirectional and reducing routing ambiguity at activation. Pure description edit. |
| 1.1.2   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` before and after metadata generation. |
| 1.1.1   | 2026-05-20 | Added workflow-level approval, specialist-agent splitting, and handoff checkpoint guidance for metadata builds. |
| 1.1.0   | 2026-05-18 | Added BRIX-aware permission generation: when `cumulusci.yml` is present and qx is installed, run `qx utils access-checker` after metadata generation so Admin profile XML is generated in `unpackaged/post`; otherwise continue to emit the manual Admin profile fragment. |
| 1.0.1   | 2026-05-14 | Shortened install-facing and registry descriptions for Cursor/Claude compatibility; aligned headings with CLAUDE.md skill structure. |
| 1.0.0   | 2026-05-07 | Initial release. Plans Salesforce demo data models from natural-language briefs and emits deployable metadata. Inventories existing schema and reuses semantically equivalent objects/fields rather than duplicating. Anchors every net-new custom object to Account or Contact unless explicitly admin-only. Auto-emits Roll-Up Summary fields when a Master-Detail relationship implies aggregation (sum, count, min, max). Auto-emits narrow formula fields when the brief implies derivation (Days to Close, Full Name, Is High Risk). Prefixes net-new API names with `AI_` (configurable per session). Emits `External_ID__c` (Text 255, unique) on every net-new custom object as standard infrastructure. Emits `profiles/Admin.profile-meta.xml` fragment granting full CRUD + viewAll/modifyAll, read+edit FLS, and `DefaultOn` tab visibility on every net-new artifact. Mirrors API version from `sfdx-project.json` `sourceApiVersion`; never hardcodes. Vertical calibration for 10 industry verticals (banking, wealth, health provider/payer, retail, manufacturing, telco, insurance, public sector, nonprofit). Field-name-driven type inference (`*_Amount` → Currency, `Total_*` → Roll-Up Summary candidate, etc.). Generates ERD in Mermaid format and a structured `review.md` for SE review before deploy. Delegates XML emission to forcedotcom/afv-library skills (`generating-custom-object`, `generating-custom-field`, `generating-custom-tab`). |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
