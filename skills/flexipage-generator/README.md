# flexipage-generator

Build Lightning Record Pages and App Pages that put the right components, tabs, related lists, and highlights in front of the right persona — the visual layer on top of the classic layouts and record types produced by `layout-generator`.

## Quick Start

> "Add related lists to the loan application record page."
> "Build a Lightning record page for loan officers vs underwriters."
> "Create a demo home App Page with a pinned list view."

Or invoke explicitly:

```
/flexipage-generator
```

## What This Skill Does

- Inventories existing FlexiPages to avoid duplicating or silently replacing activated pages
- Plans Lightning Record Pages per persona or record type variant
- Plans App Pages (home/welcome landing pages) for the demo
- Delegates XML emission to `generating-flexipage` (forcedotcom/afv-library) via CLI bootstrap (`sf template generate flexipage`)
- Uses `flexipage:relatedList` (not `<relatedLists>` in Layout XML) for related list placement in Lightning
- Surfaces Setup UI activation steps for org-default, app-scoped, and profile-scoped page assignment (no CLI command exists for FlexiPage activation)
- Writes `flexipage-review.md` and `activation-matrix.md` outside `force-app/` for SE review before deploy
- Mirrors API version from `sfdx-project.json`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **`sfdx-project.json`** with `sourceApiVersion`
- An existing schema (typically produced by `metadata-generator`)
- Record types and compact layouts (typically produced by `layout-generator`) — the FlexiPage highlights panel reads from the active compact layout

## What This Skill Does Not Do

- Doesn't create custom objects or fields — refers to `metadata-generator`
- Doesn't create classic page layouts, record types, or compact layouts — refers to `layout-generator`
- Doesn't create list views — refers to `list-view-generator`
- Doesn't generate validation rules, flows, triggers, Apex, LWC, or permission sets
- Doesn't auto-activate pages — surfaces Setup UI activation steps for the SE to follow (there is no CLI command for FlexiPage activation)
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.2 | 2026-10-14 | Declared the forcedotcom/afv-library dependency in compatibility. |
| 1.0.1   | 2026-08-27 | Added canonical project-local solution-context tracking before FlexiPage, activation-matrix, and review artifact writes. |
| 1.0.0   | 2026-05-25 | Initial release. Plans Lightning Record Pages and App Pages per persona or record type variant. Related lists placed via FlexiPage components (not Layout XML `<relatedLists>`). Supports visibility rules for component-level conditional display. Surfaces activation commands (org-default, app-scoped, profile-scoped). Writes `flexipage-review.md` and `activation-matrix.md` outside `force-app/`. Mirrors API version from `sfdx-project.json`. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
