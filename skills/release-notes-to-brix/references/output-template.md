# Feature Delivery Dossier Template

Use this template exactly when returning release-note-derived implementation guidance.

## 1) Release + Source Links

- Release selected: (e.g. Summer '26 — release=262, API v67.0)
- Industry:
- Feature:
- User-provided documents used:
- Salesforce Help links used:
- Additional setup/help links used:
- Release resolution note: (state how release was resolved — auto from date, or user-specified)

## 2) Feature Summary

- What the feature enables:
- Why it matters for demo outcomes:
- Known scope boundaries:
- Confidence summary:

## 3) Setup Steps (ordered)

1. Pre-checks and prerequisites
2. Core enablement steps
3. Secondary configuration
4. Verification and smoke tests

For each step include:

- Where to perform it (Setup path or tool)
- Exact action
- Expected result
- Failure notes (if action does not appear)
- Confidence: high / medium / low + why

## 4) Permissions & Licences

- Required licences:
- Required permission sets:
- Required user permissions/system permissions:
- Assignment sequence:
- Validation query/check:
- Evidence link per requirement:

## 5) Required Metadata/XML Files — Generated

List each artifact, then output its full content as a labelled code block.

- Metadata type:
- Path: `force-app/main/default/.../`
- Dependency order:
- Status: confirmed / `[VERIFY: confirm in org]`
- Suggested retrieval command:

**Generated files** (one labelled code block per file):

```xml
<!-- FILE: force-app/main/default/permissionsets/{FeatureName}_Access.permissionset-meta.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<PermissionSet xmlns="urn:metadata.tooling.soap.sforce.com" fqn="{FeatureName}_Access">
    <description>Grants access to {FeatureName} for {Industry}.</description>
    <label>{FeatureName} Access</label>
    <!-- [VERIFY: add object/field/custom permission entries] -->
</PermissionSet>
```

```xml
<!-- FILE: manifest/package.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<Package xmlns="http://soap.sforce.com/2006/04/metadata">
    <types>
        <members>*</members>
        <name>PermissionSet</name>
    </types>
    <!-- [VERIFY: add additional metadata types] -->
    <version>{API_VERSION}</version>
</Package>
```

_(add additional XML stubs as needed — custom permissions, custom settings, etc.)_

## 6) Q Brix Config YAML — Generated

```yaml
# FILE: qbrix/QBrix-{FeatureName}.yml
name: "{FeatureName}"
label: "{Feature Full Name}"
description: "Enables {Feature} for {Industry} — {Release}."

deploy:
  pre_steps: []
  metadata:
    - path: force-app/main/default/permissionsets/{FeatureName}_Access.permissionset-meta.xml
    - path: manifest/package.xml
  post_steps: []

roboscripts:
  # Reference path only — do NOT inline script content (private repo: sfdc-qbranch-emu/qbrix_cli)
  - path: "[VERIFY: locate relevant .robot file in qbrix_cli/qbrix/robot/ for {FeatureName}]"
    description: "Enable {FeatureName} in org settings"

validation:
  - description: "Verify permission set assigned to test user"
  - description: "[VERIFY: add feature-specific smoke test]"
```

## 7) Roboscript/Automation Candidates

For each candidate from `qbrix_cli` (reference path only — do not fetch or inline content):

- Likely script path: `qbrix_cli/qbrix/robot/` — search for `Enable_{FeatureName}.robot`, `Setup_{FeatureName}.robot`, `{Industry}_{FeatureName}.robot`
- Purpose:
- Inputs required:
- Adaptation needed for this feature:
- Source freshness: live (MCP) / repo fallback

If none found:

- "No reusable roboscript candidate found in qbrix_cli for this feature."

## 8) PR Description — Ready to Paste

```markdown
## Brix: {FeatureName} — {Release}

### What this PR does
{One paragraph summary of the feature and what was brixed}

### Salesforce release notes
- [{Feature area} — {Release} Release Notes]({release_notes_url})

### Files changed
- `force-app/main/default/permissionsets/{FeatureName}_Access.permissionset-meta.xml`
- `manifest/package.xml`
- `qbrix/QBrix-{FeatureName}.yml`

### Setup requirements
{Bullet list of licences, permission sets, editions required}

### Manual verification required
{Bullet list of all [VERIFY] items from generated files}

### Roboscripts to wire up
{Checklist from section 7}

### Testing
- [ ] Deploy to scratch org
- [ ] Assign permission set to test user
- [ ] Verify feature is visible/functional
- [ ] Run roboscript
- [ ] [VERIFY: add feature-specific test steps]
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

- Missing source documentation:
- Permissions/licences not confirmed:
- Metadata components pending org validation:
- Required user follow-up:
