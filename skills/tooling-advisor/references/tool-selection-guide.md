# Tool Selection Guide

Read this when the user describes a demo-building task and wants to know which tool to reach for. Format: **first choice → fallback → CLI/scripted equivalent**.

## Task: Create Scratch Org

**First choice**: Salesforce CLI

```bash
sf org create scratch -f config/project-scratch-def.json -a demo-org
```

**Fallback**: Code Builder (browser IDE) if you can't install sf CLI locally — same `sf` commands inside the browser shell.

## Task: Import Demo Data

| Scenario | First choice | Why |
| -------- | ------------ | --- |
| Internal demo, any size, relationship-heavy | **NextGen Data Tool** | Handles huge datasets, automatic relationship mapping, rollback |
| Customer-facing flow, < 50K records, UI-friendly | **Data Import Wizard** | Setup → Data Import Wizard, no install, customer can replicate |
| Customer-facing flow, > 50K records | **Salesforce Data Loader** | Public, supported, Bulk API 2.0 to 150M records |
| Small (< 200 records), scripted | **Salesforce CLI** | `sf data import tree -p data/accounts.json` |
| Guided non-technical | **Demo Wizard** | Pre-configured demo scenarios, no CLI |
| Generate variations of existing data | **Data Editor** (Demo Wizard) | In-org, no files needed |

**Best practice**: For demo orgs use NextGen Data Tool. For demos where the customer wants to replicate the import themselves, use Data Loader or Data Import Wizard.

## Task: Export Demo Data

| Scenario | First choice |
| -------- | ------------ |
| Demo backup with relationships intact | **NextGen Data Tool** |
| Public/customer-facing export | **Salesforce Data Loader** |
| Quick browser export of a query result | **Salesforce Inspector Reloaded** |
| Scripted export (small) | **Salesforce CLI** — `sf data export tree -q "SELECT Id, Name FROM Account" -o -p data/` |

## Task: Manipulate Existing Data

| Scenario | First choice |
| -------- | ------------ |
| Tweak data already in the org | **Data Editor** (Demo Wizard) |
| Browser edit a few records | **Salesforce Inspector Reloaded** |
| Scripted update | **Salesforce CLI** — `sf data update record -s Account -i <id> -v "Name='Updated'"` |
| Bulk import-driven update | **Data Loader** or **NextGen Data Tool** |

## Task: Generate Additional Data

| Scenario | First choice |
| -------- | ------------ |
| Variations of existing demo records | **Data Editor** (Demo Wizard) |
| Bulk new records from templates | **NextGen Data Tool** |
| Generate via Apex during demo | **Developer Console** Anonymous Apex |

## Task: Query Data

| Scenario | First choice |
| -------- | ------------ |
| Ad-hoc, browser-based, no install | **Salesforce Inspector Reloaded** |
| Ad-hoc, native macOS performance | **SoqlXplorer (SoqlX)** |
| Ad-hoc, browser, with metadata exploration | **Workbench** |
| Inside the org with schema browser | **Developer Console** Query Editor |
| Scripted | **Salesforce CLI** — `sf data query -q "SELECT Id, Name FROM Account WHERE Industry = 'Technology'"` |

## Task: Test an API (REST or SOAP)

| Scenario | First choice |
| -------- | ------------ |
| REST quick test inside the org | **Salesforce Inspector Reloaded** REST tab |
| REST/SOAP cross-call collections, OAuth flows | **Postman** |
| SOAP regression suite or legacy enterprise APIs | **SoapUI** |
| Browser-based one-off (no install) | **Workbench** REST Explorer |

## Task: Deploy Metadata

| Scenario | First choice |
| -------- | ------------ |
| Individual file changes from local editor | **VS Code Salesforce Extension Pack** (Ctrl+Shift+P → Deploy) |
| Bulk deploys, CI/CD | **Salesforce CLI** — `sf project deploy start -d force-app/` |
| Pipeline UI, audit trail, customer admin collaboration | **DevOps Center** |
| BRIX/QBrix install | **Demo Store** (UI) or **sf CLI** package commands |
| Complex orchestration (CumulusCI flows) | **QX CLI** |

## Task: Develop without local install (locked-down machine, demo-day fallback)

**First choice**: **Code Builder / Agentforce Vibes IDE** — browser-based VS Code, sf CLI preinstalled, GitHub-integrated.

## Task: Source-control demo metadata

**First choice**: **GitHub** with `force-app/` committed and a feature-branch workflow. Pair with `sf project deploy start` from a CI Action.

**Demo collaboration with a customer admin who can't drive Git**: **DevOps Center** layered on top.

## Task: Build an integration demo

| Layer | First choice |
| ----- | ------------ |
| Mule app + DataWeave | **MuleSoft Anypoint Studio** |
| Enterprise ETL backbone | **Informatica IICS** |
| API exercise during the demo | **Postman** (or Inspector Reloaded for a Salesforce-only call) |
| External relational data context | **DBeaver** |

## Task: Build an analytics demo

| Need | First choice |
| ---- | ------------ |
| Native CRM Analytics dashboards | Lightning App Builder (out of scope here) |
| Tableau-led story | **Tableau Desktop** + **Tableau Prep** |
| Customer is a Tableau or Informatica shop | combine **Informatica IICS** → **Tableau** |

## Task: Reset Demo Data

| Scenario | First choice |
| -------- | ------------ |
| Guided in-org reset | **Demo Wizard** built-in reset workflows |
| Simple stage/status reset | **Developer Console** Anonymous Apex |
| Repeatable reset script | **Salesforce CLI** |

```bash
#!/bin/bash
# Reset all opportunities
sf data query -q "SELECT Id FROM Opportunity" -r json | \
  jq -r '.result.records[].Id' | \
  xargs -I {} sf data update record -s Opportunity -i {} -v "StageName='Prospecting'"
```

## Task: Configure Demo Org

**First choice**: **Demo Wizard** for guided setup.

1. Open Demo Wizard tab: `https://<your-org>.lightning.force.com/lightning/n/qbranch__Demo_Wizard`
2. Or open Q Branch app → Demo Wizard tab
3. Follow configuration wizards for feature enablement, permission sets, org settings, demo scenarios

**Scripted equivalent**: **Salesforce CLI**

```bash
sf org assign permset -n Demo_User --target-org <alias>
```
