# picklist-generator

Generate vertical-appropriate picklist values for custom picklist or multi-select fields. Turns empty or placeholder picklists into demo-ready value sets.

## Quick Start

> "Generate picklist values for Risk_Rating__c on a banking demo."

Or invoke explicitly:

```
/picklist-generator
```

## What This Skill Does

- Generates 4–6 values per picklist (6–12 for multi-select), tuned to the industry vertical
- Picks one ordering strategy (ordinal, lifecycle, frequency, alphabetical) and explains why in the review doc
- Sets exactly one default value (or none if no default is appropriate)
- Uses real industry terminology — banking risk uses Low/Moderate/Substantial/High, not Red/Yellow/Green
- Preserves existing values in extend mode (opt-in to replace with diffs)
- Generates safe API names (≤40 chars, no year-stamped or campaign-specific values)
- Emits a `values.csv` for Quip/Slides paste
- Mirrors the project's API version from `sfdx-project.json`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **`sfdx-project.json`** with `sourceApiVersion`
- A target field (live org alias + object + field name, or path to a `.field-meta.xml` file)

## What This Skill Does Not Do

- Doesn't build dependent (controlling/dependent) picklist relationships — flags and refers out
- Doesn't create profile or permission-set XML — picklist value changes reuse existing field access
- Doesn't modify GlobalValueSets without explicit confirmation
- Doesn't populate picklists on standard fields that drive built-in Salesforce behaviour (e.g. Opportunity.StageName)
- Doesn't assign per-record-type picklist values — flags as follow-up
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.6   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.5   | 2026-06-30 | Added per-picklist value ceiling Gotchas — single picklist (2,000), multi-select picklist (500), controlling picklist (500). Tells the agent to inventory existing value counts before generating additive values and to flag controller candidates that exceed the 500 cap. Values sourced from `Limits.txt` fallback where the current Salesforce developer cheatsheet is silent on declarative platform-builder limits. |
| 1.0.4   | 2026-05-27 | Tightened install-facing description: explicitly scoped to "already-existing" picklist fields, and added explicit reverse routing to `metadata-generator` for new picklist fields created from a demo brief. Reduces routing ambiguity at activation. Pure description edit. |
| 1.0.3   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for picklist updates. |
| 1.0.2   | 2026-05-20 | Added workflow-level approval, specialist-agent splitting, and handoff checkpoint guidance for picklist work. |
| 1.0.1   | 2026-05-18 | Clarified that picklist-value-only work does not emit permission metadata; new picklist fields must be created through `metadata-generator` so field permissions are generated or BRIX `qx utils access-checker` runs. |
| 1.0.0   | 2026-05-07 | Initial release. Generates vertical-appropriate picklist values for custom picklist or multi-select fields. 4–6 values per picklist (6–12 for multi-select), tuned to industry vertical. Picks one ordering strategy (ordinal, lifecycle, frequency, alphabetical) and explains the choice in `review.md`. Sets exactly one default value (or none if no default is appropriate). Uses real industry terminology — banking risk uses Low/Moderate/Substantial/High, not Red/Yellow/Green. Preserves existing values in extend mode by default; `replace: true` is opt-in and surfaces a diff. Refuses to touch GlobalValueSets without explicit confirmation (they're shared across fields and orgs). Refuses to populate picklists on standard fields driving built-in Salesforce behaviour (Opportunity.StageName, Case.Status). Generates safe, stable API names (≤40 chars, no year-stamped or campaign-specific values). Multi-select handling with `<visibleLines>` defaulting to 4. Vertical calibration for 8 industries (banking, wealth, health provider, retail, manufacturing, telco, public sector). Emits `values.csv` for Quip/Slides paste and translation-tracking workflows. Mirrors API version from `sfdx-project.json` `sourceApiVersion`. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
