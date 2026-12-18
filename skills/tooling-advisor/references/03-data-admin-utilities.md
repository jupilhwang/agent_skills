# Data and Admin Utilities

Read this when the user asks about Data Loader, Data Import Wizard, Workbench, or DBeaver — bulk data movement, public/customer-facing imports, browser-based metadata exploration, or external relational database work.

For demo-internal data tools (NextGen Data Tool, Data Editor), read [`07-demo-internal-utilities.md`](07-demo-internal-utilities.md) instead.

## Salesforce Data Loader

**Use when:**

- Bulk data imports/exports — up to 5M records (Bulk API) or 150M (Bulk API 2.0)
- Scheduled loads (Windows command-line mode)
- Large-scale demo migrations
- Customer-facing demos where the SE wants to show the official, public-facing tool (Data Loader is publicly available; NextGen Data Tool is internal)

**Do not use when:**

- Small record updates can be handled via list views or Data Import Wizard
- You're inside a demo org with NextGen Data Tool access — NextGen handles relationships better
- Records < 50K and you have a UI-comfortable user — use Data Import Wizard

**Download**: [developer.salesforce.com/tools/data-loader](https://developer.salesforce.com/tools/data-loader) — Win/Mac, Intel and ARM.

## Data Import Wizard

**Use when:**

- Importing < 50K records into Accounts, Contacts, Leads, Solutions, Campaign Members, or custom objects
- Customer admin needs to do imports themselves without installing software
- Demo audience benefits from seeing the standard in-Setup wizard rather than a CLI

**Do not use when:**

- Records > 50K (use Data Loader or NextGen Data Tool)
- Object isn't supported by the wizard
- You need scheduled / scripted imports

**Access**: Setup → Data Import Wizard.

## Workbench

**Use when:**

- Metadata inspection
- SOQL/SOSL queries from the browser
- Quick API exploration
- Debugging REST/SOAP API calls
- Apex execution without setting up a project

**Do not use when:**

- Security policies prohibit browser-based tooling
- Salesforce Inspector Reloaded already covers the requirement (faster, no separate login)

**URL**: https://workbench.developerforce.com

## DBeaver

**Use when:**

- Informatica-related database work
- SQL analysis across SQL Server / PostgreSQL / MySQL / Oracle
- Multi-database environments adjacent to a Salesforce demo
- Visualising relational data that will land in Salesforce

**Do not use when:**

- Salesforce-only administration — use Workbench, Salesforce Inspector Reloaded, or SoqlXplorer instead
- The demo doesn't touch external relational databases

**URL**: https://dbeaver.io
