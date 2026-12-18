# lightning-app-generator

Build a custom Lightning App — the branded navigation shell that groups tabs, configures branding, sets the utility bar, wires action overrides to FlexiPages, and gives the demo a polished, role-specific entry point.

## Quick Start

> "Create a custom Lightning app called 'Lending Hub' for this demo."
> "Build me a console app for the service team."
> "Set up the nav bar with custom branding and the right tab order."

Or invoke explicitly:

```
/lightning-app-generator
```

## What This Skill Does

- Inventories existing custom applications to avoid duplicates or conflicts
- Plans navigation type (Standard vs Console) based on the demo narrative
- Plans tab selection and ordering to match the demo flow
- Plans branding (header colour, theme override) with WCAG AA contrast checking
- Plans utility bar contents for console/service demos
- Plans action overrides to wire FlexiPages to the "View" and "Tab" actions
- Plans profile action overrides for persona-specific experiences
- Delegates XML emission to `generating-custom-application` (forcedotcom/afv-library)
- Emits a `profiles/Admin.profile-meta.xml` fragment granting app visibility (visible + default) to System Admin
- Writes `app-review.md` outside `force-app/` for SE review before deploy
- Mirrors API version from `sfdx-project.json`

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **`sfdx-project.json`** with `sourceApiVersion`
- An existing schema with tabs (typically produced by `metadata-generator`)
- Optionally: FlexiPages (from `flexipage-generator`) for action overrides

## What This Skill Does Not Do

- Doesn't create custom objects, fields, or tabs — refers to `metadata-generator`
- Doesn't create Lightning Record Pages / FlexiPages — refers to `flexipage-generator`
- Doesn't create classic page layouts or record types — refers to `layout-generator`
- Doesn't create list views — refers to `list-view-generator`
- Doesn't generate validation rules, flows, Apex, LWC, or permission sets
- Doesn't assign apps to non-Admin profiles — surfaces post-deploy instructions (Admin visibility is emitted automatically)
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.2 | 2026-10-14 | Declared the forcedotcom/afv-library dependency in compatibility. |
| 1.0.1   | 2026-08-27 | Added canonical project-local solution-context tracking before app and review artifact writes. |
| 1.0.0   | 2026-05-25 | Initial release. Plans custom Lightning Apps (Standard and Console nav). Tab ordering by demo flow. Branding with vertical colour defaults and WCAG AA contrast checking. Utility bar planning for console apps. Action overrides to wire FlexiPages to record view. Profile action overrides for persona-specific experiences. Emits `profiles/Admin.profile-meta.xml` with `<applicationVisibilities>` (visible + default) so System Admin sees the app immediately. Delegates XML to generating-custom-application (afv-library). |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
