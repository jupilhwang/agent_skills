---
name: distillator
description: "Performs lossless, LLM-optimized compression of source documents into token-efficient distillates that preserve every fact, decision, and constraint. Use when asked to distill, compress, or create a distillate of one or more documents."
---

# Distillator

## Contents

- **Overview** — what a distillate is and the lossless goal
- **When to Use / When NOT to Use** — triggers and exclusions
- **Inputs** — source documents and options
- **Execution** — distillation procedure
- **Source Analysis** — how to inventory facts and structure in the sources
- **Distillation Complete** — closing summary format
- **Integration with OpenCode** — use inside OpenCode
- **Common Mistakes** — frequent errors to avoid

## Overview

Produce hyper-compressed, token-efficient documents (distillates) from any set of source documents. A distillate preserves every fact, decision, constraint, and relationship while stripping all overhead that humans need and LLMs don't.

<HARD-GATE>
This is a COMPRESSION task, NOT a SUMMARIZATION task. Summaries are lossy. Distillates are lossless compression optimized for LLM consumption. If you find yourself dropping facts to "keep it brief" — STOP. You are summarizing, not distilling.
</HARD-GATE>

## When to Use

- User asks to "distill", "compress", or "create a distillate" of documents
- Preparing long planning docs, PRDs, or specs as context for downstream agents
- Compressing meeting notes, research findings, or multi-file codebases for LLM consumption
- Reducing token cost of documents fed into agent workflows
- Creating portable context that preserves full semantic content

## When NOT to Use

- User wants a **summary** (lossy, human-readable) — just summarize normally
- Source is already concise (<2K tokens) — compression overhead exceeds benefit
- Source is code — use code-specific tools, not document compression
- User wants editorial judgment on what matters — that's curation, not compression

## Inputs

| Parameter | Required | Description |
|-----------|----------|-------------|
| `source_documents` | Yes | One or more file paths or content blocks to distill |
| `downstream_consumer` | No | What workflow/agent consumes this distillate (helps optimize format) |
| `token_budget` | No | Approximate target size. Triggers semantic splitting when exceeded |
| `output_path` | No | Where to save. Default: adjacent to source with `-distillate.md` suffix |
| `--validate` | No | Flag: run round-trip reconstruction test after producing the distillate |

## Execution

```dot
digraph distillation {
    "Analyze Sources" [shape=box];
    "Route: single or fan-out?" [shape=diamond];
    "Compress (single)" [shape=box];
    "Compress (fan-out)" [shape=box];
    "Merge & Deduplicate" [shape=box];
    "Verify & Output" [shape=box];
    "--validate flag set?" [shape=diamond];
    "Round-Trip Validation" [shape=box];
    "Done" [shape=doublecircle];

    "Analyze Sources" -> "Route: single or fan-out?";
    "Route: single or fan-out?" -> "Compress (single)" [label="<=3 files AND <=15K tokens"];
    "Route: single or fan-out?" -> "Compress (fan-out)" [label=">3 files OR >15K tokens"];
    "Compress (single)" -> "Verify & Output";
    "Compress (fan-out)" -> "Merge & Deduplicate";
    "Merge & Deduplicate" -> "Verify & Output";
    "Verify & Output" -> "--validate flag set?";
    "--validate flag set?" -> "Round-Trip Validation" [label="yes"];
    "--validate flag set?" -> "Done" [label="no"];
    "Round-Trip Validation" -> "Done";
}
```

### Stage 1: Analyze Sources

1. Read all source documents
2. Measure approximate token count per source
3. Identify document types (code, spec, architecture, PRD, meeting notes, etc.)
4. Determine routing:
   - **Single mode**: <=3 files AND <=15K estimated tokens — process all at once
   - **Fan-out mode**: >3 files OR >15K tokens — group by theme/document type
5. Report analysis:

```
## Source Analysis
- Files: [N] ([type1], [type2], ...)
- Estimated tokens: ~[X]
- Routing: [single / fan-out]
- Groupings: [if fan-out, list groups]
```

### Stage 2: Compress

Apply these rules uniformly — no exceptions:

**Format Rules (STRICT):**
- Bullets ONLY — no prose paragraphs
- `##` headings to delineate themes/sections
- Each bullet is self-contained — understandable without surrounding context
- No decorative formatting — no bold for aesthetics, no horizontal rules
- No repeated information — each fact appears exactly once
- Abbreviate known terms (e.g., "req" for requirement, "impl" for implementation)
- Strip attribution — "John said X" becomes just "X" (unless attribution is semantically meaningful)

**Preservation Rules (STRICT):**
- Preserve ALL: decisions, constraints, requirements, technical details, rationale
- Preserve relationships — if A depends on B, that relationship must appear
- Preserve named entities, version numbers, dates, quantities

**Discard Rules:**
- Greeting text, transition phrases, filler words, formatting overhead
- Redundant examples (keep one representative example per concept)
- Meta-commentary ("as mentioned above", "in the following section")

**For single mode:** Process all sources in one pass.

**For fan-out mode:**
1. Compress each group independently
2. Merge results:
   - Cross-group deduplication
   - Thematic regrouping
   - Final compression pass

### Stage 3: Verify & Output

1. **Completeness check**: Verify all section headings and named entities from sources appear in distillate
2. **Format check**: No prose paragraphs, no decorative formatting, no repeated info, each bullet self-contained
3. **Save output**: Write distillate to `output_path`
4. **Report results**:

```
## Distillation Complete
- Sources: [N] files, ~[X] tokens
- Distillate: ~[Y] tokens
- Compression ratio: [X/Y]:1
- Format: [single file / N split files]
```

### Stage 4: Round-Trip Validation

Only when `--validate` flag is specified.

1. Attempt to reconstruct original content from ONLY the distillate (no access to originals)
2. Compare reconstruction against originals
3. Identify semantic gaps (facts present in original but missing from distillate)
4. Report:
   - **PASS**: No gaps found
   - **PASS_WITH_WARNINGS**: Minor gaps (stylistic, not semantic)
   - **FAIL**: Significant semantic gaps detected
5. If gaps found, offer targeted fix pass on the distillate

## Integration with OpenCode

- **Memory storage**: `remem memory set --label "distillate-[name]" --content "..."` for persistent distillates
- **Complementary to DCP**: DCP auto-manages context window; Distillator is intentional document compression
- **Chaining**: Distillate of PRD -> feed to Architect agent as context
- **Common targets**: long planning docs, meeting notes, research findings, multi-file specs

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Dropping facts to hit token budget | Budget is a guide, not a hard cap. Lossless > short. |
| Writing prose paragraphs | Bullets only. Always. |
| Keeping "John suggested..." | Strip attribution unless semantically meaningful. |
| Repeating the same fact in multiple sections | Each fact exactly once. Cross-reference if needed. |
| Treating this as summarization | If original says 47 requirements, distillate has 47 requirements. |
| Over-abbreviating domain terms | Abbreviate common terms, keep domain-specific terms intact. |
