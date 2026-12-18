# list-view-generator

Plan persona-scoped list views on Salesforce objects so a demo opens with the right records in view.

## Quick Start

> "Create list views so the loan officer sees their open queue and the underwriter sees loans in review."

Or invoke explicitly:

```
/list-view-generator
```

## What This Skill Does

- Inventories existing list views to avoid duplicates
- Plans persona-scoped views (My Open X, My Team's X, In Stage Y)
- Plans record-type-aware views (Commercial Loans In Underwriting)
- Designs filters using Salesforce date literals (`THIS_WEEK`, `LAST_N_DAYS:30`) — never hardcoded dates
- Caps columns per view (default 6) for demo screen sizes
- Always sorts the view (no random ordering)
- Makes Admin visibility explicit for restricted views without assuming a `SystemAdministrator` role exists
- Mirrors the project's API version from `sfdx-project.json`
- Writes a `review.md` with a per-object plan and a coverage matrix
- Delegates XML emission to forcedotcom/afv-library `generating-list-view`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **forcedotcom/afv-library** installed: `npx skills add forcedotcom/afv-library`
- **`sfdx-project.json`** with `sourceApiVersion`
- An existing schema (typically produced by `metadata-generator` first)

## What This Skill Does Not Do

- Doesn't create custom objects, fields, tabs, record types, or layouts
- Doesn't create profile or permission-set XML — list views rely on existing object access plus `<sharedTo>` sharing
- Doesn't create reports or dashboards
- Doesn't modify existing list views — only additive
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.6 | 2026-10-14 | The afv-library check now asks whether the `generating-list-view` skill is available in the current agent instead of probing `~/.claude/skills/`, which is wrong outside Claude Code. |
| 1.0.5   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.4   | 2026-06-24 | Added explicit ## Examples section heading to surface inline example content.                       |
| 1.0.3   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for list-view generation. |
| 1.0.2   | 2026-05-20 | Added workflow-level approval, specialist-agent splitting, and handoff checkpoint guidance for list-view work. |
| 1.0.1   | 2026-05-18 | Clarified that list-view-only work does not emit permission metadata, and replaced the unsafe assumed `SystemAdministrator` role sharing pattern with confirmed targets or `<allInternalUsers/>` for broad demo sharing. |
| 1.0.0   | 2026-05-07 | Initial release. Plans persona-scoped list views on Salesforce objects so a demo opens with the right records in view. Plans persona-scoped views (My Open X), record-type-aware views (Commercial Loans In Underwriting), and stage-filtered views (In Underwriting, Funded This Month). Designs filters using Salesforce date literals (`THIS_WEEK`, `LAST_N_DAYS:30`, `THIS_QUARTER`) — never hardcoded dates. Caps columns per view (default 6) so views render cleanly at demo screen sizes. Always emits a sort field and direction — unsorted views look noisy. Always includes System Admin in `<sharedTo>` blocks so views appear in Admin's view picker without manual setup. Inventories existing list views to avoid clutter (My Loans vs MyOpenLoans). Mirrors API version from `sfdx-project.json` `sourceApiVersion`. Delegates XML emission to forcedotcom/afv-library `generating-list-view`. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
