# dependency-checker

Verify and bootstrap the NextGen Demos toolchain — `sf`, `qx`, demo skills, and
demo subagent plugins — from a single skill.

## Quick Start

```
/dependency-checker
```

Ask questions like:

- "Am I set up for nextgen demos?"
- "Check my dependencies."
- "Install qx and sf cli for me."
- "Bootstrap the nextgen demos toolchain."

## What this skill does

1. Probes the local machine for each dependency the demo skills library needs
   (`sf`, `qx`, Node.js, `npx`, Git, `gh`, Python 3, the demo skills install,
   the demo subagents install, and VPN reachability).
2. Reports installed versus missing in a Markdown table.
3. When the user consents, recommends and runs the **NextGen Demos One-Stop
   Setup** bootstrap to fill any gaps in one command.

The skill operates in three modes — `check` (default, read-only),
`install-missing` (probe then offer the bootstrap), and `install-all` (offer
the bootstrap unconditionally). All install paths require explicit user
consent.

## Why this skill exists

Before this skill, every sibling skill (`org-builder`, `get-demo-org`,
`metadata-generator`, etc.) had to either embed its own copy of the install
advice or fail with a cryptic "command not found" error. This skill is the
single canonical owner of the install advice: when the bootstrap URL or
installer behaviour changes, only this skill needs editing, and every other
skill routes here.

## The bootstrap

```bash
# macOS / Linux
curl -fsSL https://nextgen-distribution-39906f323e6d.herokuapp.com/bootstrap_nextgen | bash
```

The bootstrap installs Homebrew (macOS), `sf`, `qx`, Node.js, the cross-agent
demo skills via `npx skills add`, and the four demo subagent plugins
(`sf-demo-strategy`, `sf-pre-sale`, `sf-design-build`, `sf-post-sale`). It is
idempotent — safe to re-run.

Windows is supported via WSL2 only; native PowerShell is out of scope.

## Design notes

- **No bundled scripts.** Per the repo convention, this skill expresses the
  workflow in prose plus inline shell probes. The bootstrap itself is hosted
  externally at the Heroku URL — this repo does not vendor a copy.
- **Read-only by default.** Mode `check` never installs anything. The agent
  must ask for consent before running `install-missing` or `install-all`.
- **Consent before piping curl to bash.** The skill always shows the exact
  command before running, even though the source is a Salesforce-internal
  Heroku app. Some SEs are on locked-down machines.
- **Routing target, not a routing source.** Other skills route *here* when a
  CLI is missing. This skill does not delegate to others.

## Version history

| Version | Date       | Highlights                                                                                          |
| ------- | ---------- | --------------------------------------------------------------------------------------------------- |
| 1.0.4 | 2026-10-15 | Skills-installed check passes on either channel (npx or plugin); fixed the plugin probe name to `demo-skills`; documented `grep -c` exit code. |
| 1.0.3   | 2026-10-14 | Python 3 probe now cites repo validation tooling; the retired Claude Code installer is no longer referenced. Narrowed the description so it no longer triggers on any tool failure. |
| 1.0.2   | 2026-08-27 | Replaced the stale workspace `PROJECTS/` tracking criterion with explicit/current project-root indicators. |
| 1.0.1   | 2026-06-05 | Added a gotcha that `qx --version` / `qx --help` probes must run outside the agent command sandbox (Claude Code `dangerouslyDisableSandbox: true`, Codex escalated/full-access, Cursor run-outside-sandbox). Sandboxed, QX emits keyring/log errors and can look broken or missing when it is installed and working — do not report `qx` missing on sandbox noise; re-probe with the sandbox disabled. Requested by user. |
| 1.0.0   | 2026-05-27 | Initial release. Three modes (check, install-missing, install-all). Probes for sf, qx, Node.js, npx, Git, gh, Python 3, demo-skills install, demo-subagents install, and VPN reachability. Recommends the NextGen Demos One-Stop Setup bootstrap when gaps are detected. |

Bumps follow semver:

- **Patch (1.0.x)** — wording, doc fixes, references-only edits
- **Minor (1.x.0)** — new probe, new mode, new dependency
- **Major (x.0.0)** — flow restructure, breaking change to the consent model or bootstrap URL contract

Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table —
see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync
rule.

## Related documentation

- [`SKILL.md`](SKILL.md) — agent-facing spec
- [Root `AGENTS.md`](../../AGENTS.md) — repo-wide conventions for skill authoring
- [Root `README.md`](../../README.md) — public-facing skill index
- [Agent Skills specification](https://agentskills.io/specification) — the cross-agent standard this skill conforms to
