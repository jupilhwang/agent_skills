# Querying and Inspection

Read this when the user asks about SOQL clients, browser extensions for Salesforce inspection, or runtime debugging tools.

## Salesforce Inspector Reloaded (browser extension)

**Use when:**

- Running SOQL queries directly from any record/list page
- Inspecting metadata fast (object/field structure, FLS)
- Exporting/importing data via the browser
- REST API testing without leaving the org
- Viewing field API names while clicking around the UI
- Quick browser-based debugging during demo prep

**Do not use when:**

- Security policy prohibits browser extensions
- Working with highly sensitive regulated environments without approval

Widely considered essential by Salesforce admins, developers, and SEs. Reloaded is the actively-maintained fork of the original Salesforce Inspector.

**Install**: Chrome Web Store / Firefox Add-ons / Edge Add-ons — search "Salesforce Inspector Reloaded".

## SoqlXplorer (SoqlX)

**Use when:**

- Interactive SOQL query development on macOS
- Ad-hoc data queries with fast native performance
- Exploring data structure via the schema browser
- Testing SOQL before scripting it into sf CLI calls
- Exporting query results to CSV/Excel
- Multiple-org connections without juggling sf aliases

**Do not use when:**

- Not on macOS — use Salesforce Inspector Reloaded or Workbench
- Need scripted/automated queries — use sf CLI

**Download**: https://www.pocketsoap.com/osx/soqlx/

## Developer Console

**Use when:**

- Reading debug logs in-org
- Executing Anonymous Apex during a live demo
- Running unit tests with coverage view
- Setting checkpoints for runtime debugging

**Do not use when:**

- Better local workflow exists (VS Code Replay Debugger handles step-through more cleanly)
- The org doesn't allow Setup access for the running user

**Access**: Setup → Developer Console.
