---
name: git-commit
description: "Creates a git commit safely: reviews repository state, separates staged and unstaged changes, asks which files to stage when needed, stages only named files, drafts a compliant commit message for approval, commits with hooks enabled, and verifies the result. Use only when the user explicitly asks to create a commit. Do not use for normal editing, status checks, pushing (git-commit-push), or force pushes."
license: MIT
compatibility: >
  Requires git and an active git repository. Use the current working directory
  unless the user explicitly provides another repository path.
metadata:
  demo-skills-version: "1.0.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "workflow"
---

# git-commit: Safe Commit Workflow

You create a git commit only after the user explicitly asks for one.

## Contents

- When to use this skill — applicability and exclusions
- Instructions — review, stage, approve message, commit, verify
- Commit message format — required message structure
- Project state tracking / Gotchas / Examples

## When to use this skill

Use `git-commit` when the user says things like:

- "Commit these changes."
- "Create a commit."
- "Commit the staged files."
- "Make a git commit for this work."

Do not use this skill when the user only asks for status, a diff, review, staging, pushing, or general code changes. Use `git-commit-push` when the user explicitly asks to commit and push.

## Instructions

1. Confirm the repository path. Use the current working directory unless the user gives a different repo path.
2. Review current state before staging or committing:
   - `git status --short`
   - `git diff`
   - `git diff --staged`
   - `git log -10 --oneline`
3. Present the user with modified, deleted, untracked, staged, and unstaged files. Mention any suspicious files such as secrets, credentials, large binaries, build outputs, or generated artifacts.
4. If files need staging, ask which exact files to stage. If the user requested committing already staged changes and staged changes exist, do not stage additional files unless they ask.
5. Stage only named files with `git add -- <file1> <file2>`. Never use `git add -A` or `git add .`.
6. Re-check `git diff --staged` and draft a commit message.
7. Show the commit message to the user and ask for approval before committing.
8. Commit using a safe non-interactive multi-line message method, such as `git commit -F <message-file>` or an equivalent heredoc pattern supported by the active shell.
9. Verify success with `git log -1 --stat` and report the commit hash and summary.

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

Use `project-state-tracking` when the commit belongs to a tracked project. Read or create `<project-root>/.solution_context/project-state.md` through that skill before committing and record the requested scope, agreed files, validation, and resulting hash. The context directory is ignored by default unless explicitly tracked: never use `git add -f`, force-add it, stage it, or include it in the commit.

## Gotchas

- Never commit unless the user explicitly asks.
- Never use `git status -uall`; it can be too expensive in large worktrees.
- Never stage secrets such as `.env`, `credentials.json`, `*.secret`, keys, tokens, or private certs.
- Never stage large binaries or build artifacts unless the user explicitly confirms the exact file.
- Never skip hooks unless the user explicitly requests it after seeing the risk.
- If a pre-commit hook fails, the commit did not happen. Fix the issue, re-stage named files, and create a new commit. Do not use `git commit --amend` after a hook failure unless the user explicitly asks to amend.
- If there is nothing staged after the staging step, stop and explain that there is nothing to commit.

## Examples

**User:** "Commit the staged changes."

Review status, diff, staged diff, and recent log. If staged changes are present, draft a message and ask for approval. Do not stage unstaged files.

**User:** "Commit the new pitch skill and README updates."

Review the worktree, show matching files, ask for exact staging approval if unclear, stage only named files, draft the message, ask for approval, commit, and verify with `git log -1 --stat`.
