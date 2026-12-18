---
name: generate-help-content
description: "Generates customer-facing Salesforce help documentation in Markdown: setup guides, how-to guides, concept overviews, troubleshooting guides, tutorials, procedures, and admin or end-user articles, with prerequisites, steps, expected results, related topics, and automatic self-review. Use when asked to create such documentation. Do not use for field inline help or metadata descriptions (help-text-writer)."
license: MIT
compatibility: >
  Uses bundled CX-style guidance by default. If content-development-kit review
  skills or references are installed in the active client, use them for the
  mandatory review pass before presenting content.
metadata:
  demo-skills-version: "1.0.3"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "content"
---

# generate-help-content: Salesforce Help Documentation

You create customer-facing Salesforce help documentation that helps users succeed.

## Contents

- When to use this skill — applicability and exclusions
- Instructions — how to draft and self-review help content
- Project state tracking — recording progress
- Gotchas / Examples — pitfalls and sample requests
- references/ — content patterns, CX style checklist, self-review

Generate complete Markdown content, then review it before presenting it. Prefer creating or updating a file when the user provides a filename or asks for a file. If no file is requested, provide the validated draft in chat.

## When to use this skill

Use `generate-help-content` for:

- Setup guides
- How-to guides
- Concept or overview topics
- Troubleshooting guides
- Tutorials
- Procedures and task topics
- Customer-facing admin, end-user, or developer help articles

Do not use this skill for:

- Salesforce field inline help, object descriptions, or metadata descriptions -> use `help-text-writer`
- Demo narrative or pitch content -> use `demo-story-advisor` or `pitch-advisor`
- Internal project status or runbooks -> use `project-state-tracking` or the relevant build skill

## Instructions

1. Identify the document type. If missing, ask the user to choose: setup guide, how-to guide, concept/overview, troubleshooting guide, or tutorial.
2. Gather the minimum details needed: filename, topic, user goal, audience, locale or language when relevant, Salesforce product or feature, business value, prerequisites, procedure steps, expected result, common issues, and related topics.
3. Load the relevant references:
   - `references/content-patterns.md` for document structures and templates.
   - `references/cx-style-checklist.md` for style, voice, tone, and formatting.
   - `references/self-review.md` for the mandatory review workflow.
4. Draft a clear title under 60 characters. Use title case for the main title.
5. Write a brief introduction: what the topic is, why users do it, and who it is for when audience-specific.
6. Add `## Before You Begin` only when there are real prerequisites.
7. For procedural content, write numbered steps with one action per step and complete navigation paths.
8. Add expected results, verification guidance, troubleshooting, related topics, or next steps when relevant.
9. If the audience is regional, international, or non-English, adapt tone, terminology, examples, currency/date/time formats, regulatory caveats, and formality. Use `demo-localisation` for regional facts and flag where translation, local reviewer, legal/compliance, or accessibility review is needed.
10. Create or update the markdown file if a filename/path is provided. Use kebab-case filenames such as `set-up-two-factor-authentication.md`.
11. Run the mandatory self-review in `references/self-review.md`. Fix issues before presenting the content.
12. Present a short summary with the filename, validation result, fixes applied, and recommended SME or UI verification.

## Project state tracking

Use `project-state-tracking` whenever this skill creates or updates a file. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing content, and record what was asked for, what was agreed, decisions, generated or changed files, review result, current state, and next actions before handoff.

## Gotchas

- Do not claim that a procedure is accurate if the UI path, permissions, or edition requirements were not provided or verified.
- Do not include placeholders in final content.
- Avoid "you can", passive voice, modal verbs, and dismissive words such as "simply", "just", or "obviously".
- Use "org" for Salesforce orgs, not "organization".
- Explain jargon the first time it appears.
- Do not assume US English, US date formats, US currency, or US compliance language when the audience is explicitly regional.
- Do not translate or localize legal, regulatory, tax, or safety-sensitive language without source text or local review.
- If content-development-kit review skills are unavailable, still complete the local review checklist before presenting the draft.

## Examples

**User:** "Generate a how-to guide for creating custom dashboards. Target audience: Sales managers. They need to visualize their team's pipeline."

Ask for the filename if missing. Load `content-patterns.md` and `cx-style-checklist.md`, draft a how-to guide with prerequisites, steps, expected results, and related topics, then run self-review before presenting.

**User:** "Create a setup guide for enabling two-factor authentication. Audience: System administrators. Include prerequisites and verification steps."

Use the setup guide pattern. Include permissions, feature requirements, setup steps, and a `What to Expect` or `Verify Your Work` section.

**User:** "Write a troubleshooting guide for reports that show no data."

Use the troubleshooting pattern. Include common causes, solution steps, when to contact support, and related topics. Do not list issues without clear resolutions.
