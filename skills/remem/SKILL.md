---
name: remem
description: "Memory and knowledge engine CLI for session recall, error-pattern storage, preferences, reflexions, search, consolidation, and agent-to-agent handoffs. Use when starting a session (mandatory), when recording errors or retrospectives, searching prior memory, or handing work between agents; replaces inline memory usage patterns."
metadata:
  model: sonnet
---

# Skill: remem

remem is the memory & knowledge engine CLI. Use it for session recall, pattern storage, preference tracking, agent-to-agent handoffs, search, and housekeeping. This skill is the single source of truth for all memory operations — agents load this instead of maintaining inline memory snippets.

## Contents

- Memory architecture — Hermes and Supermemory inspired design
- Do not use this skill when — out-of-scope cases
- Quick Reference — session start, store error/preference/reflexion/snapshot, log event, search, consolidate
- Session Lifecycle — start, during work, end/PDCA completion
- Memory Operations — read, write, agent-to-agent, housekeeping
- Search Operations — memory search (CLI) and document search (server mode)
- System Operations — CLI vs server-mode commands
- Output Formats and Parameter Types — reference tables
- Common Patterns by Agent Role — per-role recipes (@dev, @explore, Alfred, @pm/@sm)
- Notes — caveats

## Hermes & Supermemory Inspired Memory Architecture

OpenCode integrates an automated memory lifecycle through background hooks & hybrid search:

1. **Pre-Tool Memory Retrieval (`tool.execute.before`)**: Automatically extracts target files, commands, or skill names before execution, performs Hybrid Search over `remem` memory, and injects relevant `ErrorPattern` and `KnowHow` hints into context.
2. **Post-Tool Failure Auto-Capture (`tool.execute.after`)**: Detects execution errors (nonzero exit code, exception tracebacks) and automatically creates `candidate` ErrorPattern blocks for passive indexing.
3. **Session Compaction Recovery (`session.compacting`)**: Captures active session state before context truncation and restores key knowledge blocks back into surviving context.
4. **Session End Decay & Promotion (`session.end`)**: Runs `remem memory consolidate` & `auto-promote` to decay stale memories and elevate frequent high-importance candidates to `durable` status.
5. **Hybrid Search RAG (`hybridSearch`)**: Combines Sparse (BM25 Keyword) and Dense vector similarity ranking for accurate context retrieval.

## Do not use this skill when

- You need document search or cross-collection search (use MCP server mode)
- You need directory indexing or onboarding (use MCP server mode)

## Quick Reference (Most Common Operations)

### Session Start (MANDATORY — every session)

```bash
remem memory recall --trigger session_start --project "<auto>"
```

### Store Error Pattern

```bash
remem memory set \
  --label "ErrorPattern_YYMMDDHHmm_<desc>" \
  --content "Trigger: ...\nMistake: ...\nRule: ..." \
  --importance 0.7 \
  --tags '["error-pattern"]' \
  --project "<auto>"
```

### Store User Preference

```bash
remem memory set \
  --label "UserPref_<desc>" \
  --content "..." \
  --importance 0.9 \
  --tags '["user-preference"]' \
  --project "<auto>"
```

### Store Reflexion (Self-Critique)

```bash
remem memory set \
  --label "Reflexion_YYMMDDHHmm" \
  --content "What went well: ...\nWhat went wrong: ...\nRule: When [trigger], do [correct] instead of [mistake]" \
  --importance 0.8 \
  --tags '["reflexion", "self-critique"]' \
  --project "<auto>"
```

### Store Session Snapshot

```bash
remem memory set \
  --label "SessionSnapshot_latest" \
  --content "task: ...\nbranch: ...\npdca_phase: ...\nprogress: ...\nnext_action: ..." \
  --importance 1.0 \
  --tags '["session-snapshot"]' \
  --project "<auto>"
```

### Log Event

```bash
remem memory set \
  --label "EventLog_<desc>" \
  --content "..." \
  --tags '["event-log"]'
```

### Search Memory

```bash
remem search --query "<keywords>" --collection memory --limit 5
```

### Consolidate + Health Check

```bash
remem memory consolidate && remem memory stats
```

## Session Lifecycle

### 1. Session Start (MANDATORY)

```bash
remem memory recall --trigger session_start --project "<auto>"
```

Returns: snapshots, error patterns, preferences, reflexions, PDCA state, handoff context.

> **Note**: `session_start` trigger now includes handoff context that was previously returned by `before_delegate`. No separate `before_delegate` call is needed — use the cached recall result for delegation context.

### 2. During Work

- Record error patterns **immediately** when mistakes happen
- Store preferences when user corrects behavior
- Use targeted search for debugging:

```bash
remem search --query "<keywords>" --collection memory --limit 10
remem memory search --query "<keywords>" --tags '["error-pattern"]'
```

### 3. Session End / PDCA Completion

```bash
remem memory consolidate && remem memory stats
remem memory set --label "Reflexion_YYMMDDHHmm" --content "..." --importance 0.8 --tags '["reflexion"]' --project "<auto>"
```

## Memory Operations (Full Reference)

### Read Operations

| Command | Purpose |
|---------|---------|
| `remem memory get --label X` | Retrieve specific block by label |
| `remem memory list [--scope project] [--tags '["X"]'] [--limit N]` | List blocks with optional filters |
| `remem memory search --query "X" [--tags '["Y"]']` | Search blocks by keyword match |
| `remem memory recall --trigger T --project "<auto>"` | Structured recall (see triggers below) |
| `remem memory related --label X` | Get 1-hop related blocks |
| `remem memory stats [--scope project] [--project "<auto>"]` | Health metrics and capacity info |

**Valid recall triggers:** `session_start`, `before_task`, `before_delegate`, `on_failure`

### Write Operations

| Command | Purpose |
|---------|---------|
| `remem memory set --label X --content "..." [--importance 0.8] [--tags '["Y"]']` | Create or overwrite a block |
| `remem memory update --label X --content "append text"` | Append content to existing block |
| `remem memory replace --label X --old-str "old" --new-str "new"` | Find-and-replace within a block |
| `remem memory delete --label X` | Delete a block permanently |
| `remem memory promote --label X [--durability durable]` | Promote block durability |
| `remem memory unarchive --label X` | Resurrect an archived block |

### Agent-to-Agent Operations

| Command | Purpose |
|---------|---------|
| `remem memory handoff --label "Handoff_from_to" --content "..."` | Create agent handoff block |
| `remem memory distill --label "Analysis_topic" --content "..."` | Store analysis/distillation |

Both accept `--related-to '[{"label":"X","relation":"from"}]'` for linking.

### Housekeeping

| Command | Purpose |
|---------|---------|
| `remem memory consolidate` | Decay + dedup + capacity enforcement |
| `remem memory stats` | Block counts, capacity, avg importance/age |

## Search Operations

### Memory Search (CLI)

```bash
remem search --query "pattern" --collection memory \
  [--limit 10] \
  [--tags '["X"]'] \
  [--project "<auto>"] \
  [--json]
```

Also available via `remem memory search --query "..." [--tags ...]`.

### Document Search (Server Mode Only)

Document and cross-collection search require the MCP server (`remem serve`).
For document/code search, use the `Grep` and `Glob` tools directly. For memory-only search, use the CLI above.
The `--doc-id` flag also requires server mode.

## System Operations

### CLI Available

```bash
remem system status                # Cache dir, block count, project
remem system check-onboarding      # Check if onboarding completed
```

### Server Mode Only

```bash
# These require `remem serve` (MCP server):
remem system index --path /dir     # Index a directory
remem system onboarding            # Run project onboarding
remem system maintenance           # Trigger maintenance cycle
```

## Output Formats

- **Default:** human-readable text
- **JSON:** append `--json` to any command for machine-readable output

## Parameter Types

| Parameter | Type | Example |
|-----------|------|---------|
| `--tags` | JSON array string | `'["error-pattern", "critical"]'` |
| `--related-to` | JSON array string | `'[{"label": "X", "relation": "from"}]'` |
| `--importance` | float 0.0–1.0 | `0.7` |
| `--scope` | `all` / `global` / `project` | `project` |
| `--project` | project name string | Use `<auto>` for auto-detection |
| `--trigger` | recall trigger | `session_start` / `before_delegate` / `before_task` / `on_failure` |
| `--durability` | durability level | `transient` / `candidate` / `durable` |
| `--limit` | integer | `10` |
| `--decay-aware` | flag (no value) | Enables decay-aware ranking |
| `--include-archived` | flag (no value) | Include archived blocks |
| `--include-event-logs` | flag (no value) | Include event log blocks |
| `--clear-project` | flag (no value) | Remove project binding on update |

## Common Patterns by Agent Role

### All Agents — Session Start

```bash
remem memory recall --trigger session_start --project "<auto>"
```

### @dev / @frontend — Error Recording

```bash
remem memory set \
  --label "ErrorPattern_YYMMDDHHmm_<desc>" \
  --content "Trigger: ...\nMistake: ...\nRule: ..." \
  --importance 0.7 \
  --tags '["error-pattern"]' \
  --project "<auto>"
```

### @explore — RETROSPECTION

```bash
remem memory consolidate
remem memory stats
remem memory set \
  --label "Reflexion_YYMMDDHHmm" \
  --content "What went well: ...\nWhat went wrong: ...\nRule: ..." \
  --importance 0.8 \
  --tags '["reflexion", "self-critique"]' \
  --project "<auto>"
```

### Alfred — SCRIBE Phase

```bash
remem memory consolidate
remem memory stats
remem memory distill \
  --label "Analysis_<topic>" \
  --content "..." \
  --related-to '[{"label":"source","relation":"distilled_from"}]'
remem memory promote --label "Analysis_<topic>"
```

### Alfred — Before Delegation

```bash
# No separate before_delegate call needed — session_start recall includes handoff context
# For complex handoffs, create a handoff block:
remem memory handoff \
  --label "Handoff_dev_to_qa" \
  --content "Task: ...\nChanges: ...\nBranch: ..." \
  --related-to '[{"label":"task","relation":"from"}]'
```

### @pm / @sm — Research

```bash
remem search --query "requirements" --collection memory --limit 3
remem memory set \
  --label "PRD_<feature>" \
  --content "..." \
  --importance 0.8 \
  --tags '["requirements"]' \
  --project "<auto>"
```

## Notes

- `remem` must be on PATH — run `./scripts/setup-remem.sh` to install via `cargo install` (to `~/.cargo/bin`) or symlink the debug binary to `~/.local/bin`
- Replace `<auto>` with the detected project name at invocation time
- Session snapshot (`SessionSnapshot_latest`) is always overwritten, not versioned — keep under 2000 chars
- `action: "log"` was removed — use `set` with `--tags '["event-log"]'` instead
