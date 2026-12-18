# help-text-writer

Fill in the help text (the ⓘ tooltip) and descriptions on Salesforce custom fields and objects so demo orgs look polished and self-document.

## Quick Start

> "Fill in help text on the Loan_Application__c fields."

Or invoke explicitly:

```
/help-text-writer
```

## What This Skill Does

- Reads metadata from a live org or sfdx folder
- Generates concise help text (≤255 chars, end-user-facing) for every custom field missing one
- Generates admin-facing descriptions for every custom field and object missing one
- Preserves existing non-empty entries by default (opt-in to overwrite with diffs)
- Flags fields with ambiguous purpose (`Flag_1__c`, generic `Status__c`) for SE review
- Produces minimal-diff metadata patches — only objects/fields that changed
- Mirrors the project's API version from `sfdx-project.json`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **`sfdx-project.json`** with `sourceApiVersion`
- A schema source (live org alias or sfdx folder)

## What This Skill Does Not Do

- Doesn't change field types, picklist values, or any metadata beyond `inlineHelpText` and `description`
- Doesn't create profile or permission-set XML — help text changes reuse existing field access
- Doesn't write help text for standard Salesforce fields
- Doesn't overwrite existing non-empty entries unless explicitly asked
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.6   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.5   | 2026-06-24 | Added explicit ## Examples section heading to surface inline example content.                       |
| 1.0.4   | 2026-05-27 | Tightened install-facing description: explicit reverse routing to `generate-help-content` for customer-facing help articles, setup guides, how-to guides, and troubleshooting (this skill is field/object metadata only). Mirrors the routing line already present in `generate-help-content`. Pure description edit. |
| 1.0.3   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for help-text and description updates. |
| 1.0.2   | 2026-05-20 | Added workflow-level approval, specialist-agent splitting, and handoff checkpoint guidance for help-text work. |
| 1.0.1   | 2026-05-18 | Clarified that help-text-only work does not emit permission metadata; new fields or objects must be created through `metadata-generator` so permissions are generated or BRIX `qx utils access-checker` runs. |
| 1.0.0   | 2026-05-07 | Initial release. Fills in help text and descriptions on Salesforce custom fields and objects. Reads schema from a live org alias, sfdx metadata folder, or pasted schema summary. Generates concise `<inlineHelpText>` (≤255 chars, end-user-facing) for every custom field missing one. Generates admin-facing `<description>` for every custom field and object missing one. Preserves existing non-empty entries by default; `overwrite: true` is opt-in and surfaces a diff in `review.md`. Flags ambiguous fields (`Flag_1__c`, generic `Status__c`) with ⚠ for SE review rather than inventing confident prose. Formula-field intent translation (describes what the field shows in plain English, not the formula syntax). Mirrors API version from `sfdx-project.json` `sourceApiVersion`. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
