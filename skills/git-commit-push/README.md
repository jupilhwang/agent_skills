# git-commit-push

Safe git commit and push workflow for changes ready to share.

## Quick Start

```
/git-commit-push
```

Ask questions like:

- "Commit and push these changes."
- "Commit the staged files and push the branch."
- "Save this work to git and push it to origin."

## What This Skill Does

1. Reviews repository status, branch, unstaged diff, staged diff, and recent commits.
2. Stages only explicit file paths when staging is needed.
3. Drafts a present-tense commit message for user approval.
4. Commits with hooks enabled.
5. Pushes the current branch and verifies the result.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.0.4 | 2026-10-14 | Added a git-commit redirect to the description. |
| 1.0.3   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.2   | 2026-05-27 | Broadened the force-push prohibition: refuses force push to any branch (not just `main`/`master`) unless the user explicitly asks, names the target branch, and confirms; names `--force-with-lease` alongside `--force`/`-f`. Pure guardrail tightening. |
| 1.0.1   | 2026-05-21 | Added workspace `PROJECTS/{project}/project-state.md` tracking for commit-and-push workflows belonging to tracked projects. |
| 1.0.0   | 2026-05-15 | Initial release adapted from the provided `git-commit-push` workflow; added repo-standard metadata, portable commit-message guidance, and force-push guardrails. |
