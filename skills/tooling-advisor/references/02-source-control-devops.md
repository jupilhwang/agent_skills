# Source Control and DevOps

Read this when the user asks about GitHub, version control for demo metadata, DevOps Center, or Change Sets replacement workflows.

## GitHub

**Use when:**

- Source control for demo metadata
- Pull requests and code reviews across the SE team
- DevOps automation (Actions for sf CLI deploys, validation, code analyzer)
- Branching strategies (`main`, `feature/*`) for multi-SE demo teams

**Do not use when:**

- Working on throwaway prototypes only
- Single-admin orgs with no SDLC

## DevOps Center

**Use when:**

- Tracking metadata changes across sandboxes without writing CLI scripts
- Collaborating with a customer admin who can't drive CLI/Git themselves
- Modern replacement for Change Sets — Salesforce-managed pipeline UI backed by Git
- Need an audit trail of who deployed what, when

**Do not use when:**

- Your demo workflow is fully scratch-org-and-CLI driven
- You need fine-grained branch strategies that DevOps Center's pipeline can't model

**Access**: Setup → DevOps Center (must be installed in the org first).
