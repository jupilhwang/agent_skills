# validation-rule-generator

Plan demo-narrative-driven validation rules on top of an existing Salesforce schema. Generates deployable `ValidationRule` metadata with clear error messages and sensible scoping.

## Quick Start

Describe the demo's data-integrity story and the skill picks it up automatically:

> "Add validation rules so loan amount must be positive and Closed Won opportunities require a close reason."

Or invoke explicitly:

```
/validation-rule-generator
```

## What This Skill Does

- Plans narrative-driven validation rules — rules that fire at specific demo moments, not on every save
- Inventories existing rules to avoid double-firing
- Scopes rules by record type, stage, or field condition so they don't block the happy path
- Writes demo-ready error messages (≤255 chars, action-explaining)
- Pins errors to the specific field via `<errorDisplayField>` when possible
- Caps rules per object (default 3) to prevent over-validation
- Mirrors the project's API version from `sfdx-project.json`
- Writes a `review.md` with a per-object plan and a happy-path safety checklist
- Delegates XML emission to forcedotcom/afv-library `generating-validation-rule`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **forcedotcom/afv-library** installed: `npx skills add forcedotcom/afv-library`
- **`sfdx-project.json`** with `sourceApiVersion`
- An existing schema (typically produced by `metadata-generator` first)

## What This Skill Does Not Do

- Doesn't create custom objects or fields — flag and refer to `metadata-generator`
- Doesn't create profile or permission-set XML — validation rules do not need permission artifacts
- Doesn't generate flows, triggers, Apex, or approval processes
- Doesn't enforce edit-blocking via `PRIORVALUE()` — that's permission-set work
- Doesn't deploy, commit, or push automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.6 | 2026-10-14 | The afv-library check now asks whether the `generating-validation-rule` skill is available in the current agent instead of probing `~/.claude/skills/`, which is wrong outside Claude Code. |
| 1.0.5   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.4   | 2026-06-24 | Added explicit ## Examples section heading to surface inline example content. |
| 1.0.3   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for validation-rule generation and handoff. |
| 1.0.2   | 2026-05-20 | Added workflow-level approval, specialist-agent splitting, and handoff checkpoint guidance for validation-rule work. |
| 1.0.1   | 2026-05-18 | Clarified that validation-rule-only work does not emit permission metadata; new fields, objects, record types, or layouts must be created by their owning skills so those skills generate access or run BRIX `qx utils access-checker`. |
| 1.0.0   | 2026-05-07 | Initial release. Plans demo-narrative-driven validation rules on top of an existing schema. Plans rules tied to specific demo moments (close-reason on closed-won, DSCR on commercial loans, authorisation before claim payment). Inventories existing `ValidationRule` metadata to avoid double-firing. Caps rules per object (default 3) so demos do not drown in validation. Scopes rules by record type, stage, or field condition to avoid blocking the happy path. Generates demo-ready error messages (≤255 chars, action-explaining, not just "invalid"). Pins errors to specific fields via `<errorDisplayField>` when the rule targets one field. `active_by_default` and `severity` (soft/hard) configuration knobs. Happy-path safety checklist printed post-generation so the SE tests valid records before the demo. Mirrors API version from `sfdx-project.json` `sourceApiVersion`. Delegates XML emission and formula correctness (`ISPICKVAL` vs `=`, `TEXT()`, `CASE()`, `DATEVALUE`, `ISCHANGED`) to forcedotcom/afv-library `generating-validation-rule`. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
