---
name: git-commit-push
description: "Commits changes and pushes them to a remote branch safely: reviews repository state, stages only named files, gets commit-message approval, commits with hooks enabled, verifies the commit, pushes the current branch, and verifies remote status. Use only when the user explicitly asks to commit and push. Do not use for commit-only requests (git-commit), normal editing, status checks, or force pushes to main or master."
license: MIT
compatibility: >
  Requires git, an active git repository, and network/remote access for push.
  Use the current working directory unless the user explicitly provides another
  repository path.
metadata:
  demo-skills-version: "1.0.4"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "workflow"
---

# git-commit-push: Safe Commit and Push Workflow

You create a git commit and push it only after the user explicitly asks for both.

## Contents

- When to use this skill — applicability and exclusions
- Instructions — review, stage, approve message, commit, push, verify
- Commit message format — required message structure
- Project state tracking / Gotchas / Examples

## When to use this skill

Use `git-commit-push` when the user says things like:

- "Commit and push this work."
- "Commit these changes and push the branch."
- "Save this to git and push it."
- "Commit, then push to origin."

Use `git-commit` instead when the user only asks to commit.

## Instructions

1. Confirm the repository path. Use the current working directory unless the user gives a different repo path.
2. Review current state before staging or committing:
   - `git status --short --branch`
   - `git diff`
   - `git diff --staged`
   - `git log -10 --oneline`
3. Present the current branch, modified files, deleted files, untracked files, staged changes, and unstaged changes. Mention suspicious files such as secrets, credentials, large binaries, build outputs, or generated artifacts.
4. If files need staging, ask which exact files to stage. If the user requested committing already staged changes and staged changes exist, do not stage additional files unless they ask.
5. Stage only named files with `git add -- <file1> <file2>`. Never use `git add -A` or `git add .`.
6. Re-check `git diff --staged` and draft a commit message.
7. Show the commit message to the user and ask for approval before committing.
8. Commit using a safe non-interactive multi-line message method, such as `git commit -F <message-file>` or an equivalent heredoc pattern supported by the active shell.
9. Verify the commit with `git log -1 --stat`.
10. Get the current branch with `git branch --show-current`.
11. State the remote and branch, ask the user to confirm the push, then push with `git push origin <branch>`. If the branch has no upstream, use `git push -u origin <branch>`.
12. Verify with `git status --short --branch` and `git log -1 --oneline`.

## Commit message format

Use this format:

```text
Brief present-tense summary

Explain why the change was made and the approach taken.
Focus on the problem solved, not a file-by-file list.
```

Rules:

- First line is 50 characters or fewer when practical.
- Use present tense: "Add workflow skill", not "Added workflow skill".
- Add a body for non-trivial changes.
- Keep the body focused on why and context.

## Project state tracking

Use `project-state-tracking` when the commit and push belong to a tracked project. Read or create `<project-root>/.solution_context/project-state.md` through that skill before committing and record the requested scope, agreed files, validation, resulting hash, push target, and remote status. The context directory is ignored by default unless explicitly tracked: never use `git add -f`, force-add it, stage it, or include it in the commit.

## Gotchas

- Never commit or push unless the user explicitly asks for both.
- Never use `git status -uall`; it can be too expensive in large worktrees.
- Never stage secrets such as `.env`, `credentials.json`, `*.secret`, keys, tokens, or private certs.
- Never stage large binaries or build artifacts unless the user explicitly confirms the exact file.
- Never skip hooks unless the user explicitly requests it after seeing the risk.
- Never run `git push --force`, `git push -f`, or `git push --force-with-lease` unless the user explicitly asks for a force push, names the target branch, and confirms they understand it can overwrite remote work. Always refuse force-push to `main` or `master` and explain the risk; for any other branch, refuse without an explicit named-branch confirmation.
- If a pre-commit hook fails, the commit did not happen. Fix the issue, re-stage named files, create a new commit, then push. Do not use `git commit --amend` after a hook failure unless the user explicitly asks to amend.
- If push is rejected because the branch is behind, stop and explain that the branch needs integration before retrying.

## Examples

**User:** "Commit and push these changes."

Review status, diffs, branch, and recent log. Ask which files to stage if needed. Draft the commit message and ask for approval. Commit, push the current branch, and verify status.

**User:** "Push this to origin after committing the staged files."

Do not stage extra files. Commit only the staged changes after message approval, then push the current branch.
