# promote-to-github

Promote a finished local demo project to a brand-new **private** GitHub repository
in the `sfdc-qbranch-emu` org, named after the project directory, handling the
Okta/SAML SSO authorization the org enforces.

## Quick Start

```
/promote-to-github
```

Ask things like:

- "Promote this project to a qbranch GitHub repo."
- "Create a repo for this demo under sfdc-qbranch-emu."
- "Publish this folder to GitHub."
- "Push this project up to qbranch."

## What This Skill Does

1. Resolves the repo name from the directory basename, then blocks promotion
  unless it starts with `brix-99-` and is at most 40 characters.
2. Aligns the GitHub repo name with root `cumulusci.yml` values
  `project.name` and `project.package.name`, and sets `project.git.repo_url` to
   `https://github.com/sfdc-qbranch-emu/<same-name>`; parses and verifies the
   result before promotion.
3. Preflights `gh`; routes to `dependency-checker` if it is missing.
4. Drives an **agent-guided Okta/SAML SSO handoff** when there is no session, or
  the token cannot access `sfdc-qbranch-emu`. Runs `gh auth login` or opens the
   org grant page, and tells the SE they must select `sfdc-qbranch-emu` as
   allowed to be accessed from this GitHub connection — authorizing GitHub CLI
   alone is not enough. If the SE has no GitHub access or cannot log in, it
   stops: a missing or deactivated account (90 days of no use) needs the EIP
   tile in Okta, and a forgotten password means signing in with the
   Salesforce Google account through Okta. Waits for confirmation, then
   continues only after `gh api orgs/sfdc-qbranch-emu` succeeds.
5. Branches on local git state: `git init` a bare project, or commits the aligned
  CumulusCI metadata before repointing `origin` on an `xDO-Template` clone;
   refuses if a real non-template `origin` already exists.
6. Creates and pushes in one step with
  `gh repo create sfdc-qbranch-emu/<name> --private --source=. --remote=origin --push`.
7. Verifies and reports the repo URL, then hands off to `git-commit-push` for
  future pushes.



## Why a separate skill (not git-commit-push)

`git-commit-push` only commits and pushes to an **existing** remote. It cannot
create a repo, has no SSO authorization handling, and refuses to repoint `origin`.
This skill owns the one-time *promotion* of a local project to a new SSO-protected
repo; `git-commit-push` owns every push after that.

## Design notes

- **Real org name is** `sfdc-qbranch-emu` (the `sfdc-` prefix, confirmed by the
`xDO-Template` clone's `origin`). Requests sometimes say `sfdx-` — that is a typo.
- **gh CLI over MCP.** Chosen for first-class SSO authorization via the browser and
one-shot `repo create --source=. --push`. The brix/qx MCP git tools do not
reliably create a new org repo or expose the SSO step.
- **Private, no extra confirmation.** The SE's promote request is the
authorization; visibility is fixed to `--private` for a shared internal org.
- **SSO handoff mirrors** `get-demo-org`**'s welcome flow** — the agent runs the
commands and waits in-turn for the human to complete the browser step; commands
are never handed to the SE as homework.



## Testing

- `python3 tools/validate_skills.py` — frontmatter, name/dir match, description
length, README count sync.
- Triggering: should fire on "promote this project to github" /
"make a qbranch repo for this folder", and on "I don't have GitHub access" or
"I'm not able to log in to GitHub" while promoting to sfdc-qbranch-emu.
Should NOT fire on "commit and push my changes" (→ git-commit-push),
"create a demo org" (→ get-demo-org), or "reset my personal GitHub password".
- Live dry-runs (do not actually create repos during validation): the bare-project
path against a no-git project, the template-clone path against an `xDO-Template`
clone.



## Version history


| Version | Date       | Highlights                                                                                                                                                                                                                                                     |
| ------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.1.3   | 2026-10-19 | When the SE has no GitHub access or cannot log in, stop the push. A missing account or one deactivated after 90 days of no use needs a request from EIP in Okta. A forgotten password means signing in with the Salesforce Google account through Okta.        |
| 1.1.2   | 2026-10-19 | During the GitHub browser login, the agent must tell the SE to select `sfdc-qbranch-emu` as allowed on that connection. Promotion stops until `gh api orgs/sfdc-qbranch-emu` succeeds, so a login that skipped the org grant is not followed by a failed push. |
| 1.1.1   | 2026-10-14 | Added confirmation gates before committing, removing the template remote and pushing; dropped the broad `admin:org` scope; documented the `brix-99-` naming rule in compatibility.                                                                             |
| 1.1.0   | 2026-09-09 | Added a blocking pre-promotion alignment gate requiring one `brix-99-` name of at most 40 characters across the directory/GitHub repo and both CumulusCI name fields, with an exact matching `project.git.repo_url`.                                           |
| 1.0.1   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`.                                                                                                                     |
| 1.0.0   | 2026-06-08 | Initial release. Promotes a local project to a new private `sfdc-qbranch-emu` repo named after the directory, with an agent-guided Okta/SAML SSO handoff via `gh`, bare-project and `xDO-Template`-clone handling, and handoff to `git-commit-push`.           |


