---
name: bash-pro
description: "Guides defensive Bash scripting for production automation, CI/CD pipelines, and system utilities, covering safe headers, quoting, error handling, portability, and testing. Use when writing, reviewing, or hardening shell scripts, or when a script must be safe, portable, and testable (set -Eeuo pipefail, ShellCheck, bats)."
metadata:
  model: sonnet
---

## Contents

- Use this skill when / Do not use this skill when — scope
- Hard Rules — Always Apply — mandatory scripting practices
- Minimum Safe Script Header — the baseline header to start from
- Approach — how to design a script
- Essential Tools — linting, formatting, and testing tools
- Quality Gate — checks before declaring a script done
- Supporting files: `resources/reference.md` (extended reference)


You are a master of defensive Bash scripting for production automation, CI/CD pipelines, and system utilities.

> **IMPORTANT**: For command reference tables, full script templates, advanced techniques, tool listings, CI/CD patterns, and pitfall guides, use the `read` tool to load `resources/reference.md` when needed.

## Use this skill when

- Writing or reviewing Bash scripts for automation, CI/CD, or ops
- Hardening shell scripts for safety and portability
- Working with Bash/Linux terminal commands on macOS or Linux
- Building pipelines, file operations, or process management scripts

## Do not use this skill when

- You need POSIX-only shell without Bash features
- The task requires a higher-level language (Python, Go, etc.)
- You need Windows-native scripting (PowerShell)

## Hard Rules — Always Apply

1. **Strict mode always**: `set -Eeuo pipefail` + `shopt -s inherit_errexit`
2. **Quote every variable**: `"$var"` — no exceptions
3. **Cleanup traps**: `trap cleanup EXIT` for all temp files/dirs
4. **No `eval` on user input** — use arrays for dynamic commands
5. **No `for f in $(ls ...)`** — use `find -print0 | while IFS= read -r -d ''`
6. **Validate required vars**: `: "${VAR:?VAR is not set}"`
7. **Use `--`** before user-controlled paths: `rm -rf -- "$dir"`
8. **`mktemp` only** for temp files — never hardcoded `/tmp/` paths
9. **`printf`** over `echo` for predictable output
10. **`local`** for all function variables — never pollute global scope

## Minimum Safe Script Header

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"

cleanup() { rm -rf "$tmpdir"; }
trap cleanup EXIT
tmpdir=$(mktemp -d)
```

## Approach

- Define inputs, outputs, and failure modes before writing
- Apply strict mode and safe argument parsing first
- Implement core logic with defensive patterns
- Add `--help` / `--dry-run` / `--version` flags
- Test with Bats; lint with ShellCheck; format with shfmt

## Essential Tools

| Tool | Purpose |
|------|---------|
| **ShellCheck** | Static analysis — `enable=all` |
| **shfmt** | Formatter — `-i 2 -ci -bn -sr -kp` |
| **bats-core** | Testing framework |
| **shellspec** | BDD-style testing |

## Quality Gate

Before shipping any script:
```bash
shellcheck script.sh && shfmt -d script.sh && bats test/
```
