# Stage Templates (aligned to demo-build-advisor)

Canonical stage shapes the planner uses as starting points. Each template is a partial frontmatter block — the planner fills in `params` based on the customer scenario, then assembles the final plan.

## discovery

Used in **org-builder mode** to record the captured discovery context as a non-destructive plan body section. Placeholder for traceability — the actual discovery happens before the plan is written.

```yaml
- id: discovery
  description: Captured discovery context — customer, industry, locale, products, narrative, persona
  depends_on: []
  steps:
    - id: discovery.01-review-context
      action: manual
      instruction: "Discovery already captured. See `## Discovery` body section. No-op stage — exists only so the executor displays the captured context at start of build."
      destructive: false
```

## org-init

Used in **org-builder mode** after org-builder has acquired or bound the org and scaffolded the project. The canonical `project.org.strategy` values are `byo`, `qx-signup`, `qlabs-plan`, and `pool-org`. This stage only verifies and reuses `project.org` and `project.root`; it never checks out another pool org or creates another project.

```yaml
- id: org-init
  description: Verify and reuse the org and project already bound by org-builder
  depends_on: [discovery]
  steps:
    - id: org-init.01-verify-binding
      action: manual
      instruction: "Verify project.org.username, project.org.alias, and project.org.strategy identify the org already acquired or bound by org-builder. Allowed strategies: byo, qx-signup, qlabs-plan, pool-org."
      destructive: false
    - id: org-init.02-verify-project
      action: manual
      instruction: "Verify project.root is the existing scaffolded Salesforce project and contains sfdx-project.json and cumulusci.yml. Reuse it; do not scaffold another project."
      destructive: false
    - id: org-init.03-switch-org
      action: skill
      target: switching-org
      params: {orgIdentifier: <project.org.alias or project.org.username>}
      destructive: false
    - id: org-init.04-set-brix-context
      action: mcp
      target: mcp__brix__set_context
      params: {sessionContext: {username: <project.org.username>, locale: <project.locale>, agentName: demo-build-executor}}
      destructive: false
```

## org-selection

```yaml
- id: org-selection
  description: Select and check out a demo pool org appropriate for the industry/products
  depends_on: []
  steps:
    - id: org-selection.01-recommend-orgs
      action: mcp
      target: mcp__brix__recommended_orgs
      params: {industry: <industry>, products: <products>}
      destructive: false
    - id: org-selection.02-checkout-org
      action: mcp
      target: mcp__brix__checkout_org
      params: {orgpool: <result-from-recommended_orgs>}
      destructive: true   # cost-incurring; explicit confirm required
```

**Fallback (no brix MCP):**

```yaml
- id: org-selection
  description: Manually select demo org
  depends_on: []
  steps:
    - id: org-selection.01-recommend-org
      action: skill
      target: demo-build-advisor
      params: {operation: org-selection, industry: <industry>}
      destructive: false
    - id: org-selection.02-provision-org
      action: manual
      instruction: "Provision the recommended org type (SDO/IDO/CDO) per demo-build-advisor output."
      destructive: true
```

## brix-install

Used in **org-builder mode** when the SE selected one or more BRIX in Step 5 of the org-builder flow. Fires the BRIX order(s) and immediately moves on — installation runs in the BRIX backend asynchronously. The order ID(s) are captured into state so the later `brix-wait` stage can poll for completion.

This stage exists **specifically so branding can start before BRIX installation finishes**. BRIX deployments can take 10–60+ minutes; blocking branding behind that wastes the SE's time.

### Single brix

```yaml
- id: brix-install
  description: Fire BRIX order(s) and capture order IDs — does NOT wait for completion
  depends_on: [org-init]
  steps:
    - id: brix-install.01-order-brix
      action: mcp
      target: mcp__brix__order_brix
      params:
        targetUsername: <org_username>
        brixName: <selected_brix[0].brixName>
        # selected_brix[0].demoStoreName is display-only and is retained in context
        # planner notes: capture the returned order ID in execution.brix_orders
        # so the brix-wait stage can poll it later
      destructive: true
```

### Multiple brix

```yaml
- id: brix-install
  description: Fire BRIX order(s) and capture order IDs — does NOT wait for completion
  depends_on: [org-init]
  steps:
    - id: brix-install.01-order-brix
      action: mcp
      target: mcp__brix__order_mulitple_brix
      params:
        targetUsername: <org_username>
        brixNames: <list of selected_brix[].brixName>
        # selected_brix[].demoStoreName values are display-only
      destructive: true
```

**Executor contract for this stage:**

- The order MCP call returns once the order is *placed*, not once installation finishes. Mark the step `completed` as soon as the call returns successfully. Do NOT block waiting for installation.
- Capture returned order IDs in the step's `result_summary` and `execution.brix_orders` in `.solution_context/project-state.md` so `brix-wait` can find them.
- After this stage completes, move straight to `branding` — installation continues in the BRIX backend.

## brix-wait

Used in **org-builder mode** when a `brix-install` stage was emitted. Polls each captured order ID until all reach the documented successful terminal status `completed`, or an unsuccessful terminal status is observed. This is the single gate that ensures BRIX-shipped metadata is in place before the `data` stage tries to load records that depend on it.

Sits between `build` and `data` so the order is: order brix → branding → build local metadata → wait for brix → load data.

```yaml
- id: brix-wait
  description: Wait for previously-fired BRIX orders to reach a terminal state before data load
  depends_on: [brix-install, branding, build]
  steps:
    - id: brix-wait.01-poll-orders
      action: mcp
      target: mcp__brix__order_status
      params:
        poll_until_terminal: true
        interval_seconds: 60
        order_ids_from_state: execution.brix_orders
      destructive: false
```

**Executor contract for this stage:**

- Read `execution.brix_orders` from `.solution_context/project-state.md`. Because this stage exists only when BRIX were selected, an empty list is an invalid state: keep the polling step `pending`, atomically set the stage and execution to `blocked`, point to `brix-wait` / `brix-wait.01-poll-orders`, and require reconciliation before data enrichment. Do not treat missing order IDs as successful completion.
- For each entry, call `mcp__brix__order_status` (or `mcp__brix__getorderstatus`) on a 60-second cadence (use the value of `interval_seconds` if the planner overrode it).
- After each poll round, emit a one-line progress update so the SE knows you're alive: `[brix-wait] <brix_name>: <status> (elapsed <Xm>)`.
- preserve the captured order IDs and their order throughout polling and reconciliation.
- When all orders reach the successful terminal status `completed`, mark the step `completed` and proceed to `data`.
- If any order reaches the documented unsuccessful terminal status `failed`, keep the polling step `pending` as the blocked diagnostic target, set the stage and execution to `blocked`, retain stage-level `error_summary` and failure evidence, set the pointer pair to `brix-wait` / `brix-wait.01-poll-orders`, set `context.next_action` to `Reconcile or retry the failed BRIX order; do not execute or resume data enrichment until reconciliation completes.`, and persist the transition atomically. The wait gate is idempotent and data remains blocked until reconciliation succeeds.
- This is the only step that uses the `poll_until_terminal: true` semantic. The executor recognises it by step ID `brix-wait.01-poll-orders` and the param flag; treat both as required for activating the polling loop.
- Manual steps still mean SE-physical-action — this is an `action: mcp` step, not `manual`, even though the executor implements it as a loop rather than a single MCP call.

## branding

Three mode-specific variants are available. In org-builder mode, both branding variants depend on `org-init` because that mode does not emit `org-selection`. Direct mode depends on `org-selection`.

### Variant A — brix theme generator (org-builder mode, customer_url present)

```yaml
- id: branding
  description: Generate and apply a Lightning theme from the customer URL via brix MCP
  depends_on: [org-init]
  steps:
    - id: branding.01-apply-theme
      action: mcp
      target: mcp__brix__theme_generator
      params:
        targetUsername: <org_username>
        theme:
          company_name: <customer>
          company_url: <customer_url>
      destructive: true   # writes a generated theme to the org
```

### Variant B — manual branding (org-builder mode, no customer URL)

```yaml
- id: branding
  description: Apply customer branding to Lightning Experience and Experience Cloud
  depends_on: [org-init]
  steps:
    - id: branding.01-generate-branding
      action: skill
      target: demo-build-advisor
      params: {operation: branding, customer: <customer>}
      destructive: false
    - id: branding.02-deploy-theme
      action: mcp
      target: mcp__salesforce-dx__deploy_metadata
      params: {source-dir: force-app/main/default/themes/}
      destructive: true
```

### Variant C — manual branding (direct mode)

```yaml
- id: branding
  description: Apply customer branding to Lightning Experience and Experience Cloud
  depends_on: [org-selection]
  steps:
    - id: branding.01-generate-branding
      action: skill
      target: demo-build-advisor
      params: {operation: branding, customer: <customer>}
      destructive: false
    - id: branding.02-deploy-theme
      action: mcp
      target: mcp__salesforce-dx__deploy_metadata
      params: {source-dir: force-app/main/default/themes/}
      destructive: true
```

## build

```yaml
- id: build
  description: Build custom features per the narrative
  depends_on: [branding]
  steps:
    # repeat per metadata artifact needed, using its deterministic stable ID:
    - id: build.account-generate-artifact
      action: skill
      target: generating-custom-object   # or generating-flow / generating-apex / generating-flexipage / etc.
      params: {<skill-specific>}
      destructive: false
    - id: build.deploy-metadata
      action: mcp
      target: mcp__salesforce-dx__deploy_metadata
      params: {source-dir: force-app/}
      destructive: true
```

**Repeated artifact stable IDs:** the `build` stage typically contains one generation step per metadata artifact followed by a single deploy. The stable-ID source is the artifact API name or repository-relative path: use the API name when available, otherwise the path. Lowercase that value, replace each run of non-alphanumeric characters with one hyphen, and trim leading or trailing hyphens to produce `<artifact-slug>`. Assign `build.<artifact-slug>-generate-artifact` and preserve that ID when the same artifact remains in a later revision. If multiple artifacts produce the same slug, append `-2`, `-3`, and so on in source order. Do not derive repeated artifact IDs from their current sequence position. Use `build.deploy-metadata` for the final deploy step.

## data

The `data` stage **enriches existing demo records** to fit the customer story. It is not a CSV import or a bulk record-create operation. Use the `data-enrichment-customizer` skill, which calls the Org Customizer External Enrichment API at `https://q-org-customizer.herokuapp.com/api/enrichData`.

### Org-builder mode — BRIX selected

When the planner was invoked from `org-builder`, the handoff bundle contains a `data_enrichment` block (built in org-builder Step 7). Pass those values straight through as `params`:

```yaml
- id: data
  description: Enrich existing demo records via Org Customizer API
  depends_on: [brix-wait, build]
  steps:
    - id: data.01-enrich-records
      action: skill
      target: data-enrichment-customizer
      params:
        target_org: <org_username from handoff>
        scenario_brief: <handoff.data_enrichment.scenario_brief>
        target_objects: <handoff.data_enrichment.target_objects>
        named_anchors: <handoff.data_enrichment.named_anchors>
        locale_packet: <handoff.data_enrichment.locale_packet>
        record_limit_per_object: <handoff.data_enrichment.record_limit_per_object, default 100>
        safe_email_domain: ".demo"
        requires_revert_plan: true
      destructive: true   # writes to org
```

### Org-builder mode — no BRIX selected

When `selected_brix` is empty, omit both `brix-install` and `brix-wait`. The data stage depends on `build`, whose ordered steps own branding, metadata generation, layouts, list views, and validation rules selected in the handoff.

```yaml
- id: data
  description: Enrich existing demo records via Org Customizer API
  depends_on: [build]
  steps:
    - id: data.01-enrich-records
      action: skill
      target: data-enrichment-customizer
      params:
        target_org: <org_username from handoff>
        scenario_brief: <handoff.data_enrichment.scenario_brief>
        target_objects: <handoff.data_enrichment.target_objects>
        named_anchors: <handoff.data_enrichment.named_anchors>
        locale_packet: <handoff.data_enrichment.locale_packet>
        record_limit_per_object: <handoff.data_enrichment.record_limit_per_object, default 100>
        safe_email_domain: ".demo"
        requires_revert_plan: true
      destructive: true
```

### Direct mode

When no `data_enrichment` handoff is present, emit the same step shape but ask the SE for the scenario brief and target objects. Do not substitute `demo-build-advisor` data-load or `sf data import bulk` — those are different operations (loading new records vs enriching existing ones) and bypass the Org Customizer API contract.

```yaml
- id: data
  description: Enrich existing demo records via Org Customizer API
  depends_on: [build]
  steps:
    - id: data.01-enrich-records
      action: skill
      target: data-enrichment-customizer
      params:
        target_org: <org-alias-or-username>
        scenario_brief: <industry + story + buyer proof moments>
        target_objects: <explicit objects or null for favorites + standard defaults>
        record_limit_per_object: 100
        safe_email_domain: ".demo"
        requires_revert_plan: true
      destructive: true
```

### When to use bulk import instead

If the demo genuinely needs **new records loaded from a CSV** (not enriching existing ones — e.g. seeding a fresh org from a packaged dataset), use a separate stage with a different `id` (e.g. `data-seed`). Do not call it `data` and do not collapse it into the enrichment step:

```yaml
- id: data-seed
  description: Seed org with packaged dataset before enrichment
  depends_on: [build]
  steps:
    - id: data-seed.01-import-dataset
      action: skill
      target: tooling-advisor
      params: {tool: nextgen-data-tool, operation: import, dataset: <dataset-name>}
      destructive: true
```

`data-seed` runs **before** the `data` enrichment stage — load records first, then enrich them.

## localisation

Skip this stage if `locale: en-US`. Required when `locale != en-US`.

```yaml
- id: localisation
  description: Apply locale, currency, language settings, and regional data
  depends_on: [data]
  steps:
    - id: localisation.01-apply-locale
      action: skill
      target: demo-localisation
      params: {locale: <locale>, currency: <currency>, language_tier: <fully-supported|end-user|platform-only>}
      destructive: true
```

## test

```yaml
- id: test
  description: Verify demo paths work end-to-end
  depends_on: [data]
  steps:
    - id: test.01-walk-demo-path
      action: manual
      instruction: "Walk through the demo path: <key scenes from narrative>. Confirm no errors, no test data, demo user has correct profile."
      destructive: false
```

For agent-driven demos:

```yaml
    - id: test.02-test-agent
      action: skill
      target: testing-agentforce
      params: {agent: <agent-name>, scenarios: <scenario-list>}
      destructive: false
```

## reset

```yaml
- id: reset
  description: Document reset procedure for repeat demos
  depends_on: [test]
  steps:
    - id: reset.01-document-reset
      action: skill
      target: demo-build-advisor
      params: {operation: reset-procedure, dataset: <dataset-name>}
      destructive: false
```

## Stage ordering

**Direct mode** (created via `/build-demo plan`): `org-selection` → `branding` → `build` → `data` → `localisation` → `test` → `reset`

**Org-builder mode with BRIX** (created via `/org-builder`, `selected_brix` non-empty): `discovery` → `org-init` → `brix-install` → `branding` → `build` → `brix-wait` → `data` → `localisation` → `test` → `reset`

**Org-builder mode without BRIX** (created via `/org-builder`, `selected_brix` empty): `discovery` → `org-init` → `branding` → `build` → `data` → `localisation` → `test` → `reset`

The `brix-install` and `brix-wait` stages are emitted as a pair, only when `selected_brix` is non-empty in the handoff bundle. Skip both if the SE selected no BRIX. The split exists so branding and local-metadata build can run while the BRIX backend installs in parallel; the wait gate ensures BRIX-shipped metadata is in place before the data stage loads records that depend on it.

Skip stages that don't apply (e.g., no `localisation` for en-US demos; org-builder-mode plans skip `org-selection` because `org-init` covers provisioning). Custom stages can be inserted with new `id` slugs but must NOT reuse the canonical slugs above.
