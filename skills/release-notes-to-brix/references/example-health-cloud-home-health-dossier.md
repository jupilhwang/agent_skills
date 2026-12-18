# Example Dossier: Health Cloud -> Home Health

Use this as a starter output example for the Feature Delivery Dossier format. Treat values marked `[VERIFY: confirm in org]` as placeholders until validated in the target org.

## 1) Release + Source Links

- Release selected: Summer '26 (example — release=262, API v67.0)
- Industry: Health Cloud
- Feature: Home Health
- User-provided documents used: none provided in this example
- Salesforce Help links used:
  - Main release notes entry: https://help.salesforce.com/s/articleView?id=release-notes.rn_industries_health.htm&release=262&type=5
  - Industry section and feature links: to be captured during live run
- Additional setup/help links used: to be captured during live run
- Release resolution note: resolved to Summer '26 automatically from release calendar (today = 2026-06-28)

## 2) Feature Summary

- What the feature enables:
  - Home Health workflow support for care coordination and operational visibility in Health Cloud scenarios.
- Why it matters for demo outcomes:
  - Demonstrates payer/provider care-at-home processes and measurable operational efficiency gains.
- Known scope boundaries:
  - This dossier focuses on release-note-driven enablement and PR packaging, not full org architecture redesign.
- Confidence summary:
  - Medium overall until org-specific permission and metadata names are confirmed in a connected org.

## 3) Setup Steps (ordered)

1. Pre-checks and prerequisites
   - Where: Salesforce Setup + org context queries
   - Exact action: Confirm target org, edition, and Health Cloud licence availability.
   - Expected result: Validated org context and source baseline.
   - Failure notes: If edition/licensing mismatch, move requirement to blocked section.
   - Confidence: medium (depends on org access)

2. Core enablement
   - Where: Health Cloud setup paths from release-linked documentation
   - Exact action: Enable Home Health feature switch/setting in Setup.
   - Expected result: Home Health feature controls visible and enabled.
   - Failure notes: If setting is missing, verify release scope, org type, and licence prerequisites.
   - Confidence: medium

3. Permission and access setup
   - Where: Permission Sets, Permission Set Licenses, User assignments
   - Exact action: Assign `HomeHealth_Access` permission set (or equivalent — `[VERIFY: confirm API name in org]`) to target users.
   - Expected result: Target users can access Home Health functionality.
   - Failure notes: Missing PSL should be captured as blocked.
   - Confidence: low-to-medium until validated in org

4. Secondary configuration
   - Where: Layouts, flows, app/page config, supporting metadata
   - Exact action: Configure referenced metadata components required for demo flow.
   - Expected result: End-to-end scenario works for selected persona.
   - Failure notes: If API names are unknown, mark `[VERIFY]` — do not fabricate.
   - Confidence: medium

5. Verification and smoke test
   - Where: Target app + test user walkthrough
   - Exact action: Run core user journey and validate expected record/page behaviour.
   - Expected result: Key Home Health scenario executes without access/config errors.
   - Failure notes: Capture any gap with source reference and remediation action.
   - Confidence: medium

## 4) Permissions & Licences

- Required licences: Health Cloud licence (confirm availability via PSL query — see `validation-commands.md`)
- Required permission sets: `[VERIFY: confirm Home Health permission set API name in org]`
- Required user permissions/system permissions: feature-specific permissions from release docs — `[VERIFY]`
- Assignment sequence:
  1. Confirm licence availability
  2. Assign permission set licence (if required)
  3. Assign permission set to test user
  4. Validate access with test user login
- Validation query/check: see queries in `validation-commands.md` for PermissionSet, PermissionSetLicense, and PermissionSetAssignment
- Evidence link per requirement: capture direct release/setup doc links during live run

## 5) Required Metadata/XML Files — Generated

### Permission Set

- Metadata type: PermissionSet
- Path: `force-app/main/default/permissionsets/HomeHealth_Access.permissionset-meta.xml`
- Dependency order: before user assignment validation
- Status: `[VERIFY: confirm field and custom permission API names in org]`
- Suggested retrieval command: `sf project retrieve start --metadata "PermissionSet:HomeHealth_Access"`

```xml
<!-- FILE: force-app/main/default/permissionsets/HomeHealth_Access.permissionset-meta.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<PermissionSet xmlns="urn:metadata.tooling.soap.sforce.com" fqn="HomeHealth_Access">
    <description>Grants access to Home Health features for Health Cloud.</description>
    <label>Home Health Access</label>
    <!-- [VERIFY: add customPermissions entries from release docs] -->
    <!-- [VERIFY: add objectPermissions for Home Health objects] -->
    <!-- [VERIFY: add fieldPermissions for key Home Health fields] -->
    <hasActivationRequired>false</hasActivationRequired>
</PermissionSet>
```

### Deployment Manifest

- Metadata type: Package manifest
- Path: `manifest/package.xml`
- Dependency order: used for full retrieve and deploy operations
- Status: `[VERIFY: add all confirmed metadata types]`

```xml
<!-- FILE: manifest/package.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<Package xmlns="http://soap.sforce.com/2006/04/metadata">
    <types>
        <members>HomeHealth_Access</members>
        <name>PermissionSet</name>
    </types>
    <!-- [VERIFY: add CustomMetadata, Flow, Layout types as confirmed] -->
    <version>67.0</version>
</Package>
```

## 6) Q Brix Config YAML — Generated

```yaml
# FILE: qbrix/QBrix-HomeHealth.yml
name: "HomeHealth"
label: "Home Health"
description: "Enables Home Health for Health Cloud — Summer '26 (API v67.0)."

deploy:
  pre_steps:
    # [VERIFY: add any CumulusCI pre-deploy tasks, e.g. util_sleep or assign_permission_sets]
    []
  metadata:
    - path: force-app/main/default/permissionsets/HomeHealth_Access.permissionset-meta.xml
    - path: manifest/package.xml
  post_steps:
    # [VERIFY: add post-deploy tasks from qbrix_cli, e.g. assign_permission_sets]
    []

roboscripts:
  # Reference path only — do NOT inline script content (private repo: sfdc-qbranch-emu/qbrix_cli)
  - path: "[VERIFY: locate relevant .robot file in qbrix_cli/qbrix/robot/ — search Enable_HomeHealth.robot or HealthCloud_HomeHealth.robot]"
    description: "Enable Home Health in org settings"

validation:
  - description: "Verify HomeHealth_Access permission set deployed and assigned to test user"
  - description: "[VERIFY: add Home Health feature-specific smoke test step]"
```

## 7) Roboscript/Automation Candidates

- Source target: `qbrix_cli` (sfdc-qbranch-emu/qbrix_cli — private repo)
- Likely script paths to check:
  - `qbrix_cli/qbrix/robot/Enable_HomeHealth.robot`
  - `qbrix_cli/qbrix/robot/HealthCloud_HomeHealth.robot`
  - `qbrix_cli/qbrix/robot/Setup_HomeHealth.robot`
- Purpose: automate Home Health feature switch enablement and permission assignment
- Inputs required: org alias/username, feature identifiers
- Adaptation needed: likely required — confirm inputs match current script version
- Source freshness: repo fallback in this example (no local `qbrix_cli` checkout detected)

If none found:
- "No reusable roboscript candidate found in qbrix_cli for this feature."

## 8) PR Description — Ready to Paste

```markdown
## Brix: Home Health — Summer '26

### What this PR does
Adds the BRIX packaging for Home Health in Health Cloud (Summer '26, API v67.0).
Includes permission set, deployment manifest, Q Brix config YAML, and roboscript wiring.

### Salesforce release notes
- [Health Cloud — Summer '26 Release Notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_industries_health.htm&release=262&type=5)

### Files changed
- `force-app/main/default/permissionsets/HomeHealth_Access.permissionset-meta.xml`
- `manifest/package.xml`
- `qbrix/QBrix-HomeHealth.yml`

### Setup requirements
- Health Cloud licence required
- `HomeHealth_Access` permission set must be assigned to target user
- Home Health feature switch must be enabled in Setup

### Manual verification required
- [ ] Confirm `HomeHealth_Access` permission set API name in org
- [ ] Confirm Home Health object and field API names for FLS entries
- [ ] Confirm custom permission API names from release docs
- [ ] Locate and wire up roboscript from `qbrix_cli/qbrix/robot/`

### Roboscripts to wire up
- [ ] `[VERIFY: Enable_HomeHealth.robot or equivalent]` — enable feature switch

### Testing
- [ ] Deploy to scratch org
- [ ] Assign HomeHealth_Access permission set to test user
- [ ] Verify Home Health tab/feature is visible and functional
- [ ] Run roboscript (once wired)
- [ ] [VERIFY: add Home Health feature-specific test steps from release docs]
```

## 9) BRIX PR Readiness Checklist

- [ ] Release and feature source links captured
- [ ] Setup sequence validated end-to-end
- [ ] Licences and permissions confirmed
- [ ] Metadata/XML files generated (section 5)
- [ ] Q Brix config YAML generated (section 6)
- [ ] Roboscript candidates reviewed or explicitly marked unavailable
- [ ] PR description drafted (section 8)
- [ ] All `[VERIFY]` items listed and assigned for org validation
- [ ] QA-first validation completed before final PR packaging
- [ ] Test evidence attached (verification checks/screenshots/logs as needed)
- [ ] Rollback/disable path documented

## 10) Not Found / Blocked Items

- Missing source documentation: direct Home Health setup links for Summer '26 need to be captured during live run
- Permissions/licences not confirmed: final permission set and licence API names pending org validation
- Metadata components pending org validation: all component API names and package.xml members tagged `[VERIFY]`
- Required user follow-up: provide internal implementation docs if available for higher-confidence output
