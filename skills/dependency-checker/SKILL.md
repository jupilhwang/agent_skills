---
name: dependency-checker
description: "Use this skill when the user asks to check, verify, install, or bootstrap the prerequisites for the NextGen Demos toolchain — Salesforce CLI v2 (`sf`), QX CLI (`qx`), the demo skills library, and the demo subagent plugins. Triggers on \"check my dependencies\", \"do I have everything installed\", \"install qx\", \"install sf cli\", \"install the demo skills\", \"set up my machine for nextgen demos\", \"bootstrap nextgen\", and similar setup intents. Also use this skill when another skill reports that sf or qx is not installed. The skill verifies presence and version of each dependency, reports what is installed and what is missing, and — when the user asks to install — recommends the NextGen Demos One-Stop Setup bootstrap command. Do not use for committing or pushing code (use git-commit-push), for acquiring demo orgs (use get-demo-org), or for orchestrating end-to-end org build (use org-builder)."
license: MIT
compatibility: >
  Requires a POSIX shell (bash or zsh) on macOS or Linux. Network access is
  required to run the bootstrap installer. The skill itself only reads local
  state; the bootstrap step downloads from
  nextgen-distribution-39906f323e6d.herokuapp.com and the user must explicitly
  consent before any install command runs.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.0.4"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "workflow"
---

# dependency-checker: NextGen Demos Toolchain Setup and Verification

## Contents

- **When to use this skill** — checking or installing sf, qx, demo skills, and subagent plugins
- **Modes** — check-only versus install/bootstrap
- **What gets checked** — dependencies and version requirements
- **Process** — step-by-step verification
- **One-Stop Setup** — the NextGen Demos bootstrap command and consent rules
- **Output format** — dependency check report layout
- **Recommendation** — next-step advice based on results
- **Routing from other skills** — how other skills trigger this check
- **Project state tracking** — recording results
- **Gotchas / Examples** — pitfalls and sample requests
- **README.md** — additional overview

Verify that a Sales Engineer's machine has the dependencies the demo skills
library expects. When something is missing, route to the NextGen Demos One-Stop
Setup bootstrap so the SE can install everything from a single command instead
of chasing five separate installers.

## When to use this skill

Use `dependency-checker` when:

- The SE asks "what do I need installed?", "check my dependencies", "am I set
  up for nextgen demos?", or runs `/dependency-checker`.
- The SE asks to install or bootstrap the toolchain ("install qx", "install
  sf cli", "set up my machine", "bootstrap nextgen demos").
- Another skill cannot proceed because a CLI it depends on is missing or the
  wrong version. In that case, *that* skill should hand off here with a short
  explanation of what was missing.

Do **not** use this skill for:

- Acquiring a demo org — that is `get-demo-org`.
- Running an org build — that is `org-builder`.
- Committing or pushing code — that is `git-commit-push`.
- Updating already-installed dependencies in routine maintenance — the bootstrap
  is idempotent and safe to re-run, but if the SE is just looking for "the
  latest sf version", point them at `sf update` and stop.

## Modes

The skill operates in three explicit modes. Confirm which mode the SE wants
before running anything.

| Mode             | What it does                                                                              | When to choose it                                                |
| ---------------- | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| `check`          | Read-only verification. Reports installed versions and missing items. No installs.        | Default. Always run this first on a new machine or new session. |
| `install-missing`| Runs `check`, then offers the bootstrap to fill gaps.                                      | The SE wants to fix gaps without thinking about which installer. |
| `install-all`    | Runs the bootstrap directly, even if everything appears installed (idempotent reinstall). | The SE explicitly asked to (re)install everything.               |

If the user's request is ambiguous, ask which mode. Default to `check`.

## What gets checked

Run each probe and capture the result. If a command is missing, the shell
returns non-zero — record that as **not installed**, do not error out.

| Dependency               | Probe                                | Why it matters                                                                  |
| ------------------------ | ------------------------------------ | ------------------------------------------------------------------------------- |
| Salesforce CLI v2 (`sf`) | `sf --version`                       | Required by every skill that touches metadata, orgs, or deploys                  |
| QX CLI (`qx`)            | `qx --version`                       | Required by `get-demo-org` for SDO/CDO/IDO signup and pool checkout              |
| Node.js                  | `node --version`                     | Required by `npx skills add` and by `sf` plugins                                 |
| `npx`                    | `npx --version`                      | Required to install the cross-agent skills via the Agent Skills standard         |
| Git                      | `git --version`                      | Required by `git-commit`, `git-commit-push`, and any GitHub-backed skill         |
| GitHub CLI (`gh`)        | `gh --version`                       | Required by some agent plugins; also recommended for VPN-gated repo access      |
| Python 3                 | `python3 --version`                  | Required for repo validation tooling (`tools/validate_skills.py`)               |
| Demo Skills installed    | `npx skills list 2>/dev/null \| grep -c sfdc-qbranch-emu/nextgen-demos-ai-skills` | Confirms the npx channel; a count of 0 is also the plugin-only result, so check the plugin row before reporting skills missing |
| Demo Skills plugin installed | `claude plugin list 2>/dev/null \| grep -c demo-skills` (Claude Code only) | Confirms the plugin channel; either this or the npx row passing means skills are installed |
| VPN reachability         | `curl -fsS -o /dev/null -w "%{http_code}" https://github.com/sfdc-qbranch-emu --max-time 5` | The repo is internal — no VPN, no install |

For each probe, report **installed (version)**, **installed (version unknown)**,
or **not installed**. Do not invent versions. If `sf --version` fails because
the binary isn't on the PATH, the answer is "not installed", full stop.

## Process

1. Resolve the mode (`check`, `install-missing`, `install-all`). Ask if
   ambiguous; default to `check`.
2. Run every probe in the table above. Capture stdout and exit code.
3. Build a summary table. Group results into:
   - **OK** — installed, version recognised
   - **Stale** — installed but below a known-good floor (sf v2 only — reject
     legacy `sfdx`)
   - **Missing** — not installed
4. If mode is `check`, print the table and stop. Suggest the SE run the
   skill again with `install-missing` if anything is missing.
5. If mode is `install-missing` and there are gaps, present the One-Stop
   Setup command (see "One-Stop Setup" below) and ask for explicit consent
   before running. Never run it without consent.
6. If mode is `install-all`, present the same command, ask for explicit
   consent, and run it.
7. After any install path completes, re-run all probes and report the
   delta — what is now present that was missing before, and anything still
   not installed.

## One-Stop Setup

When the SE consents to install, recommend the **NextGen Demos One-Stop
Setup**. This is a single bootstrap script that installs `sf`, `qx`, the demo
skills library, and the demo subagent plugins idempotently.

### macOS / Linux

```bash
curl -fsSL https://nextgen-distribution-39906f323e6d.herokuapp.com/bootstrap_nextgen | bash
```

### Windows

The One-Stop Setup is currently macOS / Linux only. On Windows, use WSL2 and
run the bash command above from inside the Linux shell. Native PowerShell
support is not provided — flag this and stop, do not improvise an alternative.

### What the bootstrap does

- Installs Homebrew if missing (macOS)
- Installs Salesforce CLI v2 (`sf`)
- Installs QX CLI (`qx`)
- Installs Node.js LTS if missing
- Runs `npx skills add forcedotcom/afv-library --all`
- Runs `npx skills add sfdc-qbranch-emu/nextgen-demos-ai-skills --all`
- Adds the `nextgen-demos-ai-subagents` Claude Code marketplace and installs
  the four category plugins (`sf-demo-strategy`, `sf-pre-sale`,
  `sf-design-build`, `sf-post-sale`)

It is safe to re-run — each step is a no-op when already satisfied.

### Consent before piping curl to bash

Always show the SE the exact command before running it. Never run it
silently. If they decline, stop and report which dependencies remain missing
so they can install manually.

## Output format

Always produce a Markdown summary the SE can paste into Slack or a ticket:

```markdown
# NextGen Demos Dependency Check — <ISO date>

| Dependency             | Status        | Version        |
| ---------------------- | ------------- | -------------- |
| Salesforce CLI (`sf`)  | ✅ Installed  | `@salesforce/cli/2.x.y` |
| QX CLI (`qx`)          | ❌ Missing    | —              |
| Node.js                | ✅ Installed  | `v20.11.0`     |
| Git                    | ✅ Installed  | `2.43.0`       |
| GitHub CLI (`gh`)      | ⚠️ Missing    | —              |
| Python 3               | ✅ Installed  | `3.11.7`       |
| Demo Skills            | ✅ Installed  | (npx)          |
| Demo Subagents         | ❌ Missing    | —              |
| VPN reachability       | ✅ OK         | github.com/sfdc-qbranch-emu reachable |

## Recommendation
Run the NextGen Demos One-Stop Setup to fill the gaps:

​```
curl -fsSL https://nextgen-distribution-39906f323e6d.herokuapp.com/bootstrap_nextgen | bash
​```
```

Use the ✅ / ⚠️ / ❌ symbols consistently — they read at a glance.

## Routing from other skills

When a sibling skill cannot proceed because a CLI is missing, the sibling skill
should:

1. Stop the failing flow.
2. Print a one-line gap summary ("`qx` is required for QX signup but is not
   installed").
3. Recommend the SE run the `dependency-checker` skill (`/dependency-checker`
   or "check my dependencies"), which will route to the One-Stop Setup.

This skill is the **single canonical place** that owns the install advice. No
other skill should embed a copy of the bootstrap curl command — they should
defer here so that, when the bootstrap URL or installer behaviour changes, only
this skill needs editing.

## Project state tracking

If an explicit project root or a current-directory project marker resolves a
project, use `project-state-tracking` to record:

- The dependency check timestamp
- Which dependencies were missing
- Whether the bootstrap was offered and whether the SE consented
- The post-install delta

Do not treat a workspace `PROJECTS/` directory or enclosing Git repository as
proof of an active project. If no project root is resolved, skip state tracking:
this is a machine-level operation, not a project-level one.

## Gotchas

Non-obvious environment facts that bite users:

- **`sfdx` is not `sf`.** Salesforce CLI v2 ships as `sf`. The legacy `sfdx`
  binary may still be on the PATH from an old install — that does not satisfy
  the v2 requirement. If `sf` is missing but `sfdx` is present, report it as
  **stale**, not OK, and recommend the bootstrap.
- **`qx --version` exits non-zero on some QX builds.** If `qx --help` succeeds
  but `qx --version` does not, report as **installed (version unknown)**.
- **Run `qx` probes outside the agent command sandbox.** In Claude Code set
  `dangerouslyDisableSandbox: true` on the `qx --version` / `qx --help` Bash call;
  in Cursor/Codex use the equivalent run-without-sandbox affordance. Sandboxed,
  `qx` can emit `Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'` or
  `Operation not permitted: '.../.qbrix/logs/qx.log'` and look broken or missing
  when it is actually installed and working. Do not report `qx` as missing on the
  strength of sandbox noise — re-probe with the sandbox disabled first.
- **`npx skills list` is verbose.** Pipe through `grep -c` to count matches
  rather than parsing the full output. `grep -c` exits 1 when the count is 0;
  that means "not found", not a failed command.
- **VPN required.** The `sfdc-qbranch-emu` GitHub org is internal. If the VPN
  reachability probe fails, every other "installed via npx" check is suspect
  because the next install attempt will also fail. Surface VPN failures
  prominently.
- **Bootstrap is idempotent.** The user will sometimes ask "will running this
  break my existing sf install?" — the answer is no, the script no-ops on
  satisfied dependencies. State this when offering the command.
- **Never pipe curl to bash without consent.** Even though the source is a
  Salesforce-internal Heroku app, always show the URL and ask before running.
  Some SEs are on locked-down corporate machines where this requires manual
  approval.
- **Claude Code plugin checks only work in Claude Code.** `claude plugin list`
  is unavailable in Cursor or other agents. If `claude` is not on the PATH,
  report the demo-subagents check as **not applicable in this environment**,
  not as missing.

## Examples

**SE:** "Am I set up for nextgen demos?"

→ Run mode `check`. Probe everything. Print the summary table. If anything
is missing, suggest re-running with `install-missing`.

**SE:** "Install everything I need."

→ Run mode `install-all`. Show the bootstrap command. Ask for consent. Run
the bootstrap. Re-probe and report the delta.

**SE:** (after `org-builder` failed because `qx` wasn't on PATH) "QX isn't
installed, what now?"

→ Run mode `install-missing`. Report `qx` as missing (and anything else).
Offer the One-Stop Setup. After install, re-probe and confirm `qx` is
present so `org-builder` can resume.

For version history, see [`README.md`](README.md#version-history).
