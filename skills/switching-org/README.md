# switching-org

Switch the active Salesforce target org for CLI work, preferring QX when available and falling back to Salesforce CLI config when QX is missing.

## Quick Start

```
/switching-org
```

Ask questions like:

- "Switch everything to stew2."
- "Change my default org to acme-demo."
- "Set target-org to my sandbox."
- "Use this scratch org for the project."

## What This Skill Does

1. Resolves the requested org alias or username, or lists authenticated orgs when the user has not supplied one.
2. Checks whether `qx` is installed.
3. Uses `qx org switch --org <orgIdentifier>` when QX is available.
4. Falls back to `sf config set target-org <orgIdentifier>` only when QX is unavailable.
5. Uses `--global` only when the user explicitly asks for a global default.
6. Verifies the effective target org with `sf config get target-org --json`.

## Design Notes

- QX is the preferred switching mechanism because it is expected to switch the active org consistently across the local Salesforce demo toolchain.
- The Salesforce CLI fallback intentionally uses `target-org`, not legacy `defaultusername`.
- Verification confirms the effective value only; Salesforce CLI JSON output does not expose local versus global scope.
- If the switch appears not to take effect, check `SF_TARGET_ORG` because environment variables override CLI config.

## Version history

| Version | Date       | Highlights                                                                                  |
| ------- | ---------- | ------------------------------------------------------------------------------------------- |
| 1.1.4 | 2026-10-15 | Global scope is now an explicit, confirmed exception for the no-project-directory case, consistent with the local-by-default rule. |
| 1.1.3 | 2026-10-14 | Noted the qx sandbox requirement in compatibility. |
| 1.1.2   | 2026-09-05 | Required both project files before QX switching and used the Salesforce CLI directly when either file is absent. |
| 1.1.1   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.1.0   | 2026-06-05 | Added Step 5: when the brix MCP is connected, reset the brix session context after a successful switch — `mcp__brix__clear_context()` then `mcp__brix__set_context({sessionContext:{...}})` for the new org (clear before set; payload wrapped in `sessionContext`, all keys required). Without this, brix tools (`order_brix`, `theme_generator`, `serviceability_check`) keep pointing at the previous org's cached context after a switch. Step skipped silently when brix isn't connected (not a dependency). Description, compatibility, gotchas, and project-state tracking updated. Requested by user. |
| 1.0.2   | 2026-06-05 | Removed the "stop, don't fall back to `sf config set`" rule. **`qx org switch` needs a CCI/BRIX or SFDX project context and fails outside one** (`Failed to switch org` even for a fully authenticated org) — so the skill now falls back to the SF CLI target-org config immediately rather than stopping, which is essential for the org-builder pre-project phase. Only a genuine auth failure (org unknown/unauthenticated, `sf org display` also fails) stops and routes to re-auth. Step 2, gotchas, and the worked example updated. Requested by user. |
| 1.0.1   | 2026-06-05 | Added cross-tool guidance that `qx` commands (`command -v qx`, `qx org switch`) must run with the agent command sandbox disabled (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). Sandboxed, QX fails opaquely with keyring/bearer-token/log errors that look like a switch failure but are the sandbox. Requested by user. |
| 1.0.0   | 2026-06-02 | Initial release. Added QX-first org switching with Salesforce CLI target-org fallback.       |

Bumps follow semver:

- **Patch (1.0.x)** - wording, doc fixes, references-only edits
- **Minor (1.x.0)** - new switch mode, verification path, or related CLI fallback
- **Major (x.0.0)** - flow restructure, breaking change, removed capability
