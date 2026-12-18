# git-commit

Safe git commit workflow for staged or selected files.

## Quick Start

```
/git-commit
```

Ask questions like:

- "Commit the staged changes."
- "Create a commit for these files."
- "Commit the new skill work."

## What This Skill Does

1. Reviews repository status, unstaged diff, staged diff, and recent commit history.
2. Separates staged and unstaged changes before action.
3. Stages only explicit file paths.
4. Drafts a present-tense commit message for user approval.
5. Commits with hooks enabled and verifies the resulting commit.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.0.3 | 2026-10-14 | Added a git-commit-push redirect to the description. |
| 1.0.2   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.1   | 2026-05-21 | Added workspace `PROJECTS/{project}/project-state.md` tracking for commits belonging to tracked projects. |
| 1.0.0   | 2026-05-15 | Initial release adapted from the provided `git-commit` workflow; added repo-standard metadata and portable commit-message guidance. |
