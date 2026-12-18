---
name: switching-org
description: "Switches the default Salesforce org for CLI work (target org, scratch org, sandbox, production, username, or alias), preferring qx org switch and falling back to Salesforce CLI target-org config, and resetting brix MCP session context when connected. Use when the user asks to switch, change, set, or point to another org. Do not use for creating, signing up for, logging into, or deploying to orgs."
license: MIT
compatibility: >
  Requires either QX CLI or Salesforce CLI v2 with an authenticated Salesforce
  org. QX is preferred when installed; sf is the fallback when qx is unavailable.
  The brix MCP is optional: when connected, the skill also resets the brix
  session context (clear_context + set_context) for the new org.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.1.4"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "workflow"
---

# switching-org: Salesforce Org Switch Workflow

Use this skill to change which authenticated Salesforce org local CLI commands run against.

## Contents

- When to use this skill — switch-org triggers
- Instructions — qx path, sf fallback, and brix context reset
- Project state tracking — recording the active org
- Gotchas — known pitfalls
- Examples — sample switch requests
- Bundled files — README.md (overview)

## When to use this skill

Use `switching-org` when the user asks to:

- Switch orgs, change orgs, or point CLI work to a different org.
- Set or change the default Salesforce org.
- Use a specific org alias or username for subsequent Salesforce CLI commands.
- Work against a named scratch org, sandbox, production org, or demo org.

Do not use this skill to create, sign up for, authenticate, or deploy to an org. Use `get-demo-org` for new org acquisition and `sfdx-deploy-doctor` for deploy recovery.

## Instructions

### Step 1: Identify the org

Resolve the org identifier from the user's request. It can be an alias or username, such as `stew2`, `acme-demo`, or `admin@example.com`.

If the user did not provide an org identifier, run:

```bash
sf org list
```

Show the authenticated orgs and ask the user which alias or username to use. Do not guess.

### Step 2: Prefer QX when installed

Check whether QX is available:

```bash
command -v qx
```

If `qx` is installed and the confirmed current project contains both
`sfdx-project.json` and `cumulusci.yml`, switch with QX:

```bash
qx org switch --org <orgIdentifier>
```

Replace `<orgIdentifier>` with the chosen org alias or username. Preserve the identifier exactly; quote it if it contains spaces or shell-special characters.

> **Run `qx` commands with the agent command sandbox disabled** (Claude Code: `dangerouslyDisableSandbox: true` on the Bash call; Codex CLI: escalated permissions / full-access profile; Cursor: approve "run outside sandbox"), including `command -v qx` and `qx org switch`. QX needs keyring access, `~/.qbrix/logs` writes, and network egress that the default sandbox blocks; sandboxed it fails opaquely with `Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `Cannot mint Unified Demos bearer token`, or `Operation not permitted: '.../.qbrix/logs/qx.log'`. Don't read those as a switch/org failure — disable the sandbox up front.

If QX succeeds, continue to verification.

**`qx org switch` requires both project files.** When either
`sfdx-project.json` or `cumulusci.yml` is absent, do not attempt QX; use the
Salesforce CLI fallback immediately. A QX project-context failure is not an org
authentication failure.

Use the SF CLI fallback (Step 3) when **any** of these hold:
- `qx` is not installed or cannot execute.
- `qx org switch` fails for a non-credential reason (no project context, CCI error, generic "Failed to switch org").
- Either required project file is absent, including the org-builder pre-project phase.

Only stop (rather than fall back) if the failure is clearly a genuine auth problem — the org is unknown or unauthenticated locally (`sf org display --target-org <id>` also fails). In that case route to `get-demo-org` / `sf org login web` to re-authenticate, then retry the switch.

### Step 3: Salesforce CLI fallback

Use this path only when QX is not installed or cannot be executed.

For normal project work, set the local default target org:

```bash
sf config set target-org <orgIdentifier>
```

Use the global scope only when the user explicitly asks for a global or system-wide default:

```bash
sf config set target-org <orgIdentifier> --global
```

If the command fails, report the error and suggest:

```bash
sf org login web
```

Use that suggestion when the org may not be authorized locally.

### Step 4: Verify

Verify the effective Salesforce CLI target org:

```bash
sf config get target-org --json
```

The JSON output does not include scope or location, so it cannot prove whether the value came from local or global config. Confirm only the effective value:

```text
target-org is now set to: <value>
```

If verification fails, report the error and advise the user to run:

```bash
sf config get target-org
```

### Step 5: Reset the brix MCP session context (only when the brix MCP is connected)

The brix MCP caches a **session context** (username, org ID, instance URL, locale, etc.) that downstream brix tools read. That context is per-session, not per-command — so after switching orgs it still points at the **previous** org until you reset it. If you switch orgs and don't reset, brix calls (`order_brix`, `theme_generator`, `serviceability_check`, `generate_plan`, …) silently run against the wrong org's context.

This skill does **not** require the brix MCP. Only do this step when `mcp__brix__*` tools are available in the session (e.g. inside an org-builder flow). If brix isn't connected, skip it silently — a plain CLI org switch needs nothing more than Steps 1–4.

When brix **is** connected, after a successful switch + verify:

1. **Clear the stale context:**

   ```text
   mcp__brix__clear_context()
   ```

2. **Capture the new org's identity** from the CLI (the values the context needs):

   ```bash
   sf org display --target-org <orgIdentifier> --json
   ```

   Read `result.username`, `result.id` (org ID), `result.instanceUrl`, and `result.userId` if present.

3. **Set the new org's context.** The payload **must** be wrapped in a single `sessionContext` object — `set_context` does not take flat top-level fields. All keys inside `sessionContext` are required by the schema; pass `null` for any you don't have:

   ```text
   mcp__brix__set_context({
       sessionContext: {
           username: <result.username>,
           instanceUrl: <result.instanceUrl>,
           userId: <result.userId or null>,
           organizationId: <result.id>,
           agentName: "switching-org",
           locale: <known locale or null>,
           timezone: <known timezone or null>,
           metadata: <known customer/industry map or null>,
           createdAt: <now ISO>,
       }
   })
   ```

Always clear **before** setting — a bare `set_context` without the preceding `clear_context` can leave residual keys from the old session. Order is: clear → capture → set.

> Run any `qx`/`sf` commands in this step under the same conventions as the rest of the skill (sandbox-disabled for `qx`; `--json` parsed by `status`).

## Project state tracking

Use `project-state-tracking` when the org switch belongs to a tracked project. Read or create `<project-root>/.solution_context/project-state.md` through that skill before switching, and record the requested org identifier, whether QX or sf was used, local versus global scope when relevant, whether the brix context was reset (Step 5), verification result, current target org, blockers, and next actions.

## Gotchas

- Prefer `qx org switch --org <orgIdentifier>` when QX is installed **and** you are inside a CCI/BRIX or SFDX project. Outside a project (e.g. org-builder's pre-project phase), `qx org switch` fails with `Failed to switch org` even for a fully authenticated org — fall back to `sf config set target-org` immediately rather than stopping.
- `sf config set target-org <id> --global` is the exception to local scope: use it only when no project directory exists yet (for example, the org-builder pre-project phase), and confirm with the user first because it changes the machine-wide default.
- **When the brix MCP is connected, a CLI org switch alone is not enough** — the brix session context still points at the old org. Run `mcp__brix__clear_context()` then `mcp__brix__set_context({sessionContext: {...}})` for the new org (Step 5). Forgetting this makes brix tools (`order_brix`, `theme_generator`, `serviceability_check`) operate against the previous org's context. Skip this entirely when brix isn't connected — it's not a dependency of this skill.
- `set_context` takes a single `sessionContext` wrapper object, not flat top-level keys; all inner keys are required (pass `null` where unknown). Always `clear_context` before `set_context`.
- Use unified Salesforce CLI key `target-org`, not legacy `defaultusername`.
- `sf config set` has no `--local` or `--scope` flags. Local project scope is the default.
- `sf config get target-org --json` confirms the value only; it does not show whether config is local or global.
- `SF_TARGET_ORG` overrides CLI config. If the org does not appear to change after a successful switch, check whether `SF_TARGET_ORG` is set in the shell.
- Do not run `sf config set target-dev-hub` unless the user explicitly asks to switch the Dev Hub; this skill is for active target org switching.

## Examples

**User:** "Switch everything to stew2."

Check for QX. If installed and inside a project, run `qx org switch --org stew2`, then verify with `sf config get target-org --json` and report the effective `target-org`. If `qx org switch` fails (e.g. no project context), fall back to `sf config set target-org stew2` and verify the same way — don't stop on the QX failure.

**User:** "Set my default org to acme-demo globally."

If QX is unavailable, run `sf config set target-org acme-demo --global`, then verify with `sf config get target-org --json`. If QX is installed, use `qx org switch --org acme-demo` and report that QX handled the switch.

**User:** "Use the sandbox for this project."

If no alias or username is provided, run `sf org list`, show the authenticated orgs, and ask which sandbox alias or username to use.
