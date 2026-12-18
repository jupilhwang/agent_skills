# Destructive Actions Catalogue

This document enumerates operations that MUST be tagged `destructive: true`. The executor discloses them in the full stage summary and obtains consent at the stage gate.

## Always destructive

### brix MCP

- `mcp__brix__order_brix` — orders BRIX into an org; cost-incurring
- `mcp__brix__order_mulitple_brix` — same, batch
- `mcp__brix__checkout_org` — provisions a demo pool org; consumes a slot
- `mcp__brix__expire_org` — releases an org back to the pool (cannot be undone within the session)
- `mcp__brix__activate_beacon` — modifies org configuration
- `mcp__brix__request_recipe` — orders a recipe; cost-incurring
- `mcp__brix__set_context` — modifies session-wide context
- `mcp__brix__clear_context` — clears session-wide context (analogous to `set_context`)
- `mcp__brix__auto_upgrade_brix` — modifies installed BRIX in an org
- `mcp__brix__theme_generator` — generates and applies a Lightning theme to the target org from `company_name` + `company_url`. Writes theme metadata directly to the org.

### salesforce-dx MCP

- `mcp__salesforce-dx__deploy_metadata` — writes metadata to the org
- `mcp__salesforce-dx__retrieve_metadata` — overwrites local files; reversible only via VCS
- `mcp__salesforce-dx__create_scratch_org` — provisions a scratch org; consumes daily limit
- `mcp__salesforce-dx__delete_org` — deletes the org (irreversible)
- `mcp__salesforce-dx__create_org_snapshot` — creates a snapshot; consumes capacity
- `mcp__salesforce-dx__assign_permission_set` — modifies user access
- `mcp__salesforce-dx__commit_devops_center_work_item` — modifies shared DevOps Center state
- `mcp__salesforce-dx__create_devops_center_work_item` — creates shared DevOps Center state
- `mcp__salesforce-dx__checkout_devops_center_work_item` — mutates DevOps Center work-item state
- `mcp__salesforce-dx__create_devops_center_pull_request` — creates a PR (visible to others)
- `mcp__salesforce-dx__promote_devops_center_work_item` — promotes through pipeline (visible to others)
- `mcp__salesforce-dx__resolve_devops_center_merge_conflict` — modifies shared state
- `mcp__salesforce-dx__update_devops_center_work_item_status` — modifies shared state
- `mcp__salesforce-dx__enrich_metadata` — modifies metadata files; treat as destructive on local-side effects

### Skills (when used in `action: skill` steps)

- `demo-build-advisor` with `operation: data-load` — writes data to the org
- `demo-build-advisor` with `operation: branding` — modifies org settings (the deploy step that follows is also destructive)
- `demo-localisation` — modifies locale/language settings on the org

## Conditionally destructive

These depend on params — the planner must inspect the call and tag accordingly.

- `demo-build-advisor` with `operation: reset-procedure` — destructive only if it actually performs the reset rather than just documenting one. Default: `destructive: false` for documentation, `destructive: true` for execution.
- sf-skills `generating-*` skills — non-destructive at generation time (they write local files only). The deploy step that follows is destructive. **Plan authors should NOT mark `generating-*` skills as destructive.**

## Never destructive

These are read-only and MUST NOT be tagged destructive:

- All `mcp__brix__search_*`, `mcp__brix__neuron_search`, `mcp__brix__qverse_search_*`, `mcp__brix__get_context`, `mcp__brix__get_brix_widget`, `mcp__brix__recommended_orgs`, `mcp__brix__available_orgpools`, `mcp__brix__hello_world`
- All `mcp__salesforce-dx__list_*`, `mcp__salesforce-dx__describe_*`, `mcp__salesforce-dx__guide_*`, `mcp__salesforce-dx__explore_*`, `mcp__salesforce-dx__run_soql_query` (read-only), `mcp__salesforce-dx__open_org`, `mcp__salesforce-dx__get_username`
- `mcp__salesforce-dx__run_apex_test` — writes test results but is conventionally non-destructive (no production data change)
- `mcp__salesforce-dx__run_code_analyzer` — read-only

## Executor consent behavior

Before a stage starts, display all step IDs, actions, targets, affected resources, parameters needed to understand impact, and destructive flags. In interactive mode prompt `continue / skip-this-stage / stop`. Approval covers every declared operation in that stage; do not add per-step destructive prompts. Manual steps may pause for physical completion, and failures always halt.

## What if a plan tags something incorrectly?

The planner is responsible for correct flags using this catalogue. The executor validates known operations and must halt on a contradictory flag rather than silently running it.
