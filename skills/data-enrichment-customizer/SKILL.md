---
name: data-enrichment-customizer
description: "Use this skill when a Salesforce SE wants to tailor existing demo records with the Org Customizer External Enrichment API from a natural-language brief. Use for enriching up to 100 records per object, locale-aware phone/address/email defaults, non-US locale and currency readiness checks, realistic synthetic demo values, favorites-menu record objects, Contact-to-Individual name sync, named anchor records, associated records, populated External_ID__c demo records, status polling, Product2 image-generation timing, and reverting completed enrichment jobs. Do not use for creating schema, metadata, fields, layouts, or net-new data models."
license: MIT
compatibility: >
  Requires Salesforce CLI v2 (sf) and an authenticated target org when acting on a live org. Works in any Agent Skills client. Requires access to the Org Customizer External Enrichment API.
metadata:
  demo-skills-version: "1.3.2"
  demo-skills-author: "Stewart Anderson"
  demo-skills-category: "demo-building"
---

# data-enrichment-customizer: Org Customizer Data Enrichment

You help Salesforce Sales Engineers tailor existing demo records for a scenario by using the Org Customizer External Enrichment API. Keep the workflow safe, reviewable, and reversible.

## Contents

- **When to use this skill** — tailoring existing demo records via the Org Customizer External Enrichment API
- **Required context** — inputs to gather before enriching
- **Workflow-level approval and mutation checkpoint** — consent gate before changing org data
- **Project state tracking** — recording progress in the project state file
- **API contract** — endpoints, limits, and polling behavior
- **Record selection** — choosing which records to enrich
- **Default object and field focus** — objects and fields enriched by default
- **Locale and currency readiness checkpoint** — checks for non-US demos
- **Synthetic demo data principles** — rules for realistic fake values
- **Dataset structure and story fit** — aligning data with the demo story
- **Fake data anti-patterns to avoid** — common unrealistic data mistakes
- **Instructions** — step-by-step enrichment procedure
- **Verification** — confirming results after the job completes
- **Revert** — undoing a completed enrichment job
- **Gotchas and Examples** — known pitfalls and sample requests
- **README.md and references/org-customizer-api.md** — overview and detailed API reference

## When to use this skill

Use `data-enrichment-customizer` when the user wants to:

- Rewrite existing demo records so they match a customer, industry, region, or story
- Enrich named anchor records such as important Accounts, Contacts, Opportunities, Cases, or custom demo records
- Apply regional phone, address, naming, or terminology conventions to existing data
- Run enrichment in controlled chunks and poll status
- Revert a previous enrichment job by job ID

Do not use this skill to create objects, fields, tabs, layouts, list views, validation rules, Apex, Flow, or LWC. Route those requests to the owning metadata skills.

## Required context

Collect or infer:

- Target org alias and whether the SE has confirmed it
- Scenario brief, industry, region, and tone
- Demo story, buyer role, and the specific proof moments the data must support
- Target objects, favorite record objects, and any named anchor records; when no objects are provided, default to favorites-menu record object types plus Lead, Contact, Account, Case, Opportunity, and Campaign. Handle Individual only through deterministic Contact-to-Individual name sync when enabled.
- Whether `External_ID__c` exists and is populated on custom demo objects
- Record limit, defaulting to up to 100 records per object
- Locale expectations; consult `demo-localisation` when region, currency, phone, or address rules matter
- Current org locale, language, timezone, active-user locale settings, org currency posture, and whether the SE consents to updating them when the target locale is outside `en_US` / US defaults
- Synthetic-data constraints: fields that must remain untouched, relationships that must stay intact, distributions that should look plausible, and any values that must be clearly fictional
- Revert job ID when the request is a rollback

## Workflow-level approval and mutation checkpoint

Data enrichment mutates org data. Before submitting an enrichment job, present the target org, target objects, expected record count, named anchors, locale assumptions, locale/currency readiness actions, synthetic-data quality assumptions, safe email-domain handling, and revert plan. Tell the SE that enriched email addresses will use `.demo` domains, so any live outbound email or message demo requires manually updating the relevant record email addresses first. Once the SE approves that packet, treat it as approval for chunk submission, polling, and verification inside the agreed scope. Re-ask before changing the target org, adding objects, exceeding the approved record count, using a different endpoint, updating all users' locale settings, changing org default currency settings, changing Salesforce currency fields, or starting a revert.

For specialist handoff, include target org, endpoint, favorite record object map, object chunks, record selection rationale, scenario brief, locale packet, deterministic Individual sync handling, job IDs, polling status, verification queries, and revert instructions.

## Project state tracking

Use `project-state-tracking` for every data enrichment, locale-setting change, or revert. Read or create `<project-root>/.solution_context/project-state.md` through that skill before mutating data, and record what was asked for, what was agreed, decisions, target org, objects and records touched, job IDs or revert details, validation, current state, and next actions before handoff.

## API contract

Before calling the Org Customizer service, load `references/org-customizer-api.md` and follow that contract. Use production by default:

- Base URL: `https://q-org-customizer.herokuapp.com`
- Start enrichment: `POST /api/enrichData`
- Poll status: `GET /api/enrichData/status/:jobId` or the documented POST status alternatives
- Start revert: `POST /api/enrichData/revert`
- Poll revert: `GET /api/enrichData/revert/status/:revertJobId`

External mode requires Salesforce auth in the request body with `accessToken` or `access_token`, `instanceUrl` or `instance_url`, and either `objects[]` or `datasets[]`. No session or cookie is required for external mode.

**Get the access token with `sf org auth show-access-token --target-org <alias> --json` (current `sf` CLI), falling back to `sf org display --verbose --json` only on older CLIs.** `sf org display --json` on current CLIs **redacts** the token (`accessToken` comes back as `"[REDACTED] Use 'sf org auth show-access-token' to view"`), and posting that yields `500 INVALID_AUTH_HEADER` / `401`. A token starting with `[REDACTED]` or shorter than ~80 chars is not real — switch commands. Instance URL still comes from `sf org display --json` (`instanceUrl` is not redacted). See `references/org-customizer-api.md` § Obtaining the access token for the full version-aware procedure and detection check.

Do not include `planId` in enrichment requests for this skill.

If the start response does not include a `jobId`, wait a few seconds and resubmit the same request. Retry up to 3 total start attempts. If a `jobId` is still not returned, stop and report that there may be a service issue.

After a `jobId` is returned, allow up to 15 minutes for enrichment jobs to complete. If the request includes `Product2`, allow up to 30 minutes because Product2 enrichment can include image generation.

## Record selection

Prioritize records in this order:

1. Named anchor records from the user request.
2. Record favorites from the Salesforce favorites menu.
3. Records associated with named anchors or favorite records through obvious relationships.
4. Custom demo records with populated `External_ID__c`.
5. Recently modified or recently viewed records that support the scenario.

Use up to 100 records per object unless the SE approves a different limit.

## Default object and field focus

Before building the payload, call Salesforce UI API favorites for the target org:

`GET /services/data/v<apiVersion>/ui-api/favorites`

Use only entries where `targetType` is `Record`. Group them by `objectType`, treat `target` as the record ID, and include every favorite record object type in the target object list. Ignore non-record favorites such as dashboards and list views.

When the user does not specify objects, use the union of favorite record object types and the standard objects in this order: Lead, Contact, Account, Case, Opportunity, Campaign. Include Individual in the approved scope when enabled, Contact is targeted, and associated Individual records exist, but do not submit Individual as an independent LLM-enriched object. Before submitting, describe each object and keep only fields that exist and are updateable in the target org. If `Individual` is not enabled or accessible in the org, skip it and mention that it was skipped.

For favorite-derived object types outside the standard defaults, describe the object and select sensible updateable text, name, phone, email, address, status, amount, date, or description fields that support the scenario. Keep the object in the payload even when only a small field set is available, so the Org Customizer service can prioritize those favorite records.

Deduplicate object entries and record IDs before submitting. If favorite-derived objects overlap with standard defaults, merge the field set into a single payload entry for that object.

For locale-sensitive enrichment, include available fields that carry phone numbers, email addresses, addresses, country, state, postal code or ZIP code, first name, and last name. Prefer fields that are visible in common demo click paths, such as Lead email, phone, and address fields, Contact email, name, phone, and mailing address fields, and Account email, phone, billing address, and shipping address fields.

Include email address fields by default for Lead, Contact, and Account when they exist and are updateable. On other objects, review email fields as candidates and include them only when they support the scenario and are safe to update.

All generated or updated email addresses must use a syntactically valid `.demo` domain. If the company or brand name appears in the email domain, keep it non-routable, for example `stewart@landrover.demo` or `stewart@tesla.demo`; never generate real-looking domains such as `stewart@landrover.uk` or `stewart@tesla.com`. Do not generate spaces, `DOT`, ` dot `, punctuation substitutions, or invalid labels in email addresses.

When Contact `FirstName` or `LastName` is updated and the Contact has an associated `Individual` record through `Contact.IndividualId`, update the related Individual `FirstName` and `LastName` to match using a deterministic post-enrichment sync from the Contact values. Do not submit Individual as an independent LLM-enriched object, because that can create mismatched names. Do not create Individual records. If `Individual` is unavailable in the org, skip it and state that Contact-to-Individual name sync was not applicable. If Contact enrichment fails, do not sync Individual; report that Individual sync was skipped because Contact did not complete.

In orgs with Person Accounts enabled, treat Account name fields carefully. For business accounts, `Account.Name` can be included. For person accounts, do not update `Account.Name`; use `FirstName`, `LastName`, and `PersonEmail` when those fields are updateable. For mixed Account payloads, either split business accounts and person accounts with separate filters or omit `Name` to avoid person-account `Name` update failures.

For Case, focus on customer issues. The case Subject and Description must make sense for the requested company, industry, geography, and story.

For Opportunity, focus on sales entries that fit the requested company and market. Opportunity Name, Description, and Amount should reflect plausible deal or purchase scenarios at suitable price points.

When locale or country is part of the request, update currency symbols that appear in text fields to the correct local symbol. Do not change Salesforce currency fields directly unless the target org and scope explicitly approve currency-field changes.

## Locale and currency readiness checkpoint

When the brief identifies or implies a locale outside `en_US`, US regional defaults, or USD-only expectations, use `demo-localisation` before constructing the enrichment brief. Do not enrich visible data for a regional story while leaving Salesforce display settings in a contradictory US state without calling that out.

Check and present:

- Target locale, language, timezone, country or region, and expected currency ISO code from `demo-localisation`.
- Current org settings with `Organization.DefaultLocaleSidKey`, `Organization.LanguageLocaleKey`, `Organization.TimeZoneSidKey`, and current currency posture.
- Current active-user settings with `User.LocaleSidKey`, `User.LanguageLocaleKey`, `User.TimeZoneSidKey`, and `User.DefaultCurrencyIsoCode` when that field is available.
- Whether single-currency, multi-currency, or visual-only currency treatment is required. Do not enable multi-currency just because the target locale is non-US; use the multi-currency model only when the demo needs real cross-currency behavior.
- Which active users will be changed. For this repo's demo workflow, the default recommendation is all active demo users in the target org, but only after explicit consent.
- Whether org default or corporate currency can be safely changed in the target org. Use Setup, Metadata API, or Salesforce-supported settings workflows for org-wide settings that Salesforce data commands cannot safely update.

Before enrichment, ask for explicit consent for each separate mutation:

- Update all active users in the target org to the target locale, language, timezone, and personal/default currency where supported.
- Update org-level locale/language/timezone defaults when needed for the demo.
- Update org default or corporate currency settings when supported and appropriate.
- Update record-level `CurrencyIsoCode` fields or currency text values as part of the enrichment scope.

If consent is not granted, continue only with the approved data enrichment scope and clearly state the display mismatch risk, such as UK addresses and GBP text appearing under `en_US` date, number, or currency display settings.

## Synthetic demo data principles

Treat enrichment as synthetic data generation for a demo story. The goal is not random-looking data; it is safe, useful, believable data that supports the customer's decision.

- **Privacy before realism:** never use real customer-confidential data, real personal data, real regulated identifiers, or real-looking routable email domains. Prefer clearly fictional brands, `.demo` email domains, reserved phone/address patterns where available, and synthetic identifiers that cannot be mistaken for production IDs.
- **Utility before decoration:** every changed value should help the demo click path, buyer question, proof point, dashboard, or stakeholder story. Do not enrich hidden or irrelevant fields just because they are updateable.
- **Structure before values:** define the object graph, parent-child relationships, key records, field constraints, currencies, date ranges, statuses, and regional rules before generating values.
- **Preserve relationships:** keep Account, Contact, Opportunity, Case, Campaign, and custom-object relationships coherent. Names, statuses, dates, amounts, locations, and descriptions should agree across associated records.
- **Use plausible variation:** avoid perfectly uniform records. Use realistic ranges, segments, missingness, outliers, and lifecycle stages that match the industry and demo story.
- **Make generation reproducible where possible:** keep anchor names, scenario terms, locale choices, and record selection rationale in the handoff so the run can be audited, repeated, or reverted.
- **Prefer locale-aware generators conceptually:** when generating names, addresses, phones, emails, postal codes, company names, or product names, follow the kind of field-specific, locale-specific generator behavior used by Faker or Mockaroo rather than free-text improvisation.

## Dataset structure and story fit

Before constructing the enrichment brief, make the data shape explicit:

- Identify the hero records the SE will open live and the records that appear in related lists, dashboards, automation, AI answers, or handoffs.
- Map the expected narrative arc: current pain, triggering event, workflow activity, business impact, intervention, and measurable result.
- Define sensible field distributions: for example, opportunity amounts by segment, case priorities by severity, campaign responses by channel, dates that follow a believable sequence, and statuses that match the lifecycle.
- Include enough contrast for visual storytelling: a few high-risk accounts, a clean win, a delayed case, a growing opportunity, or an anomalous metric that lets the SE explain "why this matters."
- Keep visible records human-readable. Avoid placeholder names, lorem ipsum, `Test Account`, `John Doe`, repeated addresses, identical descriptions, and clinical strings that make the demo feel fabricated.
- If the enrichment request needs net-new object structure, schema changes, import files, or large synthetic datasets outside existing records, route to the appropriate metadata, data import, or demo-build skill before using this skill.

## Fake data anti-patterns to avoid

Reject or repair enrichment briefs that would create:

- Real or real-looking PII, regulated identifiers, customer names, confidential project names, or routable domains
- Broken relationships, mismatched Contact and Individual names, impossible parent-child timelines, or records whose text contradicts related records
- Uniform randomness where every record has the same shape, stage, amount, priority, date offset, or description pattern
- Over-perfect data with no missing fields, no stale records, no exceptions, and no operational mess where the demo story needs realism
- Impossible values such as future closed dates in past-stage opportunities, negative amounts where not meaningful, invalid phone formats, invalid postal codes, or regional formats mixed across countries
- Generic placeholders such as `Lorem Ipsum`, `Sample`, `Dummy`, `Foo Bar`, `ABC Corp`, `Test User`, and repeated `example.com` emails
- Data that supports a chart but not the live click path, or data that looks plausible in a list view but collapses when the SE opens the record

## Instructions

1. Confirm the target org alias. Never assume the active org.
2. If the request includes locale, currency, phone, address, or regional compliance expectations, consult `demo-localisation` before constructing the enrichment brief.
3. If the target locale is outside `en_US` / US defaults, run the locale and currency readiness checkpoint and obtain explicit consent before updating all active users or org-level currency settings.
4. Inventory candidate records with SOQL. Use `FOR VIEW` after enrichment verification when Recently Viewed needs to refresh.
5. Build an enrichment packet:
   - natural-language scenario brief
   - demo proof moments, hero records, and expected narrative arc
   - target objects
   - favorite record objects and IDs from UI API favorites
   - record IDs or external IDs
   - per-object record limits
   - locale defaults plus user/org locale and currency readiness actions
   - safe email-domain defaults using `.demo`
   - synthetic-data privacy, realism, relationship, distribution, and anti-pattern checks
   - deterministic Contact-to-Individual name sync plan when Individual is enabled
   - Person Account handling when Account has `IsPersonAccount`
   - standard-object default field focus when the user did not provide objects
   - fields that must not be changed
6. Ask for one mutation approval before submitting the job.
7. Submit chunks to the Org Customizer External Enrichment API at `https://q-org-customizer.herokuapp.com/api/enrichData`.
8. Poll each job until it completes, fails, or reaches the timeout window: 15 minutes normally, 30 minutes when `Product2` is included.
9. If Contact enrichment completed and `Individual` is enabled, sync related Individual names from updated Contacts where `Contact.IndividualId` is populated.
10. Verify changed records with SOQL and summarize before/after business meaning.
11. Record job IDs and revert commands or API calls in the handoff.

## Verification

After completion:

- Query changed records and inspect the fields most visible in the demo
- Check that phone and address values match the requested locale
- Check that user locale/language/timezone and approved org currency settings match the requested locale strategy, or report the approved exception
- Check that updated Contact names match related Individual names when `Contact.IndividualId` is populated
- Check that generated email fields use valid `.demo` domains and no real-looking company domains
- Check that anchor records, related lists, dates, statuses, amounts, and descriptions support the intended demo story
- Check that values show plausible variation without placeholder names, uniform repetition, or impossible combinations
- Confirm object-specific terminology still makes sense
- Run `FOR VIEW` queries for anchor records if the demo depends on Recently Viewed
- Capture job IDs and the revert path

## Revert

For revert requests, require the job ID and target org confirmation. Explain that revert should stay scoped to the completed job unless the SE approves a wider data reset. Poll revert status and verify records after completion.

## Gotchas

- The org access token is sent to the Org Customizer service (a Heroku app) in the request body. Tell the SE before the first call, never echo or log the token, and send it only to the approved endpoint.
- Build the favorites URL with the org's current API version (from `sf org display --target-org <alias> --json`), not a fixed one.


- This skill modifies data, not metadata.
- Locale and currency readiness may require user-record updates or org-level configuration outside the Org Customizer API; do not hide those mutations inside the enrichment job.
- The default endpoint is production: `https://q-org-customizer.herokuapp.com/`.
- Use any other endpoint only when the SE or repo guidance explicitly approves it.
- Preserve the API payload shape from `references/org-customizer-api.md`; do not invent wrapper fields.
- Do not include `planId`; it is not needed for this workflow.
- Do not enrich sensitive, customer-confidential, or real personal data.
- Do not mistake anonymized production data for safe synthetic data. If the source may contain real people, companies, regulated identifiers, or customer-confidential patterns, stop and require a safer demo-data approach.
- Do not change all users, org defaults, corporate currency, or multi-currency settings without explicit consent. Multi-currency and ACM decisions can affect everyone using the org and may be irreversible.
- Do not invent IDs. Query and confirm candidate records.
- Keep chunks small enough that failed jobs can be understood and retried.
- Allow longer polling for larger requests: 15 minutes by default, 30 minutes when `Product2` is included because image generation can run as part of enrichment.
- Do not continue after an API failure without summarizing the failed object, job ID, and error.

## Examples

- "Update up to 100 records per object so this org looks like a UK wealth demo for a high-net-worth client."
- "Make Lauren Bailey and related records fit a manufacturing service scenario."
- "Revert enrichment job 750xx0000001234 in my demo org."
