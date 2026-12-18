# Demo-Internal Utilities

Read this when the user asks about NextGen Data Tool, Data Editor, Demo Wizard, Demo Store, or any internal Salesforce demo-team tool. All of these require VPN access.

For public/customer-facing data tools (Data Loader, Data Import Wizard), read [`03-data-admin-utilities.md`](03-data-admin-utilities.md) instead.

## NextGen Data Tool (internal)

**Use when:**

- Importing massive datasets for demo orgs (handles huge datasets without performance issues)
- Exporting data with relationships intact
- Need pre-built demo data templates
- Want smart field mapping, real-time preview, and rollback capabilities
- Internal demo workflow with VPN access

**Do not use when:**

- You're showing the demo to a customer admin and want them to be able to replicate the workflow — pivot to Data Loader or Data Import Wizard, which are public tools
- Off VPN or no demo-tools-portal access

**What it is**: A modern, cloud-based, internal demo data tool. Handles bulk operations (insert, update, upsert, delete), automatic relationship handling, scheduled data refreshes, and rollback. Integrated with Demo Store and BRIX data.

**Access**: Internal Salesforce demo tools portal.

## Data Editor (within Demo Wizard)

**Use when:**

- Manipulating data already in the org (no CSV import/export needed)
- Generating additional records based on existing patterns
- Bulk-updating fields across multiple records
- Cloning records with variations during demo prep
- In-place data manipulation
- Quick tweaks the day before a demo

**Do not use when:**

- Importing fresh data from external files (use NextGen Data Tool, Data Loader, or Data Import Wizard)
- The org doesn't have Demo Wizard installed

**Access**: Demo Wizard → Customisation → Data → Data Editor.

**Data Editor vs NextGen Data Tool**:

- **Data Editor**: manipulate data already in the org, generate more records
- **NextGen Data Tool**: import new data from external files, export data for backup

## Demo Wizard

**Use when:**

- Setting up demo data without CLI
- Configuring demo-specific settings
- Guided demo setup workflows for non-technical demo prep
- Quick access to demo tools (Data Editor, scenario selection, demo resets)
- Feature enablement wizards
- In-org demo management

**Do not use when:**

- The org doesn't have Demo Wizard installed (most NextGen demo orgs do; one-off scratch orgs may not)
- You need scripted/automated setup — go to sf CLI

**What it is**: A Lightning tab within demo orgs providing a centralised interface for demo setup and management.

**Access Method 1 — Direct URL (if org is connected via CLI)**:

```bash
# Get your org's instance URL
sf org display --target-org <alias> --json | jq -r .result.instanceUrl

# Construct Demo Wizard URL
# Replace the subdomain in: https://<subdomain>.lightning.force.com/lightning/n/qbranch__Demo_Wizard
# Example: https://<subdomain>.lightning.force.com/lightning/n/qbranch__Demo_Wizard
```

**Access Method 2 — Via Q Branch App** (if URL doesn't work or org not connected):

1. Open your Salesforce demo org
2. Click the App Launcher (waffle icon)
3. Search for and select "Q Branch" Lightning app
4. Navigate to the "Demo Wizard" tab

## Demo Store (BRIX/QBrix portal)

**Use when:**

- Installing BRIX components for demos
- Finding pre-built demo accelerators by industry, feature, or use case
- One-click deployment of BRIX to connected demo orgs
- Checking available industry solutions before building from scratch
- Updating existing BRIX versions in your org
- Accessing BRIX setup guides, feature walkthroughs, and sample data

**Do not use when:**

- Off VPN
- The capability you need is genuinely net-new — invoke `brix-advisor` first to confirm nothing fits, then build

**URL**: https://www.solutionswork.space/demos/store

**Common BRIX Operations**:

```bash
# Check installed BRIX/QBrix
sf data query -q "SELECT MasterLabel, xDO_Version__c, xDO_Repository_URL__c FROM xDO_Base_QBrix_Register__mdt ORDER BY MasterLabel"

# Count installed BRIX
sf data query -q "SELECT COUNT(Id) FROM xDO_Base_QBrix_Register__mdt"

# List standard packages
sf package installed list
```
