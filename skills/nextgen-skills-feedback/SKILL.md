---
name: nextgen-skills-feedback
description: "Submits feedback about the NextGen Agent Skills library or a named NextGen skill through QX MCP feedback tools. Use when the user asks to submit, send, or report feedback, or implicitly describes praise, criticism, wrong skill selection, failed commands, errors, or unexpected skill output; for implicit feedback only prepare the proposed submission and ask for confirmation. Requires a Salesforce employee email. Do not use for QX MCP feedback, authoring or reviewing skill definitions, diagnosing or fixing implementations, or managing GitHub issues."
license: MIT
compatibility: >
  Requires QX MCP with the dedicated NextGen Agent Skills feedback tools and a
  Salesforce employee email ending in @salesforce.com.
metadata:
  demo-skills-version: "1.0.5"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "workflow"
---

# nextgen-skills-feedback: Submit Library Feedback

## Contents

- When to use this skill — explicit versus implicit feedback
- Instructions — steps to prepare, confirm, and submit feedback
- Project state tracking — shared state conventions
- Gotchas — pitfalls
- Examples — sample interactions
- README.md — human-oriented overview

## When to use this skill

Use `nextgen-skills-feedback` when the user explicitly asks to send or report
feedback about this library or one of its named skills. Also use it to prepare a
proposed submission when the user describes feedback but has not yet asked for
submission.

Do not use it for QX MCP feedback. QX MCP feedback must use its own dedicated
tools and workflow.

## Instructions

1. Classify the target. Continue only for the NextGen Agent Skills library or a
   named NextGen skill. Stop and route elsewhere if the feedback concerns QX
   MCP, its tools, or MCP behaviour.
2. Classify the mode:
   - Use `general-feedback` for praise, criticism, usability feedback, general
     routing criticism, unexpected output, and improvement suggestions that are
     not a concrete failed skill execution.
   - Use `skill-error` when a named NextGen skill failed, ignored required
     input, selected the wrong workflow, returned an error, or could not
     complete the user's request.
3. Check submission intent. If the user explicitly says submit, send, report,
   file, or equivalent, continue. Otherwise show the proposed fields and ask
   one confirmation question. Do not call a tool before confirmation.
4. Collect a valid `@salesforce.com` email. Do not infer or invent one.
5. For `skill-error`, require the exact original failed request. Use it verbatim
   only when it is present in the current context. If it is not present, ask the
   user to provide it; never infer or reconstruct it.
6. Apply the privacy and diagnostics checks below before building the payload.
7. Build the smallest complete payload and show it before submission when any
   field was inferred or summarised.
8. Before the one-shot external feedback call for an established project workflow,
   inspect the active `project-state-tracking` skill and require its current
   minimum version, currently `2.9.2+`. Then read the existing canonical state and
record the submission intent as a pre-checkpoint before calling either feedback
   tool. If the dependency is missing or incompatible, do not call either external feedback tool
   and return exactly: `project-state-tracking 2.9.2+ is required before artifact or project-state writes. Read-only guidance remains available. No files or external state were changed.`
9. Call exactly one dedicated NextGen feedback tool. Each call creates a new
   QLABS record, so never retry automatically.
10. Parse the returned JSON or `Error:` response and report the outcome using
   the response rules below.

## Project state tracking

After the submission attempt, use `project-state-tracking` to update the
existing canonical state.
Encode the outcome as one `context.validation` entry and update
`context.next_action` separately. Use exactly this shape:

```yaml
context:
  validation:
    - check: nextgen-skills-feedback/org-builder
      result: submitted
      evidence: feedback_id=a01; attachment_failure=none
  next_action: Continue the established project workflow.
```

The `check` value is the scalar `nextgen-skills-feedback/<skill-name>`. The
`result` value and scalar `evidence` value have exactly these combinations:

- `submitted` -> `feedback_id=<sanitized-id>; attachment_failure=none`
- `partial_failure` -> `feedback_id=<sanitized-id>; attachment_failure=<sanitized-category>`
- `not_confirmed` -> `feedback_id=none; attachment_failure=none`

Validate the status and sanitized evidence together before recording. Reject
every other pairing and every unknown status rather than writing inconsistent
canonical state.

`not_confirmed` always uses both `none` values, including when malformed or
partial output contains an apparent ID, because no record was confirmed.

Sanitize returned `feedback_id` and attachment-failure category values before recording,
in this exact order:

1. Keep only ASCII letters (`A-Z`, `a-z`), digits (`0-9`), dot (`.`), underscore (`_`), and hyphen (`-`);
   replace every run of one or more other characters with one hyphen. This
   replacement includes whitespace, tabs,
   controls, CR/LF, Unicode, delimiters, and YAML-significant characters.
2. trim leading and trailing hyphens.
3. If the result is empty, use `none` and stop.
4. Otherwise, truncate it to 128 characters.
5. trim any trailing hyphen exposed by truncation.
6. If that result is empty, use `none`.

For example, ` id:#\tα;=42 ` becomes `id-42`. The 128-character limit is the
canonical-state maximum for each returned value. Preserve a raw returned value
only in the immediate user response when existing privacy rules permit it.

Do not add new `context` keys for feedback. In particular, do not write
`skill`, `status`, `feedback_id`, or `attachment_failure` directly beneath
`context`. Do not classify external feedback as `context.artifacts`.

General feedback unrelated to a project workflow does not create project state.
Do not initialize `.solution_context/project-state.md` for it, and leave the
submission flow unchanged.

Never store the employee email, feedback body, original request, credentials,
diagnostics contents, or attachment contents in canonical state. Never create a
local receipt, diagnostics copy, or attachment beneath `.solution_context/`.

### General feedback

Call `submit_nextgen_skills_feedback` with:

- `email`: required Salesforce employee email.
- `sentiment`: exactly `Positive` or `Negative`; ask the user if their intent is
  genuinely ambiguous.
- `comment`: optional concise explanation of what worked or did not work and
  why it mattered. Include the exact skill name when one skill is involved.
- `agent`: the active agent name, for example `OpenCode`.

### Skill error

Call `report_nextgen_skills_error` with:

- `email`: required Salesforce employee email.
- `error_summary`: required factual summary of expected behaviour, observed
  behaviour, and the failure point. Do not present a speculative root cause as
  fact.
- `skill`: required exact NextGen skill name.
- `original_request`: required exact original failed request, preserved
  verbatim. If it is not present verbatim in the current context, stop and ask
  the user to provide it. Never infer, reconstruct, or summarise it.
- `diagnostics_file`: optional existing relevant file inside the current
  project. Before attaching it, inspect the complete file for relevance and for
  sensitive or unrelated content. Omit an unsafe file without changing the
  source. Never create a sanitised or artificial attachment merely to submit it.
- `agent`: the active agent name, for example `OpenCode`.

Privacy overrides payload completeness. If the exact original request contains
credentials, tokens, API keys, passwords, or unrelated personal information, do
not submit it and do not silently redact it while claiming it is verbatim. Ask
the user for a safe, non-sensitive version of the original request. Exclude the
same sensitive or unrelated content from every other field and attachment.

### Response handling

- For `status: submitted`, tell the user the record was saved and return
  `feedback_id`.
- For `status: partial_failure`, tell the user the feedback record was saved,
  return `feedback_id`, and report the diagnostics attachment error. Do not
  resubmit because that would create a duplicate record.
- For a response beginning with `Error:`, say that submission was not confirmed,
  explain the validation or command error, and ask for corrected input when the
  user can resolve it.
- For malformed or unrecognised output, say submission was not confirmed and do
  not retry automatically.

## Gotchas

- The external agent never supplies a QX `--tool` slug. The dedicated MCP tool
  selects `nextgen_agent_skills` internally.
- Negative general feedback and an error report are different modes. Use the
  error tool only when a named skill execution failed and all required error
  fields are available.
- Verbatim does not override privacy. A sensitive original request blocks
  submission until the user provides a safe, non-sensitive version.
- A successful record plus failed diagnostics upload is `partial_failure`, not
  a failed submission. Never create a duplicate record to repair the attachment.
- The current project directory is the diagnostics path boundary, but an
  in-project file is attachable only after its complete contents pass the
  relevance and privacy checks.

## Examples

**Explicit general feedback:** "Submit feedback that org-builder resumed my
plan correctly." Collect the Salesforce email, show a `Positive` payload naming
`org-builder`, call `submit_nextgen_skills_feedback` once, and return the
`feedback_id`.

**Description without submission intent:** "org-builder ignored my supplied
plan ID." Classify this as a likely `skill-error`, prepare only the known fields,
and ask the user to provide the exact original failed request before proposing or
submitting the complete error payload. Do not treat this description as the
verbatim original request, and do not call a tool yet.

**Explicit error report without the failed request:** "Report this org-builder
failure." Collect the Salesforce email, then ask for the exact original failed
request because it is not present verbatim. Do not infer or reconstruct it. If
the supplied request is sensitive, ask for a safe non-sensitive version instead.
Inspect the complete contents of any proposed diagnostics file and omit it if it
is irrelevant or unsafe. Only then call `report_nextgen_skills_error` once and
handle `submitted`, `partial_failure`, or `Error:` without retrying.
