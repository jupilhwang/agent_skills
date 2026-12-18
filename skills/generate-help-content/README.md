# generate-help-content

Scaffolds customer-facing Salesforce help documentation such as setup guides, how-to guides, concept topics, troubleshooting guides, tutorials, and procedures.

## Quick Start

```
/generate-help-content
```

Ask questions like:

- "Generate a how-to guide for creating custom dashboards."
- "Create a setup guide for enabling two-factor authentication."
- "Write a troubleshooting guide for reports that show no data."
- "Create a concept topic explaining permission sets."

## What This Skill Does

1. Identifies the right help content type.
2. Gathers user goal, audience, product, prerequisites, procedure, expected results, and related topics.
3. Generates clear Markdown help content with complete steps and success indicators.
4. Applies CX-style guidance for active voice, direct instructions, and user-focused language.
5. Adapts regional content for locale conventions, formality, terminology, examples, and review needs when relevant.
6. Runs mandatory self-review before presenting content.

## Version history

| Version | Date       | Highlights                                                                 |
| ------- | ---------- | -------------------------------------------------------------------------- |
| 1.0.3   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.0.2   | 2026-05-21 | Added workspace `PROJECTS/{project}/project-state.md` tracking when generated help content is written to a file. |
| 1.0.1   | 2026-05-20 | Added localization-aware content guidance for regional tone, terminology, examples, date/time/number/currency conventions, compliance caveats, and local review needs. |
| 1.0.0   | 2026-05-15 | Initial release adapted from the provided `generate-help-content` skill; added repo metadata, progressive-disclosure references, and a fallback review workflow for environments without `content-development-kit` review skills. |
