# Mandatory Self-Review Workflow

Run this review after generating help content and before presenting it to the user.

## Preferred Review Path

If the active client has the `content-development-kit` review skills installed, run them in this order without asking for additional permission:

1. `content-development-kit:review-help-content`
2. `content-development-kit:review-grammar`
3. `content-development-kit:review-terminology`

Fix any issues immediately, then re-run the affected review. Present the content only after the review passes.

## Local Fallback Review

If those review skills are unavailable, perform this local review manually and fix any issues found.

### Review 1: User Success and Accuracy

- The user goal is clear.
- The business value is clear.
- The audience is identified or intentionally broad.
- Prerequisites are explicit.
- Steps are complete, ordered, and use full navigation paths.
- Expected results and verification are included for procedures.
- Troubleshooting issues have clear resolutions.
- No unsupported UI paths, permissions, or edition claims are presented as verified facts.
- If the content is localized, locale conventions, regional examples, and compliance caveats are verified or explicitly flagged for local review.

### Review 2: Style and Grammar

- Active voice throughout.
- Direct imperatives in steps.
- No unnecessary "you can" phrasing.
- No unnecessary modal verbs.
- Present tense.
- Short paragraphs.
- Clear heading hierarchy.
- No placeholders.
- No dismissive wording.

### Review 3: Terminology

- Salesforce product names are capitalized consistently.
- "org" is used for Salesforce orgs.
- UI labels are formatted consistently.
- Code, API names, commands, and literal values use code formatting.
- Jargon is explained the first time it appears.
- Regional terminology, formality, date/time/number/currency formats, and names are consistent with the stated audience.

## Final Response Pattern

After review passes, summarize:

```markdown
Generated: [filename or draft title]

Validated and ready for review.

Self-review results:
- User success and accuracy: passed
- Style and grammar: passed
- Terminology: passed

Fixes applied:
- [List material fixes, or "None"]

Recommended next steps:
1. Test the steps in a current org.
2. Have a new user try the instructions.
3. Get SME review for technical accuracy.
```
