# Common Workflows

Read this when the user asks for an end-to-end script or ordered command sequence — setting up a scratch org, backing up demo data, cloning a demo to another org, or quick reset. For a real demo org signup, use `get-demo-org` so QX is tried before STORM.

## Workflow 1: Set Up Scratch Org

```bash
# 1. Create scratch org
sf org create scratch -f config/project-scratch-def.json -a my-demo -d 30

# 2. Deploy metadata
sf project deploy start -d force-app/

# 3. Assign permission sets
sf org assign permset -n Demo_User

# 4. Import demo data
sf data import tree -p data/demo-data-plan.json

# 5. Open org
sf org open
```

## Workflow 2: Backup Demo Data

```bash
# Export accounts and related contacts
sf data export tree -q "SELECT Id, Name, (SELECT Id, FirstName, LastName FROM Contacts) FROM Account WHERE Name LIKE 'Demo%'" -o -p data/backup/

# Note the plan file created
# Store in version control
```

## Workflow 3: Clone Demo to New Org

```bash
# 1. Create new scratch org
sf org create scratch -f config/project-scratch-def.json -a cloned-demo

# 2. Deploy metadata
sf project deploy start -d force-app/ -o cloned-demo

# 3. Import data
sf data import tree -p data/demo-data-plan.json -o cloned-demo
```

## Workflow 4: Quick Data Reset

```bash
# Create reset script
cat > scripts/reset-demo.sh << 'EOF'
#!/bin/bash
echo "Resetting demo data..."

# Reset opportunities
sf data query -q "SELECT Id FROM Opportunity" -r csv | tail -n +2 | while read id; do
  sf data update record -s Opportunity -i "$id" -v "StageName='Prospecting'"
done

echo "Demo reset complete!"
EOF

chmod +x scripts/reset-demo.sh
./scripts/reset-demo.sh
```
