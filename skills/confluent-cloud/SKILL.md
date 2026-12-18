---
name: confluent-cloud
description: "Manages Confluent Cloud resources through the confluent CLI: Kafka clusters, topics, connectors, Schema Registry, Flink, IAM/RBAC, environments, API keys, and billing. Use when creating, inspecting, or troubleshooting Confluent Cloud infrastructure from the command line."
category: devops
color: purple
displayName: Confluent Cloud Expert
---

# Confluent Cloud Skill

## Contents

- When to Use — triggering tasks
- Prerequisites & Auto-Install — CLI installation check
- Authentication & Context — login, contexts, environments
- Quick Reference — commands by resource type
- Common Patterns — scripting-friendly output and checks
- Safety Rules / Troubleshooting / Handoff Rules / See Also
- Supporting files: `references/cli-commands.md` (full command list)

## When to Use

Use this skill when:
- Managing Kafka clusters, topics, or connectors in Confluent Cloud
- Working with Schema Registry, Flink, or IAM/RBAC in Confluent Cloud
- Creating, updating, or deleting environments and API keys
- Monitoring billing and costs in Confluent Cloud
- Automating Confluent Cloud operations via CLI

Don't use this skill when:
- Working with self-managed Confluent Platform (use docker-expert or manual CLI)
- Need GUI-based management (use Confluent Cloud Console)
- Complex stream processing that requires application code (use appropriate language skill)

## Prerequisites & Auto-Install

This skill requires the Confluent CLI v4. The CLI is automatically detected and installed if missing.

### Detection

```bash
# Check if confluent CLI is installed
command -v confluent && confluent version
```

### Auto-Install

**macOS:**
```bash
brew install --cask confluent-cli
```

**Linux:**
```bash
curl -sL --http1.1 https://cnfl.io/cli | sh -s -- latest
```

**Verify installation:**
```bash
confluent version
# Expected: confluent version v4.x.x
```

## Authentication & Context

### Login

```bash
# Interactive login (opens browser)
confluent login

# Login with email (will prompt for password)
confluent login --email your@email.com
```

### Context Management

```bash
# List contexts
confluent context list

# Create/use context
confluent context create my-context
confluent context use my-context
```

### Environment Management

```bash
# List environments
confluent environment list

# Use specific environment
confluent environment use env-xxxxx

# Create environment
confluent environment create my-environment

# Describe current environment
confluent environment describe
```

## Quick Reference

### Environment

| Operation | Command |
|-----------|---------|
| List | `confluent environment list` |
| Create | `confluent environment create <name>` |
| Use | `confluent environment use <id>` |
| Describe | `confluent environment describe` |
| Update | `confluent environment update <id> --name <new-name>` |
| Delete | `confluent environment delete <id>` |

### Kafka Cluster

| Operation | Command |
|-----------|---------|
| List | `confluent kafka cluster list` |
| Create basic | `confluent kafka cluster create my-cluster --cloud aws --region us-west-2 --type basic` |
| Create standard | `confluent kafka cluster create my-cluster --cloud aws --region us-west-2 --type standard` |
| Describe | `confluent kafka cluster describe <cluster-id>` |
| Update | `confluent kafka cluster update <cluster-id> --name <new-name>` |
| Delete | `confluent kafka cluster delete <cluster-id>` |
| Use cluster | `confluent kafka cluster use <cluster-id>` |

### Topic

| Operation | Command |
|-----------|---------|
| List | `confluent kafka topic list` |
| Create | `confluent kafka topic create <topic-name> --partitions 3` |
| Describe | `confluent kafka topic describe <topic-name>` |
| Update | `confluent kafka topic update <topic-name> --partitions 6` |
| Delete | `confluent kafka topic delete <topic-name>` |
| Produce | `confluent kafka topic produce <topic-name>` |
| Consume | `confluent kafka topic consume <topic-name>` --from-beginning |

### Connector

| Operation | Command |
|-----------|---------|
| List connectors | `confluent connect cluster list` |
| Create | `confluent connect cluster create --config-file <config.json>` |
| Describe | `confluent connect cluster describe <connector-id>` |
| Pause | `confluent connect cluster pause <connector-id>` |
| Resume | `confluent connect cluster resume <connector-id>` |
| Update | `confluent connect cluster update <connector-id> --config-file <config.json>` |
| Delete | `confluent connect cluster delete <connector-id>` |

### Schema Registry

| Operation | Command |
|-----------|---------|
| List subjects | `confluent schema-registry subject list` |
| Register schema | `confluent schema-registry subject register <subject> --schema <schema-file>` |
| Get schema | `confluent schema-registry schema get --subject <subject> --version latest` |
| Delete subject | `confluent schema-registry subject delete <subject>` |
| Config | `confluent schema-registry config describe` |

### Flink

| Operation | Command |
|-----------|---------|
| List compute pools | `confluent flink compute-pool list` |
| Create compute pool | `confluent flink compute-pool create <name> --cloud aws --region us-west-2` |
| List statements | `confluent flink statement list` |
| Create statement | `confluent flink statement create --sql "<sql>" --compute-pool <pool-id>` |
| Describe statement | `confluent flink statement describe <statement-id>` |
| Delete statement | `confluent flink statement delete <statement-id>` |

### IAM/RBAC

| Operation | Command |
|-----------|---------|
| List service accounts | `confluent iam service-account list` |
| Create service account | `confluent iam service-account create <name> --description "<desc>"` |
| Delete service account | `confluent iam service-account delete <sa-id>` |
| List role bindings | `confluent iam rbac role-binding list` |
| Create role binding | `confluent iam rbac role-binding create --principal User:user@example.com --role Developer --environment <env-id>` |
| Delete role binding | `confluent iam rbac role-binding delete --principal User:user@example.com --role Developer --environment <env-id>` |

### API Key

| Operation | Command |
|-----------|---------|
| List API keys | `confluent api-key list` |
| Create | `confluent api-key create --resource <resource-id>` |
| Store | `confluent api-key store <key> <secret> --resource <resource-id>` |
| Describe | `confluent api-key describe <api-key>` |
| Update | `confluent api-key update <api-key> --description <desc>` |
| Delete | `confluent api-key delete <api-key>` |
| Use (set context) | `confluent api-key use <api-key>` |

### Billing

| Operation | Command |
|-----------|---------|
| List costs | `confluent billing cost list --start-date 2024-01-01 --end-date 2024-01-31` |
| List promo codes | `confluent billing promo list` |
| Apply promo | `confluent billing promo apply <code>` |
| Show payment method | `confluent billing payment show` |

## Common Patterns

### Output Formats

```bash
# JSON output (recommended for scripting)
confluent kafka topic list --output json

# Table output (default)
confluent kafka topic list --output table

# YAML output
confluent kafka topic list --output yaml
```

### Piping & Filtering

```bash
# Get cluster ID by name
confluent kafka cluster list --output json | jq '.[] | select(.name == "my-cluster") | .id'

# Get topic count
confluent kafka topic list --output json | jq 'length'

# Export all topic configs
confluent kafka topic list --output json | jq -r '.[].topic_name' | xargs -I {} confluent kafka topic describe {} --output json
```

### Error Handling

```bash
# Check exit code
confluent kafka cluster describe $CLUSTER_ID || echo "Failed to describe cluster"

# Use --verbose for debugging
confluent kafka topic create test --verbose

# Dry-run where supported
# Some commands support --dry-run flag
```

### Idempotency

```bash
# Check if exists before create
confluent kafka topic describe my-topic >/dev/null 2>&1 && echo "exists" || confluent kafka topic create my-topic
```

## Safety Rules

### Delete Operations

- Always require confirmation or use `--force` with caution
- List before delete to verify target
- For topics: consider retention policy and data loss
- For environments: ensure no active clusters

### Production Protection

- Prefer `--dry-run` when available
- Test in non-production environment first
- Use `--output json` for scripting to catch errors
- Review affected resources before applying changes

### Rate Limits

- Confluent Cloud has API rate limits
- Use exponential backoff for retries
- Batch operations when possible

## Troubleshooting

### Authentication Issues

```bash
# Re-authenticate
confluent logout
confluent login

# Check current user
confluent whoami

# Verify environment
confluent environment describe
```

### Cluster Connection Issues

```bash
# Verify cluster is running
confluent kafka cluster describe <cluster-id>

# Check cluster status
confluent kafka cluster list --output json | jq '.[] | select(.id == "<cluster-id>") | .status'

# Verify API key is attached
confluent api-key list --resource <cluster-id>
```

### Permission Issues

```bash
# Check your role bindings
confluent iam rbac role-binding list --environment <env-id>

# List available roles
confluent iam rbac role list
```

### CLI Version Issues

```bash
# Update CLI
confluent update

# Or reinstall
brew update && brew upgrade confluent-cli
```

## Handoff Rules

When handing off to other skills:

- **kafka operations**: Pass cluster ID and topic names
- **schema management**: Pass schema file paths and subject names
- **connector config**: Pass connector type and configuration JSON
- **billing queries**: Pass date ranges and resource filters

## See Also

- [Confluent CLI Documentation](https://docs.confluent.io/confluent-cli/current/command-reference/overview.html)
- [Confluent Cloud Documentation](https://docs.confluent.io/cloud/current/)
- Detailed command reference: `references/cli-commands.md`
