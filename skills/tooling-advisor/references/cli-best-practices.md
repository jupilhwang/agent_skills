# Salesforce CLI Best Practices

Read this when the user asks how to make their sf CLI workflow more efficient — aliases, saved queries, scripting, or JSON output for automation.

## 1. Use Aliases

Save time with org aliases:

```bash
# Set default org
sf config set target-org my-demo

# Use aliases in commands
sf org open -o my-demo
```

## 2. Save Queries

Store common queries in files:

```bash
# queries/active-opps.soql
SELECT Id, Name, StageName, Amount
FROM Opportunity
WHERE IsClosed = false

# Run saved query
sf data query -f queries/active-opps.soql
```

## 3. Script Repetitive Tasks

Create bash/shell scripts for common operations:

```bash
# deploy-and-test.sh
sf project deploy start -d force-app/
sf apex run test -l RunLocalTests -w 10
```

## 4. Use JSON Output for Scripting

Parse JSON output for automation:

```bash
# Get all account IDs
sf data query -q "SELECT Id FROM Account" -r json | jq -r '.result.records[].Id'
```
