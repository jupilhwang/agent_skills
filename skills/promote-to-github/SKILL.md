---
name: promote-to-github
description: "Promotes a local demo project to a brand-new private GitHub repository in the sfdc-qbranch-emu org, named after the project directory, handling Okta/SAML gh sign-in (including a missing or 90-day-deactivated GitHub account or forgotten password during the promote). Use when a Salesforce SE says \"promote this project to GitHub\", \"create a qbranch repo for this folder\", \"publish this to sfdc-qbranch-emu\", for a bare project or an xDO-Template clone. Not for routine commits or pushes to an existing remote (git-commit-push), demo orgs (get-demo-org), or standalone GitHub login help."
license: MIT
compatibility: >
  Requires the GitHub CLI (gh) and git, a GitHub account that is a member of the
  sfdc-qbranch-emu org, VPN access, and a browser for the Okta/SAML SSO
  authorization handoff. If gh is missing, route to dependency-checker.
  The target repository name must start with brix-99- and be at most 40 characters, and the project root must contain cumulusci.yml.
metadata:
  demo-skills-version: "1.1.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "workflow"
---

# promote-to-github: Promote a Local Project to a New sfdc-qbranch-emu Repo

You take a finished local demo project and stand it up as a new **private** GitHub
repository inside the `sfdc-qbranch-emu` org, named after the project directory,
handling the Okta/SAML SSO authorization the org enforces.

## Contents

- When to use this skill — triggers and hand-offs
- Instructions — 1 resolve project name, 2 align root cumulusci.yml, 3 preflight gh, 4 Okta/SAML SSO handoff, 5 stage the local repo, 6 create repo and push, 7 verify and report
- Project state tracking — recording progress
- Gotchas — pitfalls
- Examples — A bare project, B xDO-Template clone, C cannot sign in
- Files: `README.md`

## When to use this skill

Use it when the SE says things like "promote this project to GitHub", "create a
qbranch repo for this folder", "publish this demo to sfdc-qbranch-emu", or "push
this project up to qbranch". Also use it when, during that sign-in, the SE says
"I don't have GitHub access" or "I'm not able to log in to GitHub". The defining
signal is **creating a new remote repo** from a local project — not pushing to one that already exists.

Hand off instead when:

- The project already has a real (non-template) `origin` and the SE just wants to
  commit/push → **git-commit-push**.
- The SE wants a Salesforce org, not a GitHub repo → **get-demo-org**.
- `gh` or `git` is missing → **dependency-checker**, then return here.

## Instructions

### 1. Resolve and validate the canonical project name

Use the current project directory unless the SE names another path. Resolve the
directory basename as the proposed canonical name. Before any authentication,
git mutation, commit, or GitHub operation, require the canonical name to:

- start with `brix-99-` exactly;
- contain no more than 40 characters; and
- be the exact value used for the GitHub repo, `project.name`, and
  `project.package.name`.

Do not silently truncate, prepend, sanitise, or otherwise invent a compliant
name. If the basename fails either rule, stop, explain the failure, ask the SE
to rename the project directory to a compliant canonical name, and restart this
step after the rename. State the resolved target so it is visible; visibility is
fixed to private.

```bash
name="$(basename "$PWD")"
# Target: sfdc-qbranch-emu/$name  (private)
```

Count characters, not bytes. The name must satisfy the regex-style prefix
check `^brix-99-` and `len(name) <= 40` in a Unicode-aware parser.

### 2. Align and verify root `cumulusci.yml`

Require `<project-root>/cumulusci.yml`. If it is absent, stop: this project is
not ready for this promotion workflow. Read the complete root-level file before
editing it, preserve unrelated keys and comments, and set exactly:

```yaml
project:
  name: <canonical-name>
  package:
    name: <canonical-name>
  git:
    repo_url: https://github.com/sfdc-qbranch-emu/<canonical-name>
```

Use the same case-sensitive canonical value in all four places: directory
basename/GitHub repo name, `project.name`, `project.package.name`, and the final
path segment of `project.git.repo_url`. The URL has no `.git` suffix and must
start exactly with `https://github.com/sfdc-qbranch-emu/`.

After editing, parse and reread the YAML. Do not proceed unless all three fields
exist as strings and satisfy these exact checks:

```text
project.name == canonical-name
project.package.name == canonical-name
project.git.repo_url == "https://github.com/sfdc-qbranch-emu/" + canonical-name
```

If parsing fails or any value differs, stop and report the mismatched field. Do
not remove a remote, commit, or create the GitHub repository while the values
are unverified.

### 3. Preflight gh

```bash
command -v gh || echo "MISSING"     # if MISSING -> route to dependency-checker
gh auth status 2>&1
```

Read the **output text**, not just the exit code. A logged-in account with a
valid token is not enough: the token must be allowed to access
`sfdc-qbranch-emu`. Confirm that with:

```bash
gh api orgs/sfdc-qbranch-emu --jq .login
```

- `gh` missing → route to **dependency-checker**, then return here.
- Output shows *"token … is invalid"* or *"not logged"* → step 4 (device login).
- The account is logged in, but the org call fails, or `gh auth status` says
  `sfdc-qbranch-emu` is missing SSO authorization → step 4 (org grant only).
- The org call prints `sfdc-qbranch-emu` → go to step 5.

### 4. Agent-guided Okta/SAML SSO handoff

`sfdc-qbranch-emu` enforces SSO. Signing in and clicking **Authorize** on GitHub
CLI only approves the app for the personal account. The SE must also select
`sfdc-qbranch-emu` as allowed to be accessed from this GitHub connection. If
they finish the browser flow without that selection, login looks complete and
the later push fails because the org is not accessible.

Run the auth command **yourself** and guide the SE one step at a time — never
paste the commands as homework.

**No session, or the token is invalid** — start a device login:

```bash
gh auth login --hostname github.com --git-protocol https --web
```

**Already logged in, but `sfdc-qbranch-emu` was not granted** — do not start a
new login. Ask GitHub for the grant page for this token:

```bash
gh api -i orgs/sfdc-qbranch-emu
```

Use the URL in the `X-GitHub-SSO` response header
(`https://github.com/orgs/sfdc-qbranch-emu/sso?authorization_request=...`).
If that header is absent, refresh and let `gh` open the browser:

```bash
gh auth refresh -h github.com -s repo
```

When the one-time code and link appear, tell the SE the following before they
leave the chat. Keep the org-selection sentence; do not shorten it to
"authorize" or "continue":

1. Open the link and enter the one-time code.
2. Complete the Okta/SAML login if GitHub asks for it.
3. Authorize GitHub CLI.
4. On the organization access list, **select `sfdc-qbranch-emu` as allowed to be accessed from this GitHub connection.** Click **Grant** or **Authorize** next to `sfdc-qbranch-emu`. That control is separate from the main Authorize button. Finishing without it leaves the connection unable to access the org, and the push fails.
5. Reply "done" only after `sfdc-qbranch-emu` shows as granted.

If you are sending them to an SSO URL instead of a fresh device login, skip the
code and say the same thing about step 4: they must grant `sfdc-qbranch-emu` on
that page. **Wait in the same turn** for them to reply "done". Do not continue
on silence.

Re-verify before any git change or push. `gh auth status` showing a logged-in
account is not this check:

```bash
gh api orgs/sfdc-qbranch-emu --jq .login
```

Continue only when that prints `sfdc-qbranch-emu`. If it fails with SAML
enforcement, "must grant", or "not authorized", stop. Tell the SE the browser
step finished but `sfdc-qbranch-emu` is still not allowed on this connection,
give them the `X-GitHub-SSO` URL from `gh api -i orgs/sfdc-qbranch-emu`, and
repeat the grant instruction. Wait for "done" and run the check again. Do not
init, commit, create the repository, or push until it passes.

#### No GitHub account, deactivated account, or cannot sign in

Leave the device-code flow when the SE says "I don't have GitHub access",
"I'm not able to log in to GitHub", "my account is deactivated", or "I forgot
my password", or when the browser says the account does not exist or is
disabled. Do not run `gh auth login` again. Do not create the repository or
push. Those sentences can mean either of two different problems — say which
one you are addressing:

- **No account, or the account was deactivated.** GitHub accounts are
  deactivated after 90 days of no use. A new account and a deactivated account
  are both fixed by opening the **EIP tile in Okta** so the account is
  provisioned or provisioned again. Lead with this when they say they do not
  have GitHub access.
- **They have an account and forgot the password.** Do not send them through a
  GitHub password reset. Tell them to sign in with their **Salesforce Google
  account through Okta**. Lead with this when they say they cannot log in or
  forgot the password, and also mention the 90-day deactivation and the EIP
  tile in Okta in case the account is no longer active.

Resume step 4 only after they confirm they can sign in, and only after
`gh api orgs/sfdc-qbranch-emu --jq .login` prints `sfdc-qbranch-emu`.

### 5. Stage the local repo (branch on its git state)

Before editing `cumulusci.yml`, committing, or removing the template remote, tell the SE exactly what will change and wait for an explicit yes.


```bash
git rev-parse --is-inside-work-tree 2>/dev/null || echo "NO_GIT"
git remote get-url origin 2>/dev/null
```

- **NO_GIT (bare project)** → initialise, review the ignore rules, stage named
  files including the verified CumulusCI alignment, commit:
  ```bash
  git init -b main
  # review .gitignore; flag secrets/.env/.sf auth files/large binaries BEFORE adding
  git add -- cumulusci.yml <other-approved-files>  # never git add -A / git add .
  git commit -m "Initial commit: <name> demo project"
  ```
- **Template clone** (`origin` points at `xDO-Template`) → keep history but
  **repoint origin**. Tell the SE the template history will travel into the new
  repo. Before removing the template remote, review the diff, stage
  `cumulusci.yml` by name with any other user-approved pending files, and commit
  the verified alignment so the new repository cannot receive stale metadata.
  Then drop the template remote so `gh repo create --source=.` can set the new
  one:
  ```bash
  git diff -- cumulusci.yml
  git add -- cumulusci.yml <other-approved-files>
  git commit -m "Align project metadata for <name>"
  git remote remove origin
  ```
- **Existing non-template origin** → **stop**. This project is already promoted —
  hand off to git-commit-push.

### 6. Create the repo and push

Before running the command below, state the repository name, that it will be private, the commits that will be pushed, and the files they contain. Ask the SE to confirm with an explicit yes; do not push on silence or an earlier general approval.


```bash
gh repo create "sfdc-qbranch-emu/$name" --private --source=. --remote=origin --push
```

If this fails with a SAML/SSO error (*"SAML enforcement"*, *"must authorize"*,
*"must grant"*), the token still cannot access `sfdc-qbranch-emu`. Do not retry
the create. Return to step 4, tell the SE they still need to select
`sfdc-qbranch-emu` as allowed on this GitHub connection, and retry this command
only after `gh api orgs/sfdc-qbranch-emu --jq .login` prints `sfdc-qbranch-emu`.

### 7. Verify and report

```bash
git remote -v
git status -sb
git log -1 --oneline
gh repo view "sfdc-qbranch-emu/$name" --json url,visibility,defaultBranchRef
```

Report the repo URL, visibility (private), the branch pushed, and that `origin`
now points at the new repo. Close with the handoff: *"For future commits and
pushes, use git-commit-push."*

## Project state tracking

If the project is tracked, read or create
`<project-root>/.solution_context/project-state.md` through `project-state-tracking` before finishing and record: the new repo
URL and visibility, which auth path was taken (token already valid, SSO
re-authorization, EIP tile in Okta for a missing or deactivated account, or
Salesforce Google sign-in through Okta), the prior git state (bare vs template
clone), and the `origin`
change. This keeps the promotion resumable across agents.

## Gotchas

- The org is `sfdc-qbranch-emu` — note `sfdc`, not `sfdx`. A repo under the wrong
  org name silently creates a personal/other-org repo or fails.
- SSO-protected: `gh repo create` fails until the token is **allowed to access
  `sfdc-qbranch-emu`**. On the GitHub authorization page the SE must select
  `sfdc-qbranch-emu` as allowed to be accessed from this GitHub connection
  (the **Grant** / **Authorize** control beside that org). Clicking the main
  Authorize button, or finishing the device-code page without that selection,
  leaves a valid personal token that `gh auth status` accepts and that
  `gh repo create` rejects.
- "I don't have GitHub access" or "I'm not able to log in to GitHub" is an
  account problem, not a failed device code. Accounts are deactivated after 90
  days of no use. A missing or deactivated account needs the **EIP tile in
  Okta**. A forgotten password is fixed by signing in with the
  Salesforce Google account through Okta, not a GitHub password reset. Do not
  push while this is unresolved.
- `gh auth status` can show a logged-in account whose **keyring token is invalid**
  (observed live). Parse the output for the error line; do not trust the mere
  presence of an account.
- A template clone's `origin` points at the shared `xDO-Template` repo. **Repoint
  it** — never push the new project onto the template's origin.
- `gh repo create --source=. --push` sets `origin` and pushes in one step. Do not
  pre-add an `origin` remote or it conflicts with `--remote=origin`.
- The repo name must equal the directory basename exactly, including the
  `brix-99-` prefix, and be no more than 40 characters. Do not silently change
  an invalid name; stop and have the directory renamed first.
- The root `cumulusci.yml` is a promotion gate, not advisory metadata. The repo
  name, `project.name`, and `project.package.name` must be identical, and
  `project.git.repo_url` must be exactly
  `https://github.com/sfdc-qbranch-emu/<same-name>` before any GitHub operation.
- For an existing template clone, the verified `cumulusci.yml` alignment must
  be committed before `origin` is removed. `gh repo create --push` pushes Git
  commits, not uncommitted working-tree changes.
- For a bare project, explicitly stage `cumulusci.yml` in the initial commit for
  the same reason; a verified but untracked working-tree file is not promoted.
- Never `git add -A` / `git add .`. Stage named files and scan for secrets and
  auth artifacts (`.sf/`, `.sfdx/`, `sfdxAuthUrl*`, `.env*`, `*.pem`) before the
  first commit — `xDO-Template` clones carry `.gitignore` rules for these, a bare
  project may not.

## Examples

### Example A — bare local project → new repo

**Input:** SE is in `…/PROJECTS/brix-99-microsoft_uk_case_management` (no `.git`)
and says *"promote this project to a qbranch github repo"*.

**Flow:**
1. Repo name → `brix-99-microsoft_uk_case_management`; target
   `sfdc-qbranch-emu/brix-99-microsoft_uk_case_management` (private).
2. Set both CumulusCI name fields to `brix-99-microsoft_uk_case_management` and
   `project.git.repo_url` to
   `https://github.com/sfdc-qbranch-emu/brix-99-microsoft_uk_case_management`;
   parse and verify all three fields.
3. `gh auth status` → *token invalid* → run `gh auth login --web`. Tell the SE
   to enter the code, complete Okta, authorize GitHub CLI, and select
   `sfdc-qbranch-emu` as allowed to be accessed from this GitHub connection.
   Wait for "done". Continue only after
   `gh api orgs/sfdc-qbranch-emu --jq .login` prints `sfdc-qbranch-emu`.
4. No git → `git init -b main`, review ignores, stage named files, initial commit.
5. `gh repo create sfdc-qbranch-emu/brix-99-microsoft_uk_case_management --private --source=. --remote=origin --push`.
6. Report URL, private, `main`, origin set.

### Example B — xDO-Template clone → new repo

**Input:** SE is in `…/PROJECTS/brix-99-ford_uk_employee_service_cases` (clone of
`sfdc-qbranch-emu/xDO-Template.git`) and says *"publish this to sfdc-qbranch-emu"*.

**Flow:**
1. Repo name → `brix-99-ford_uk_employee_service_cases`.
2. Align and verify the three root `cumulusci.yml` values against that name.
3. `gh auth status` OK (already authorized) → skip the SSO handoff.
4. `origin` is `xDO-Template` → warn that template history carries over, then
   review and commit the verified `cumulusci.yml` alignment with any other
   user-approved files; then `git remote remove origin`.
5. `gh repo create sfdc-qbranch-emu/brix-99-ford_uk_employee_service_cases --private --source=. --remote=origin --push`.
6. Verify origin now points at the new repo; report URL and hand off to
   git-commit-push for future pushes.

### Example C — cannot sign in

**Input:** During the device-code step the SE says *"I don't have GitHub
access"* or *"I'm not able to log in to GitHub"*.

**Flow:**
1. Stop. Do not run `gh auth login` again and do not create or push the repo.
2. If they have no access: GitHub accounts deactivate after 90 days of no use.
   Tell them to open the EIP tile in Okta to provision the account or provision
   it again.
3. If they cannot log in or forgot the password: tell them to sign in with
   their Salesforce Google account through Okta, and mention the EIP tile in
   Okta in case the account was deactivated.
4. Resume the SSO handoff only after they can sign in and
   `gh api orgs/sfdc-qbranch-emu --jq .login` prints `sfdc-qbranch-emu`.
