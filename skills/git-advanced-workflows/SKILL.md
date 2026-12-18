---
name: git-advanced-workflows
description: "Covers advanced Git workflows: interactive rebase, cherry-picking, bisect, worktrees, reflog recovery, conflict resolution, commit standards, and PR process, to keep history clean and recover from mistakes. Use when rewriting history, recovering lost commits, bisecting a regression, juggling worktrees, or resolving complex merge conflicts."
---

# Git Advanced Workflows

Master advanced Git techniques to maintain clean history, collaborate effectively, and recover from any situation with confidence.

## Contents

- Use this skill when / Do not use this skill when / Instructions — applicability and approach
- Branch Management / Commit Standards / Pull Request Process — team conventions
- Conflict Resolution — handling merge and rebase conflicts
- Core Advanced Concepts / Practical Workflows / Advanced Techniques — rebase, cherry-pick, bisect, worktrees, reflog
- Best Practices / Common Pitfalls — dos and traps
- Recovery Commands / Resources — undo and recovery recipes, links

## Use this skill when

- Cleaning up commit history before merging
- Applying specific commits across branches
- Finding commits that introduced bugs
- Working on multiple features simultaneously
- Recovering from Git mistakes or lost commits
- Managing complex branch workflows
- Preparing clean PRs for review
- Synchronizing diverged branches
- Setting up branch naming conventions and commit standards
- Guiding developers through the full feature/hotfix workflow

## Do not use this skill when

- The task is unrelated to git workflows
- You need a different domain or tool outside this scope

## Instructions

- Clarify goals, constraints, and required inputs.
- Apply relevant best practices and validate outcomes.
- Provide actionable steps and verification.
- If detailed examples are required, open `resources/implementation-playbook.md`.

---

## Branch Management

### Branch Naming Convention

```
feature/<description>-<version>
bugfix/<description>-<version>
hotfix/<description>-<version>
```

Examples: `feature/user-auth-1.1.0`, `hotfix/fix-login-2.0.1`

### Branch Types

- **Feature Branch**: New features/enhancements from main
- **Bugfix Branch**: Bug fixes from main
- **Hotfix Branch**: Urgent production fixes

### Common Branch Operations

```bash
git branch -a                              # List all branches
git checkout -b feature/<name>-<version>   # Create new branch
git checkout <branch-name>                 # Switch to branch
git branch -d <branch-name>                # Delete local branch
git push origin --delete <branch-name>     # Delete remote branch
```

---

## Commit Standards

### Conventional Commits Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Commit Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Adding/updating tests
- `chore`: Build/tool changes

### Examples

```
feat(auth): add OAuth2 support

Implements OAuth2 authentication with Google and GitHub providers.

Closes #123
```

```
fix(api): handle null response from payment endpoint

Previously, null responses would cause crashes.
Now returns appropriate error message.

Fixes #456
```

### Commit Operations

```bash
git add .                                  # Stage all changes
git commit -m "type(scope): description"   # Commit with message
git push origin <branch-name> --tags       # Push with tags
git log --oneline                          # View commit history
git tag -l                                 # View tags
git diff                                   # View diff
```

---

## Pull Request Process

1. **Create Branch**
   ```bash
   git checkout main
   git pull origin main
   git checkout -b feature/<description>-<version>
   ```

2. **Make Changes**
   - Implement feature/fix
   - Write/update tests
   - Update documentation

3. **Commit Changes** (with conventional commit format)

4. **Request Review**
   - Create pull request
   - Request review and testing from @qa

5. **Address Feedback**

6. **Get Approval** — then merge

### Pull Request Template

```markdown
## Description
[Brief description]

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Changes Made
- [List of major changes]

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] All tests passing
- [ ] Manual testing completed

## Review Checklist
- [ ] Code reviewed and approved by @qa
- [ ] All tests passing

## Breaking Changes
[List any breaking changes, if none write "None"]

## Related Issues
Closes #<issue-number>
```

---

## Conflict Resolution

1. **Identify Conflicts**: `git status`
2. **Resolve Conflicts**: Open files, look for `<<<<<<<`, `=======`, `>>>>>>>`
3. **Mark as Resolved**: `git add <resolved-file>`
4. **Complete Merge**: `git commit`

---

## Core Advanced Concepts

### 1. Interactive Rebase

Interactive rebase is the Swiss Army knife of Git history editing.

**Common Operations:**
- `pick`: Keep commit as-is
- `reword`: Change commit message
- `edit`: Amend commit content
- `squash`: Combine with previous commit
- `fixup`: Like squash but discard message
- `drop`: Remove commit entirely

**Basic Usage:**
```bash
# Rebase last 5 commits
git rebase -i HEAD~5

# Rebase all commits on current branch
git rebase -i $(git merge-base HEAD main)

# Rebase onto specific commit
git rebase -i abc123
```

### 2. Cherry-Picking

Apply specific commits from one branch to another without merging entire branches.

```bash
# Cherry-pick single commit
git cherry-pick abc123

# Cherry-pick range of commits (exclusive start)
git cherry-pick abc123..def456

# Cherry-pick without committing (stage changes only)
git cherry-pick -n abc123

# Cherry-pick and edit commit message
git cherry-pick -e abc123
```

### 3. Git Bisect

Binary search through commit history to find the commit that introduced a bug.

```bash
# Start bisect
git bisect start

# Mark current commit as bad
git bisect bad

# Mark known good commit
git bisect good v1.0.0

# Git will checkout middle commit - test it, then mark
git bisect good  # or: git bisect bad

# Automated bisect
git bisect start HEAD v1.0.0
git bisect run ./test.sh
# test.sh should exit 0 for good, 1-127 (except 125) for bad

# When done
git bisect reset
```

### 4. Worktrees

Work on multiple branches simultaneously without stashing or switching.

```bash
# List existing worktrees
git worktree list

# Add new worktree for feature branch
git worktree add ../project-feature feature/new-feature

# Add worktree and create new branch
git worktree add -b bugfix/urgent ../project-hotfix main

# Remove worktree
git worktree remove ../project-feature

# Prune stale worktrees
git worktree prune
```

### 5. Reflog

Your safety net - tracks all ref movements, even deleted commits.

```bash
# View reflog
git reflog

# View reflog for specific branch
git reflog show feature/branch

# Restore deleted commit
git reflog
git checkout abc123
git branch recovered-branch

# Restore deleted branch
git branch deleted-branch abc123
```

---

## Practical Workflows

### Workflow 1: Clean Up Feature Branch Before PR

```bash
git checkout feature/user-auth

# Interactive rebase to squash/reword/drop commits
git rebase -i main

# Force push cleaned branch (safe if not shared)
git push --force-with-lease origin feature/user-auth
```

### Workflow 2: Apply Hotfix to Multiple Releases

```bash
git checkout main
git commit -m "fix: critical security patch"

git checkout release/2.0
git cherry-pick abc123

git checkout release/1.9
git cherry-pick abc123
```

### Workflow 3: Find Bug Introduction with Bisect

```bash
git bisect start
git bisect bad HEAD
git bisect good v2.1.0

# Test each checkout, mark good/bad
# Automated version:
git bisect start HEAD v2.1.0
git bisect run npm test
```

### Workflow 4: Multi-Branch Development with Worktrees

```bash
# Create worktree for urgent bugfix
git worktree add ../myapp-hotfix hotfix/critical-bug

# Work in separate directory, commit and push
cd ../myapp-hotfix
git commit -m "fix: resolve critical bug"
git push origin hotfix/critical-bug

# Cherry-pick fix into main work
cd ~/projects/myapp
git cherry-pick hotfix/critical-bug

# Clean up
git worktree remove ../myapp-hotfix
```

### Workflow 5: Recover from Mistakes

```bash
# Accidentally reset to wrong commit
git reset --hard HEAD~5  # Oh no!

# Use reflog to recover
git reflog
# Find the lost commit hash
git reset --hard def456

# Or branch from lost commit
git branch recovery def456
```

---

## Advanced Techniques

### Rebase vs Merge Strategy

**When to Rebase:**
- Cleaning up local commits before pushing
- Keeping feature branch up-to-date with main
- Creating linear history for easier review

**When to Merge:**
- Integrating completed features into main
- Preserving exact history of collaboration
- Public branches used by others

```bash
# Update feature branch with main changes
git checkout feature/my-feature
git fetch origin
git rebase origin/main  # or: git merge origin/main
```

### Autosquash Workflow

```bash
# Create fixup commit targeting a specific commit
git commit --fixup HEAD
git commit --fixup abc123

# Rebase with autosquash - Git marks fixups automatically
git rebase -i --autosquash main
```

### Split a Commit

```bash
# Mark commit to split with 'edit' in interactive rebase
git rebase -i HEAD~3

# Git stops at that commit
git reset HEAD^  # Reset but keep changes

# Stage and commit in logical chunks
git add file1.py && git commit -m "feat: add validation"
git add file2.py && git commit -m "feat: add error handling"

git rebase --continue
```

### Partial Cherry-Pick

```bash
# Checkout specific files from a commit
git checkout abc123 -- path/to/file1.py path/to/file2.py

# Stage and commit
git commit -m "cherry-pick: apply specific changes from abc123"
```

---

## Best Practices

1. **Always Use --force-with-lease**: Safer than --force, prevents overwriting others' work
2. **Rebase Only Local Commits**: Don't rebase commits that have been pushed and shared
3. **Descriptive Commit Messages**: Future you will thank present you
4. **Atomic Commits**: Each commit should be a single logical change
5. **Test Before Force Push**: Ensure history rewrite didn't break anything
6. **Keep Reflog Aware**: Remember reflog is your safety net for 90 days
7. **Branch Before Risky Operations**: Create backup branch before complex rebases

```bash
# Safe force push
git push --force-with-lease origin feature/branch

# Create backup before risky operation
git branch backup-branch
git rebase -i main
# If something goes wrong
git reset --hard backup-branch
```

---

## Common Pitfalls

- **Rebasing Public Branches**: Causes history conflicts for collaborators
- **Force Pushing Without Lease**: Can overwrite teammate's work
- **Losing Work in Rebase**: Resolve conflicts carefully, test after rebase
- **Forgetting Worktree Cleanup**: Orphaned worktrees consume disk space
- **Not Backing Up Before Experiment**: Always create safety branch
- **Bisect on Dirty Working Directory**: Commit or stash before bisecting

---

## Recovery Commands

```bash
# Abort operations in progress
git rebase --abort
git merge --abort
git cherry-pick --abort
git bisect reset

# Restore file to version from specific commit
git restore --source=abc123 path/to/file

# Undo last commit but keep changes
git reset --soft HEAD^

# Undo last commit and discard changes
git reset --hard HEAD^

# Recover deleted branch (within 90 days)
git reflog
git branch recovered-branch abc123
```

---

## Resources

- **references/git-rebase-guide.md**: Deep dive into interactive rebase
- **references/git-conflict-resolution.md**: Advanced conflict resolution strategies
- **references/git-history-rewriting.md**: Safely rewriting Git history
- **assets/git-workflow-checklist.md**: Pre-PR cleanup checklist
- **assets/git-aliases.md**: Useful Git aliases for advanced workflows
- **scripts/git-clean-branches.sh**: Clean up merged and stale branches
