# quick-action-generator

Build quick actions that give the demo one-click polish — create child records, update status fields, log activities, launch flows, or surface custom forms from the record page action bar.

## Quick Start

> "Add an Approve action to the Loan Application record page."
> "Create a quick action to log site visits on Account."
> "Add actions to the action bar for the underwriter persona."

Or invoke explicitly:

```
/quick-action-generator
```

## What This Skill Does

- Inventories existing quick actions per object to avoid duplicates
- Plans object-specific and global quick actions (Create, Update, LogACall, Flow, SendEmail, LWC)
- Plans action layouts (field selection, ordering, uiBehavior)
- Plans predefined field values for one-click demo polish
- Updates page layout `<platformActionList>` so actions appear on the record page action bar
- Plans action bar ordering (custom actions first, standard buttons retained)
- Writes `action-review.md` outside `force-app/` for SE review before deploy
- Mirrors API version from `sfdx-project.json`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **`sfdx-project.json`** with `sourceApiVersion`
- An existing schema (typically produced by `metadata-generator`)
- Page layouts (from `layout-generator`) if action bar placement is needed

## What This Skill Does Not Do

- Doesn't create custom objects or fields — refers to `metadata-generator`
- Doesn't create FlexiPages or Lightning Record Pages — refers to `flexipage-generator`
- Doesn't create Lightning Apps or action overrides — refers to `lightning-app-generator`
- Doesn't create classic page layouts or record types — refers to `layout-generator`
- Doesn't generate flows, Apex, LWC, validation rules, or permission sets
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.2 | 2026-10-14 | Moved the per-type XML examples and deployment errors into `references/quick-action-types.md`, bringing SKILL.md under the 500-line limit. |
| 1.0.1   | 2026-08-27 | Added canonical project-local solution-context tracking before quick-action, layout, and review artifact writes. |
| 1.0.0   | 2026-05-16 | Initial release. Plans quick actions (Create, Update, LogACall, Flow, SendEmail, LWC). Action layout design with field selection and predefined values. Page layout `<platformActionList>` updates for action bar placement. Vertical calibration for action suggestions per industry. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
