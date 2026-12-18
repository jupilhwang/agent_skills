# Quick Action Types and Deployment Errors

Per-type XML examples and planning rules for Create, Update, Log a Call, Flow, Send Email and Custom (LWC) actions, plus common deployment errors.

## Contents

- [Quick action types](#quick-action-types)
- [Common deployment errors (and how to avoid them)](#common-deployment-errors-and-how-to-avoid-them)

## Quick action types

### Create (child record)

Creates a new record of a related object pre-populated with context from the parent.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<QuickAction xmlns="http://soap.sforce.com/2006/04/metadata">
    <label>New Document</label>
    <optionsCreateFeedItem>false</optionsCreateFeedItem>
    <quickActionLayout>
        <layoutSectionStyle>TwoColumnsLeftToRight</layoutSectionStyle>
        <quickActionLayoutColumns>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Name</field>
                <uiBehavior>Required</uiBehavior>
            </quickActionLayoutItems>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Document_Type__c</field>
                <uiBehavior>Edit</uiBehavior>
            </quickActionLayoutItems>
        </quickActionLayoutColumns>
        <quickActionLayoutColumns>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Status__c</field>
                <uiBehavior>Edit</uiBehavior>
            </quickActionLayoutItems>
        </quickActionLayoutColumns>
    </quickActionLayout>
    <targetObject>AI_Document__c</targetObject>
    <targetParentField>AI_Loan_Application__c</targetParentField>
    <targetRecordType>AI_Document__c.Application_Document</targetRecordType>
    <type>Create</type>
</QuickAction>
```

**Planning rules for Create actions:**
- `targetObject` = the child object to create
- `targetParentField` = the lookup/MD field on the child that points back to the parent
- `targetRecordType` = (optional) pre-select a record type on the new record
- The action layout controls which fields appear in the creation form
- Pre-populate fields via `<fieldOverrides>` to reduce clicks during the demo

### Update (field subset)

Updates specific fields on the current record — used for status transitions, approvals, and quick edits.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<QuickAction xmlns="http://soap.sforce.com/2006/04/metadata">
    <label>Approve</label>
    <optionsCreateFeedItem>false</optionsCreateFeedItem>
    <quickActionLayout>
        <layoutSectionStyle>TwoColumnsLeftToRight</layoutSectionStyle>
        <quickActionLayoutColumns>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Status__c</field>
                <uiBehavior>Required</uiBehavior>
            </quickActionLayoutItems>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Approved_Date__c</field>
                <uiBehavior>Edit</uiBehavior>
            </quickActionLayoutItems>
        </quickActionLayoutColumns>
        <quickActionLayoutColumns>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Approval_Notes__c</field>
                <uiBehavior>Edit</uiBehavior>
            </quickActionLayoutItems>
        </quickActionLayoutColumns>
    </quickActionLayout>
    <type>Update</type>
</QuickAction>
```

**Planning rules for Update actions:**
- Only include the fields the SE will change in the demo — not the full record
- Use `<fieldOverrides>` to pre-fill values (e.g. set Status to "Approved" so the SE just clicks Save)
- Max 4–6 fields in the action layout — it's a quick form, not a page layout

### Log a Call

Standard activity logging — captures Subject, Comments, Date, Related To.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<QuickAction xmlns="http://soap.sforce.com/2006/04/metadata">
    <label>Log Site Visit</label>
    <optionsCreateFeedItem>false</optionsCreateFeedItem>
    <quickActionLayout>
        <layoutSectionStyle>TwoColumnsLeftToRight</layoutSectionStyle>
        <quickActionLayoutColumns>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Subject</field>
                <uiBehavior>Required</uiBehavior>
            </quickActionLayoutItems>
            <quickActionLayoutItems>
                <emptySpace>false</emptySpace>
                <field>Description</field>
                <uiBehavior>Edit</uiBehavior>
            </quickActionLayoutItems>
        </quickActionLayoutColumns>
    </quickActionLayout>
    <type>LogACall</type>
</QuickAction>
```

**Planning rules for Log a Call:**
- Label should reflect the demo narrative ("Log Site Visit", "Log Call", "Log Interaction")
- Pre-populate Subject via `<fieldOverrides>` to speed up the demo
- Keep layout minimal — Subject + Description is usually enough

### Flow

Launches a screen flow from the action bar.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<QuickAction xmlns="http://soap.sforce.com/2006/04/metadata">
    <flowDefinition>AI_Onboarding_Flow</flowDefinition>
    <label>Start Onboarding</label>
    <optionsCreateFeedItem>false</optionsCreateFeedItem>
    <type>Flow</type>
</QuickAction>
```

**Planning rules for Flow actions:**
- `flowDefinition` must reference a deployed Flow API name — verify it exists or flag as a prerequisite
- No action layout needed — the flow provides its own screens
- Label should describe the outcome ("Start Onboarding", "Submit for Approval", "Generate Report")

### Send Email

Standard email action — opens the email composer, optionally pre-populated with a template.
```xml
<?xml version="1.0" encoding="UTF-8"?>
<QuickAction xmlns="http://soap.sforce.com/2006/04/metadata">
    <label>Send Welcome Email</label>
    <optionsCreateFeedItem>false</optionsCreateFeedItem>
    <type>SendEmail</type>
</QuickAction>
```

### Custom (LWC)

Launches a custom Lightning Web Component.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<QuickAction xmlns="http://soap.sforce.com/2006/04/metadata">
    <actionSubtype>ScreenAction</actionSubtype>
    <label>Risk Assessment</label>
    <lightningWebComponent>riskAssessmentAction</lightningWebComponent>
    <optionsCreateFeedItem>false</optionsCreateFeedItem>
    <type>LightningWebComponent</type>
</QuickAction>
```

**Planning rules for LWC actions:**
- The LWC must already be deployed — confirm the exact component name with the SE
- Do not invent component names — if the SE can't confirm, flag as a prerequisite

## Common deployment errors (and how to avoid them)

1. **`TypeInferenceError: Unexpected child metadata [.../objects/Patient__c/quickActions/...] found for parent type [CustomObject]`** — quick action files were placed under `objects/<Object>/quickActions/`. SFDX source format does NOT recognise `quickActions/` as a valid child folder under an object directory. Move to the top-level: `force-app/main/default/quickActions/<Object>.<ActionName>.quickAction-meta.xml`.
2. **`Error parsing file: Element actionListContext invalid at this location in type PlatformActionListItem`** — `<actionListContext>` was placed inside `<platformActionListItems>`. It must be a direct child of `<platformActionList>`, declared once per block. See "Placement rules" above.
3. **`QuickAction target object not found: AI_Document__c`** — the child object must be deployed before the Create action. Deploy schema first.
4. **`Field not found: Approval_Notes__c on AI_Loan_Application__c`** — the field in the action layout doesn't exist on the target object. Cross-check against the schema inventory.
5. **`Flow definition not found: AI_Onboarding_Flow`** — the referenced flow isn't deployed. Deploy the flow first or include it in the same source-dir.
6. **`Invalid targetParentField: Loan_Application on AI_Document__c`** — must be the full field API name including `__c` suffix for custom lookup fields (e.g. `Loan_Application__c`, not `Loan_Application`).
7. **`Cannot override publisher default actions: layout does not support platformActionList`** — this happens on very old layout formats. Retrieve and redeploy the layout to upgrade its format.
