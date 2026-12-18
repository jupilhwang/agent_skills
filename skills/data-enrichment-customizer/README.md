# data-enrichment-customizer

Uses the Org Customizer External Enrichment API to tailor existing Salesforce demo records from a natural-language brief.

## Quick Start

```
/data-enrichment-customizer
```

Ask questions like:

- "Update up to 100 existing records per object for a UK wealth demo."
- "Enrich Lauren Bailey and related records for a manufacturing service story."
- "Revert this enrichment job ID."

## What This Skill Does

1. Selects existing records for enrichment rather than creating schema.
2. Prioritizes named anchors, associated records, and populated `External_ID__c` demo records.
3. Defaults to favorite record object types plus Lead, Contact, Account, Case, Opportunity, and Campaign when the user does not specify objects.
4. Uses up to 100 records per object on the production Org Customizer endpoint.
5. Consults `demo-localisation` for locale-sensitive phone, email, address, name, postal code, and currency-symbol expectations.
6. Polls enrichment jobs, verifies output, refreshes Recently Viewed where useful, and records revert details.
7. Uses non-routable `.demo` email domains and warns SEs to manually update emails before live outbound email or message demos.
8. Keeps related Individual names aligned through deterministic post-Contact sync when Contact names are updated and `Contact.IndividualId` is populated.
9. Allows up to 15 minutes for enrichment jobs, or 30 minutes when `Product2` is included because product enrichment may generate images.
10. Uses Salesforce UI API favorites to include all favorite record object types by default.
11. Applies synthetic demo-data quality checks for privacy, relationship integrity, plausible variation, locale-aware values, and story-driven proof moments.
12. Uses `demo-localisation` findings to check non-US locale and currency readiness, with explicit consent before updating all active users or org default/corporate currency settings.

## Reference Docs

- [`references/org-customizer-api.md`](references/org-customizer-api.md) - production API contract, request payloads, status polling, revert calls, current behavior notes, and expected errors.

## What This Skill Does Not Do

- Does not create objects, fields, tabs, layouts, list views, validation rules, Apex, Flow, or LWC.
- Does not deploy metadata.
- Does not mutate data before the SE approves the target org, scope, record count, and revert plan.

## Version History

| Version | Date       | Highlights                                                  |
| ------- | ---------- | ----------------------------------------------------------- |
| 1.3.2 | 2026-10-14 | Added the `compatibility` frontmatter field (tool and agent requirements). Added a gotcha that the access token is sent to the Org Customizer service and must not be echoed or logged; replaced the fixed API version in the favorites call. |
| 1.3.1   | 2026-08-27 | Updated active project-state guidance to the project-local `.solution_context/project-state.md` contract through `project-state-tracking`. |
| 1.3.0   | 2026-06-05 | Added a version-aware **access-token retrieval** procedure (new `references/org-customizer-api.md` § Obtaining the access token + SKILL pointer). Current `sf` CLI redacts the token in `sf org display --json` (`accessToken` = `"[REDACTED] Use 'sf org auth show-access-token' to view"`), so posting it gives `500 INVALID_AUTH_HEADER`. The skill now defaults to `sf org auth show-access-token --target-org <alias> --json` and falls back to `sf org display --verbose --json` only on older CLIs, with a `--help`-based detection check and a "token starting with `[REDACTED]` or < ~80 chars is not real" guard. Added the `INVALID_AUTH_HEADER` cause to Expected Errors and noted `instanceUrl` is never redacted. Root-caused from a Microsoft/UK run that burned several turns rediscovering the redaction. Requested by user. |
| 1.2.14  | 2026-05-21 | Added workspace project-state tracking via `PROJECTS/{project}/project-state.md` for enrichment, locale-setting changes, and reverts. |
| 1.2.13  | 2026-05-20 | Added a locale and currency readiness checkpoint for non-`en_US` demos, requiring `demo-localisation` findings and explicit consent before all-user locale updates, org default locale changes, org default/corporate currency changes, or record-level currency updates. |
| 1.2.12  | 2026-05-20 | Added synthetic demo-data guidance for privacy versus utility, dataset structure before value generation, plausible variation, story fit, Faker/Mockaroo-style locale awareness, and fake-data anti-pattern checks. |
| 1.2.11  | 2026-05-20 | Clarified that Individual is not a default enrichment object and is handled through post-Contact deterministic sync while favorite record object types remain default targets. |
| 1.2.10  | 2026-05-20 | Clarified that Individual name sync is deterministic after Contact enrichment, added strict `.demo` email syntax guidance, deduping, and Person Account handling. |
| 1.2.9   | 2026-05-20 | Added default inclusion of all record object types found in Salesforce UI API favorites. |
| 1.2.8   | 2026-05-20 | Added polling timeout guidance: 15 minutes for standard enrichment jobs and 30 minutes when Product2/image generation is included. |
| 1.2.7   | 2026-05-20 | Added conditional Individual object handling so related Individual names stay aligned when Contact names change. |
| 1.2.6   | 2026-05-20 | Added safe `.demo` email-domain handling, outbound-email demo warnings, and bounded start-call retry guidance when no job ID is returned. |
| 1.2.5   | 2026-05-20 | Increased the production enrichment scope from 20 records per object to 100 records per object. |
| 1.2.4   | 2026-05-20 | Added default standard objects and locale-sensitive field focus for unspecified enrichment requests, including Case, Opportunity, and currency-symbol guidance. |
| 1.2.3   | 2026-05-20 | Restored the full Org Customizer External API contract as a reference doc, using the production endpoint and omitting `planId`. |
| 1.2.2   | 2026-05-20 | Switched the default Org Customizer enrichment endpoint to production at `https://q-org-customizer.herokuapp.com/`. |
| 1.2.1   | 2026-05-20 | Added workflow approval, mutation checkpoint, and Demo Data Specialist handoff guidance for data enrichment runs. |
| 1.2.0   | 2026-05-20 | Switched to 20-record object chunks toward about 100 total records; prioritized named anchor records, associated records, and populated `External_ID__c` demo records. |
| 1.1.2   | 2026-05-20 | Added post-enrichment localisation QA for phone/address outputs and object-type mismatches. |
| 1.1.1   | 2026-05-20 | Added current-session object/field review and target-object updateable field selection guidance. |
| 1.1.0   | 2026-05-20 | Added demo-localisation handoff for locale requests, phone/address defaults, and `recordsPerObjectLimit: 100`. |
| 1.0.1   | 2026-05-20 | Added explicit post-enrichment `FOR VIEW` refresh and RecentlyViewed verification guidance. |
| 1.0.0   | 2026-05-20 | Initial release for Org Customizer data enrichment and revert. |

Bumps follow semver. Update `metadata.demo-skills-version` in `SKILL.md` and add a row to the top of this table — see root [`AGENTS.md`](../../AGENTS.md#version-management) for the full sync rule.
