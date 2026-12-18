# Confluent CLI Commands Reference

This document provides detailed command reference for all Confluent Cloud CLI operations.

## Table of Contents

1. [Environment](#environment)
2. [Kafka Cluster](#kafka-cluster)
3. [Topic](#topic)
4. [Connector](#connector)
5. [Schema Registry](#schema-registry)
6. [Flink](#flink)
7. [IAM/RBAC](#iamrbac)
8. [API Key](#api-key)
9. [Billing](#billing)

---

## Environment

Manage Confluent Cloud environments.

### List Environments

```bash
confluent environment list
# Output: table or json with id, name, created_at, state
```

### Create Environment

```bash
confluent environment create <name>
# Example: confluent environment create production

# With output format
confluent environment create staging --output json
```

### Use Environment

```bash
confluent environment use <environment-id>
# Example: confluent environment use env-12345678
```

### Describe Environment

```confluent environment describe
# Shows: id, name, display_name, created_at, state, api_version, kind
```

### Update Environment

```bash
confluent environment update <environment-id> --name <new-name>
# Example: confluent environment update env-12345678 --name new-staging
```

### Delete Environment

```bash
confluent environment delete <environment-id>
# Prompts for confirmation

# Force delete (skip confirmation in scripts)
confluent environment delete <environment-id> --force

# Note: Cannot delete environment with active clusters
```

---

## Kafka Cluster

Manage Kafka clusters in Confluent Cloud.

### List Clusters

```bash
confluent kafka cluster list
# Output: id, name, status, type, cloud, region

# Filter by cloud
confluent kafka cluster list --cloud aws

# Filter by region
confluent kafka cluster list --region us-west-2
```

### Create Cluster

```bash
# Basic cluster
confluent kafka cluster create <name> \
  --cloud aws \
  --region us-west-2 \
  --type basic

# Standard cluster (HA)
confluent kafka cluster create <name> \
  --cloud aws \
  --region us-west-2 \
  --type standard \
  --availability single-zone \
  --cku 2

# Dedicated cluster
confluent kafka cluster create <name> \
  --cloud aws \
  --region us-east-1 \
  --type dedicated \
  --availability multi-zone

# Flags:
#   --cloud          Cloud provider: aws, azure, gcp
#   --region         Region code (e.g., us-west-2, eastus)
#   --type           basic, standard, dedicated
#   --availability   single-zone, multi-zone (standard/dedicated)
#   --cku            Number of Confluent Kafka Units (dedicated)
#   --output         json, table, yaml
```

### Describe Cluster

```bash
confluent kafka cluster describe <cluster-id>
# Shows: id, name, status, type, cloud, region, created_at, cku, egress, ingress, storage
```

### Update Cluster

```bash
# Rename cluster
confluent kafka cluster update <cluster-id> --name <new-name>

# Update cluster type (may require migration)
confluent kafka cluster update <cluster-id> --type standard --cku 4
```

### Delete Cluster

```bash
confluent kafka cluster delete <cluster-id>
# Prompts for confirmation

# Force delete
confluent kafka cluster delete <cluster-id> --force

# Must delete all topics first
```

### Use Cluster (Set Context)

```bash
confluent kafka cluster use <cluster-id>
# Sets current cluster for subsequent commands
```

### Cluster Authentication

```bash
# Get bootstrap servers
confluent kafka cluster describe <cluster-id> --output json | jq -r '.endpoint'

# Get SASL credentials
confluent kafka cluster describe <cluster-id> --output json | jq -r '.api_versions.sasl'
```

---

## Topic

Manage Kafka topics.

### List Topics

```bash
confluent kafka topic list
# Output: name, partition_count, replication_factor, retention_ms, cleaning_policy

# For specific cluster (if not using context)
confluent kafka topic list --cluster <cluster-id>
```

### Create Topic

```bash
confluent kafka topic create <topic-name>
# Creates with defaults: 1 partition, 3 replicas (standard), delete cleanup

# Custom configuration
confluent kafka topic create my-topic \
  --partitions 6 \
  --retention-ms 604800000 \
  --cleanup-policy compact \
  --compression-type gzip

# Flags:
#   --partitions        Number of partitions (default: 1)
#   --retention-ms      Retention time in ms (default: 604800000 = 7 days)
#   --cleanup-policy   delete, compact
#   --compression-type none, gzip, snappy, lz4, zstd
#   --output           json, table, yaml
```

### Describe Topic

```bash
confluent kafka topic describe <topic-name>
# Shows: name, partition_count, replication_factor, configs

# Detailed configs
confluent kafka topic describe <topic-name> --output json | jq '.configs'
```

### Update Topic

```bash
# Update partitions
confluent kafka topic update <topic-name> --partitions 12

# Update retention
confluent kafka topic update <topic-name> --retention-ms 2592000000

# Note: Can only increase partitions
```

### Delete Topic

```bash
confluent kafka topic delete <topic-name>
# Prompts for confirmation

# Force delete
confluent kafka topic delete <topic-name> --force

# Warning: Data loss is irreversible
```

### Produce to Topic

```bash
# Interactive producer (type messages in terminal)
confluent kafka topic produce <topic-name>

# Produce from file
confluent kafka topic produce <topic-name> --from-file /path/to/messages.json

# With key
confluent kafka topic produce <topic-name> --key-format json

# Flags:
#   --from-file      Read messages from file
#   --key-format     json, avro, string
#   --value-format   json, avro, string (default: string)
#   --parse-headers  Parse headers from input
```

### Consume from Topic

```bash
# From beginning
confluent kafka topic consume <topic-name> --from-beginning

# From latest
confluent kafka topic consume <topic-name>

# With group
confluent kafka topic consume <topic-name> --group my-group

# Limit messages
confluent kafka topic consume <topic-name> --from-beginning --max-messages 100

# Flags:
#   --from-beginning  Start from earliest offset
#   --group           Consumer group ID
#   --max-messages    Stop after N messages
#   --offset          Start from specific offset
#   --partition       Consume from specific partition
#   --key-format      Parse key format
#   --value-format    Parse value format
```

---

## Connector

Manage Kafka Connect connectors.

### List Connect Clusters

```bash
confluent connect cluster list
# Shows: id, name, status, type, endpoint
```

### List Connectors

```bash
confluent connect cluster list --cluster <connect-cluster-id>
# Or if connected to Kafka cluster
confluent connect cluster list
```

### Create Connector

```bash
# From config file
confluent connect cluster create --config-file connector-config.json

# Example config (Debezium MySQL):
# {
#   "name": "mysql-source",
#   "config": {
#     "connector.class": "io.debezium.connector.mysql.MySqlConnector",
#     "database.hostname": "mysql-host",
#     "database.port": "3306",
#     "database.user": "debezium",
#     "database.password": "password",
#     "database.server.id": "1",
#     "database.server.name": "mysql-server",
#     "database.include.list": "mydb",
#     "topic.prefix": "mysql",
#     "schema.history.internal.kafka.bootstrap.servers": "broker:9092"
#   }
# }
```

### Describe Connector

```bash
confluent connect cluster describe <connector-id>
# Shows: name, type, state, tasks, config
```

### Pause Connector

```bash
confluent connect cluster pause <connector-id>
# Pauses connector, stops processing
```

### Resume Connector

```bash
confluent connect cluster resume <connector-id>
# Resumes paused connector
```

### Update Connector

```bash
confluent connect cluster update <connector-id> --config-file new-config.json
```

### Delete Connector

```confluent connect cluster delete <connector-id>
# Prompts for confirmation

# Force delete
confluent connect cluster delete <connector-id> --force
```

---

## Schema Registry

Manage Schema Registry schemas and subjects.

### Get Subject Mode

```bash
confluent schema-registry subject describe <subject-name>
```

### List Subjects

```bash
confluent schema-registry subject list
# Shows: subject, schema_type, version, id, latest_version

# For specific subject
confluent schema-registry subject list | grep <subject-name>
```

### Register Schema

```bash
# Register new schema version
confluent schema-registry subject register <subject> \
  --schema /path/to/schema.avsc \
  --schema-type avro

# Flags:
#   --schema          Path to schema file
#   --schema-type     avro, json, protobuf (default: avro)
#   --references      Schema references (for dependent schemas)
#   --compatibility   BACKWARD, BACKWARD_TRANSITIVE, FORWARD, FORWARD_TRANSITIVE, FULL, FULL_TRANSITIVE, NONE
```

### Get Schema

```bash
# Get latest version
confluent schema-registry schema get --subject <subject> --version latest

# Get specific version
confluent schema-registry schema get --subject <subject> --version 1

# By schema ID
confluent schema-registry schema get --id <schema-id>

# Output format
confluent schema-registry schema get --subject <subject> --version latest --output json
```

### Delete Schema

```bash
# Delete specific version
confluent schema-registry subject delete <subject> --version 1

# Delete entire subject
confluent schema-registry subject delete <subject> --version all

# Force delete
confluent schema-registry subject delete <subject> --version all --force
```

### Schema Registry Config

```bash
# Get config
confluent schema-registry config describe

# Get config for subject
confluent schema-registry config describe --subject <subject>

# Update config
confluent schema-registry config update --compatibility BACKWARD

# Update subject config
confluent schema-registry config update --subject <subject> --compatibility FULL
```

---

## Flink

Manage Flink compute pools and SQL statements.

### Compute Pools

```bash
# List compute pools
confluent flink compute-pool list
# Shows: id, name, cloud, region, status, cfu

# Create compute pool
confluent flink compute-pool create <name> \
  --cloud aws \
  --region us-west-2

# Describe compute pool
confluent flink compute-pool describe <pool-id>

# Delete compute pool
confluent flink compute-pool delete <pool-id>
```

### Statements

```bash
# List statements
confluent flink statement list
# Shows: name, statement, compute_pool, status, created_at

# Create statement
confluent flink statement create \
  --sql "SELECT * FROM kafka_topic EMIT CHANGES;" \
  --compute-pool <pool-id> \
  --name my-statement

# Describe statement
confluent flink statement describe <statement-id>

# Show statement results
confluent flink statement results <statement-id>

# Delete statement
confluent flink statement delete <statement-id>
```

### Flink Applications

```bash
# List applications
confluent flink application list

# Describe application
confluent flink application describe <app-id>
```

---

## IAM/RBAC

Manage Identity and Access Management.

### Service Accounts

```bash
# List service accounts
confluent iam service-account list
# Shows: id, name, description, created_at

# Create service account
confluent iam service-account create <name> --description "<description>"
# Example: confluent iam service-account create app-producer --description "Producer application"

# Describe service account
confluent iam service-account describe <sa-id>

# Update service account
confluent iam service-account update <sa-id> --description "<new-description>"

# Delete service account
confluent iam service-account delete <sa-id>
# Warning: Must delete associated role bindings first
```

### Users

```bash
# List users
confluent iam user list
# Shows: id, email, full_name, status

# Describe user
confluent iam user describe <user-id>
```

### RBAC Role Bindings

```bash
# List role bindings
confluent iam rbac role-binding list
# Shows: principal, role, resource, environment, cluster

# List for specific user
confluent iam rbac role-binding list --principal User:user@example.com

# Create role binding
confluent iam rbac role-binding create \
  --principal User:user@example.com \
  --role Developer \
  --environment <env-id>

# Create for cluster
confluent iam rbac role-binding create \
  --principal User:user@example.com \
  --role DeveloperWrite \
  --environment <env-id> \
  --cluster <cluster-id>

# Create for topic
confluent iam rbac role-binding create \
  --principal ServiceAccount:<sa-id> \
  --role ResourceOwner \
  --environment <env-id> \
  --cluster <cluster-id> \
  --topic <topic-name>

# Delete role binding
confluent iam rbac role-binding delete \
  --principal User:user@example.com \
  --role Developer \
  --environment <env-id>
```

### Available Roles

```bash
# List all roles
confluent iam rbac role list
# Shows: name, description, crn_pattern

# Role descriptions:
#   CloudClusterAdmin        Full cluster management
#   CloudClusterAdminRead   Read-only cluster management
#   DeveloperAdmin          Full topic/connector management
#   DeveloperWrite          Read/write topics, create connectors
#   DeveloperRead           Read-only access
#   Operator                Cluster operator
#   ResourceOwner           Own specific resources
```

---

## API Key

Manage API keys for Confluent Cloud.

### List API Keys

```bash
confluent api-key list
# Shows: key, secret, owner, resource, description, created

# For specific resource
confluent api-key list --resource <resource-id>
```

### Create API Key

```bash
# Interactive (will output secret once)
confluent api-key create --resource <resource-id>

# With description
confluent api-key create --resource <resource-id> --description "My API key"

# For service account
confluent api-key create --resource <resource-id> --service-account <sa-id>
```

### Store API Key

```bash
confluent api-key store <key> <secret> --resource <resource-id>
# Stores key/secret pair locally for CLI use
```

### Use API Key

```bash
confluent api-key use <api-key>
# Sets current context to use this API key
```

### Describe API Key

```bash
confluent api-key describe <api-key>
# Shows: key, owner, resource, description, created
```

### Update API Key

```bash
confluent api-key update <api-key> --description "Updated description"
```

### Delete API Key

```bash
confluent api-key delete <api-key>
# Warning: This revokes the key permanently

# Force delete
confluent api-key delete <api-key> --force
```

---

## Billing

Manage billing and costs.

### List Costs

```bash
# By date range
confluent billing cost list --start-date 2024-01-01 --end-date 2024-01-31

# By environment
confluent billing cost list --start-date 2024-01-01 --end-date 2024-01-31 --environment <env-id>

# By cluster
confluent billing cost list --start-date 2024-01-01 --end-date 2024-01-31 --cluster <cluster-id>

# Output formats
confluent billing cost list --start-date 2024-01-01 --end-date 2024-01-31 --output json

# Cost breakdown
confluent billing cost list --start-date 2024-01-01 --end-date 2024-01-31 --breakdown environment
```

### Promo Codes

```bash
# List available promos
confluent billing promo list

# Apply promo code
confluent billing promo apply <promo-code>
```

### Payment Method

```bash
# Show payment method
confluent billing payment show
```

### Price List

```bash
# List prices
confluent billing price list
# Shows: product, metric, price, region

# By product
confluent billing price list --product Kafka
```

---

## Additional Commands

### Context

```bash
# List contexts
confluent context list

# Create context
confluent context create <context-name>

# Use context
confluent context use <context-name>

# Delete context
confluent context delete <context-name>
```

### Login/Logout

```bash
# Login
confluent login

# Login with email
confluent login --email your@email.com

# Logout
confluent logout

# Who am I
confluent whoami
```

### Help

```bash
# General help
confluent help

# Command-specific help
confluent kafka topic --help
confluent kafka topic create --help
```

---

## Common Flags

| Flag | Description |
|------|-------------|
| `--output` | Output format: json, table, yaml |
| `--force` | Skip confirmation prompts |
| `--verbose` | Enable verbose output |
| `--environment` | Target environment ID |
| `--cluster` | Target Kafka cluster ID |

## Environment Variables

| Variable | Description |
|----------|-------------|
| `CONFLUENT_CLOUD_EMAIL` | Email for login |
| `CONFLUENT_CLOUD_PASSWORD` | Password for login |
| `CONFLUENT_CLI_NO_PROMPT` | Disable interactive prompts |
