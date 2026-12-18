# Validation Commands Reference

Use these commands as reusable snippets when preparing the "Required Metadata/XML Files" and verification sections.

## Org Context Checks

```bash
sf org display
sf data query -q "SELECT Id, Name, OrganizationType, Edition FROM Organization"
```

## Permission Set and Licence Validation

```bash
# Permission sets by name pattern
sf data query -q "SELECT Id, Name, Label FROM PermissionSet WHERE Name LIKE '%Health%' ORDER BY Name"

# Permission set licenses available
sf data query -q "SELECT Id, MasterLabel, DeveloperName, Status FROM PermissionSetLicense ORDER BY MasterLabel"

# User assignments for a permission set
sf data query -q "SELECT AssigneeId, PermissionSetId FROM PermissionSetAssignment WHERE PermissionSet.Name = 'YOUR_PERMISSION_SET_NAME'"
```

## Metadata Retrieval Examples

```bash
# Retrieve permission sets
sf project retrieve start --metadata "PermissionSet:YOUR_PERMISSION_SET_NAME"

# Retrieve custom metadata records
sf project retrieve start --metadata "CustomMetadata:*"

# Retrieve flows
sf project retrieve start --metadata "Flow:*"

# Retrieve layouts
sf project retrieve start --metadata "Layout:*"

# Retrieve profile (when required)
sf project retrieve start --metadata "Profile:YOUR_PROFILE_NAME"
```

## Manifest-Based Retrieval

```bash
# Retrieve using package.xml manifest
sf project retrieve start --manifest manifest/package.xml
```

## Suggested QA-First Sequence

```bash
# 1) Confirm target org
sf config get target-org

# 2) Retrieve required metadata
sf project retrieve start --manifest manifest/package.xml

# 3) Validate feature prerequisites in QA org
# (run org-specific setup checks and smoke tests)

# 4) Package final BRIX PR artifacts after QA verification
```

## Org Strategy Commands (Option A / B / C)

### List connected orgs (all options — run first)

```bash
sf org list
```

### Option A — Retrieve from source org (feature already set up)

```bash
# Retrieve full metadata package from source org
sf project retrieve start --manifest manifest/package.xml --target-org SOURCE_ORG_ALIAS

# Retrieve specific permission set by name (when package.xml is not yet defined)
sf project retrieve start --metadata "PermissionSet:YOUR_PERMISSION_SET_NAME" --target-org SOURCE_ORG_ALIAS

# Check xDO registration in source org
sf data query --target-org SOURCE_ORG_ALIAS -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

### Option B — Deploy to new/target org from generated files

```bash
# Deploy full package to target org
sf project deploy start --manifest manifest/package.xml --target-org TARGET_ORG_ALIAS

# Validate deploy (dry run — no actual changes)
sf project deploy start --manifest manifest/package.xml --target-org TARGET_ORG_ALIAS --dry-run

# Check deploy status
sf project deploy report
```

### Option C — Retrieve from source, deploy to target (full pipeline)

```bash
# Step 1: Retrieve from source org
sf project retrieve start --manifest manifest/package.xml --target-org SOURCE_ORG_ALIAS

# Step 2: Review retrieved files — confirm API names and update manifest/package.xml
# Step 3: Deploy to target org
sf project deploy start --manifest manifest/package.xml --target-org TARGET_ORG_ALIAS

# Step 4: Assign permission sets in target org
sf data query --target-org TARGET_ORG_ALIAS -q "SELECT Id FROM User WHERE Username = 'YOUR_DEMO_USER@example.com'"
# Then assign via Setup UI or roboscript
```

### Post-deploy verification (all options)

```bash
# Confirm permission set landed in target org
sf data query --target-org TARGET_ORG_ALIAS -q "SELECT Id, Name, Label FROM PermissionSet WHERE Name = 'YOUR_PERMISSION_SET_NAME'"

# Confirm xDO registration in target org
sf data query --target-org TARGET_ORG_ALIAS -q "SELECT MasterLabel FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"
```

## Notes

- Replace `SOURCE_ORG_ALIAS`, `TARGET_ORG_ALIAS`, `YOUR_PERMISSION_SET_NAME`, `YOUR_PROFILE_NAME`, and `YOUR_DEMO_USER` with confirmed values from your environment.
- Do not guess API names from documentation alone; verify in org where possible.
- Option C is the recommended BRIX pipeline: retrieve confirmed metadata from a configured source org, then deploy cleanly to a fresh target.
