# Tool Comparison Matrices

Read this when the user wants a side-by-side comparison of tools in the same category — data operations, querying, metadata deploy, or API testing.

## Data Operations — full matrix

| Aspect | sf CLI | NextGen Data Tool | Data Editor | Data Loader | Data Import Wizard |
|--------|--------|-------------------|-------------|-------------|--------------------|
| **Best for** | < 200 records, scripted | Internal demos, any size, relationships | In-org tweaks/generation | Public/customer-facing bulk | Customer admin UI loads |
| **Audience** | SE/dev | Internal SE | Internal SE | Public (SE + customer) | Public (admin) |
| **Format** | JSON tree | CSV, Excel, Templates | In-org (no files) | CSV | CSV |
| **Dataset size** | < 200 records | Unlimited | Any (in-org) | 5M (Bulk) / 150M (Bulk 2.0) | < 50K records |
| **Relationships** | JSON-nested | Automatic | Direct in-org | Manual mapping | Limited |
| **Automation** | Excellent | Good (API) | Manual/UI | Win command-line | None |
| **Speed** | Moderate | Fast | Very fast | Fast (Bulk API) | Slow (UI) |
| **Install** | npm | None (web) | None (in-org) | Win/Mac installer | None (Setup) |
| **Cost / access** | Free | Internal/VPN | Internal/VPN | Free | Free |
| **Customer-replicable** | Possibly | ❌ internal only | ❌ internal only | ✅ public | ✅ public |
| **Demo features** | Basic | ✅ Templates, Preview, Rollback | ✅ Generate, Clone, Edit | Basic | Field mapping wizard |
| **Learning curve** | Medium | Easy | Very easy | Medium | Very easy |

**Recommendation by audience**:

- **Internal demo prep** → NextGen Data Tool (imports), Data Editor (in-org tweaks), sf CLI (scripted small jobs)
- **Customer-facing flow they should be able to replicate** → Data Loader (bulk) or Data Import Wizard (UI, < 50K)

## Querying — SoqlXplorer vs Salesforce Inspector Reloaded vs Workbench vs Developer Console vs sf CLI

| Aspect | SoqlXplorer | Inspector Reloaded | Workbench | Developer Console | sf CLI |
|--------|-------------|--------------------|-----------|-------------------|--------|
| **Install** | Native macOS app | Browser extension | None (web) | None (in-org) | npm |
| **Platform** | macOS only | Chrome/Firefox/Edge | Web | In-org | All OS |
| **Performance** | Native (fastest) | Fast (browser) | Slower (web) | Moderate | Moderate |
| **Schema browser** | ✅ Excellent | ✅ Inline FLS/types | ✅ Object explorer | ✅ Side panel | ❌ |
| **Multi-org** | ✅ Saved orgs | One per browser session | One per session | One (current org) | ✅ Aliases |
| **Export** | CSV/Excel | CSV | CSV | CSV | JSON / CSV |
| **Scripted** | ❌ | ❌ | ❌ | ❌ | ✅ |
| **API testing** | ❌ | ✅ REST tab | ✅ REST/SOAP/Apex | Limited | Limited |
| **Best for** | Mac SE doing ad-hoc | Click-around browser work | Cross-API exploration | In-org debugging | Automation |

**Recommendation**:

- **macOS, ad-hoc, frequent** → SoqlXplorer (it's the fastest)
- **Any browser, click-around** → Inspector Reloaded (essential extension)
- **Cross-API exploration / one-off** → Workbench
- **In-org debugging session** → Developer Console
- **Scripted/automated** → sf CLI

## Metadata Deploy — VS Code vs sf CLI vs Code Builder vs DevOps Center vs QX CLI

| Aspect | VS Code Extension Pack | sf CLI | Code Builder / Vibes IDE | DevOps Center | QX CLI |
|--------|------------------------|--------|--------------------------|---------------|--------|
| **Install** | Local VS Code + ext | npm | None (browser) | In-org install | Python uv |
| **UI** | Visual selection | Command line | Visual selection (browser) | Pipeline UI | CLI |
| **Best for** | Single-file, quick | Bulk, CI/CD | Locked-down/no-install | Pipeline + audit | BRIX orchestration |
| **Validation** | In-editor | Post-deploy | In-editor (remote) | Pipeline-stage gates | Post-deploy |
| **Audit trail** | Git-only | Git-only | Git-only | ✅ Built-in | Git + CumulusCI logs |
| **Customer admin friendly** | ❌ | ❌ | Possibly | ✅ | ❌ |
| **CI/CD** | Limited | ✅ Excellent | Possible | ✅ | ✅ Strong |
| **BRIX/CumulusCI** | ❌ | Limited | ❌ | ❌ | ✅ |
| **Network requirement** | Local | Local | ✅ Always-on | Always-on | Local |

**Recommendation**:

- **Day-to-day SE deploys** → VS Code + sf CLI
- **Bulk + CI/CD** → sf CLI in GitHub Actions
- **No local install possible** → Code Builder / Agentforce Vibes IDE
- **Need pipeline UI + audit trail with customer admin** → DevOps Center
- **Building BRIX or complex orchestration** → QX CLI

## API Testing — Inspector Reloaded vs Postman vs SoapUI vs Workbench

| Aspect | Inspector Reloaded | Postman | SoapUI | Workbench |
|--------|--------------------|---------|--------|-----------|
| **REST** | ✅ | ✅ | ✅ | ✅ |
| **SOAP** | Limited | ✅ | ✅ Best-in-class | ✅ |
| **OAuth flows** | Inherits browser session | ✅ First-class helpers | Manual | Inherits browser session |
| **Collection sharing** | ❌ | ✅ Cloud-synced | ✅ XML projects | ❌ |
| **Assertion suites** | ❌ | ✅ | ✅ Strong | ❌ |
| **Install** | Browser extension | Desktop app + cloud | Desktop app | None (web) |
| **Best for** | Quick in-org REST call | Cross-API collection, OAuth | SOAP regression | One-off exploration |

**Recommendation**:

- **One-off REST call inside the org** → Inspector Reloaded
- **Cross-API collections, OAuth dance, team sharing** → Postman
- **SOAP regression / legacy enterprise APIs** → SoapUI
- **Browser-based one-off** → Workbench
