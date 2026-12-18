---
name: sfdx-deploy-doctor
description: "Diagnoses and auto-fixes failed Salesforce metadata deploys: parses component failures, matches known error patterns, patches source files surgically, retries up to five times, and reports unresolved failures. Use when sf project deploy start, sf project deploy report, or an npm deploy script fails with component failures, or when the user asks to fix the deploy, run deploy doctor, or diagnose a Salesforce deploy. Optionally uses qx qlabs error-support, and qx utils doctor only for BRIX projects with cumulusci.yml."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and an authenticated target org. QX CLI is
  optional: qx qlabs error-support may be used for grounded deploy-error
  guidance in any project when the installed qx exposes the qlabs command;
  qx utils doctor is BRIX-only and must only be used when cumulusci.yml
  exists in the project root.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.1.6"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "deployment"
---

# sfdx-deploy-doctor: Salesforce Deploy Recovery

You diagnose failed Salesforce metadata deploys and apply narrow, known-safe source fixes before retrying.

## Contents

- When to use this skill — failed-deploy triggers
- Instructions — parse failures, match patterns, patch, retry loop, and report
- Fix scope — which kinds of fixes are allowed
- Workflow-level approval and specialist handoff — when to pause for approval or hand off
- Project state tracking — recording progress in project state
- Gotchas — known pitfalls
- Examples — sample deploy failures and fixes
- Bundled files — README.md, references/pattern-library.md (known error patterns), references/handoff-report.md (unresolved-failure report format)

## When to use this skill

Use `sfdx-deploy-doctor` when:

- `sf project deploy start` fails with `Status: Failed` and `Component Failures`.
- `sf project deploy report` shows metadata component failures.
- An `npm run *:deploy` script fails because the underlying Salesforce deploy failed.
- The user says "fix the deploy", "run deploy doctor", "diagnose this deploy", or similar.

Do not use for:

- Runtime Apex errors or debug log analysis.
- Apex test failures where metadata deployed but tests failed.
- Org login, auth, network, or CLI installation problems.
- Non-Salesforce deployment systems.

## Instructions

1. Confirm the deploy command, target org alias, and source directory. Default source directory is `force-app` or `force-app/main/default` when present.
2. Run the deploy or retrieve the latest report:
   - `sf project deploy start --source-dir force-app --target-org <alias> --wait 10`
   - or `sf project deploy report --use-most-recent --target-org <alias>`
3. If the project root contains `cumulusci.yml` and `qx` is available, run `qx utils doctor` before manual pattern fixes. Do not run `qx utils doctor` in non-BRIX projects. Review and summarize any file changes it makes before retrying deploy. **Run every `qx` command outside the agent command sandbox** (in Claude Code set `dangerouslyDisableSandbox: true`; in Cursor/Codex use the equivalent run-without-sandbox affordance) — this applies to `command -v qx`, `qx utils doctor`, and `qx qlabs error-support` below. QX needs keyring access, `~/.qbrix/logs` writes, and network egress the default sandbox blocks; sandboxed it fails with `Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `Cannot mint Unified Demos bearer token`, or `Operation not permitted: '.../.qbrix/logs/qx.log'`. Treat those as sandbox symptoms, not a QX/QLabs fault.
4. Parse the `Component Failures` table. Extract Type, Name, Problem, and any file path or line/column detail.
5. If `qx` is available and the installed QX exposes the `qlabs` command, run `qx qlabs error-support --error-message "<problem>"` for each unique, meaningful failure problem before manual pattern fixes. Use the exact deploy error text when practical, but redact access tokens, session IDs, passwords, and customer secrets. Treat the QX output as grounded diagnostic guidance, not automatic permission to patch unrelated files. If the command fails with `No such command 'qlabs'` or equivalent, note that QLabs is unavailable in this QX install and continue with the local pattern library; do not block deploy recovery.
6. Load `references/pattern-library.md` and match each failure to a known pattern. Use any QX error-support guidance to choose between matching patterns or to improve the handoff when no local pattern matches.
7. Patch only the affected source files. Preserve indentation and make the smallest viable change.
8. Show a concise patch summary or diff summary before the next retry.
9. Retry the deploy.
10. Repeat until deploy succeeds, the same error repeats for the same file, an unknown pattern appears, or five iterations are reached.
11. Report final status. If stopping early, use the handoff format in `references/handoff-report.md`.

### QX error-support usage

Use this command when QX is installed, the `qlabs` command is available, and a deploy failure message is available:

```bash
qx qlabs error-support --error-message "REQUIRED_FIELD_MISSING:Required fields are missing: [Fieldname__c]:FieldName__c"
```

Rules:

- Run it once per unique normalized failure `Problem`, not once per repeated component row.
- Prefer the `Problem` text from the component failure table. Include component type/name only if the problem text is too vague.
- Quote the error message so punctuation, spaces, and brackets are preserved.
- Do not run it with secrets or full logs that contain credentials. Redact sensitive values first.
- Do not let QX advice override local source inspection. Read the affected file before patching.
- If QX returns `Error: No such command 'qlabs'`, skip QX error-support for the rest of the session and continue with local diagnosis. Some QX installs include `utils` but not `qlabs`.

## Fix scope

Allowed automatic patch locations:

- `force-app/main/default/**`
- `force-app/**` when the project uses a nonstandard package directory
- The setup script, `package.json`, `Makefile`, GitHub Actions workflow, or scratch definition file that invokes `sf community create` for the URL-prefix pattern
- Files changed by `qx utils doctor`, but only when `cumulusci.yml` exists and qx is available

Ask before editing anything else.

## Workflow-level approval and specialist handoff

Treat the SE's approval of a deploy-recovery plan as approval for iterative local diagnosis, surgical source patches, and validation retries within the named deployment scope. Re-ask before expanding scope, touching unrelated metadata, running destructive data commands, committing, or pushing. Hand off stubborn failures with component errors, attempted fixes, remaining hypotheses, target org, commands run, and the next QA or release specialist owner.

## Project state tracking

Use `project-state-tracking` for every deploy recovery that patches source or runs validation retries. Read or create `<project-root>/.solution_context/project-state.md` through that skill before patching files, and record what was asked for, what was agreed, deploy command, target org, failures, fixes attempted, files touched, validation, current state, and next actions before handoff.

## Gotchas

- Use `sf`, not legacy `sfdx`, for deploy commands.
- Do not skip validation, bypass hooks, commit, push, or open issues.
- Do not apply speculative fixes. If a pattern does not match, stop with a handoff report.
- Do not add duplicate XML elements. Read the source file before inserting anything.
- If two consecutive iterations produce the same error for the same file, stop. The pattern likely does not apply.
- Cap retry loops at five iterations.
- Some fixes remove metadata that must be configured post-deploy in Setup. Call that out in the summary.
- QX CLI doctor is BRIX-only here: never run `qx utils doctor` unless `cumulusci.yml` is present in the project root.
- QX error support is advisory and can be used in any project when the installed `qx` has `qlabs`. It does not expand the automatic patch scope.
- Some QX installs include `qx utils` but not `qx qlabs`; treat missing `qlabs` as a graceful degradation, not a deploy-doctor failure.

## Examples

**User:** "Deploy the project to myorg."

Run the deploy. If it fails with component failures, run deploy doctor. In a BRIX project with `cumulusci.yml` and qx available, run `qx utils doctor`, summarize its changes, retry, then parse remaining failures. If qx includes the `qlabs` command, ask `qx qlabs error-support` for guidance on each unique remaining problem, then apply known patterns if they match.

**User:** "Fix this deploy failure: Element isApplicableToScriptSrc invalid at this location in type CspTrustedSite."

Run `qx qlabs error-support` with the error text when qx includes the `qlabs` command, then load the pattern library, remove the unsupported element from the affected `cspTrustedSite-meta.xml`, show the patch summary, and retry the deploy. If `qlabs` is unavailable, skip QX guidance and use the local pattern library.

**User:** "npm run scratch:deploy failed."

Inspect the script to find the underlying `sf project deploy start` command, run or report the deploy, then diagnose component failures with the pattern library.
