# SFDX Deploy Doctor Handoff Report

Use this format when deploy doctor stops before success.

Stop conditions:

- Five retry iterations were reached.
- The same error for the same file appears in two consecutive iterations.
- A failure does not match the pattern library.
- A required target org, deploy command, or source directory is unknown and cannot be inferred.

## Report Format

```markdown
## sfdx-deploy-doctor handoff

**Reason**: <iteration-cap | same-error-loop | unknown-pattern | missing-context>
**Iterations run**: <N>/5
**Final deploy status**: <Failed | Partial | Unknown>

### Patches applied
- <pattern-id or qx-utils-doctor> -> <file path> - <one-line description>

### Unresolved failures
| Type | Name | Problem | Matched pattern? |
| ---- | ---- | ------- | ---------------- |
| <Type> | <Name> | <truncated problem string> | <pattern-id or none> |

### Suggested next steps
- If unknown-pattern: add a new pattern with the error signature, affected file type, and draft fix.
- If same-error-loop: re-read the file manually; the existing pattern probably does not apply.
- If iteration-cap: inspect remaining failures and decide whether to add patterns or patch manually.
```

Keep the report terse. Each table row should fit on one line.
