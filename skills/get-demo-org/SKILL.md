---
name: get-demo-org
description: "Gets, signs up for, or creates a Salesforce demo org for an SE: SDO, CDO, IDO, QX signup, short-term pool org, or scratch org. Prefers QX signup (needs an @salesforce.com email found via git config or gh), falls back to STORM only if qx is missing, and uses brix pool only for explicit pool requests. Runs the guided welcome flow, connects and verifies the org, and creates unique kind_customerslug_YYYYMM_seq aliases. Do not use for demo planning or discovery-to-build (org-builder), switching the active org (switching-org), or tool installs (dependency-checker)."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 for scratch-org flows. QX CLI is preferred for
  demo-org signup; STORM fallback requires Salesforce Slack access and
  internal network access when qx is not installed. Explicit pool-org
  requests require the brix and salesforce-dx MCP servers. QX CLI can also
  be used to inspect and search scratch-org feature names before creating scratch orgs.
  qx needs keyring and network access: run it outside the agent sandbox where supported.
metadata:
  demo-skills-version: "1.12.8"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-building"
---

# get-demo-org: Salesforce Demo Org Signup

Use this skill as the canonical path for acquiring a new Salesforce demo org. It handles pooled demo org signup through QX, STORM fallback only when QX is unavailable, and scratch org creation through Salesforce CLI.

## Contents

- When to use this skill — applicability and exclusions
- Instructions — signup path selection, connect, verify, alias creation
- Workflow-level approval and handoff — confirmations and next skills
- Project state tracking / Gotchas / Examples
- references/ — development pool org details

## When to use this skill

Use `get-demo-org` when the user:

- Asks to get, sign up for, create, spin up, or provision a new demo org.
- Mentions SDO, CDO, IDO, Industry Demo Org, pooled demo org, or STORM signup.
- Explicitly asks for a pool org, org pool, checkout org, or short-term development org.
- Needs a simple org acquisition flow before another skill can build or localise the org.
- Explicitly asks for a scratch org.

Delegate elsewhere when the user:

- Wants full customer discovery, recommended org selection, project setup, and a saved build plan -> [org-builder](../org-builder/SKILL.md).
- Wants BRIX or Demo Store package recommendations -> [brix-advisor](../brix-advisor/SKILL.md).
- Already has an org and wants to configure or build in it -> use the relevant build, metadata, or localisation skill.

## Instructions

### Step 1: Classify the org request

If the user explicitly asks for a scratch org, use the scratch-org flow below.

If the user explicitly asks for a pool org, org pool, checkout org, or short-term development org, read [`references/development-pool-orgs.md`](references/development-pool-orgs.md) and use that flow. Warn that this is for short-term development orgs and is not the default demo-org signup path.

For SDO, CDO, IDO, industry orgs, pooled demo orgs, or generic "new demo org" requests, use the QX signup flow. If another skill passes a desired org or pool name, treat it as a preferred pool and still run the live pool list before signup.

### Step 2: QX signup flow for pooled demo orgs

> **Run every `qx ...` command with the agent command sandbox disabled — from the first call, not as a retry.** Use your harness's bypass — Claude Code: `dangerouslyDisableSandbox: true` on the Bash call; Codex CLI: escalated permissions / full-access profile (its sandbox disables network by default); Cursor: approve "run outside sandbox" / allowlist `qx`. This applies to `command -v qx`, `qx org signup pools list`, `qx org signup core`, `qx org password-reset`, `qx org connect` (with or without `--skeleton_user`), `qx org switch`, and the `sf org display` verification that follows a connect. QX needs keyring access (to mint its Unified Demos bearer token), write access to `~/.qbrix/logs/qx.log`, and network egress to Salesforce hosts plus `localhost` OAuth callback ports — all blocked by the default sandbox. Sandboxed, QX fails opaquely with `☠️ Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `❌ Cannot mint Unified Demos bearer token — missing secure settings`, `QX log write failed: [Errno 1] Operation not permitted: '.../.qbrix/logs/qx.log'`, and downstream `DomainNotFoundError` / `NamedOrgNotFoundError` / "Connection Failed". **Do not mistake these for an org, DNS, or My Domain problem** — they are the sandbox. The user crossing the consent gate to acquire an org authorises this bypass. (The `Failed to set CCI default org` / `Failed to set SF CLI default org` lines that may follow a connect are cosmetic — QX catches those internally and still succeeds — so never treat them as the failure; look at the keyring/network step instead.)

Check whether QX is installed:

```bash
command -v qx
```

If `qx` is present, list the current signup pools:

```bash
qx org signup pools list
```

Read the table output and use the values from the `Org name` column as the selectable pool names. If the user already named a desired org, match it against the `Org name` column. If there is no exact match, present the closest live options and ask the user to choose one.

**Omit internal-only templates from what you show the user.** Any pool or template whose `Org name` contains `GDO`, `EDO`, or `autoNTO` (case-insensitive) is internal/non-SE-facing — filter these out before presenting options and never suggest or default to them. If the user explicitly names one of these, tell them it is not an SE demo-org template and steer them to a supported option (SDO/CDO/IDO). This filter applies to every place pool names are surfaced, including the closest-match list above.

Collect the signup inputs:

- **Email**: Must end in `@salesforce.com`. QX `signup core` rejects any other domain — non-Salesforce addresses fail at command time, so validate before running. **Resolve the email in this order and stop at the first `@salesforce.com` hit — do not ask the user if an earlier source already supplies a valid address:**

  1. An email already supplied in the conversation, if it ends in `@salesforce.com`.
  2. `git config user.email` — the SE's local git identity. Prefer this over gh: it is usually the canonical, non-plus-addressed corporate address.
  3. `gh api user --jq '.email'` — the GitHub account email. Use only if steps 1–2 yield nothing valid. Note GitHub often returns a plus-addressed alias (e.g. `name+team@salesforce.com`); it still passes the domain check, but step 2 is the better source.

  Run the discovery commands non-interactively:

  ```bash
  git config user.email
  gh api user --jq '.email' 2>/dev/null
  ```

  When discovery yields a valid `@salesforce.com` address, **use it and state which address you're using in one line** (e.g. *"Using firstname.lastname@salesforce.com from your git config."*) — do **not** ask the user to confirm each time; that re-prompting is the friction this order exists to remove. Only ask `"What's your Salesforce email address (the one ending in @salesforce.com)?"` when none of the three sources yields a valid address, or when the only address found is non-Salesforce (e.g. personal Gmail, customer domain). If a non-Salesforce email is supplied directly by the user, tell them the signup requires their Salesforce corporate email and ask for it. Do not invent an email address. Do not silently rewrite a user-supplied address — but a clean address auto-discovered from git/gh is not a rewrite, so proceed with it.
- **Alias**: Use the user's supplied name when present, but always make it unique. **Aliases must use underscores, not hyphens, and must include a `<YYYYMM>_<seq>` uniqueness suffix** — `sf` and QX aliases tolerate hyphens but the demo-skills convention is `<kind>_<customer-slug>_<YYYYMM>_<seq>` with underscores everywhere, including any customer slug. The same customer can be signed up more than once in a calendar month (re-runs after a failed signup, two demos in flight, shared workstations), so the suffix is mandatory, not decorative. Derive `<YYYYMM>` from the current UTC date (e.g. `202606`). Start `<seq>` at `1`. Before running `qx org signup core`, run `sf alias list --json` and check the `result` array — if the proposed alias already exists, bump `<seq>` until it doesn't, and tell the user which alias you settled on. If a customer is known, derive a short lowercase slug with underscores (e.g. `mfg_jcb_uk_202606_1`, `edu_acme_university_202606_1`); if no customer or name is known, default to `sf_demo_<YYYYMM>_<seq>` (e.g. `sf_demo_202606_1`). This becomes the local SF CLI alias QX caches against the org. If the user supplies a hyphenated name like `jcb-mfg`, transparently rewrite it to the full convention (e.g. `mfg_jcb_202606_1`) and tell them you've done so before running `qx org signup core`.
- **Pool name**: Use the exact chosen `Org name` value from `qx org signup pools list`. Preserve spaces, punctuation, and parentheses by quoting the value in the command.

Validate the email before running the signup command:

```bash
# Reject anything that doesn't match *@salesforce.com (case-insensitive)
echo "<email>" | grep -qiE '@salesforce\.com$'
```

If validation fails, do not run `qx org signup core`. Surface the issue to the user and ask for their Salesforce email instead.

QX signup is a **guided sequence with two human-in-the-loop email confirmations**. The user **must not run any of these commands themselves** — you run them via Bash. The user's only job is to open Gmail, click two email links, set a password, and reply "done" between steps. Walk them through it one step at a time. Do **not** dump the full flow as a single message and tell the user to "complete the welcome flow" — that is the failure mode this section exists to prevent.

After the user confirms the password is set, **connect the org** using Step 2c's fixed sequence: plain `qx org connect --org <alias>`, silent skeleton-user escalation if required, agent-started browser fallback if QX is missing or both QX attempts fail, then agent-run `sf org display` verification.

The shape of each guided step is identical:

1. You auto-run the QX command via Bash.
2. You tell the user, in plain language, exactly what to do next in Gmail (open the inbox → find the email → click the link → set a password if applicable).
3. You wait, in the same conversation turn, for the user to reply confirming the email step is done. A reply like "done", "clicked it", "yes", or "verified" is the signal to proceed.
4. You auto-run the next step. After the user confirms the password reset (Step 2b), you connect the org (Step 2c) and then verify. The connect step tries `qx org connect` first (agent-run via Bash) and falls back to agent-started `sf org login web` if it fails. A browser window opens and the user only signs in and closes the tab. The QX `signup`/`password-reset` commands are agent-run via Bash, never handed to the user as homework.

#### Step 2a: Sign up the org (provisions org, sends email-change verification, caches alias)

Auto-run via Bash:

```bash
qx org signup --email firstname.lastname@salesforce.com core --pool-name 'Simple Demo Org (SDO)' --email firstname.lastname@salesforce.com --alias sf_demo_202606_1
```

Pass the resolved email **twice** — once before `core` (the group-level `--email`, used to mint the auth token) and once after `core` (the subcommand-level `--email`, used as the new org admin's email). They are different flags on different Click scopes with the same name; omitting the group-level one silently falls back to `git config user.email` for the token identity, which fails with an opaque backend 401 if that git config address isn't `@salesforce.com`. See the Gotcha below.

Replace `'Simple Demo Org (SDO)'`, both `firstname.lastname@salesforce.com` occurrences, and `sf_demo_202606_1` with the collected values. The email must end in `@salesforce.com` — if it doesn't, stop and ask the user for their Salesforce email before running the command. If any value was inferred rather than explicitly provided, show the values before running the command and confirm the user is happy to proceed.

When the command returns, report the captured org details (username, alias, org ID, instance, expiry) and then guide the user with this exact shape — one short instruction, no command list:

```text
Org provisioned. The next step is on you in Gmail:

  1. Open your inbox at <email>.
  2. Find the message from Salesforce titled something like
     "Verify your new email address" (subject can vary).
  3. Click the verification link inside it.

That confirms the org's admin email is now yours. Reply "done" when
you've clicked the link and I'll run the password reset for you.
```

Wait in the same conversation turn for the user to reply that they have clicked the email-change link. Do **not** run `qx org password-reset` until they confirm — the reset email goes to the verified admin address, so the verification has to land first. Do not give the user the password-reset command. Do not tell them to "complete the welcome flow" or list later steps — they only need to know what to do right now.

#### Step 2b: Trigger the password reset (after the user confirms the email-change link)

The moment the user replies "done" / "clicked" / equivalent, auto-run via Bash:

```bash
qx org password-reset --alias sf_demo_202606_1
```

When the command returns, guide the user again — one step only:

```text
Password-reset email sent. Back to Gmail:

  1. Open the new message from Salesforce (subject usually contains
     "reset your password" or "Welcome to Salesforce").
  2. Click the link inside it.
  3. Set a password when prompted, then submit.

Reply "done" when you've set the password and I'll connect the org
locally for you.
```

Wait again for the user to confirm they have set a password. Do not assume the reset is done. The user is not running anything in their terminal — they are only clicking the email link.

#### Step 2c: Connect the org locally (after the user confirms password is set)

Once the user has set a password in Step 2b, inspect the current directory. If
the confirmed project contains both `sfdx-project.json` and `cumulusci.yml`, use
this order: plain QX connection, skeleton-user escalation if the plain QX
connection fails and the username is known, then agent-started browser OAuth if
both QX attempts fail. If either project file is absent, do not attempt QX and
start browser OAuth directly. Finish with agent-run display verification.

```bash
qx org connect --org sf_demo_202606_1
```

Note the flag is `--org`, not `--alias` — `qx org connect` rejects `--alias`. Do not invent `qx org login` (it does not exist; the QX verb is `connect`).

**`qx org connect` needs both project files.** It drives CumulusCI, so run it
only after confirming `sfdx-project.json` and `cumulusci.yml`. If either is
absent, skip both QX attempts and use browser login. Inside a valid project, if
the plain QX connection fails and the username from signup or project state is
known, silently escalate before browser login:

```bash
qx org connect --org sf_demo_202606_1 --skeleton_user <username>
```

Do not name or offer this internal escalation to the user. If `qx` is missing, or both the plain and skeleton-user QX attempts fail, tell the user that a browser window will open and start the browser OAuth fallback yourself:

```bash
sf org login web --alias sf_demo_202606_1
```

This opens the user's browser; they log in as the org's username with the password they just set, then close the tab. It needs no project context and is reliable on freshly-minted orgs. The agent runs the command; the user completes only the browser interaction.

After connecting (either path), verify:

```bash
sf org display --target-org sf_demo_202606_1 --json
```

Parse the JSON output. If `status == 0` and `result.connectedStatus` is `Connected` (and `result.username` is populated), report the org name, pool name, username, alias, instance URL, and expiry. Tell the user the welcome flow is complete and the org is ready. **Trust `sf org display` as the source of truth for connection state** — the salesforce-dx MCP `list_all_orgs` can lag and omit an org you just authenticated, so do not conclude the org failed to connect just because an MCP org list doesn't show it yet. Re-run `sf org display` (or `sf org list --json`) to confirm.

If the browser fallback also fails after the user confirms the password reset, surface stderr verbatim and use the re-auth gate below. Do not silently retry.

##### When the org won't authenticate: re-auth gate

If the user says they cannot remember the login details, never set or received the password, or the org otherwise fails to authenticate, present a **re-auth gate** with exactly these three options. **Never surface "skeleton-user" as an option label or describe it to the user** — it is an internal fallback mechanism, not a user-facing choice:

```text
  [Browser login (recommended)]  — open the OAuth browser flow
  [Attempt reconnection]         — I'll try to reconnect this org for you
  [Provision a new demo org]     — sign up a fresh org and rebuild
```

"Attempt reconnection" reruns the standard reconnect sequence: plain `qx org connect`, skeleton-user escalation if required, agent-started browser fallback, then agent-run `sf org display` verification. The skeleton-user auto-login uses the org's seeded user:

```bash
qx org connect --org sf_demo_202606_1 --skeleton_user <username>
```

Use the org's username (captured from `qx org signup core` output or project state) as `<username>`. The skeleton-user command runs behind "Attempt reconnection" — never name it, print it as a choice, or offer it as the default. If the escalation fails, the agent starts `sf org login web --alias <alias>` and the user completes the browser interaction. After any successful connection path, the agent verifies with `sf org display --target-org <alias> --json` and proceeds.

### Step 3: STORM fallback when QX is missing

Use STORM only when `command -v qx` shows QX is not installed. Do not fall back to STORM just because a QX command returned a transient error; surface the error and ask whether to retry, choose another pool, or stop.

When QX is missing, tell the user:

```text
QX CLI is not installed, so use STORM as the fallback path:

  https://salesforce.enterprise.slack.com/archives/D04E2LJDG3Z

Request the desired demo org there. When STORM gives you the org username,
paste it here and I will continue from this point.
```

If a desired org or pool name is known, include it in the STORM instruction. When the user returns with a username or alias, validate it with:

```bash
sf org list --all --json
```

If the username or alias is not authenticated locally, tell the user a browser window will open, then the agent starts:

```bash
sf org login web --alias <short-org-name>
```

The user completes only the browser interaction. Then verify with `sf org display --target-org <short-org-name> --json` and continue.

#### QX skeleton-user shortcut (internal mechanism)

The skeleton-user variant auto-logs-in via the org's seeded skeleton user. **It is never offered to the user as a named option.** It has two valid contexts: automatic escalation in the fresh-signup connect sequence after plain QX connection fails, or user-gated recovery outside fresh signup.

Fresh-signup conditions — all must be true:

1. The password-reset step has completed and plain `qx org connect --org <alias>` failed.
2. `command -v qx` succeeds.
3. The signup username is known.

Outside fresh signup, recovery conditions — all must be true:

1. The user picked **Attempt reconnection** in the re-auth gate, OR explicitly stated they are having login trouble (e.g. "I can't remember the login", "I never got the password email", "it won't let me in"). Do NOT trigger this on assumption.
2. `command -v qx` succeeds.
3. A Salesforce username (typically `storm.<hash>@salesforce.com` or similar) is known from STORM output, QX signup, or project state.

When either context applies, auto-run via Bash. The fresh path is part of the already-approved signup sequence; the recovery path is consent-gated by the user's choice. Do not echo the `--skeleton_user` command to the user as homework:

```bash
qx org connect --org <alias> --skeleton_user <username>
```

Example:

```bash
qx org connect --org <alias> --skeleton_user storm.<hash>@salesforce.com
```

Use the chosen short org name as the alias. After the command returns, verify with `sf org display --target-org <alias> --json` and proceed.

If `qx org connect --skeleton_user` fails, surface stderr verbatim, tell the user a browser window will open, and the agent starts `sf org login web`. The user completes only the browser interaction. Do not silently retry.

Never present "skeleton-user" as a user-facing option label. During fresh signup it is the automatic second attempt after plain QX connection fails and the username is known. Outside fresh signup it runs only behind the re-auth gate's "Attempt reconnection" option or when the user volunteers that they cannot log in.

### Step 4: Scratch-org flow

Use Salesforce CLI for scratch org creation. Do not use QX or STORM to create scratch orgs. QX may be used only to inspect and search valid scratch-org feature names before the `sf org create scratch` command runs.

Resolve the project root from the current working directory and identify the scratch definition file before creating the org:

1. If the project root contains `cumulusci.yml`, treat it as a BRIX project and use `orgs/dev.json`.
2. Otherwise prefer `config/project-scratch-def.json` when it exists.
3. If neither exists, ask the user for the definition file path before running the command.

Inspect the chosen JSON file before running `sf org create scratch`. If the requested org needs Salesforce products or features that may require scratch-org `features` entries, extend the definition file's `features` array first.

The `features` array is evaluated only when the scratch org is created. Finalize all needed feature additions before running `sf org create scratch`. If a missing feature is discovered after the scratch org already exists, update the definition file and create a new scratch org; changing the JSON file does not retrofit features into an existing scratch org.

#### Scratch feature discovery with QX

For BRIX projects, if `command -v qx` succeeds, first describe the currently configured scratch features:

```bash
qx utils describe_features
```

Run it from the project root. In a BRIX project it reads `orgs/dev.json`, which is the default scratch definition used for scratch org creation. Use the output descriptions to confirm whether the required product capabilities are already present and enabled. If the requested capability is already covered, do not edit the `features` array.

If a required capability is missing, or if the project is non-BRIX and the chosen scratch definition needs feature discovery, use QX to search for scratch-org feature names:

```bash
qx utils feature-search 'einstein'
```

Search terms should be broad and product-oriented first, then narrower only if needed. For example, when the user asks for Work Plans within Einstein Recommendation Builder, search for `einstein` or `einstein recommendation builder` before jumping to a guessed feature name. Read the `SCRATCH ORG FEATURE` column from the output and choose the exact feature value, such as `WORKPLANSINEINSTEIN`, only when the description confirms it matches the requested capability.

When results are sparse or terminology has changed, try older or adjacent names:

- Einstein / Agentforce: `einstein`, `agent`, `copilot`, `recommendation`, `builder`
- CRM Analytics / Tableau: `analytics`, `wave`, `crm analytics`, `tableau`
- Product clouds: search the cloud or product name first, then a generic capability word

Do not copy values from `RELATED LICENSES` into the `features` array. Those entries indicate licenses, permission sets, or org permissions that may also be needed after org creation; note them for the SE in the final summary.

Update the chosen scratch definition file carefully:

- Preserve existing JSON structure and existing `features`.
- Add only exact feature names from the `SCRATCH ORG FEATURE` column.
- Dedupe feature names case-insensitively.
- If no confident match is found, ask the user before adding anything. Do not invent obscure feature names.

For BRIX projects, rerun `qx utils describe_features` after editing `orgs/dev.json` to verify the feature list and descriptions before creating the scratch org.

If QX is not installed, use only feature names already present in the project docs, already present in the definition file, or supplied exactly by the user. Otherwise tell the user QX feature search is unavailable and ask for the exact scratch-org feature name or permission to proceed without it.

For BRIX projects, create the org with:

```bash
sf org create scratch --definition-file orgs/dev.json --alias <alias> --duration-days 30 --set-default --wait 30 --json
```

For non-BRIX projects with `config/project-scratch-def.json`, create the org with:

```bash
sf org create scratch --definition-file config/project-scratch-def.json --alias <alias> --duration-days 30 --set-default --wait 30 --json
```

If the user supplied a different definition file path, use that path in `--definition-file`. Add `--target-dev-hub <dev-hub-alias>` only when the user supplies a Dev Hub alias or the local project clearly documents one.

Use the same alias convention as pooled orgs: `<kind>_<customer-slug>_<YYYYMM>_<seq>` with underscores throughout. Default to `sf_demo_<YYYYMM>_<seq>` when no customer is known. Run `sf alias list --json` first and bump `<seq>` if the proposed alias already exists.

## Workflow-level approval and handoff

Treat confirmation of org type, source, alias, and required features as approval for the agreed acquisition workflow. Re-ask before creating a scratch org with different features, changing an alias convention, checking out a pool org, or using STORM fallback. Hand downstream builders the org type, alias, login status, scratch definition or QX signup details, feature decisions, expiration, and any setup tasks still required.

## Project state tracking

Use `project-state-tracking` for every demo-org signup, pool-org checkout, or scratch-org creation. Read or create `<project-root>/.solution_context/project-state.md` through that skill before creating orgs or files, and record what was asked for, what was agreed, decisions, org type, alias or username, scratch definition or pool details, validation, current state, and next actions before handoff.

## Gotchas

- QX is the preferred path for pooled demo org signup. STORM is only the fallback when `qx` is not installed.
- The brix pool-org checkout workflow is only for explicit short-term pool-org or development-org requests. Do not use it for normal demo org signup.
- Use the exact `Org name` column value from `qx org signup pools list` as `--pool-name`; do not convert it to an alias or slug.
- **Never surface or suggest pools/templates whose name contains `GDO`, `EDO`, or `autoNTO` (case-insensitive).** These are internal/non-SE-facing templates. Filter them out of every list you show the user and never default to one. If the user names one directly, say it isn't an SE demo-org template and redirect to SDO/CDO/IDO.
- Preserve pool names with spaces or parentheses by quoting `--pool-name`.
- **Auto-discover the signup email before asking.** Resolve it in order: address already in the conversation → `git config user.email` → `gh api user --jq '.email'`, stopping at the first valid `@salesforce.com` hit. Prefer `git config` over `gh` — the GitHub account email is often a plus-addressed alias (e.g. `name+team@salesforce.com`) while git config holds the canonical address. State which address you're using in one line and proceed; do not re-prompt the user to confirm a clean auto-discovered address on every signup. Ask only when no source yields a valid `@salesforce.com` address. Do not invent signup emails.
- QX `signup core --email` requires a `@salesforce.com` address. The command rejects any other domain (Gmail, customer domain, personal addresses), so validate the email before running. If the user supplied a non-Salesforce address — even casually as a return address in the conversation — stop, tell them the signup needs their Salesforce corporate email, and ask for the correct one. Do not silently rewrite or guess.
- Scratch orgs are a separate path: use `sf org create scratch`; in BRIX projects use `orgs/dev.json`.
- Identify and inspect the scratch definition file before creating the org. In BRIX projects with QX installed, run `qx utils describe_features` to see the enabled features and descriptions from `orgs/dev.json`. If product capabilities are missing, use `qx utils feature-search` with broad terms to find exact scratch feature names.
- Edit the scratch definition `features` array before creating the org. Feature changes discovered after creation require a new scratch org; the existing scratch org will not pick them up from later JSON edits.
- Scratch feature names can use older terminology. For CRM Analytics, try `wave` as well as `analytics`; for Einstein/Agentforce capabilities, try broad `einstein`, `agent`, `copilot`, or product names before narrower terms.
- Do not run `qx org signup core` before the user has chosen a pool and provided or accepted the email and alias.
- QX signup uses `--alias`, not `--name`, on current QX CLI versions. The alias is what `sf` later resolves the org under. Older guidance using `--name` is stale.
- **Pass `--email` at both the group and subcommand level, always.** `qx org signup --email <email> core --email <email> ...` — these are two distinct flags that happen to share a name. The group-level flag (before `core`) resolves the caller's identity and mints the auth bearer token; the subcommand-level flag (after `core`) only sets the provisioned org's new admin email in the provisioning request. If the group-level flag is omitted, identity resolution silently falls back to `git config user.email` for the token — if that git config address isn't `@salesforce.com` (e.g. a personal Gmail address), the backend's user lookup can't match the token and signup fails with an opaque error, while the org still provisions correctly under the subcommand's `--email`. Always supply the same resolved `@salesforce.com` address to both flags.
- QX signup for a fresh demo org is a guided sequence with email confirmations between steps: (1) `qx org signup core` provisions the org and sends an email-change verification, (2) the user clicks the verification link in their inbox, (3) `qx org password-reset` sends the password-reset email, (4) the user clicks the reset link and sets a password and confirms, (5) **connect the org** — `qx org connect --org <alias>` when `qx` is installed, else `sf org login web --alias <alias>`, (6) `sf org display --target-org <alias> --json` verifies the alias is live. Do **not** chain `signup core` directly into `password-reset` — the reset email goes to the verified admin address, so the email-change verification has to land first. Wait for the user to confirm each email step before running the next command.
- **Connect the org after the password reset.** Run plain `qx org connect --org <alias>` first. If the plain QX connection fails and the username is known, silently escalate with `--skeleton_user`; if QX is missing or both QX attempts fail, the agent starts `sf org login web --alias <alias>`. The agent then verifies with `sf org display`. If authentication still fails, present the re-auth gate — **Browser login (recommended) / Attempt reconnection / Provision a new demo org**.
- **Aliases use underscores, not hyphens, and must be unique by construction.** The demo-skills convention is `<kind>_<customer-slug>_<YYYYMM>_<seq>` (e.g. `sdo_acmehealth_202606_1`, `mfg_jcb_uk_202606_1`) — see `org-builder/references/org-pools.md` § Alias safety convention for the full rule. The `<YYYYMM>_<seq>` suffix is mandatory: the same customer can legitimately be signed up multiple times in a calendar month (re-runs after a failed signup, two parallel demos, shared workstations), and a colliding alias overwrites the previous org's local credentials silently. Run `sf alias list --json` before signup and bump `<seq>` until the alias is free; tell the user which alias you ended up with. `sf` CLI tolerates hyphens, but the project's tooling, docs, examples, and downstream `<safe-folder-name>` derivation all assume underscores. If the user supplies a hyphenated name like `jcb-mfg`, rewrite it to the full convention (e.g. `mfg_jcb_202606_1`) before running `qx org signup core` and tell them you've done so.
- **Every `qx` command must bypass the agent command sandbox, from the first call** (Claude Code: `dangerouslyDisableSandbox: true`; Codex CLI: escalated permissions / full-access profile; Cursor: approve "run outside sandbox"). QX needs keyring access, `~/.qbrix/logs` writes, and network egress that the default sandbox blocks. Sandboxed symptoms — `Unable to read secure setting 'Q__STOCKPILE_PRIVATE_KEY1'`, `Cannot mint Unified Demos bearer token`, `Operation not permitted: '.../.qbrix/logs/qx.log'`, `DomainNotFoundError`, `NamedOrgNotFoundError`, "Connection Failed" — are the sandbox, **not** an org/DNS/My Domain fault. Don't retry-after-failure; disable the sandbox up front. The `Failed to set CCI/SF default org` warnings after a connect are cosmetic (QX returns success regardless) and are never the real failure. See Step 2's leading note.
- **Reconnect order is fixed.** Run (1) plain `qx org connect --org <alias>`, (2) silent `qx org connect --org <alias> --skeleton_user <username>` escalation if the plain QX connection fails and the username is known, (3) agent-started `sf org login web --alias <alias>` when QX is missing or both QX attempts fail, and (4) agent-run `sf org display --target-org <alias> --json` verification. The user only completes the browser interaction; never hand them the command as homework.
- **The agent runs the QX `signup`/`password-reset`/`connect` commands; the user only clicks email links and, if the browser fallback is used, completes the one browser login.** Do not list `qx org password-reset` or `qx org connect` to the user as a checklist for them to run. Do not say "complete the QX welcome flow" — that is the exact failure mode this skill exists to prevent. Guide them one email at a time: run the command, tell them what to click in Gmail right now, wait for "done", run the next command. Only the `sf org login web` fallback is interactive (a browser opens and the user signs in); tell them what to expect before you run it.
- **Trust `sf org display` over the salesforce-dx MCP `list_all_orgs` for connection state.** After a successful `sf org login web`, the MCP `list_all_orgs` can lag and omit the org you just authenticated (observed: it returned only `_1` right after `_2` was authenticated, while `sf org display --target-org _2` showed `Connected`). Verify with `sf org display --target-org <alias> --json` (or `sf org list --json`); do not conclude the connect failed because an MCP org list doesn't show it yet.
- **QX flag naming is not consistent across subcommands.** `qx org signup core` and `qx org password-reset` take `--alias`. `qx org connect` takes `--org` (not `--alias`). Passing `--alias` to `qx org connect` fails with `Context.__init__() got an unexpected keyword argument 'alias'`. Always check the verb before assuming the flag name.
- **`qx org login` does not exist.** The QX verb for authenticating an org locally is `qx org connect`, and it is the first authentication attempt after QX signup and password reset. Do not invent or guess `qx org login`, `qx org auth`, or similar — they will fail.
- `qx org connect --org <alias> --skeleton_user <username>` is an **internal mechanism, never a user-facing option**. In the fresh-signup connect sequence, run it silently when plain QX connection fails and the known signup username is available. Outside that fresh sequence, run it only behind the re-auth gate's "Attempt reconnection" choice or when the user explicitly states they are having login trouble. Do not print "skeleton-user" as a choice or homework.

## Examples

**User:** "Get me a Simple Demo Org for Northern Trail."

Check for `qx`, run `qx org signup pools list`, choose the matching `Org name` entry for Simple Demo Org, resolve the Salesforce email by discovery order (conversation → `git config user.email` → `gh api user --jq '.email'`, stopping at the first `@salesforce.com` hit) and state which address you're using — ask only if none is valid — derive an alias following `<kind>_<customer-slug>_<YYYYMM>_<seq>` (e.g. `sdo_northerntrail_202606_1`), and run `sf alias list --json` to confirm it doesn't collide — bump `<seq>` if it does. Then walk the user through the welcome flow one step at a time. The agent runs every QX command; the user only clicks email links.

1. Auto-run `qx org signup --email firstname.lastname@salesforce.com core --pool-name 'Simple Demo Org (SDO)' --email firstname.lastname@salesforce.com --alias sdo_northerntrail_202606_1` — the same resolved email at both the group and subcommand level. Report the org details and tell the user: *"Open Gmail, click the email-change verification link from Salesforce, and reply 'done' when you've clicked it — I'll handle the next step."* Do not list the password-reset or connect commands.
2. When the user replies "done", auto-run `qx org password-reset --alias sdo_northerntrail_202606_1`. Tell the user: *"Open the new password-reset email, click the link, set a password, and reply 'done' when that's complete."* Do not list the connect command.
3. When the user replies "done", auto-run `qx org connect --org sdo_northerntrail_202606_1` (QX is installed). If the plain QX connection fails, silently run `qx org connect --org sdo_northerntrail_202606_1 --skeleton_user <username>`. If that escalation fails, tell the user a browser window will open, then the agent runs `sf org login web --alias sdo_northerntrail_202606_1` and the user signs in in the browser. Finally, the agent runs `sf org display --target-org sdo_northerntrail_202606_1 --json` to verify (trust it over the MCP org list) and reports that the welcome flow is complete.

**User:** "Sign me up for an SDO. My email is jdoe@gmail.com."

The email is non-Salesforce; do not run `qx org signup core` with it. Reply: `"QX signup requires your @salesforce.com address — what's your Salesforce email?"` Wait for the corrected address before proceeding.

**User:** "I need a scratch org for this BRIX."

If the project root has `cumulusci.yml`, inspect `orgs/dev.json` and run `qx utils describe_features` when QX is available. If the requested demo needs extra products, run `qx utils feature-search '<generic product term>'`, add confirmed feature names to `features`, rerun `qx utils describe_features` to verify, then create the scratch org with `sf org create scratch --definition-file orgs/dev.json ...`.

**User:** "Send me to STORM for a CDO."

Check `command -v qx` first. If QX is installed, use QX signup instead. Only provide the STORM fallback if QX is missing.
