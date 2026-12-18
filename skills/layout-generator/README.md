# layout-generator

Plan record types, page layouts, and compact layouts on top of a demo's existing schema so the UI varies per persona, product line, or process stage.

## Quick Start

> "Build page layouts for the loan officer vs underwriter views."

Or invoke explicitly:

```
/layout-generator
```

## What This Skill Does

- Inventories existing record types and layouts to avoid duplication
- Plans record types per variation (consumer vs commercial, B2B vs B2C, etc.)
- Plans persona-specific page layouts that surface different fields per record type
- Plans compact layouts (the highlights panel) per record type
- Emits `recordType-meta.xml`, `layout-meta.xml`, and `compactLayout-meta.xml`
- Generates System Admin record-type visibility and layout assignments, using BRIX `qx utils access-checker` when available or a manual `profiles/Admin.profile-meta.xml` fragment otherwise
- Caps record types per object (default 4) to prevent overuse
- Mirrors the project's API version from `sfdx-project.json`
- Writes a `review.md` with a layout assignment matrix per persona × record type

## Prerequisites

- **Salesforce CLI v2** (`sf`)
- **`sfdx-project.json`** with `sourceApiVersion`
- An existing schema (typically produced by `metadata-generator` first)
- Optional for BRIX projects: **qx CLI** (`qx utils access-checker`) to auto-generate Admin profile access in `unpackaged/post`

## What This Skill Does Not Do

- Doesn't create custom objects or fields — refers to `metadata-generator`
- Doesn't create object/field CRUD/FLS or persona permission sets — only the System Admin record-type/layout access required by its own metadata
- Doesn't generate Lightning App Pages / FlexiPages — classic layouts only; use `flexipage-generator` for the Lightning Record Page layer (related lists, tab structure, component regions)
- Doesn't generate validation rules, flows, triggers, Apex, or LWC
- Doesn't fill in picklist values or help text — surfaces follow-up prompts when needed
- Doesn't deploy automatically

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.2.4 | 2026-10-14 | Noted the qx sandbox requirement in compatibility. |
| 1.2.3   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.2.2   | 2026-06-24 | Added explicit ## Examples section heading to surface inline example content. |
| 1.2.1   | 2026-06-05 | Added cross-tool guidance that `qx utils access-checker` (and `command -v qx`) must run outside the agent command sandbox (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). Sandboxed QX keyring/log/network errors are sandbox symptoms — do not fall back to manual Admin profile XML on a false access-checker failure. Requested by user. |
| 1.2.0   | 2026-05-25 | Updated description and follow-up prompts to reference `flexipage-generator`, `lightning-app-generator`, and `quick-action-generator`. Related lists now explicitly flagged as FlexiPage-owned. |
| 1.1.2   | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for layout and record-type generation. |
| 1.1.1   | 2026-05-20 | Added workflow-level approval, specialist-agent splitting, and handoff checkpoint guidance for layout and record-type work. |
| 1.1.0   | 2026-05-18 | Added BRIX-aware access generation: when `cumulusci.yml` is present and qx is installed, run `qx utils access-checker` after layout/record-type generation so Admin profile XML is generated in `unpackaged/post`; otherwise continue to emit the manual Admin profile fragment. |
| 1.0.0   | 2026-05-07 | Initial release. Plans record types, page layouts, and compact layouts on top of an existing demo schema. Inventories existing record types, layouts, and compact layouts to avoid duplicates. Caps record types per object (default 4) — a higher count usually signals the axis should be a picklist instead. Sectioned page layouts grouped by narrative (Intake → Analysis → Decision → Docs), not alphabetically. Compact layouts capped at 4 fields by default (max 10 per Salesforce limits) for the highlights panel. Emits `profiles/Admin.profile-meta.xml` fragment granting `<recordTypeVisibilities>` (visible + default on first record type per object) and `<layoutAssignments>` mapping each record type to the most-complete layout. Layout assignment matrix per persona × record type surfaced in `review.md`. Mirrors API version from `sfdx-project.json` `sourceApiVersion`. Classic Layout metadata only — flags Lightning Record Pages (FlexiPage) as a separate follow-up. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
