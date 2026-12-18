# Org Customizer External API

Use this reference when building or calling Org Customizer enrichment, status, and revert requests.

## Table of contents

- [Base URL](#base-url)
- [Obtaining the access token](#obtaining-the-access-token)
- [Start Enrichment](#start-enrichment)
- [Default Objects and Fields](#default-objects-and-fields)
- [Poll Status](#poll-status)
- [Revert](#revert)
- [Current Behavior Notes](#current-behavior-notes)
- [Expected Errors](#expected-errors)

## Base URL

Production:

```text
https://q-org-customizer.herokuapp.com
```

Example start URL:

```text
https://q-org-customizer.herokuapp.com/api/enrichData
```

Use staging or any other endpoint only when the SE or repo guidance explicitly approves it.

## Obtaining the access token

External mode needs a **real Salesforce session access token** (format `00D...!AQEA...`, ~110+ chars) plus the instance URL. Get it with the version-aware order below — **default to the new command, fall back to the old one only if it's absent.** Do not burn turns rediscovering this.

**1. Default (current `sf` CLI) — `sf org auth show-access-token`:**

```bash
sf org auth show-access-token --target-org <alias> --json
```

Read `result.accessToken`. This returns the real session token. It prints a "sensitive Access Token" warning — that's expected, not an error.

**2. Fallback (older `sf` CLI that lacks the verb) — `sf org display --verbose`:**

```bash
sf org display --target-org <alias> --verbose --json
```

Read `result.accessToken`. Use this **only** when `show-access-token` is unavailable (see detection below).

**Why the order matters — the redaction trap.** On current `sf` CLI, `sf org display --json` (with or without `--verbose`) **redacts** the token: `result.accessToken` comes back as the literal string `"[REDACTED] Use 'sf org auth show-access-token' to view"` (~54 chars), **not** a usable token. Posting that to `/api/enrichData` fails with `500 INVALID_AUTH_HEADER` / `401`. So:

- A `result.accessToken` that starts with `[REDACTED]` or is shorter than ~80 chars is **not a token** — switch to `sf org auth show-access-token`.
- Instance URL still comes from `sf org display --json` (`result.instanceUrl`) — that field is never redacted.

**Detecting which command to use** (so you pick correctly the first time):

```bash
sf org auth show-access-token --help >/dev/null 2>&1 && echo NEW || echo OLD
```

`NEW` → use `sf org auth show-access-token`. `OLD` → use `sf org display --verbose`. When unsure, just try `show-access-token` first; if it errors with an unknown-command message, fall back.

> Run these `sf` commands sandbox-disabled if they hit an `EPERM` on `~/.sf/sf-<date>.log` (see org-builder `references/auto-run-policy.md`). The token is sensitive — pass it directly into the request payload; do not echo it to logs or print it.

## Start Enrichment

Endpoint:

```text
POST /api/enrichData
```

External mode passes Salesforce auth in the request body:

- `accessToken` or `access_token`
- `instanceUrl` or `instance_url`

No session or cookie is required for external mode.

Do not include `planId` in requests from this skill. The external enrichment calls only need Salesforce auth, scenario fields such as `locale` and `industry` when useful, and either `objects[]` or `datasets[]`.

The request is treated as external when all are present:

- access token
- instance URL
- either `objects[]` or `datasets[]`

## Default Objects and Fields

Before building the payload, call Salesforce UI API favorites in the target org:

```text
GET /services/data/v<apiVersion>/ui-api/favorites
```

Use only entries where `targetType === "Record"`. Group them by `objectType`, treat `target` as the record ID, and include every favorite record object type in the target object list. Ignore non-record favorites such as dashboards and list views.

When the user does not provide objects, target the union of favorite record object types and these standard objects:

- `Lead`
- `Contact`
- `Account`
- `Case`
- `Opportunity`
- `Campaign`

Include Individual in the approved scope when enabled, Contact is targeted, and associated Individual records exist, but do not submit Individual as an independent LLM-enriched object. Sync Individual names deterministically after Contact enrichment completes. If `Individual` is not enabled or accessible, skip it and note that Contact-to-Individual name sync was not applicable.

Describe each object in the target org and include only fields that exist and are updateable.

For favorite-derived object types outside the standard defaults, describe the object and select sensible updateable fields that support the scenario, such as name, text, description, phone, email, address, status, amount, or date fields. Keep the object in the payload even when only a small field set is available, so the Org Customizer service can prioritize the favorite records for that object type.

Deduplicate object entries and record IDs before submitting. If favorite-derived objects overlap with standard defaults, merge the field set into a single payload entry for that object.

For locale-sensitive requests, prioritize fields that can hold phone numbers, email addresses, addresses, country, state, postal code or ZIP code, first name, and last name. Typical standard-object candidates include:

- Lead: `FirstName`, `LastName`, `Company`, `Title`, `Email`, `Phone`, `MobilePhone`, `Street`, `City`, `State`, `PostalCode`, `Country`, `Description`
- Contact: `FirstName`, `LastName`, `Title`, `Email`, `Phone`, `MobilePhone`, `MailingStreet`, `MailingCity`, `MailingState`, `MailingPostalCode`, `MailingCountry`, `Description`
- Account: `Name`, `Industry`, `Phone`, `BillingStreet`, `BillingCity`, `BillingState`, `BillingPostalCode`, `BillingCountry`, `ShippingStreet`, `ShippingCity`, `ShippingState`, `ShippingPostalCode`, `ShippingCountry`, `PersonEmail`, `Description`
- Case: `Subject`, `Description`, `SuppliedEmail`, `Type`, `Reason`, `Priority`, `Status`, `Origin`
- Opportunity: `Name`, `Description`, `Amount`, `StageName`, `Type`, `CloseDate`
- Campaign: `Name`, `Description`, `Type`, `Status`

Include only email fields that exist and are updateable in the target org.

Use email address fields by default for Lead, Contact, and Account. On other objects, review email fields as candidates and include them only when they support the scenario and are safe to update.

All generated or updated email addresses must use syntactically valid `.demo` domains. If a company name or brand name is used in an email address, keep it non-routable, for example `stewart@landrover.demo` or `stewart@tesla.demo`. Never generate real-looking domains such as `stewart@landrover.uk`, `stewart@tesla.com`, or other routable company domains. Do not generate spaces, `DOT`, ` dot `, punctuation substitutions, or invalid labels in email addresses.

Before mutating data, tell the SE that email addresses will be made demo-safe using `.demo` domains. If they plan to demonstrate live outbound email or messages, they must manually update the relevant record email addresses first.

When Contact `FirstName` or `LastName` is updated and `Contact.IndividualId` points to an Individual record, keep the related Individual `FirstName` and `LastName` aligned to the Contact name. Do this as a deterministic post-enrichment sync from Contact values after Contact enrichment completes. Do not submit Individual as an independent LLM-enriched object, and do not create Individual records. If Contact enrichment fails, do not sync Individual; report that Individual sync was skipped because Contact did not complete.

In orgs with Person Accounts enabled, avoid mixed Account payload failures:

- For business accounts, `Account.Name` can be included when updateable.
- For person accounts, do not update `Account.Name`; use `FirstName`, `LastName`, and `PersonEmail` when updateable.
- For mixed Account payloads, split business accounts and person accounts with separate filters or omit `Name`.

Case data should focus on customer issues. `Subject` and `Description` must make sense for the request.

Opportunity data should focus on sales entries that fit the requested company and market. For example, a Tesla automotive scenario should produce plausible vehicle, fleet, charging, service, or related sales opportunities with suitable `Amount` values.

When locale or country is part of the request, update currency symbols that appear in text fields to the correct local symbol. Do not change Salesforce currency fields directly unless the target org and scope explicitly approve currency-field changes.

### Request Body: Objects

```json
{
  "accessToken": "<sf_access_token>",
  "instanceUrl": "https://your-org.my.salesforce.com",
  "locale": "en_AU",
  "industry": "Professional Services",
  "objects": [
    {
      "objectApiName": "Account",
      "filter": "External_ID__c != NULL",
      "fields": ["Name", "Description", "Industry"]
    },
    {
      "objectApiName": "Contact",
      "filter": "Email != NULL",
      "fields": ["FirstName", "LastName", "Email", "Title", "Description"]
    }
  ]
}
```

### Request Body: Datasets

```json
{
  "accessToken": "<sf_access_token>",
  "instanceUrl": "https://your-org.my.salesforce.com",
  "datasets": [
    {
      "datasetName": "Base Objects",
      "datasetId": "a8W...",
      "objects": [
        {
          "objectApiName": "Account",
          "filter": "External_ID__c != NULL",
          "fields": ["Name", "Description"]
        }
      ]
    },
    {
      "datasetName": "Sales",
      "datasetId": "a8W...",
      "objects": [
        {
          "objectApiName": "Opportunity",
          "filter": "Amount != NULL",
          "fields": ["Name", "StageName", "Amount"]
        }
      ]
    }
  ]
}
```

### Start Response

```json
{
  "success": true,
  "message": "External enrich started. Poll statusUrl until status is 'completed' to get results.",
  "jobId": "llm-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "status": "in_progress",
  "statusUrl": "/api/enrichData/status/llm-..."
}
```

If the start response does not include `jobId`, wait a few seconds and resubmit the same request. Retry up to 3 total start attempts. If no `jobId` is returned after 3 attempts, stop and report a likely service issue. Do not proceed to status polling without a `jobId`.

After a `jobId` is returned, poll for up to 15 minutes before treating the job as timed out. If the request includes `Product2`, poll for up to 30 minutes because Product2 enrichment can run image generation.

## Poll Status

Supported endpoints:

- `GET /api/enrichData/status/:jobId`
- `POST /api/enrichData/status` with `{ "jobId": "llm-..." }`
- `POST /api/enrichData/status/:jobId`

Important completed response fields:

- `status: "completed"`
- `data.results[]` per object with updated and failed counts
- `data.notification` summary object
- `data.llmTokenUsage` totals when present
- top-level `llmTokenUsage` convenience copy when present

Typical completed response:

```json
{
  "jobId": "llm-d45e79cc-8609-41c0-85be-501c2e9bacf5",
  "status": "completed",
  "data": {
    "success": true,
    "message": "External enrich completed",
    "datasetId": null,
    "results": [
      {
        "objectApiName": "Campaign",
        "success": true,
        "recordsEnriched": 20,
        "recordsUpdated": 20,
        "recordsFailed": 0,
        "datasetId": "a8WDU000000AMVD2A4"
      }
    ],
    "notification": {
      "jobId": "llm-d45e79cc-8609-41c0-85be-501c2e9bacf5",
      "to": "user@example.com",
      "firstName": "Example",
      "lastName": "User",
      "orgId": "00D...",
      "instanceUrl": "https://your-org.my.salesforce.com",
      "totals": {
        "successful": 141,
        "failed": 1,
        "processed": 142
      },
      "actionsSummaryLines": [
        "Campaign : Successful - 20 - Failed - 0"
      ],
      "objects": [
        {
          "objectApiName": "Campaign",
          "successful": 20,
          "failed": 0,
          "processed": 20,
          "summaryLine": "Campaign : Successful - 20 - Failed - 0",
          "error": null,
          "datasetId": "a8WDU000000AMVD2A4"
        }
      ]
    }
  },
  "error": null,
  "progress": null,
  "message": "AI data enrichment completed successfully!",
  "success": true,
  "generations": null,
  "output": null,
  "enrichedRecordCount": 0,
  "batchProgress": null,
  "imageGeneration": null
}
```

## Revert

The revert API undoes a completed external enrichment job by restoring original Salesforce field values captured before enrichment.

Start revert:

```text
POST /api/enrichData/revert
```

Body:

```json
{
  "jobId": "llm-...",
  "accessToken": "<sf_access_token>",
  "instanceUrl": "https://your-org.my.salesforce.com"
}
```

The start response returns a `revertJobId` and `statusUrl`.

Poll revert:

```text
GET /api/enrichData/revert/status/:revertJobId
```

## Current Behavior Notes

Per object, up to `RECORDS_PER_OBJECT_LIMIT` records are selected. The production default is 100.

Existing object filters are preserved and still applied for non-favorite records.

Favorites integration uses Salesforce UI API:

```text
GET /services/data/v<apiVersion>/ui-api/favorites
```

Favorites logic:

- Only `targetType === "Record"` favorites are used.
- Favorites are grouped by `objectType`.
- `target` is treated as the record ID.
- All favorite record object types should be included in the payload object list by default.
- Favorites for a matching object are included first.
- Remaining slots are filled from the normal filter query.
- Non-record favorites such as dashboards and list views are ignored.

Queries use `FOR VIEW` so returned records are marked as viewed.

If the object is `Product2` or fields include `Image__c` or `DisplayUrl`, the image generation path runs before update using the existing pipeline. Product2 jobs can take up to 30 minutes.

## Expected Errors

- `401` for missing or invalid `accessToken` or `instanceUrl`
- `500 INVALID_AUTH_HEADER` — almost always a **redacted token**: you sent `"[REDACTED] Use 'sf org auth show-access-token' to view"` (or a truncated value) instead of a real `00D...!AQEA...` token. Re-fetch with `sf org auth show-access-token` (see § Obtaining the access token) and resubmit. Do not assume the org is broken.
- `400` for invalid payloads such as missing `objects` or `datasets`, or bad fields
- `500` for processing or runtime failures
- Status may be unknown if job state is missing in memory, such as a multi-instance or restart scenario. Keep polling; it typically resolves on a subsequent poll.
