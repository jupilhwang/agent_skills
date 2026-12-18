# Bash Pro — Deep Reference

## Essential Command Tables

### Command Chaining

| Operator | Meaning | Example |
|----------|---------|---------|
| `;` | Run sequentially | `cmd1; cmd2` |
| `&&` | Run if previous succeeded | `npm install && npm run dev` |
| `\|\|` | Run if previous failed | `npm test \|\| echo "Tests failed"` |
| `\|` | Pipe output | `ls \| grep ".js"` |

### File Operations

| Task | Command |
|------|---------|
| List all | `ls -la` |
| Find files | `find . -name "*.js" -type f` |
| File content | `cat file.txt` |
| First N lines | `head -n 20 file.txt` |
| Last N lines | `tail -n 20 file.txt` |
| Follow log | `tail -f log.txt` |
| Search in files | `grep -r "pattern" --include="*.js"` |
| File size | `du -sh *` |
| Disk usage | `df -h` |

### Process Management

| Task | Command |
|------|---------|
| List processes | `ps aux` |
| Find by name | `ps aux \| grep node` |
| Kill by PID | `kill -9 <PID>` |
| Find port user | `lsof -i :3000` |
| Kill port | `kill -9 $(lsof -t -i :3000)` |
| Background | `npm run dev &` |
| Jobs | `jobs -l` |
| Bring to front | `fg %1` |

### Text Processing

| Tool | Purpose | Example |
|------|---------|---------|
| `grep` | Search | `grep -rn "TODO" src/` |
| `sed` | Replace | `sed -i 's/old/new/g' file.txt` |
| `awk` | Extract columns | `awk '{print $1}' file.txt` |
| `cut` | Cut fields | `cut -d',' -f1 data.csv` |
| `sort` | Sort lines | `sort -u file.txt` |
| `uniq` | Unique lines | `sort file.txt \| uniq -c` |
| `wc` | Count | `wc -l file.txt` |

### Network

| Task | Command |
|------|---------|
| Download | `curl -O https://example.com/file` |
| API request | `curl -X GET https://api.example.com` |
| POST JSON | `curl -X POST -H "Content-Type: application/json" -d '{"key":"value"}' URL` |
| Check port | `nc -zv localhost 3000` |

---

## Script Template

```bash
#!/usr/bin/env bash
set -Eeuo pipefail  # Exit on error, undefined var, pipe fail

RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"

log_info()  { echo -e "${GREEN}[INFO]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1" >&2; }

cleanup() {
    echo "Cleaning up..."
    rm -f /tmp/tempfile
}
trap cleanup EXIT

main() {
    log_info "Starting..."
    # Your logic here
    log_info "Done!"
}

main "$@"
```

---

## Common Patterns

### Check if command exists
```bash
if command -v node &> /dev/null; then
    echo "Node is installed"
fi
```

### Default variable value
```bash
NAME=${1:-"default_value"}
```

### Read file line by line (NUL-safe)
```bash
while IFS= read -r line; do
    echo "$line"
done < file.txt
```

### Loop over files safely
```bash
while IFS= read -r -d '' file; do
    echo "Processing $file"
done < <(find . -name "*.js" -print0)
```

### Required environment variables
```bash
: "${REQUIRED_VAR:?REQUIRED_VAR is not set}"
```

---

## Defensive Programming Rules

- Always use `set -Eeuo pipefail` + `shopt -s inherit_errexit`
- Quote ALL variable expansions: `"$var"` not `$var`
- Use `[[ ]]` for conditions (Bash) or `[ ]` for POSIX
- Use `mktemp` + `trap cleanup EXIT` for temp files
- Use `readonly` for constants
- Use `local` for all function variables
- Use `IFS=$'\n\t'` to prevent space word splitting
- Use `--` before user input: `rm -rf -- "$dir"`
- Never use `eval` on user input
- Use `timeout 30s command` for external calls

## Safety & Security

- Validate numeric input: `[[ $num =~ ^[0-9]+$ ]]`
- Sanitize before using in commands
- Set restrictive umask: `(umask 077; touch "$secure_file")`
- Log security-relevant operations
- Check exit codes of security-critical operations
- Validate env vars: `: "${REQUIRED_VAR:?not set}"`

## Performance Optimization

- Avoid subshells in loops — use `while read` instead of `for i in $(cat)`
- Use Bash builtins: `[[ ]]` instead of `test`, `${var//pat/repl}` instead of `sed`
- Batch operations (one `sed` with multiple expressions)
- Use `mapfile`/`readarray` for array population
- Store repeated command substitution results in variables
- Use `$(( ))` instead of `expr` for arithmetic
- Use associative arrays for lookups instead of repeated grepping
- Use `xargs -P $(nproc)` for parallel processing

## Advanced Techniques

```bash
# Error context
trap 'echo "Error at line $LINENO: exit $?" >&2' ERR

# Safe temp handling
trap 'rm -rf "$tmpdir"' EXIT
tmpdir=$(mktemp -d)

# Version checking
(( BASH_VERSINFO[0] >= 5 )) || exit 1

# Binary-safe arrays
readarray -d '' files < <(find . -print0)

# Associative arrays
declare -A config=([host]="localhost" [port]="8080")

# Parameter expansion tricks
${filename%.sh}     # remove extension
${path##*/}         # basename
${text//old/new}    # replace all

# Signal handling
trap cleanup_function SIGHUP SIGINT SIGTERM

# Command grouping with shared redirect
{ cmd1; cmd2; } > output.log

# Subshell isolation
( cd dir && cmd )

# Narerefs (Bash 4.3+)
declare -n ref=varname

# Parallel xargs
xargs -P $(nproc) -n 1 command
```

## Modern Bash Features (5.x)

- **Bash 5.0**: `${var@U}` uppercase, `${var@L}` lowercase
- **Bash 5.1**: Enhanced `${parameter@operator}` transformations
- **Bash 5.2**: `EPOCHREALTIME` microsecond precision
- **Bash 4.4+**: `${parameter@Q}` shell-quoted, `${parameter@E}` escape expansion
- **Bash 4.3+**: `wait -n` for any background job, `declare -n` narerefs
- **Bash 4.4+**: `mapfile -d delim` custom delimiters

## Compatibility & Portability

- `#!/usr/bin/env bash` — portable shebang
- Detect platform: `case "$(uname -s)" in Linux*) ... ;; Darwin*) ... ;; esac`
- Handle GNU vs BSD tool differences (e.g., `sed -i` vs `sed -i ''`)
- Test on all target platforms (Linux, macOS, BSD)
- Document minimum version requirements in script header

## CI/CD Integration

```yaml
# Example workflow
shellcheck *.sh && shfmt -d *.sh && bats test/
```

- **GitHub Actions**: Use `shellcheck-problem-matchers` for inline annotations
- **Pre-commit**: `.pre-commit-config.yaml` with `shellcheck`, `shfmt`, `checkbashisms`
- **Matrix testing**: Test across Bash 4.4, 5.0, 5.1, 5.2 on Linux and macOS

---

## Essential Tools

### Static Analysis & Formatting
- **ShellCheck**: `enable=all`, `external-sources=true`
- **shfmt**: `-i 2 -ci -bn -sr -kp`
- **checkbashisms**: Detect Bash-specific constructs for POSIX analysis
- **Semgrep**: SAST with custom rules

### Testing Frameworks
- **bats-core**: Maintained Bats fork with modern features
- **shellspec**: BDD-style testing with rich assertions
- **shunit2**: xUnit-style testing

### Modern Dev Tools
- **bashly**: CLI framework generator
- **basher**: Bash package manager
- **shdoc**: Generate markdown docs from comments
- **shellman**: Generate man pages

## Common Pitfalls

- `for f in $(ls ...)` → use `find -print0 | while IFS= read -r -d '' f`
- Unquoted variable expansions → always quote
- `set -e` without proper error trapping → use `set -Eeuo pipefail`
- `echo` for data output → use `printf`
- Missing cleanup traps → always `trap cleanup EXIT`
- Unsafe array population → use `readarray`/`mapfile`
- Ignoring binary-safe file handling → use NUL separators

## Quality Checklist

- [ ] Scripts pass ShellCheck with minimal suppressions
- [ ] Formatted consistently with shfmt
- [ ] Comprehensive Bats tests including edge cases
- [ ] All variable expansions properly quoted
- [ ] Error handling covers all failure modes
- [ ] Temporary resources cleaned up with EXIT traps
- [ ] Scripts support `--help` with clear usage
- [ ] Input validation prevents injection attacks
- [ ] Portable across target platforms (Linux, macOS)

## References

- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html)
- [Bash Pitfalls](https://mywiki.wooledge.org/BashPitfalls)
- [Bash Hackers Wiki](https://wiki.bash-hackers.org/)
- [ShellCheck](https://github.com/koalaman/shellcheck)
- [bats-core](https://github.com/bats-core/bats-core)
- [Pure Bash Bible](https://github.com/dylanaraps/pure-bash-bible)
