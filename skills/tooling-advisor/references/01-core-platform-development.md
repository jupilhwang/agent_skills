# Core Salesforce Platform Development

Read this when the user asks about Salesforce CLI, VS Code, Code Builder / Agentforce Vibes IDE, QX CLI, or sf CLI plugins. Each tool uses a `Use when / Do not use when` decision framework.

## Salesforce CLI (`sf`) — DEFAULT for any Salesforce org connection

**Salesforce CLI is the default tool for connecting to any Salesforce org type** (scratch, sandbox, Developer Edition, production, BRIX-checked-out demo orgs). Most other skills, agents, and tooling in this repo (org-builder, metadata-generator, validation-rule-generator, list-view-generator, etc.) all assume sf CLI is available and authenticated. If you only install one tool from this catalogue, install sf CLI first.

**Use when:**

- Connecting to any Salesforce org (this is the universal entry point)
- Automating deployments
- Running CI/CD pipelines
- Managing scratch orgs and Dev Hub workflows
- Data import/export scripting
- Package development
- Source-driven development
- Anywhere another skill, agent, or BRIX expects an authenticated org context

**Do not use when:**

- One-off manual metadata deployments are easier via the UI (Setup, Demo Wizard)
- Team lacks version-control maturity — set Git up first
- Customer audience can't follow command-line output during a live demo (drive the UI; sf CLI runs behind the scenes)

**Core Commands**:

```bash
# Org Management
sf org list                    # List all orgs
sf org display                 # Show current org info
sf org create scratch          # Create scratch org
sf org delete scratch          # Delete scratch org
sf org open                    # Open org in browser

# Data Operations
sf data query                  # SOQL queries
sf data import tree            # Import sample data
sf data export tree            # Export data
sf data create record          # Create single record
sf data update record          # Update record
sf data delete record          # Delete record

# Metadata
sf project deploy start        # Deploy metadata
sf project retrieve start      # Retrieve metadata
sf project generate            # Generate metadata files

# Package Management
sf package install             # Install package
sf package installed list      # List installed packages
```

**Install**: `npm install -g @salesforce/cli` — see the [official CLI page](https://developer.salesforce.com/tools/salesforcecli) for OS-specific installers.

## Visual Studio Code + Salesforce Extension Pack

**Use when:**

- Developing Apex, LWC, Aura, Flows, Experience Cloud
- Source-driven development with Git
- CI/CD pipelines
- Scratch org and Dev Hub workflows
- Local iteration before pushing to a demo org

**Do not use when:**

- Making simple admin-only changes directly in production
- Non-technical users need low-code-only configuration (use Lightning App Builder, Flow Builder, or Setup directly)

**Extension Pack** (bundles Apex, LWC, SOQL Builder, Replay Debugger, Lightning Aura/Visualforce):

- [Salesforce Extension Pack](https://marketplace.visualstudio.com/items?itemName=salesforce.salesforcedx-vscode)

**Recommended companion extensions**:

- Prettier — code formatting
- GitLens — Git history in-editor
- Thunder Client — REST testing without leaving VS Code

## Code Builder / Agentforce Vibes IDE

**Use when:**

- Working from a locked-down customer machine where you can't install local sf CLI / VS Code
- Demo-day backup environment when the local toolchain breaks
- Pair-coding with a customer admin during a demo without sharing your local machine
- Want a browser-based VS Code preloaded with Salesforce Extensions, sf CLI, GitHub integration, and the Agentforce Vibes MCP-powered chat extension

**Do not use when:**

- You already have a stable local sf CLI + VS Code setup
- Network connectivity is unreliable on demo day (browser IDE = network-dependent)
- The org doesn't permit Code Builder access

**What it is**: A browser-based VS Code that runs against scratch orgs, sandboxes, or Developer Edition orgs without local install. Bundles sf CLI, Salesforce Extensions, and Git/GitHub integration.

**Docs**: https://developer.salesforce.com/docs/platform/code-builder/guide/codebuilder-overview.html

## QX CLI (BRIX CLI)

**Use when:**

- Creating custom BRIX/QBrix packages
- Signing up for demo orgs when invoked through `get-demo-org`
- Complex solution building requiring orchestration
- Advanced automation beyond standard sf CLI
- Multi-step deployment workflows
- Building reusable demo solutions at scale (BRIX Builder track)

**Do not use when:**

- Standard metadata operations work fine in sf CLI — don't bring CumulusCI complexity to a one-off demo
- The demo is a one-shot, not a packaged reusable solution

**What it is**: An extended CLI built on CumulusCI for advanced demo and solution-building workflows.

**Repository**: https://github.com/sfdc-qbranch-emu/qbrix_cli

**Installation** (requires Python 3.12+, Node.js 20+):

```bash
# Install QX CLI with all dependencies
uv tool install --force \
  --with "cumulusci @ git+https://github.com/sfdc-qbranch-emu/cumulusci.git@quasar" \
  git+https://github.com/sfdc-qbranch-emu/qbrix_cli.git@main \
  --python 3.12

# Initialize Robot Framework Browser (for automation)
rfbrowser init

# Update shell configuration if needed
uv tool update-shell
```

**Key Capabilities**:

- Advanced BRIX/QBrix package creation and management
- Demo org signup through `qx org signup pools list` and `qx org signup core`
- Complex multi-org deployment orchestration
- Extended automation workflows
- CumulusCI integration for sophisticated builds
- Robot Framework browser automation
- Advanced metadata management beyond standard sf CLI

**QX CLI vs sf CLI**:

- **sf CLI**: standard metadata operations, simple data operations, basic org management
- **QX CLI**: BRIX creation, complex orchestration, advanced automation, solution packaging

## Salesforce CLI plugins

**Use when:**

- A canonical sf workflow is missing a step you keep scripting around
- You need a community-maintained extension (better data tree handling, SOQL formatters, etc.)

**Do not use when:**

- The capability already exists in core sf CLI
- The plugin is unmaintained (drift risk)

See the [Salesforce CLI Plugin Developer Guide](https://developer.salesforce.com/docs/platform/salesforce-cli-plugin/guide/conceptual-overview.html) for authoring your own.
