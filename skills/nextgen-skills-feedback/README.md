# nextgen-skills-feedback

Safely submits explicit user feedback and named-skill error reports for the
NextGen Agent Skills library through the dedicated QX MCP tools.

## What this skill does

1. Distinguishes general feedback from a named-skill execution failure.
2. Requires explicit submission intent or confirmation before creating a QLABS
   record.
3. Collects only the fields required by the matching dedicated NextGen tool.
4. Handles submitted, partial-failure, validation-error, and unconfirmed
   responses without duplicate retries.
5. For established projects, verifies the active `project-state-tracking` floor
   and records intent before the one-shot external call.

## Design notes

- The skill deliberately excludes QX MCP feedback.
- The MCP wrappers own target selection; the agent never supplies a tool slug.
- Submission is non-idempotent, so consent and response handling are part of the
  core contract.
- Error reports require the exact original failed request; privacy overrides
  completeness, so sensitive requests must be replaced by a user-supplied safe
  version rather than silently redacted.
- Diagnostics are attached only after the complete existing file passes
  relevance and privacy checks; source files are never modified or recreated
  solely for submission.
- For an established project workflow, the canonical checkpoint is one
  `context.validation` entry whose check is
  `nextgen-skills-feedback/<skill-name>` and whose scalar `evidence` stores only
  the sanitized feedback ID and attachment-failure category. Each returned
  value uses only ASCII letters, digits, dot, underscore, and hyphen after all
  other character runs are replaced by one hyphen. Values are edge-trimmed,
  empty-safe, and capped at 128 characters before the concrete resume step is
  stored separately in `context.next_action`. External feedback is validation,
  not `context.artifacts`.
- No scripts or generated diagnostics files are bundled.

## Version history

| Version | Date       | Highlights |
| ------- | ---------- | ---------- |
| 1.0.5   | 2026-09-05 | Raises the established-project project-state dependency floor to 2.9.2 before any feedback call or state write. |
| 1.0.4   | 2026-09-05 | Added an established-project preflight that requires the active project-state floor and records submission intent before the one-shot external call. |
| 1.0.3   | 2026-09-02 | Restricted unquoted feedback evidence values to a deterministic ASCII allowlist with YAML-safe replacement, trimming, empty fallback, and length handling. |
| 1.0.2   | 2026-09-02 | Standardized project feedback checkpoints as privacy-safe scalar validation evidence with deterministic statuses, sanitization, and next actions. |
| 1.0.1   | 2026-09-01 | Added conditional, privacy-preserving status checkpoints for feedback tied to an established project workflow; unrelated general feedback does not initialize project state. |
| 1.0.0   | 2026-08-21 | Initial release with general feedback and named-skill error modes through the dedicated NextGen QX MCP tools, explicit consent, diagnostics safeguards, and non-idempotent response handling. |

## Related documentation

- [Skill instructions](SKILL.md)
- [Repository guidance](../../../AGENTS.md)
- [Project overview](../../../README.md)
