# Auto-run vs manual policy

When the org-builder skill collects shell commands during the flow (template clones, fallback archive extraction, `mkdir`, `sf alias set`, archive moves, etc.), **run them directly via Bash** rather than asking the SE to copy-paste into another terminal. The consent gate has already happened — the SE asked for `/org-builder` to take them through this.

Org acquisition itself is delegated to `get-demo-org`. For normal demo orgs, that skill uses QX signup (`qx org signup ...`). Do not use `mcp__brix__checkout_org` for demo org creation — those pool orgs are short-term development orgs with similar templates, not the demo-org signup path.

## Auto-run rule

Run a command yourself when **all** of these are true, except that the agent
also starts `sf org login web` and waits while the SE completes its browser
interaction:

1. It's non-interactive (no browser flow, no TTY-only prompt).
2. It's reversible or scoped to the SE's own machine (filesystem ops, `sf alias set`, local project init).
3. The SE has already crossed the consent gate for the surrounding stage (org acquisition confirmed, project root chosen, etc.).

## Human interaction only

- `sf org login web` (or a similar OAuth flow) needs the SE's browser, but the
  agent still starts the command. The SE completes only the browser interaction.
- Command would touch a SF DX project the SE is already actively working in (cwd has `sfdx-project.json` AND files modified in last 24h) — ask before changing project-local instructions or context setup.
- Command output is uninterpretable without SE context (rare — none in the canonical flow).

## Failure handling for auto-run

If a Bash auto-run fails:

1. Surface the full stderr verbatim.
2. Offer three options:
   - `retry` — re-run the same command (useful for transient network errors).
   - `browser` — only for an interactive browser flow: the agent starts the command and waits while the SE completes the browser interaction.
   - `abort` — stop the skill, persist nothing.

Never silently retry. Never paper over an error.

## QX commands MUST bypass the Claude command sandbox

**Every `qx ...` command must be auto-run with the agent command sandbox disabled — from the first call, not as a retry after it fails.** Use whichever bypass your harness provides:

- **Claude Code** — set `dangerouslyDisableSandbox: true` on the Bash tool call.
- **Codex CLI** — request escalated permissions for the call (e.g. `with_escalated_permissions`), or run under a full-access profile (`--sandbox danger-full-access` / `--dangerously-bypass-approvals-and-sandbox`). Codex disables network in its sandbox by default, which alone breaks QX.
- **Cursor** — approve "run outside sandbox" for the command (or allowlist `qx`) when prompted in agent mode.
- **Any other harness** — use the equivalent "run outside the sandbox / full network + filesystem" affordance.

This is durable, pre-authorised guidance specific to QX — not a blanket sandbox opt-out. The SE crossing the `/org-builder` (or `get-demo-org`) consent gate authorises it.

**Why QX cannot run sandboxed.** `qx` needs three things the default Claude sandbox blocks, and it fails opaquely when any are missing:

1. **Keyring / secure settings** — QX mints a Unified Demos bearer token from keychain secrets (`Q__STOCKPILE_PRIVATE_KEY1..5`). Sandboxed, this fails with `☠️ Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'` and `❌ Cannot mint Unified Demos bearer token — missing secure settings`.
2. **Log file writes** — QX writes to `~/.qbrix/logs/qx.log`. Sandboxed, every command prints `QX log write failed: [Errno 1] Operation not permitted: '/Users/.../.qbrix/logs/qx.log'`.
3. **Network egress** — signup, token mint, `qx org connect` (which runs `cci org connect --org <alias> --global-org`, a browser OAuth flow), and the post-connect `sf org display` verification all reach Salesforce hosts and `localhost` OAuth callback ports. The sandbox's allowlist does not cover the dynamic `*.my.salesforce.com` / `*.salesforce.com` hosts a fresh org resolves to, so connect fails and sibling orgs surface `DomainNotFoundError` / `NamedOrgNotFoundError`.

**This applies to all QX verbs**, including but not limited to: `qx org signup pools list`, `qx org signup core`, `qx org password-reset`, `qx org connect` (with and without `--skeleton_user`), `qx org switch`, `qx org list`.

**Do not misread sandbox symptoms as an org or DNS problem.** If you see the keyring/log/`Operation not permitted` messages above, the cause is the sandbox, not the org. Re-run the same command with the sandbox disabled before concluding anything about org health, My Domain propagation, or auth state. A `DomainNotFoundError` immediately after a sandboxed connect is almost always the sandbox blocking egress, not real DNS lag.

**The default-org warnings are cosmetic, not the failure.** `qx org connect` ends by setting CCI + SF defaults; in the QX source those two writes (`cci org default`, `sf config set target-org`) are wrapped in try/except and the function returns success regardless. So `Failed to set CCI default org` / `Failed to set SF CLI default org` in the output are **not** why connect failed — look upstream at the auth/keyring/network step. Org-builder still requires the confirmed project root to contain both `sfdx-project.json` and `cumulusci.yml` before any QX operation; if either is absent, stop and repair or re-scaffold rather than running from the workspace root.

**`sf` CLI commands can also hit the sandbox — retry them disabled when they do.** `sf` writes a daily log to `~/.sf/sf-<date>.log`; sandboxed, a command can crash before doing any work with `Error: EPERM: operation not permitted, open '/Users/.../.sf/sf-YYYY-MM-DD.log'` (often with a Node `Unhandled 'error' event` stack and exit code 0). This is the sandbox blocking the log write, **not** an `sf`/auth failure — re-run the same command with the sandbox disabled. It was observed on `sf alias list --json`; treat it as possible on any `sf` invocation. The `sf org display` / `sf org login web` steps around a `qx org connect` likewise need the sandbox disabled so they can reach the org's instance host and `localhost` OAuth callback. Net rule: if **any** `sf` or `qx` command returns an `EPERM`/`Operation not permitted` on a `~/.sf` or `~/.qbrix` log path, or a network/host error on a `*.salesforce.com` host, re-run it with the sandbox disabled before drawing any conclusion about the org.

## Always use --json when supported

Auto-runs of `sf` commands MUST append `--json` when the sub-command supports it. Machine-parseable output is the whole point of running inline — without `--json` the skill is reading human-formatted text that drifts between `sf` CLI versions.

**Subcommands that support `--json` — append it:**

- `sf org list`
- `sf org display`
- `sf org open`
- `sf alias list`
- `sf data query`
- `sf data create record`
- `sf data update record`
- `sf data delete record`
- `sf project deploy start`
- `sf project deploy report`
- `sf project retrieve start`
- `sf apex run`
- `sf package installed list`

**Subcommands that do NOT support `--json` — don't pass it, verify by side-effect:**

- `sf alias set` (silent on success, stderr on failure)
- `sf config set`
- `sf org login web` (the agent starts browser OAuth; the SE completes only the browser interaction)

`sf project generate` is intentionally absent from the org-builder scaffolding flow. New org-builder projects are Salesforce solution projects and must use the Education/xDO template policy in `resume-flow.md` so they include `cumulusci.yml`.

## Parsing --json output

When `--json` is used, exit code alone is NOT a reliable success signal. Many `sf` commands exit `0` for soft failures and warnings. Always check both:

1. Bash exit code (`$?` / non-zero ⇒ hard failure).
2. The JSON body's `status` field (non-zero ⇒ logical failure even if bash exit was 0).

```text
status == 0  AND  exit code 0  → success, parse `result`
status != 0  OR   exit code != 0 → failure, surface `message` + stderr,
                                    invoke § Failure handling
```
