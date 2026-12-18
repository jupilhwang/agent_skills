---
name: help-text-writer
description: "Fills in inline help text (the in-app tooltip, inlineHelpText) and admin-facing descriptions on custom fields and objects so a demo org looks polished. Use when a Salesforce SE asks to fill in help text, add descriptions to fields, or document a schema in metadata after a schema build. Prefer over afv-library's generating-custom-field for populating inlineHelpText or description. Do not use for help articles or guides (generate-help-content) or for changing field types, picklist values, or other metadata."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and a project-level sfdx-project.json with sourceApiVersion.
metadata:
  demo-skills-version: "1.0.6"
  demo-skills-author: "Aashi Singh"
  demo-skills-category: "demo-building"
---

# Help Text & Description Writer

Fill in the two most-skipped fields in custom metadata — `help` (the ⓘ tooltip end users see) and `description` (the admin-facing note) — across every custom field and object in a demo. Demo orgs without these look half-built; this skill fixes that in one pass.

## Contents

- When to use this skill / Inputs to accept — applicability and what to gather
- What to produce / How to generate the text — output and writing approach
- Inference rules / Guardrails / Style rules for generated XML — deriving text, limits, XML conventions
- After writing files — post-generation steps
- Failure modes to avoid / Workflow-level approval and specialist handoff
- Examples / Project state tracking / Gotchas

## When to use this skill
- SE has finished building metadata and the fields have blank tooltips in the UI.
- SE is preparing a handoff and wants the org to self-document.
- SE asks to "polish" a demo, "fill in descriptions", or "make the tooltips work".

Do **not** use this skill to:
- Change field types, picklist values, or any other metadata beyond `help` and `description`.
- Overwrite existing non-empty help text or descriptions without asking.
- Generate help text for standard Salesforce fields.

## Inputs to accept

1. **Schema source** — live org alias, sfdx metadata folder, or package.xml scope. Reuse a pasted schema summary if one was already produced in this session.
2. **Scope filters (optional):**
   - `objects: [...]` — limit to specific custom objects.
   - `only_missing: true` (default) — only fill fields where `help` or `description` is empty.
   - `overwrite: true` — also rewrite existing entries. Requires explicit confirmation before writing files.
3. **Tone / voice (optional):** `neutral` (default), `friendly`, or `formal`. If the demos team has a house voice guide, accept a path to it.
4. **Language (optional):** default `en_US`. If non-English, generate in that language and note that standard translation workbench export is out of scope.

## What to produce

Always write patched metadata under `force-app/main/default/objects/`. If the source files live elsewhere (e.g. a retrieved sfdx folder outside `force-app/`), copy the patched files into `force-app/main/default/` so the deploy works from the standard SFDX path.

**Review docs (`review.md`, `diff-summary.md`) live OUTSIDE `force-app/` so they never deploy.** Write them to `./demo-reviews/<slug>/` at the repo root (sibling to `force-app/`), where `<slug>` is shared across all skills in this session. Nothing in `./demo-reviews/` is ever deployed.

### Files to write

1. **`objects/<ObjectName>__c/<ObjectName>__c.object-meta.xml`** — patched object metadata with filled `<description>`. Only include objects that needed changes.
2. **`objects/<ObjectName>__c/fields/<FieldName>__c.field-meta.xml`** — patched field metadata with filled `<inlineHelpText>` and `<description>`. Only include fields that needed changes.
3. **`./demo-reviews/<slug>/review.md`** — the artifact the SE reviews: a table of every field changed, with old value (if any) and proposed new value, grouped by object. Lives outside `force-app/`.
4. ~~**`package.xml`**~~ — **not emitted.** Deploy uses source tracking or `--source-dir force-app/main/default`.
5. **`./demo-reviews/<slug>/diff-summary.md`** — one-line-per-change summary for quick scanning, useful for commit messages or handoff notes. Lives outside `force-app/`.

Ask before overwriting existing files in the output folder. Never ask before writing to the output folder for the first time.

### Permissions and access

Updating `<inlineHelpText>` and `<description>` does not require Profile, Permission Set, CRUD, or FLS XML. Do **not** emit `profiles/Admin.profile-meta.xml` or permission-set XML for help-text-only work. If the request also creates new fields or objects, route that creation to `metadata-generator`; that skill must generate the permissions or run BRIX `qx utils access-checker` when available.

### review.md format

```markdown
# Help Text & Description Review — <demo slug>

Generated <date>. <N> fields and <M> objects updated across <K> custom objects.
Voice: <neutral|friendly|formal>. Only missing entries filled: <yes|no>.

## Summary
- Objects updated: <N>
- Fields updated: <M>
- Fields skipped (already had content): <S>
- Fields flagged for SE review: <F>

## <Object_API_Name> *(Object Label)*
**Object description (proposed):** <1-sentence description>
<if existing description was non-empty and overwrite=true: show old → new>

| Field | Label | Type | Proposed help text | Proposed description |
|---|---|---|---|---|
| Account_Tier__c | Account Tier | Picklist | Used by reps to prioritize outreach — higher tiers get more frequent touches. | Categorizes accounts by revenue potential. Values: Strategic, Enterprise, Mid-Market, SMB. |

Flag any field where:
- The proposed text is a guess because the field name is ambiguous (mark with ⚠).
- The field is a formula — help text mentions that it's computed.
- The field is sensitive (SSN, salary, etc.) — help text is conservative and descriptions note handling expectations.
```

## How to generate the text

### Help text (tooltip, ≤255 chars, shown to end users)
- **Audience:** the end user (sales rep, service agent, manager) hovering the ⓘ icon.
- **Purpose:** tell them *when to fill this in* and *what value to use*, not just what the field is.
- **Style:** one sentence, active voice, no jargon, no Salesforce terminology ("lookup", "picklist") unless it matters to the user.
- **Good:** *"Set this when a deal moves beyond initial discovery — drives forecast category."*
- **Bad:** *"This is the Stage field of type picklist on the Opportunity object."*
- Include picklist value guidance when it helps: *"Use 'Strategic' for accounts with >$1M ARR potential."*
- Stay under 255 characters. The UI truncates.

### Description (admin-facing, no hard limit but keep ≤500 chars)
- **Audience:** the next SE or admin inheriting this demo.
- **Purpose:** explain what the field represents *in the data model* and, if non-obvious, how it is populated (formula? set by flow? user-entered?).
- **Style:** complete sentences, can reference related fields/objects by name.
- **Good:** *"Categorizes accounts by revenue potential. Populated manually by sales reps. Drives Opportunity_Score__c formula and routing rules."*
- **Bad:** *"Account tier."* (restating the label is useless — don't do this.)
- For formula fields, describe the formula intent in English, not the syntax.
- For lookups, name the target object and why the relationship exists.

### Object description
One sentence. Answers *"what is this object for in this demo?"* — not *"what is a Salesforce object?"*.
**Good:** *"Represents a deal-specific team of internal collaborators (AE, SE, CSM) attached to an opportunity for coordinated outreach."*
**Bad:** *"Custom object for deal teams."*

## Inference rules

Base inferences on (in order of reliability):
1. Field API name — `Close_Date__c` tells you more than the label does when the label was auto-generated.
2. Field type + constraints (required, unique, length, scale, picklist values).
3. Object context — a `Status__c` on `Case` means something different than on `Invoice__c`.
4. Existing help text / description on *related* fields (if the SE wrote good help text on one field, match tone).
5. Formula body — the cleanest source of truth for formula fields; summarize intent in plain English.
6. Relationship context — lookup fields reveal how objects connect.

**If a field's purpose is genuinely ambiguous**, mark the row with ⚠ in `review.md` and set the help text to a conservative best guess with "(review)" appended. Do not invent confident-sounding prose for fields you don't understand.

## Guardrails

- **Never deploy automatically.** Write files, print the deploy command, stop.
- **Always mirror the project's API version** in `package.xml` `<version>`, never hardcode. Resolution order: `sfdx-project.json` `sourceApiVersion` → existing `package.xml` `<version>` → existing `*-meta.xml` `<apiVersion>` → ask the SE. Note the source in `review.md`.
- **Never emit profile or permission-set metadata for help-text-only work.** Existing field permissions continue to apply. New fields or objects belong to `metadata-generator`, which must produce the permissions.
- **Never overwrite non-empty entries** unless `overwrite: true` was explicitly passed. When overwriting, show old and new side-by-side in `review.md`.
- **Never modify anything besides `<inlineHelpText>` and `<description>`** (and the object-level `<description>`). If the source XML has other tags, preserve them byte-for-byte.
- **Never generate help text longer than 255 characters.** Count before writing; if too long, shorten rather than truncate mid-sentence.
- **Never include PII, internal project code names, or Salesforce opportunity/customer names** in generated text. The demo may be reused for different prospects.
- **Never fabricate behavior.** If you don't know whether a field is populated by flow or by user, say "populated as part of <object> workflow" rather than guessing.
- **Sensitive fields** (SSN, salary, medical, etc.) — help text should be conservative and not suggest casual use. Description should note that handling requires care. Flag these in `review.md`.

## Style rules for generated XML

- Preserve the original XML formatting exactly (indentation, line endings, tag order).
- Insert `<inlineHelpText>` and `<description>` in the position the Salesforce Metadata API expects (alphabetical within the field block) so the diff against a fresh retrieve is minimal.
- Escape XML entities (`&`, `<`, `>`, `'`, `"`) in generated text.
- No trailing whitespace. No empty tags — if generation failed for some reason, omit that field entirely and list it in `review.md` as "skipped".

## After writing files

Print to chat:
1. Absolute path of the output folder.
2. Counts: objects updated, fields updated, fields skipped, fields flagged.
3. A short list of the flagged fields (the ⚠ rows) with why they were flagged.
4. The exact deploy command:
   ```bash
   sf project deploy start --source-dir force-app/main/default --target-org <alias>
   ```
5. Suggest the SE spot-check 3-5 fields in the UI after deploy (hover the ⓘ) before declaring done.

Do not auto-commit, auto-push, or auto-deploy.

## Failure modes to avoid

- **Restating the label.** *"Account Tier: The tier of the account."* is noise. If the label already says it, say something new.
- **Salesforce 101 in tooltips.** End users don't need to know something is a lookup field.
- **Confident fabrication on ambiguous fields.** If the name is `Flag_1__c`, that ⚠ is mandatory.
- **Breaking formatting.** The goal is a minimal diff — a PR that only touches `<inlineHelpText>` and `<description>` lines. Don't reformat surrounding XML.
- **Over-deploying.** Only include objects/fields that actually changed in `package.xml`. A deploy of 200 fields when only 40 changed makes the diff unreviewable.
- **Losing the SE's prior work.** Default to `only_missing: true`. Overwriting existing help text is opt-in and must surface a diff before writing.

## Workflow-level approval and specialist handoff

When the SE approves help-text polish, continue with local inline help and description generation for the approved objects and fields. Re-ask before overwriting non-empty text, changing metadata beyond descriptions/help text, deploying, committing, or pushing. Hand off object, field list, audience, tone, ambiguous fields, overwrite policy, and expected review summary.

## Examples

Concrete input/output pairs drawn from the guidance above.

### Help text (tooltip, end-user-facing)
- **Good:** *"Set this when a deal moves beyond initial discovery — drives forecast category."*
- **Bad:** *"This is the Stage field of type picklist on the Opportunity object."*

### Description (admin-facing)
- **Good:** *"Categorizes accounts by revenue potential. Populated manually by sales reps. Drives Opportunity_Score__c formula and routing rules."*
- **Bad:** *"Account tier."* (restating the label is useless — don't do this.)

### Object description
- **Good:** *"Represents a deal-specific team of internal collaborators (AE, SE, CSM) attached to an opportunity for coordinated outreach."*
- **Bad:** *"Custom object for deal teams."*

### review.md row
| Field | Label | Type | Proposed help text | Proposed description |
|---|---|---|---|---|
| Account_Tier__c | Account Tier | Picklist | Used by reps to prioritize outreach — higher tiers get more frequent touches. | Categorizes accounts by revenue potential. Values: Strategic, Enterprise, Mid-Market, SMB. |

## Project state tracking

Use `project-state-tracking` for every help-text or description update. Read or create `<project-root>/.solution_context/project-state.md` through that skill before writing files, and record what was asked for, what was agreed, decisions, touched fields or objects, changed metadata, validation, current state, and next actions before handoff.

## Gotchas

Non-obvious environment facts that bite users:

- **`<inlineHelpText>` truncates at 255 chars in the UI without warning.** Even one character over and the tooltip cuts mid-word. Count before writing.
- **Standard fields don't accept custom help text via Metadata API.** This skill skips standard fields entirely. If the SE wants tooltips on `Account.Name`, that's a different workflow (translation workbench).
- **Restating the label is the most common failure mode.** *"Account Tier: The tier of the account."* is noise. If your help text only paraphrases the label, it's wrong.
- **Formula fields need help text that explains the result, not the formula.** *"Sum of all line item amounts"* beats *"Calculated via SUM(Line_Items__r.Amount__c)"* — end users don't care about syntax.
- **Long text / rich text fields don't show inline help in the same way.** The tooltip still appears but is less useful since the field already implies free-form input.
- **Existing non-empty entries are preserved by default.** Use `overwrite: true` only when explicitly asked. Overwriting silently loses prior SE work.
- **Sensitive fields** (SSN, salary, medical) need conservative help text — not "Enter the customer's SSN here" but "Required for compliance reporting; handle per data-handling policy."

For version history, see [`README.md`](README.md#version-history).
