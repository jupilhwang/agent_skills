---
name: heroku-team-deploy
description: "Creates and deploys a Heroku app for a team in a private space using standard team defaults (Fir generation, dyno-1c-0.5gb, private-0 Postgres, private-3 Key Value Store, shared Kafka where possible), with optional email-allowlist authz stored in Postgres. Use when the user wants to build, create, deploy, push, release, or ship a Heroku app and the target team/private space is not fully specified; collects both values on every invocation and drives the heroku CLI end to end."
user-invocable: true
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, AskUserQuestion
argument-hint: <app description>
---

# Heroku Team Deploy

You are creating and deploying a Heroku application for a team, into a private space, using this team's standard defaults.

## Contents

- Step 1 — collect deploy targets (team and private space) every invocation
- Step 2 — determine context (new vs existing app)
- Steps 3-5 — new app: compute name, plan, generate files, create in Heroku
- Step 6 — existing app update flow
- Step 7 / 7.5 — validate, then auto-lock the app (least privilege)
- Steps 8-9 — report result and closing note on unlocking
- Guardrails / User Request

**Transport: `heroku` CLI via Bash. Do NOT use the Heroku MCP server.**

The Heroku MCP server is unreliable on federated / SSO Heroku accounts (calls hang indefinitely; `authorizations:create` is blocked). This skill drives everything through the `heroku` CLI directly. Do not call any `mcp__heroku__*` tool — even as a fallback.

CLI prerequisite: run `heroku whoami` before the first mutating command. If it errors, stop and tell the operator to `heroku login` (or set `HEROKU_API_KEY`), then re-invoke. On federated accounts, `heroku auth:token` works; `authorizations:create` does not — do not attempt it.

Reading the surrounding project (its language, framework, existing files, `$ARGUMENTS`) with local tools (Read/Glob/Grep/Bash for read-only inspection) is expected.

**Team constant — SSO email header:** `X-Forwarded-User`

When a user signs in, Okta SSO inserts their email into this request header, and the authz check (Step 4) reads it. Trusting it relies on Okta overwriting any copy of the header sent by the browser.

---

## Step 1 — Collect deploy targets (ALWAYS, every invocation)

Before doing anything Heroku-side, ask the operator to type in the two deploy targets as free-form text. Do NOT use `AskUserQuestion` / dropdowns for these — the team has ~17 teams and many private spaces, so a picker doesn't fit; the operator must type the exact names. The operator invoking this skill already knows their team and private space — just prompt them to enter each. Do this even if the values appear in `$ARGUMENTS` — always confirm interactively, and never reuse values from a prior turn in the same conversation.

Post a single message asking the operator to reply with both values, in this exact format, before continuing:

```
Before I create anything, please reply with the two deploy targets on separate lines:

Team: <your Heroku team name — exact slug, not a display name>
Private space: <target Heroku private space name>
```

Then wait for the operator's reply. Parse the two values out of it verbatim (do not normalize case, do not "helpfully" correct spelling — pass them through as typed, minus surrounding whitespace).

If either is missing, blank, or ambiguous in their reply, stop and ask again for just the missing value(s) as free-form text. Do not proceed on partial inputs and do not infer or guess missing values. Do not offer a dropdown fallback.

Echo the two captured values back in a single sentence before continuing, e.g. *"Creating in private space `<space>` for team `<team>`."*

---

## Step 2 — Determine context

**Default assumption:** the skill is creating a **NEW Heroku app** and deploying the code in the current working directory to it. This is the common case — the operator has local code (any state: freshly scaffolded, existing repo, work-in-progress) and wants a fresh Heroku app in the target private space.

The presence or absence of `Procfile` / `app.json` locally does **not** mean the Heroku app already exists — it only tells you what files you still need to generate (Step 4). Do not use local files as a signal to skip app creation.

**Run the update flow (Step 6) only if the operator explicitly says so** — e.g. "update the existing app", "redeploy to `<name>`", or the invocation clearly names an existing Heroku app to modify. When unsure, ask a single yes/no via `AskUserQuestion`: *"Create a new Heroku app, or update an existing one?"* — default the flow to **new app**.

For the new-app flow, inspect the working directory (read-only) so Step 4 knows what to generate vs. leave alone:

```bash
ls Procfile app.json requirements.txt package.json 2>/dev/null
```

Note which standard files already exist and which are missing. Do not modify anything yet.

---

## Step 3 — NEW app: compute name, then plan the build

### 3a — Choose the app name (operator's choice, or the team default)

Ask the operator for an app name. If they don't give one, use the team default:

    <username>-demo-<MMDDYYYY>

Where:
- `<username>` is the **local-part of the operator's Heroku email** (everything before `@`), lowercased, with any non-alphanumeric character replaced by `-`, consecutive hyphens collapsed, leading/trailing hyphens stripped, and truncated to 16 characters max (Heroku caps app names at 30 chars total; `-demo-MMDDYYYY` is 14).
- `demo` is a literal string.
- `<MMDDYYYY>` is **today's date** as two-digit month + two-digit day + four-digit year, with **no separators**.

**Example:** operator `operator@example.com` running on 2026-07-22 → `brust-demo-07222026`.

The default is how the team tracks apps back to the operator who created them, so always compute it first and offer it.

To compute the default:

1. **Fetch the operator's email** via `heroku whoami`. If that fails, fall back to `git config user.email`; last resort, call `AskUserQuestion` with one question — *"What is your Heroku account email?"* — using two placeholder options and relying on the "Other" free-form path for the real value.
2. **Sanitize the local-part** (everything before `@`): lowercase, replace `[^a-z0-9]` with `-`, collapse runs of `-`, strip leading/trailing `-`, truncate to 16 chars.
3. **Fetch today's date** via Bash: `date +%m%d%Y`. **Do NOT hardcode a date** and do not carry over a date from a prior turn — always read it fresh from the system.
4. **Compose:** `<sanitized-username>-demo-<MMDDYYYY>`.

Then ask for the name as free-form text — a name is typed, not picked, so no `AskUserQuestion`. Show the computed default in the prompt:

```
What should the app be called? Reply with a name, or reply "default" (or leave it blank) to use `<computed-default>`.
```

- **Blank, "default", or an equivalent ("use the default", "that's fine"):** use the computed default.
- **A name:** trim surrounding whitespace and check it against `^[a-z][a-z0-9-]{1,28}[a-z0-9]$` (Heroku's rule: 3–30 characters, lowercase letters, digits, and hyphens, starting with a letter and not ending with a hyphen). If it fails, say why and ask again — do not lowercase, truncate, or otherwise "fix" it yourself.
- **A typo in the default** (they flag their email/username is wrong): re-run the steps above and ask again.

Echo the chosen name back, noting whether it's custom or the default, e.g. *"App name: `brust-demo-07222026` (team default)."*

**Collisions:** if Step 5a returns "name already taken":
- **Default name** (e.g. same operator, same day, second app): retry by appending `-2`, then `-3`, etc. No random suffixes, no timestamp hacks.
- **Custom name:** don't add a suffix. Tell the operator the name is taken and ask for another one (or "default").

**This convention applies to NEW apps only.** Do not rename existing apps in the Step 6 update flow — they already have names.

### 3b — Ask whether the app needs authz (email allowlist)

The space's SSO (`auth.herokuapp-internal.com`) decides who can sign in; it does not decide who can use a given app. When an app should be open only to specific people, their emails go into an `authorized_users` table in the app's Postgres, and the app checks each request's SSO email against it. These people only use the app — they don't get Heroku access to it.

Ask via `AskUserQuestion`, one question:

- **Question:** "Does this app need authz (only specific people can use it)?"
  **Header:** `Authz`
  **Options:** `Yes — restrict to an email list` and `No — anyone who passes SSO`.

**If No:** record "off" and move on to Step 3c.

**If Yes:** ask for the list as free-form text — it's a list, not a choice, so no picker:

```
Reply with the emails that should have access, one per line or comma-separated.
```

Then:

1. Split the reply on commas, whitespace, and newlines. Trim each entry, lowercase it, and drop duplicates.
2. Check each entry against `^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$`. List any that fail and ask for corrections — do not silently drop or "fix" them. This check also keeps quotes out of the SQL in Step 5e, so do not loosen it.
3. Add the operator's own email (from `heroku whoami`, Step 3a) if it's missing, so they can't lock themselves out of their own app. Say that you added it.
4. Echo the final list back with its count, e.g. *"Authz on — these 4 emails can use the app: …"*.

Authz needs Postgres: when authz is on, Postgres is on too, and Step 5d does not ask about it.

### 3c — Create TODO plan

Create a TODO plan with 8–12 items covering architecture, files to create, add-ons needed, config vars, and deploy. Present it and get user approval before generating files. In the plan, explicitly call out the team defaults and the authz choice so the operator can see them:

- **App name:** `<chosen in Step 3a>` — custom, or the default e.g. `brust-demo-07222026`.
- **Generation:** Fir (private space required — already captured in Step 1).
- **Web dyno size:** `dyno-1c-0.5gb` (Fir Classic).
- **Authz:** email allowlist (`<N>` emails, from Step 3b) in Postgres (`authorized_users`), checked by the app — or "off".
- **Postgres:** `heroku-postgresql:private-0` — *required if authz is on; otherwise only if the operator says the app needs it (asked in Step 5d).* If skipped, note "skipped" here.
- **Key Value Store (fka Redis):** `heroku-redis:private-3` — *only if the operator says the app needs it (asked in Step 5d).* If skipped, note "skipped" here.
- **Kafka:** *attach an existing shared cluster if one exists* — see Step 5c.

---

## Step 4 — NEW app: generate files (skip anything already present)

**The common case is that the operator already has local code and just wants it pushed to a new Heroku app.** Before generating anything, list what's already in the working directory and only create files that are *missing*. Do not overwrite existing files — if `Procfile`, `requirements.txt`, `package.json`, `app.json`, etc. exist, leave them alone.

For a truly-empty directory, create the standard set:

- `Procfile` — must include a `web:` process type.
- Dependency manifest: `requirements.txt` (Python), `package.json` (Node), etc.

> **IPv6 binding (Fir requirement).** Fir's routing layer reaches web dynos over **IPv6**, so the web process must bind to the IPv6 wildcard `[::]` (dual-stack) on `$PORT` — **not** `127.0.0.1` or `0.0.0.0` alone. A process that listens only on IPv4 builds fine but never receives traffic, and the release fails its port-binding health check. When generating (or inspecting) app source, make the listen address explicit:
> - **Node:** `app.listen(process.env.PORT, '::')`
> - **Python (gunicorn):** `web: gunicorn app:app --bind '[::]:'$PORT`
> - **Python (uvicorn):** `--host '::' --port $PORT`
> - **Go:** `net.Listen("tcp", "[::]:"+os.Getenv("PORT"))`
>
> If the operator already has source that binds to `0.0.0.0`/`127.0.0.1`, flag it and switch it to `[::]` before deploying.

- `.gitignore` appropriate to the stack.
- Application source code.
- **Python only:** `.python-version` containing `3.12`.
- `.env.sample` if the app needs config vars.
- **Authz check — only if authz is on (Step 3b).** This is the one case where Step 4 edits existing source: if the operator already has code, show them the change before making it. Add a check that runs before every route:
  1. Read the email from the request header named by the `AUTHZ_EMAIL_HEADER` config var (set in Step 5e). Trim and lowercase it.
  2. Look it up with a parameterized query — `SELECT 1 FROM authorized_users WHERE email = $1` (or the driver's placeholder). Never build this SQL by string concatenation; the value comes from a request header.
  3. Return `403` if the header is missing or empty, the email is not in the table, or the lookup errors. Fail closed — a database problem must never let a request through.
  4. Connect via `DATABASE_URL` over SSL (Node `pg`: `ssl: { rejectUnauthorized: false }`, as Heroku documents for its Postgres). Add the driver to the dependency manifest (`pg` for Node, `psycopg[binary]` for Python).
  5. Look the email up on every request, or cache results for at most 60 seconds, so removing someone takes effect quickly.
  6. Don't log email values or the database URL.

  If the operator's code already has its own login or access check, flag it and ask before layering this one on top.
- **`app.json`** — pin the dyno size so redeploys don't drift back to the default:

  ```json
  {
    "stack": "fir",
    "formation": {
      "web": {
        "quantity": 1,
        "size": "dyno-1c-0.5gb"
      }
    }
  }
  ```

Initialize git locally if needed (read/write of local files only — this is not a Heroku action, so plain Bash is fine). If the repo already has commits, skip the init/commit block entirely — do not add a spurious deploy commit on top of the operator's real history:

```bash
if [ ! -d .git ]; then
  git init
  git config user.email 2>/dev/null || git config user.email "heroku-team-deploy@heroku.com"
  git config user.name 2>/dev/null || git config user.name "Heroku Team Deploy"
  git add -A
  git commit --no-gpg-sign -m "Initial team deploy"
fi
```

---

## Step 5 — NEW app: create in Heroku

Everything below runs through the `heroku` CLI via Bash. Do NOT call any `mcp__heroku__*` tool.

CLI prerequisite check: before the first mutating command, run `heroku whoami` — if it errors, stop and tell the operator to `heroku login` or set `HEROKU_API_KEY`, then re-invoke.

### 5a. Create the app

```bash
heroku create <app-name> --space <space> --team <team>
```

- **`<app-name>`** = the exact name chosen in Step 3a (custom, or the default e.g. `brust-demo-07222026`). This is mandatory — always pass it; never let the CLI auto-generate a name.
- `<space>` = the private space captured in Step 1.
- `<team>` = the team captured in Step 1.

Fir is the default generation for apps created in a private space, so no explicit generation flag is needed. If your CLI version requires it, add `--generation fir`. The region is inherited from the private space — do not pass `--region`.

**Collision handling:** if the create call returns "name is already taken" or an equivalent error, follow Step 3a's rule — suffix `-2`, `-3`, etc. for the default name; ask the operator for a new one for a custom name. Do not fall back to any other naming pattern.

Capture the final app name for later steps.

Apps in the team's private spaces are behind SSO (sign-in through `auth.herokuapp-internal.com`, Okta). The CLI can't show this — the `-internal` address doesn't appear in `heroku domains` — so don't try to verify it; assume it. Capture the app's web URL for the Step 8 report:

```bash
heroku apps:info -a <app-name> | grep -i "web url"
```

Heroku reports the public `herokuapp.com` address, but users reach the app through the `-internal` one. Rewrite the host's `herokuapp.com` to `herokuapp-internal.com`, keeping the rest of the URL as-is — e.g. `https://my-app-1a2b3c.herokuapp.com/` becomes `https://my-app-1a2b3c.herokuapp-internal.com/`. Use this rewritten URL as `<heroku-url>` everywhere after this point. If the reported host isn't a `herokuapp.com` address, stop and show it to the operator instead of guessing.

Do **not** pass `--internal-routing`. It keeps the app unreachable from outside the space, so users couldn't open it.

### 5b. Pin dyno formation

Set the web formation to `size = dyno-1c-0.5gb`, `quantity = 1`. (The `app.json` will reinforce this on future deploys, but set it explicitly now so the very first release starts on the right size.)

```bash
heroku ps:scale web=1:dyno-1c-0.5gb -a <app-name>
```

### 5c. Attach or provision Kafka (shared-first)

**Kafka is expensive. Prefer attaching an existing team cluster over provisioning a new one.**

Ask the user via `AskUserQuestion`:

- **Question:** "Is there an existing Kafka cluster in this team you should attach, or do you need a new one? Kafka is expensive — attach shared where possible."
  **Header:** `Kafka`
  **Options:**
  - "Attach existing cluster" — user picks "Other" and types the existing addon name (e.g. `kafka-shared-abc123`).
  - "Provision new (WARN: cost)" — only pick this if no shared cluster exists.
  - "Skip Kafka for this app" — app has no Kafka dependency.

**If "Attach existing":** `heroku addons:attach <existing-addon-name> -a <app-name>`

**If "Provision new":** show the monthly cost of the tier you're about to provision, then require the user to reply with the literal word **CONFIRM** before proceeding. If they don't type CONFIRM, stop the Kafka step and continue without Kafka. Then run: `heroku addons:create heroku-kafka:private-standard-large -a <app-name>` (or the tier your team standardizes on).

**If "Skip":** move on.

### 5d. Provision Postgres and Key Value Store (opt-in per addon)

Postgres and Key Value Store are the team's *default* data-layer choices — when the app needs a relational DB or a KV store, these are what you provision. But not every app needs them, so ask the operator whether each is required before spending money.

Call `AskUserQuestion` once with **two questions in a single call** — a picker is fine here because each answer is a straightforward yes/no:

1. **"Does this app need a Postgres database?"** — header `Postgres`. Options: `Yes — provision heroku-postgresql:private-0` and `No — skip Postgres`.
2. **"Does this app need a Key Value Store (Redis)?"** — header `Key Value Store`. Options: `Yes — provision heroku-redis:private-3` and `No — skip Key Value Store`.

**If authz is on (Step 3b), Postgres is already decided:** drop question 1, ask only question 2, and treat Postgres as Yes.

For each `Yes`, run the corresponding CLI command below. For each `No`, skip that addon entirely — do not "helpfully" provision it anyway, and do not downgrade to a smaller tier as a compromise. Record the choice ("provisioned" or "skipped") for the Step 8 report.

If both are skipped, this whole sub-step is a no-op; move on to Step 5e.

**When the operator does provision:** the tiers are non-negotiable — `heroku-postgresql:private-0` and `heroku-redis:private-3`. Do not offer alternatives; do not "helpfully" upgrade or downgrade.

**CLI (only for the ones the operator said Yes to):**
```bash
heroku addons:create heroku-postgresql:private-0 -a <app-name>   # only if Postgres = Yes
heroku addons:create heroku-redis:private-3 -a <app-name>        # only if Key Value Store = Yes
```

### 5e. Create and seed the authz allowlist (only if authz is on)

Skip this step if authz is off (Step 3b).

Wait for Postgres to finish provisioning — private-tier databases take several minutes:

```bash
heroku addons:wait -a <app-name>
```

`heroku pg:psql` needs a local `psql`; check with `command -v psql`. If it's missing, stop and tell the operator to install it (`brew install libpq` on macOS), then resume here. Private-tier databases aren't on the public internet — the CLI reaches them through the space's bastion, so nothing else is needed. Prefix every `pg:psql` call with `PGGSSENCMODE=disable` so `psql` skips GSSAPI encryption negotiation.

Write the SQL to a temp file and run it. One row per email validated in Step 3b; `added_by` is the operator's email:

```bash
SQL_FILE=$(mktemp)
cat > "$SQL_FILE" <<'SQL'
CREATE TABLE IF NOT EXISTS authorized_users (
  email     text PRIMARY KEY CHECK (email = lower(email)),
  added_by  text NOT NULL,
  added_at  timestamptz NOT NULL DEFAULT now()
);
INSERT INTO authorized_users (email, added_by) VALUES
  ('<email-1>', '<operator-email>'),
  ('<email-2>', '<operator-email>')
ON CONFLICT (email) DO NOTHING;
SQL
PGGSSENCMODE=disable heroku pg:psql -a <app-name> -f "$SQL_FILE"
rm -f "$SQL_FILE"
```

Confirm the rows landed — the count must match Step 3b. If it doesn't, stop and show the operator:

```bash
PGGSSENCMODE=disable heroku pg:psql -a <app-name> -c "SELECT email FROM authorized_users ORDER BY email"
```

Point the app at the SSO email header (the team constant at the top of this skill):

```bash
heroku config:set AUTHZ_EMAIL_HEADER=X-Forwarded-User -a <app-name>
heroku config:get AUTHZ_EMAIL_HEADER -a <app-name>
```

### 5f. Set config vars

Set any app-specific config vars the operator provides. If none are needed, skip this step.

```bash
heroku config:set KEY=VALUE [KEY=VALUE ...] -a <app-name>
```

### 5g. Deploy

Deploy by git push to a NAMED remote. **Never overwrite the default `heroku` remote.** The `heroku git:remote -a <app>` command overwrites any existing `heroku` remote in the local repo; if the operator has another Heroku app they push to from this directory, that push path would silently break. Use a per-app remote name:

```bash
REMOTE="heroku-<app-name>"
git remote add "$REMOTE" "https://git.heroku.com/<app-name>.git" 2>/dev/null \
  || git remote set-url "$REMOTE" "https://git.heroku.com/<app-name>.git"
git push "$REMOTE" HEAD:main
```

Substitute `<app-name>` with the value captured in Step 5a. Wait for the build to complete and the release phase (if any) to succeed before continuing. Do not run `heroku git:remote` — it would clobber the operator's existing `heroku` remote.

Skip to Step 7.

---

## Step 6 — EXISTING app: update flow

1. Read the changes the user wants and produce a short 1–5 item TODO. Get approval.
2. Edit local files.
3. Commit locally: `git add -A && git commit --no-gpg-sign -m "Update: <desc>"`.
4. Trigger a redeploy of the **existing** Heroku app via `git push` to a named remote. Do not re-run add-on provisioning; do not touch the Kafka attachment; do not reset config vars; do not change the `authorized_users` table. Never overwrite the default `heroku` remote:
   ```bash
   REMOTE="heroku-<app-name>"
   git remote add "$REMOTE" "https://git.heroku.com/<app-name>.git" 2>/dev/null \
     || git remote set-url "$REMOTE" "https://git.heroku.com/<app-name>.git"
   git push "$REMOTE" HEAD:main
   ```

---

## Step 7 — Validate

Wait for the web dyno to come up on the new release. This is the **only** liveness check — the app is healthy if it returns successfully and unhealthy if it doesn't:

```bash
heroku ps:wait -t web -a <app-name>
```

`ps:wait` has no timeout flag and can block for a long time if the dyno never comes up, so run it with a Bash tool timeout of 5 minutes. An error or a timeout means unhealthy.

Don't use logs to decide health — `heroku logs` sometimes fails on its own, and that says nothing about the app.

If the app is unhealthy, gather what you can to explain why, then surface it to the user and stop — do not iterate blindly. A failure here is diagnostic only; it doesn't change the verdict:

```bash
heroku ps -a <app-name>
heroku logs -n 100 -a <app-name>              # non-streaming; do NOT use --tail here (would hang)
```

**Do not proceed to the auto-lock step if the app is unhealthy.**

---

## Step 7.5 — Auto-lock the app (default policy: least privilege)

**Once the app is validated as healthy, immediately lock it.** This is the default and does not require operator confirmation. The team's stance is least-privilege-by-default: apps are born locked, and the operator explicitly unlocks if they need collaborators.

Run via Bash:
```bash
heroku apps:lock -a <app-name>
heroku apps:info -a <app-name> | grep -i locked
```

**Skip only if** validation in Step 7 failed. In that case, tell the user the app is unhealthy and unlocked, and stop — do not auto-lock a broken deploy, because the operator will likely need to iterate and doing so from a locked state adds friction.

Record the lock status for the Step 8 output.

---

## Step 8 — Report result

Print on success:

```
🚀 Your app is live and LOCKED (least-privilege default).

App:              <app-name>
URL:              <heroku-url>
Private space:    <space>
Team:             <team>
Dyno:             dyno-1c-0.5gb (Fir)
Postgres:         heroku-postgresql:private-0  |  skipped
Key Value Store:  heroku-redis:private-3  |  skipped
Kafka:            <attached: name>  |  <provisioned: tier>  |  skipped
Authz:            email allowlist (<N> emails, header X-Forwarded-User)  |  off
Lock status:      🔒 LOCKED

View logs with `heroku logs -n 200 -a <app-name>` (add `--tail` only if you plan to interrupt).
```

Use the rewritten `-internal` URL from Step 5a for `<heroku-url>` — don't build it from the app name.

If auto-lock was **skipped** because Step 7 failed, replace the last two lines with:

```
Lock status:      ⚠️  UNLOCKED (deploy unhealthy — resolve first, then lock)
```

**Open the app for the operator.** On a healthy deploy, open `<heroku-url>` in the operator's default browser right after printing the summary.

```bash
open "<heroku-url>"        # macOS
xdg-open "<heroku-url>"    # Linux
```

Tell them it signs in through Okta first and only loads on VPN. Skip this if Step 7 failed. This opens the app only on the operator's machine — people on the allowlist need the URL sent to them.

---

## Step 9 — Closing note: how to unlock if you need to

The final thing you say to the user on every successful run is a standalone note explaining that the app is locked and how to unlock if collaborators need access. Print it as its own message so it is visually distinct from the summary:

> 🔒 **This app is locked by default (least-privilege policy).**
> Locked means only the app's owner and team admins can access or redeploy it. If a teammate needs to collaborate on this app, unlock it explicitly.
>
> • Say **"unlock the app"** and I'll unlock it for you now.
> • Or unlock it yourself in the Heroku dashboard under **Access → Unlock App**.
>
> Re-lock when you're done collaborating.

**If the operator asks Claude to unlock** (says "unlock the app", "unlock it", or an obvious equivalent), Claude may run the unlock action directly. Order of preference:

Run via Bash:
```bash
heroku apps:unlock -a <app-name>
heroku apps:info -a <app-name> | grep -i locked
```

Confirm back to the user with the app name and the resulting lock status. Do not proactively suggest unlocking — only act when the user asks.

**If authz is on**, add this to the closing note:

> 👥 **Only the emails on this app's allowlist can use it.** The lock controls who can manage the app in Heroku; the allowlist controls who can open it.
>
> • Say **"add `<email>` to the allowlist"**, **"remove `<email>` from the allowlist"**, or **"show the allowlist"** and I'll update it.

**If the operator asks to change the allowlist**, validate and lowercase each email exactly as in Step 3b, then run the matching command and show the updated list. Before removing the operator's own email, warn them they'll lose access to the app.

```bash
PGGSSENCMODE=disable heroku pg:psql -a <app-name> -c "INSERT INTO authorized_users (email, added_by) VALUES ('<email>', '<operator-email>') ON CONFLICT (email) DO NOTHING"
PGGSSENCMODE=disable heroku pg:psql -a <app-name> -c "DELETE FROM authorized_users WHERE email = '<email>'"
PGGSSENCMODE=disable heroku pg:psql -a <app-name> -c "SELECT email FROM authorized_users ORDER BY email"
```

Then output the artifact block:

```
<!-- ARTIFACT START -->
{
  "type": "heroku_app",
  "name": "<app-name>",
  "url": "<heroku-url>",
  "private_space": "<space>",
  "team": "<team>"
}
<!-- ARTIFACT END -->
```

---

## Guardrails

- **Use the `heroku` CLI exclusively.** Do NOT call any `mcp__heroku__*` tool — the Heroku MCP server hangs on federated / SSO accounts. Real Heroku errors (quotas, permissions, name collisions, unhealthy releases) are the answer — handle them per the step; don't retry hoping for a different result.
- **Never persist the two targets.** Re-ask team / private space on every invocation.
- **Never assume from prior turns.** Same-conversation re-invocations ask again.
- **Team defaults are non-negotiable *when they apply*:** Fir + `dyno-1c-0.5gb` are always used. When the operator says the app needs Postgres, the tier is `private-0`; for Key Value Store, the tier is `private-3` (Step 5d). No alternatives. If the operator says the app doesn't need one, skip it entirely; don't provision it "just in case." Authz always brings Postgres with it.
- **Assume SSO; don't verify it.** The `-internal` address can't be seen from the CLI (Step 5a). Never create apps with `--internal-routing` — users outside the space couldn't reach them.
- **Authz fails closed.** When authz is on, the app returns `403` for a missing SSO email header, an email not in `authorized_users`, or any lookup error. Never let a database problem through, and never fall back to "anyone who passed SSO."
- **Authz never grants Heroku access.** Allowlisted people use the app; they don't need the dashboard. Never run `heroku access:add` for authz emails.
- **Validate emails before they reach SQL.** Every email the operator types goes through the Step 3b check before it's written into SQL. The app's own lookup is always a parameterized query, because its email comes from a request header.
- **Never print secrets.** Don't run plain `heroku config` — it dumps the database URL and bastion keys. Read single values with `heroku config:get <KEY>`.
- **Ask for the app name; default to the convention.** Every new-app run asks for a name (Step 3a). A typed name is used as-is once it passes Heroku's naming rule — never silently rewritten. With no name, the app is `<username>-demo-<MMDDYYYY>`. Default-name collisions get `-2`, `-3`, … suffixes; custom-name collisions go back to the operator. Do NOT hardcode or reuse a date — always compute fresh from the system clock on each run.
- **Kafka is opt-in shared-first.** Never silently provision. Require explicit CONFIRM for a new cluster after showing cost.
- **If the `heroku` CLI is not installed or not authenticated**, stop and tell the operator to install / authenticate it (`heroku login`). Do not attempt other workarounds.
- **Locked-by-default is non-negotiable.** Every healthy new-app run ends with Step 7.5 auto-lock — no confirmation prompt, no opt-out. Never skip except when Step 7 validation fails.
- **Do not proactively unlock.** Unlock only when the operator explicitly asks, per Step 9.
- **Never overwrite the default `heroku` git remote.** Always use a per-app named remote (`heroku-<app-name>`). The operator's existing `heroku` remote must be preserved. Do not run `heroku git:remote -a <app>` — it clobbers whatever `heroku` currently points at.
- **Do not treat local Procfile/app.json as evidence of an existing Heroku app.** Local files describe local code state, not Heroku state. The default flow is new-app; only take the update path when the operator explicitly says so.
- **Fir dynos bind IPv6.** The web process must listen on the IPv6 wildcard `[::]:$PORT` (dual-stack), not `0.0.0.0` / `127.0.0.1` alone. An IPv4-only bind builds but never serves traffic and fails the port-binding check — verify/fix the listen address before deploy (see Step 4).

## User Request

$ARGUMENTS
