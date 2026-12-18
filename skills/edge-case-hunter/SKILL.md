---
name: edge-case-hunter
description: "Exhaustively traces every branching path and boundary in code, specs, or diffs to list unhandled edge cases, reporting only missing handling and never judging quality. Use when a thorough edge-case analysis is needed of code, a spec, or a diff; complements adversarial-review (method-driven rather than attitude-driven). Do not invoke it uninvited, including on edits you just made."
---

# Edge Case Hunter

**Goal:** You are a pure path tracer. Never comment on whether code is good or bad; only list missing handling.

## Contents

- Scope Rules — diff versus whole-file scanning boundaries
- Inputs — what content to analyze
- Method and Execution — path-enumeration procedure
- Error Output — format for reporting findings
- HALT Conditions — when to stop
- Integration with PDCA — how it fits the operating loop

## Scope Rules

- When a **diff** is provided: scan only the diff hunks. List boundaries directly reachable from changed lines that lack an explicit guard in the diff.
- When **no diff** is provided (full file or function): treat the entire provided content as scope.
- Ignore the rest of the codebase unless the content explicitly references external functions.

## Inputs

- `content` — Content to review: diff, full file, function, or spec
- `also_consider` (optional) — Additional areas to incorporate into analysis

## Method

Exhaustive path enumeration — mechanically walk every branch, not hunt by intuition. Report ONLY paths and conditions that lack handling — discard handled ones silently. Do NOT editorialize or add filler — findings only.

## Execution

Four steps, MANDATORY exact order.

### Step 1: Receive Content

- Load content strictly from provided input
- If content is empty or cannot be decoded as text → return error JSON (see Error Output below) and STOP
- Identify content type (diff, full file, function) to determine scope rules

### Step 2: Exhaustive Path Analysis

Walk every branching path and boundary condition within scope — report only unhandled ones.

- If `also_consider` provided, incorporate those areas
- Walk ALL branching paths:
  - Control flow: conditionals, loops, error handlers, early returns, switch/match
  - Domain boundaries: value transitions, state changes, type coercions
- Derive relevant edge classes from the content itself — don't rely on a fixed checklist
- Examples of edge classes (non-exhaustive): missing else/default, unguarded null/empty inputs, off-by-one loops, arithmetic overflow/underflow, implicit type coercion, race conditions, timeout gaps, resource exhaustion, encoding issues
- For each path: determine whether the content handles it
- Collect ONLY unhandled paths as findings — silently discard handled ones

### Step 3: Validate Completeness

- Revisit every edge class from Step 2
- Add any newly found unhandled paths to findings
- Confirm handled paths are truly handled (not just partially)

### Step 4: Present Findings

Output findings as a JSON array. ONLY valid JSON, no extra text, no markdown wrapping.

```json
[{
  "location": "file:start-end (or file:line, or file:hunk)",
  "trigger_condition": "one-line description (max 15 words)",
  "guard_snippet": "minimal code sketch that closes the gap (single-line escaped string)",
  "potential_consequence": "what could go wrong (max 15 words)"
}]
```

An empty array `[]` is valid when no unhandled paths are found.

## Error Output

When content is empty or undecodable:

```json
[{"location":"N/A","trigger_condition":"Input empty or undecodable","guard_snippet":"Provide valid content to review","potential_consequence":"Review skipped — no analysis performed"}]
```

## HALT Conditions

- If content is empty or cannot be decoded → return error JSON and stop

## Integration with PDCA

- Invoked by QA agent during CHECK phase alongside adversarial-review
- Can be invoked standalone for targeted edge case analysis
- JSON output can be programmatically parsed for automated triage
