# sfdx-deploy-doctor

Salesforce deploy failure recovery for `sf project deploy start`, deploy reports, and npm deploy scripts that surface Salesforce component failures.

## Quick Start

```
/sfdx-deploy-doctor
```

Ask questions like:

- "Fix the deploy failure."
- "Run deploy doctor against myorg."
- "Diagnose this `sf project deploy start` output."
- "Deploy the project and auto-fix common metadata errors."

## What This Skill Does

1. Runs or retrieves a Salesforce deploy result.
2. Runs `qx utils doctor` only when qx is available and the project contains `cumulusci.yml`.
3. Parses component failures.
4. Uses `qx qlabs error-support --error-message "<message>"` for grounded guidance when the installed qx exposes the `qlabs` command.
5. Matches failures to known metadata error patterns.
6. Applies surgical source patches.
7. Retries deploy up to five times.
8. Emits a concise success or handoff report.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.1.6 | 2026-10-14 | Noted the qx sandbox requirement in compatibility. |
| 1.1.5   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.1.4   | 2026-06-05 | Added cross-tool guidance that all `qx` commands (`command -v qx`, `qx utils doctor`, `qx qlabs error-support`) must run outside the agent command sandbox (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). Sandboxed QX keyring/log/network failures are sandbox symptoms, not a QX/QLabs fault. Requested by user. |
| 1.1.3   | 2026-05-21 | Added workspace `PROJECTS/{project}/project-state.md` tracking for deploy recovery patches and validation retries. |
| 1.1.2   | 2026-05-20 | Added deploy-recovery checkpoint and specialist QA/release handoff guidance for production-ready fix loops. |
| 1.1.1   | 2026-05-18 | Added graceful degradation when QX is installed but does not expose the `qlabs` command — continues with local diagnosis instead of treating missing QLabs as a blocker. |
| 1.1.0   | 2026-05-18 | Added optional `qx qlabs error-support --error-message "<message>"` guidance for deploy component failures when QX includes `qlabs`; kept `qx utils doctor` BRIX-only and clarified error support is advisory. |
| 1.0.0   | 2026-05-15 | Initial release adapted from the provided `sfdx-deploy-doctor` workflow; added BRIX-only `qx utils doctor` pre-pass gated by `cumulusci.yml` and split pattern library/handoff format into references. |
