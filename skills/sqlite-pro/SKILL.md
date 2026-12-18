---
name: sqlite-pro
description: "Guides SQLite as the primary application database: safe runtime baselines (PRAGMAs), single-writer architecture, and Litestream replication and failover. Use when SQLite is the production datastore and you need safe defaults, write-concurrency design, or backup and failover guidance. Not for client-server database choices."
---

# sqlite-pro

SQLite is a great fit when you preserve its core invariant: **one active database file on local disk with one writer at a time**.

## Contents

- Use this skill when / Do not use this skill when — scope boundaries
- Non-negotiables — mandatory safety settings
- Recommended decision order — sequence for making design choices
- Questions this skill should force — clarifications to ask first
- Recommended architecture — single-writer layout with Litestream
- Required outputs — what the answer must include
- Anti-patterns — mistakes to avoid

Use this skill to decide whether SQLite is still the right database, choose explicit runtime baselines, design a safe write topology, and apply Litestream without overselling it as clustered HA.

## Use this skill when

- SQLite is the system-of-record database for an app or service
- you need guidance on WAL mode, lock contention, or durability trade-offs
- you are deploying SQLite inside Docker, a VM, or a single-node service
- you want Litestream backup, restore, or active-passive failover guidance
- you need a go/no-go decision for staying on SQLite vs moving to PostgreSQL/MySQL

## Do not use this skill when

- multiple writable nodes must exist at the same time
- many concurrent writers are normal, not exceptional
- the active database would live on NFS, SMB, EFS, or another network filesystem
- you need transparent multi-node failover with no promotion or fencing step
- you need distributed transactions across services or databases

## Non-negotiables

1. Put the active database on **local disk or locally attached block storage**.
2. Treat WAL as **read/write concurrency improvement**, not multi-writer scaling.
3. Enable `PRAGMA foreign_keys = ON;` explicitly on every connection.
4. Choose `PRAGMA synchronous` intentionally:
   - `NORMAL` for most WAL deployments
   - `FULL` when losing the latest committed transaction after a host/power failure is unacceptable
5. Keep write transactions short; serialize writes if lock contention becomes visible.
6. Treat Litestream as **single-primary replication and restore**, not clustered HA.

## Recommended decision order

1. Confirm SQLite is still a fit using [architecture-patterns.md](references/architecture-patterns.md).
2. Apply explicit runtime baselines from [runtime-baselines.md](references/runtime-baselines.md).
3. Choose a write topology:
   - embedded/local app
   - single-primary backend service
   - per-tenant database files
4. Choose a durability profile (`NORMAL` vs `FULL`).
5. Add Litestream using [litestream-patterns.md](references/litestream-patterns.md).
6. Define operational checks for locks, WAL growth, backup lag, and restore drills.

## Questions this skill should force

- How many concurrent writers exist at peak?
- Is the active database file definitely on local storage?
- Can the app tolerate the latest committed transaction rolling back after a host or power failure?
- Do you need a read-only replica, backup/restore only, or active-passive failover?
- How much restore and promotion time is acceptable during failover?

## Recommended architecture

| Situation | Recommended shape | Why |
|---|---|---|
| Local or embedded app | App and DB on the same host/process boundary | Closest to SQLite's design center |
| Backend service | One writable primary instance owns the DB file | Preserves the single-writer invariant |
| Multi-tenant workload | One DB file per tenant/workspace | Better isolation and simpler replication |
| Heavy analytics or support reads | Separate read-only restored copy | Keeps long reads away from the primary |

## Required outputs

When this skill is used, produce:

1. a SQLite fit/misfit call
2. explicit PRAGMA recommendations with caveats
3. a write-topology recommendation
4. a Litestream deployment/failover recommendation
5. clear boundaries for when SQLite should be replaced

## Anti-patterns

- saying "WAL supports multiple concurrent writers"
- placing the active database on a network filesystem
- assuming `foreign_keys` is already enabled
- presenting `cache_size`, `mmap_size`, or `journal_size_limit` as universal defaults
- describing Litestream as a clustered HA layer
- recommending follow-mode replicas as writable standbys
