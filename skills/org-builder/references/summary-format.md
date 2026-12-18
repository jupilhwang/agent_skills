# Plan Summary Format

This is the verbatim presentation template the org-builder skill renders at the end of the planning flow (before "Proceed to build?") and at the resume gate (before "Continue / fresh?").

## Template

```text
## Plan Summary — <plan-path>

✓ Define Customer
   Build: <plan title or customer scenario>
   Industry: <industry>
   Status: <ReadyForSelection | InProgress | Completed | Pending>

✓ Select Demo Org
   Org templates: <selected org display name, or "Not selected yet">

✓ Add on Brix
   Estimated deployment time: <sum from brix MCP, or "—">
   <bullet list of selected brix>
   <or, if none: "No Brix add-ons selected yet.">

✓ Customize Branding
   <Customer name + primary hex + logo path>
   <or, if none: "No branding configured yet.">

✓ Enrich Data Sets
   <bullet list of late-stage data-enrichment adjustments>
   <or, if none: "No data sets selected yet.">
```

## Completion markers

The leading symbol on each block reflects the **state** of that block, derived from canonical `plan` and `execution` data:

| Symbol | Meaning |
| --- | --- |
| `✓` | Planned: block is fully populated, but the corresponding stable stage is still `pending` |
| `✅` | The corresponding stable stage ID is `completed` in `execution` |
| `▶` | Block is fully populated and the stage is `in_progress` in state |
| `○` | Block is partially populated (some required fields missing) — still planning |
| `⚠️` | Block is fully populated but the corresponding stage is `failed` in state |
| `—` | Block intentionally skipped (e.g. branding when no customer URL was provided) |

For a freshly-written plan with all blocks populated, all five blocks show the planned marker `✓` and the state is `Pending` until the user approves. Approval may change the overall plan to ready, but it does not make any execution stage completed.

## Status values for the "Define Customer" block

| Status | When |
| --- | --- |
| `ReadyForSelection` | Plan approved and bound, awaiting execution. |
| `InProgress` | Executor is part-way through the build |
| `Completed` | All stages completed |
| `Pending` | Plan is freshly written and awaiting explicit approval, or discovery is incomplete. **This is the default for a freshly-built plan.** |
| `Failed` | A stage failed and was not retried |

## Block details

### Define Customer

```text
✅ Define Customer
   Build: <customer> — <persona or one-line scenario>
   Industry: <industry>
   Status: <status>
```

`<customer>` and `<industry>` come from frontmatter. `<persona>` from the plan body's `## Narrative` section if present, otherwise the customer name with no suffix.

### Select Demo Org

```text
✅ Select Demo Org
   Org templates: <selected org name>
```

Use the **display name** (e.g. `The Simple Demo Org (SDO)`) not an internal slug. If the plan has both `selected_org` (display) and `selected_poolname` (QX `Org name` value or explicit pool-org slug), show the display name and append the extra value in parens for traceability:

```text
   Org templates: The Simple Demo Org (SDO)  [signup: Simple Demo Org (SDO)]
```

For BYO mode:

```text
   Org templates: BYO — <org-username>  [alias: <safe-alias>]
```

### Add on Brix

```text
✅ Add on Brix
   Estimated deployment time: <X minutes | —>
   • <Brix-Name-1> (<segment>) — <one-line description>
   • <Brix-Name-2> (<segment>) — <one-line description>
```

`<segment>` is the brix-name compatibility marker (`-SDO-`, `-EDU-`, `-xDO-`, etc., from `org-pools.md`). Estimated deployment time is the sum of per-brix estimates from `mcp__brix__get_brix_widget` if available, else `—`.

If no brix selected, render exactly as the user specified — no colon, no value:

```text
✅ Add on Brix
   Estimated deployment time
   No Brix add-ons selected yet.
```

### Customize Branding

```text
✅ Customize Branding
   <Customer> — primary <#hex>, secondary <#hex>
   Logo: <path or URL>
```

Sourced from the plan's `## Branding` body section (populated by `mcp__brix__theme_generator` output). If no `customer_url` was provided and no manual branding configured:

```text
✅ Customize Branding
   No branding configured yet.
```

### Enrich Data Sets

```text
✅ Enrich Data Sets
   • <dataset adjustment 1>
   • <dataset adjustment 2>
```

Sourced from the plan's `data_enrichment` stage params, plus `localisation` stage if present. This block should reflect that the executor will invoke `data-enrichment-customizer` after BRIX, branding, metadata, layouts, list views, and validation rules, and before final validation. If no data adjustments:

```text
✅ Enrich Data Sets
   No data sets selected yet.
```

## Trailing prompt

After the summary, the org-builder skill always asks ONE of these (depending on context):

**At end of planning (fresh canonical plan just written):**

```text
Proceed to build? [yes/no]
```

- `yes` → invoke the compatible `demo-build-executor` with the canonical path and `plan.fingerprint`
- `no` → exit. The plan remains in canonical state and is resumable via `/org-builder`.

**At resume gate (canonical `plan.stages` found):**

```text
You have an in-flight plan for this org.

Continue where you left off, or start fresh? [continue/fresh]
```

- `continue` → invoke the compatible executor with `.solution_context/project-state.md` and `plan.fingerprint`
- `fresh` → confirm superseding the current plan, return to discovery, and create a pending revision; compact canonical state to one concise supersession decision and optional local durable report pointer, then render Step 9 and require separate explicit approval before binding execution

## What the trailing prompt MUST NOT contain

The summary ends with the trailing prompt above and **nothing else**. In particular, do not append:

- A "Manual steps you need to do before /build-demo execute can run" block.
- A numbered list of QX commands for the SE to run (`qx org password-reset --alias ...`, etc.).
- Any "you'll need to complete the QX welcome flow before the executor stage runs" caveat.
- A `qx org connect --org <alias>` or `sf org login web --alias <alias>` step listed for the **SE** to run. The agent starts both authentication paths itself; the SE only completes the browser interaction if the conditional fallback is needed.

The QX welcome flow is the agent's job during Step 2. It auto-runs `qx org signup core`, waits for the email-change confirmation, auto-runs `qx org password-reset`, and waits for password setup. The agent then uses plain `qx org connect --org <alias>`, silently escalates with `qx org connect --org <alias> --skeleton_user <username>` if the plain QX connection fails, starts `sf org login web --alias <alias>` when `qx` is missing or both QX attempts fail, then runs `sf org display --target-org <alias> --json`. The SE only completes the browser interaction. By the time the §4 summary renders, the org is authenticated. If auth is genuinely incomplete, offer to drive the remaining work rather than listing commands as homework.

## Worked example (EDU/UK case)

Following the user-supplied example values exactly:

```text
## Plan Summary — PROJECTS/acme-education/.solution_context/project-state.md

✓ Define Customer
   Build: Test Demo Build 2
   Industry: Education
   Status: Pending

✓ Select Demo Org
   Org templates: The Simple Demo Org (SDO)

✓ Add on Brix
   Estimated deployment time
   No Brix add-ons selected yet.

✓ Customize Branding
   No branding configured yet.

✓ Enrich Data Sets
   No data sets selected yet.

Proceed to build? [yes/no]
```
