---
name: advanced-elicitation
description: "Pushes the model to reconsider, critique, and improve its own recent output by applying structured elicitation methods (Socratic questioning, first principles, pre-mortem, red team, and similar). Use when deeper critique or refinement of a prior answer is needed, or when the user names one of these methods or asks to \"go deeper\", \"challenge this\", or \"improve this output\"."
---

# Advanced Elicitation

Push the LLM to reconsider, refine, and improve its recent output through structured elicitation techniques.

## Contents

- Integration Protocol — how the skill hooks into the calling workflow and what it expects as input
- Execution Flow — step-by-step procedure for selecting and applying a method
- Advanced Elicitation — the interactive menu of methods and how to present and run them
- Key Rules — constraints that always apply during elicitation
- Method Categories — the catalogue of method groups available
- Supporting file: `methods.csv` — table of elicitation methods with descriptions and prompts

## Integration Protocol

When invoked from another skill or workflow:

1. Receive or review the current section content
2. Apply elicitation methods iteratively to enhance that content
3. Return enhanced version when user selects `x` to proceed
4. Enhanced content replaces the original in the output document

## Execution Flow

### Step 1: Method Registry Loading

- Load `methods.csv` from skill directory (use `read_skill_file` tool)
- Analyze conversation context: content type, complexity, stakeholder needs, risk level
- **Smart Selection:** Parse method descriptions, select 5 methods that best match context, balance foundational and specialized techniques

### Step 2: Present Options

Display format:

```
## Advanced Elicitation
Choose a method (1-5), [r] Reshuffle, [a] List All, or [x] Proceed:

1. [Method Name] — [brief description]
2. [Method Name] — [brief description]
3. [Method Name] — [brief description]
4. [Method Name] — [brief description]
5. [Method Name] — [brief description]
```

Response handling:

- **1-5**: Execute selected method on current content. Show enhanced version. Ask user to accept (y/n). Re-present menu.
- **r**: Select 5 new random methods, present new list
- **a**: List all methods with descriptions in compact table
- **x**: Complete elicitation, return enhanced content

### Step 3: Execution Guidelines

- Use CSV `description` to understand and apply each method
- Use `output_pattern` as flexible execution guide (not rigid template)
- Each method builds upon previous enhancements
- Always re-offer the menu after each method execution
- Continue until user selects `x`
- Track all enhancements made during session

## Key Rules

- **Always re-present** the 1-5, r, a, x menu after each method execution
- **Multi-persona methods**: Clearly identify each viewpoint with headers or labels
- **Stay relevant**: Tie elicitation to specific content being analyzed
- **Content preservation**: Track all enhancements, never lose previous improvements
- **Iterative enhancement**: Each method applies to current enhanced version, not original

## Method Categories

| Category | Focus | Count |
|----------|-------|-------|
| core | Foundational reasoning and analysis | 6 |
| collaboration | Multi-perspective simulation | 6 |
| technical | Software architecture and code | 5 |
| risk | Failure analysis and mitigation | 5 |
| competitive | Adversarial evaluation | 3 |
| creative | Alternative thinking | 3 |
| advanced | Meta-cognitive techniques | 3 |
| research | Academic rigor | 2 |

Full method details: See [methods.csv](methods.csv)
