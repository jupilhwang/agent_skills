# Troubleshooting

Read this when the user hits a tooling problem — sf CLI not found, org auth fails, slow imports, NextGen Data Tool access issues, data relationship errors during import, or deploy failures.

## CLI Not Found

```bash
# Install/update
npm install -g @salesforce/cli

# Verify installation
sf --version
```

## Org Authentication Issues

```bash
# Re-authenticate
sf org login web -a my-demo

# Or use auth URL
sf org login sfdx-url -f auth-url.txt -a my-demo
```

## Slow Data Import

```bash
# For CLI: Break into smaller batches
# Process 100 records at a time

# For demos: Use NextGen Data Tool (RECOMMENDED)
# - Optimised for demo data volumes (handles huge datasets)
# - Automatic batch sizing
# - Better relationship handling
# - No performance issues with large datasets
```

## NextGen Data Tool Access Issues

**Problem**: Can't access NextGen Data Tool

**Solution**:

1. Ensure you're on VPN (internal tool)
2. Check with demo team for access credentials
3. Alternative: Use Salesforce CLI for smaller datasets
4. Alternative: Use Data Loader for large datasets

## Data Relationship Errors

**Problem**: Parent records not found during import

**Solution**:

- **NextGen Data Tool (RECOMMENDED)**: Use automatic relationship mapping (handles order automatically, works with huge datasets)
- **CLI**: Import parents first, then children with tree structure (for small datasets)

## Deploy Failures

```bash
# Check deployment status
sf project deploy report

# Validate before deploying
sf project deploy start -d force-app/ --dry-run

# Check code coverage
sf apex get test -i <test-run-id>
```
