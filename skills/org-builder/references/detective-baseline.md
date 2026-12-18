# QX Detective Existing-Org Baseline

Use this optional workflow after Step 3 authenticates a BYO or QLABS-plan org and the local Salesforce solution project has both `sfdx-project.json` and `cumulusci.yml` in its root. If either file is missing, stop and repair the scaffold before starting Detective.

QX Detective is a recent-change detector, not a complete org inventory. It finds metadata changed by the connected user within a lookback window and reports detected BRIX and managed-package dependencies. A missing item is not proof that the org does not contain it.

## Scan And Review

1. Ask whether the SE wants a recent-change baseline. Default to a 720-hour lookback for org-builder planning unless the SE requests a narrower window.
2. Call `mcp__qx-mcp__salesforce_detective_start_scan(org_alias=<resolved alias>, hours=<lookback>, include_dependencies=true, plan_path=".qbrix/detective_plan.json", output_dir="force-app")`.
3. The scan commonly takes one or two minutes. Poll `mcp__qx-mcp__check_command_status(job_id)` until terminal; do not start a duplicate scan while it is running.
4. On completion, call `mcp__qx-mcp__salesforce_detective_view_plan`. Page until `metadata_page.has_more` is false.
5. Summarize selected metadata by type, detected BRIX dependencies, and detected package dependencies. Use this evidence to avoid planning duplicate local metadata or duplicate BRIX installation.

The scan writes the local plan JSON but does not retrieve Salesforce metadata.

## Curate And Retrieve

Use the focused qx-mcp add/remove tools when the SE changes the selection. Re-render the final plan after every curation operation.

Before retrieval, show:

- target org and plan path
- selected metadata count and type summary
- BRIX dependencies that may update `cumulusci.yml`
- managed-package dependencies that may update project configuration
- output directory and generated manifest path

Ask for explicit approval to pull the curated selection into the project. Only after approval call `mcp__qx-mcp__salesforce_detective_retrieve_plan`. Poll its job with `check_command_status` until terminal.

Retrieval writes metadata and a manifest and can update `cumulusci.yml`. Record retrieved components, dependency changes, job ID, and validation result in canonical `context` via `project-state-tracking`. Do not infer product or demo-story choices from Detective results; they describe org state, not customer intent.
