---
name: cloudflare-workers
description: "Guides development on the Cloudflare platform: Workers, KV, D1, R2, Pages, Durable Objects, Queues, and the Wrangler CLI for edge and serverless apps. Use when building or debugging Workers code, configuring bindings in wrangler.toml, choosing a Cloudflare storage option, or deploying with Wrangler."
---

# Cloudflare Workers

Comprehensive Cloudflare platform development covering Workers, KV, D1, R2, Pages, Durable Objects, Queues, and Wrangler CLI workflows.

## Contents

- When to Use / When NOT to Use — scope
- Workers: Request Handling — fetch handlers, routing, responses
- KV / D1 / R2 — key-value, SQLite, and object storage
- Pages: Static Sites + Functions — Pages with functions config
- Durable Objects / Queues — stateful serverless and async processing
- Wrangler CLI — project setup, storage commands, secrets, logs, bindings
- Performance Patterns / Common Mistakes / Quick Reference / Related Skills

## When to Use

- Building serverless applications on Cloudflare Workers
- Using KV, D1, R2, or Durable Objects for data storage
- Deploying static sites or full-stack apps with Cloudflare Pages
- Implementing edge caching, streaming, or WebSocket patterns
- Managing Cloudflare resources with Wrangler CLI
- Building queue-based async processing on the edge
- Optimizing performance with edge computing patterns

## When NOT to Use

- AWS Lambda/API Gateway development (use `aws-expert`)
- Generic serverless concepts unrelated to Cloudflare
- CDN configuration without Workers (use Cloudflare Dashboard docs)
- DNS/domain management only

## Workers: Request Handling

### Basic Worker

```typescript
// src/index.ts
export default {
  async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(request.url);

    switch (url.pathname) {
      case '/':
        return new Response('Hello from the edge!', {
          headers: { 'Content-Type': 'text/plain' },
        });
      case '/api/data':
        return handleApiData(request, env);
      default:
        return new Response('Not Found', { status: 404 });
    }
  },
} satisfies ExportedHandler<Env>;

// Environment bindings type
interface Env {
  MY_KV: KVNamespace;
  MY_DB: D1Database;
  MY_BUCKET: R2Bucket;
  MY_QUEUE: Queue;
  MY_DURABLE_OBJECT: DurableObjectNamespace;
  API_SECRET: string; // Secret binding
}
```

### Router Pattern (Hono)

```typescript
// Recommended: Use Hono for routing
import { Hono } from 'hono';
import { cors } from 'hono/cors';
import { cache } from 'hono/cache';

type Bindings = {
  DB: D1Database;
  KV: KVNamespace;
  BUCKET: R2Bucket;
};

const app = new Hono<{ Bindings: Bindings }>();

app.use('/api/*', cors({
  origin: ['https://example.com'],
  allowMethods: ['GET', 'POST', 'PUT', 'DELETE'],
}));

app.get('/api/items', async (c) => {
  const { results } = await c.env.DB.prepare('SELECT * FROM items LIMIT 50').all();
  return c.json({ items: results });
});

app.post('/api/items', async (c) => {
  const body = await c.req.json();
  const result = await c.env.DB.prepare('INSERT INTO items (name, value) VALUES (?, ?)')
    .bind(body.name, body.value)
    .run();
  return c.json({ id: result.meta.last_row_id }, 201);
});

export default app;
```

## KV: Key-Value Storage

Best for: read-heavy workloads, configuration, cached data, session storage.

```typescript
// Write
await env.MY_KV.put('user:123', JSON.stringify({ name: 'Alice' }), {
  expirationTtl: 3600, // Seconds (1 hour)
  metadata: { version: '1.0' },
});

// Read
const value = await env.MY_KV.get('user:123', 'json');
// Returns null if not found

// Read with metadata
const { value, metadata } = await env.MY_KV.getWithMetadata('user:123', 'json');

// List keys with prefix
const list = await env.MY_KV.list({ prefix: 'user:', limit: 100 });
for (const key of list.keys) {
  console.log(key.name, key.metadata);
}

// Delete
await env.MY_KV.delete('user:123');
```

### KV Cache Pattern

```typescript
async function getWithCache(env: Env, key: string, fetchFn: () => Promise<unknown>) {
  // Try KV cache first
  const cached = await env.MY_KV.get(key, 'json');
  if (cached) return cached;

  // Fetch from origin
  const fresh = await fetchFn();

  // Store in KV with TTL (eventually consistent — propagation delay up to 60s)
  await env.MY_KV.put(key, JSON.stringify(fresh), { expirationTtl: 300 });

  return fresh;
}
```

### KV Limitations

- **Eventually consistent** — writes may take up to 60 seconds to propagate globally
- **Not for high-write** — max ~1 write/second per key
- **Value size** — max 25 MiB per value
- **Key size** — max 512 bytes

## D1: SQLite Database

Best for: relational data, complex queries, transactional operations.

### Migrations

```bash
# Create migration
npx wrangler d1 migrations create my-db create-users-table

# Apply locally
npx wrangler d1 migrations apply my-db --local

# Apply to production
npx wrangler d1 migrations apply my-db --remote
```

```sql
-- migrations/0001_create-users-table.sql
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX idx_users_email ON users(email);

CREATE TABLE IF NOT EXISTS posts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  content TEXT NOT NULL,
  published BOOLEAN DEFAULT false,
  created_at TEXT DEFAULT (datetime('now'))
);

CREATE INDEX idx_posts_user_id ON posts(user_id);
CREATE INDEX idx_posts_published ON posts(published);
```

### Querying D1

```typescript
// Parameterized queries (ALWAYS use bind — never string interpolation)
const user = await env.DB.prepare('SELECT * FROM users WHERE id = ?')
  .bind(userId)
  .first(); // Returns single row or null

const { results } = await env.DB.prepare('SELECT * FROM posts WHERE user_id = ? AND published = ?')
  .bind(userId, true)
  .all(); // Returns { results: Row[], success: boolean, meta: {...} }

// Insert
const result = await env.DB.prepare('INSERT INTO users (email, name) VALUES (?, ?)')
  .bind(email, name)
  .run();
const newUserId = result.meta.last_row_id;

// Batch operations (atomic)
const batchResults = await env.DB.batch([
  env.DB.prepare('INSERT INTO users (email, name) VALUES (?, ?)').bind('a@b.com', 'Alice'),
  env.DB.prepare('INSERT INTO users (email, name) VALUES (?, ?)').bind('c@d.com', 'Bob'),
]);
```

### D1 Limitations

- **SQLite-based** — no stored procedures, limited concurrent writes
- **Row size** — max 1 MB per row
- **Database size** — max 10 GB (Workers Paid plan)
- **Read replicas** — automatic, globally distributed

## R2: Object Storage

Best for: files, images, videos, backups, static assets. S3-compatible API.

```typescript
// Upload
await env.MY_BUCKET.put('uploads/photo.jpg', fileBody, {
  httpMetadata: {
    contentType: 'image/jpeg',
    cacheControl: 'public, max-age=86400',
  },
  customMetadata: { uploadedBy: 'user_123' },
});

// Download
const object = await env.MY_BUCKET.get('uploads/photo.jpg');
if (!object) return new Response('Not Found', { status: 404 });

return new Response(object.body, {
  headers: {
    'Content-Type': object.httpMetadata?.contentType ?? 'application/octet-stream',
    'Cache-Control': object.httpMetadata?.cacheControl ?? '',
    'ETag': object.etag,
  },
});

// List objects
const listed = await env.MY_BUCKET.list({ prefix: 'uploads/', limit: 100 });
for (const object of listed.objects) {
  console.log(object.key, object.size, object.uploaded);
}

// Delete
await env.MY_BUCKET.delete('uploads/photo.jpg');

// Multipart upload (for large files)
const multipart = await env.MY_BUCKET.createMultipartUpload('large-file.zip');
const part1 = await multipart.uploadPart(1, chunk1);
const part2 = await multipart.uploadPart(2, chunk2);
await multipart.complete([part1, part2]);
```

### Presigned URLs

```typescript
// R2 presigned URLs require the S3-compatible API
import { AwsClient } from 'aws4fetch';

const r2 = new AwsClient({
  accessKeyId: env.R2_ACCESS_KEY_ID,
  secretAccessKey: env.R2_SECRET_ACCESS_KEY,
});

// Generate presigned PUT URL for direct uploads
const url = new URL(`https://${env.R2_ACCOUNT_ID}.r2.cloudflarestorage.com/${env.R2_BUCKET_NAME}/${key}`);
url.searchParams.set('X-Amz-Expires', '3600');
const signed = await r2.sign(new Request(url, { method: 'PUT' }), { aws: { signQuery: true } });
return signed.url;
```

## Pages: Static Sites + Functions

### Build Configuration

```toml
# wrangler.toml for Pages Functions
name = "my-site"
pages_build_output_dir = "./dist"

[[d1_databases]]
binding = "DB"
database_name = "my-db"
database_id = "xxx"
```

### Pages Functions (File-based Routing)

```typescript
// functions/api/hello.ts → /api/hello
export const onRequestGet: PagesFunction<Env> = async (context) => {
  return new Response(JSON.stringify({ message: 'Hello!' }), {
    headers: { 'Content-Type': 'application/json' },
  });
};

// functions/api/users/[id].ts → /api/users/:id
export const onRequestGet: PagesFunction<Env> = async (context) => {
  const userId = context.params.id;
  const user = await context.env.DB.prepare('SELECT * FROM users WHERE id = ?')
    .bind(userId)
    .first();
  return new Response(JSON.stringify(user), {
    headers: { 'Content-Type': 'application/json' },
  });
};

// Middleware: functions/_middleware.ts
export const onRequest: PagesFunction = async (context) => {
  // Auth check, logging, etc.
  const response = await context.next();
  response.headers.set('X-Custom-Header', 'value');
  return response;
};
```

## Durable Objects: Stateful Serverless

Best for: WebSockets, collaborative editing, rate limiting, counters, coordination.

```typescript
// Durable Object class
export class ChatRoom implements DurableObject {
  private sessions: WebSocket[] = [];
  private storage: DurableObjectStorage;

  constructor(state: DurableObjectState, env: Env) {
    this.storage = state.storage;
  }

  async fetch(request: Request): Promise<Response> {
    const url = new URL(request.url);

    if (url.pathname === '/websocket') {
      const pair = new WebSocketPair();
      await this.handleSession(pair[1]);
      return new Response(null, { status: 101, webSocket: pair[0] });
    }

    if (url.pathname === '/messages') {
      const messages = await this.storage.list({ prefix: 'msg:' });
      return new Response(JSON.stringify([...messages.values()]));
    }

    return new Response('Not found', { status: 404 });
  }

  private async handleSession(ws: WebSocket) {
    ws.accept();
    this.sessions.push(ws);

    ws.addEventListener('message', async (event) => {
      const data = JSON.parse(event.data as string);
      const msgId = `msg:${Date.now()}`;
      await this.storage.put(msgId, data);

      // Broadcast to all connected clients
      for (const session of this.sessions) {
        if (session.readyState === WebSocket.OPEN) {
          session.send(JSON.stringify(data));
        }
      }
    });

    ws.addEventListener('close', () => {
      this.sessions = this.sessions.filter(s => s !== ws);
    });
  }
}

// Worker: Route to Durable Object
app.get('/room/:id/websocket', async (c) => {
  const roomId = c.req.param('id');
  const id = c.env.CHAT_ROOM.idFromName(roomId);
  const room = c.env.CHAT_ROOM.get(id);
  return room.fetch(c.req.raw);
});
```

## Queues: Async Processing

```typescript
// Producer: Send messages to queue
app.post('/api/process', async (c) => {
  await c.env.MY_QUEUE.send({
    type: 'email',
    to: 'user@example.com',
    subject: 'Welcome!',
  });
  return c.json({ queued: true });
});

// Send batch
await env.MY_QUEUE.sendBatch([
  { body: { type: 'email', to: 'a@b.com' } },
  { body: { type: 'email', to: 'c@d.com' } },
]);

// Consumer: Process queue messages
export default {
  async queue(batch: MessageBatch<QueueMessage>, env: Env): Promise<void> {
    for (const message of batch.messages) {
      try {
        await processMessage(message.body, env);
        message.ack(); // Acknowledge successful processing
      } catch (err) {
        message.retry(); // Retry on failure
      }
    }
  },
};
```

## Wrangler CLI

```bash
# Project setup
npx wrangler init my-worker     # Create new project
npx wrangler dev                # Local development (port 8787)
npx wrangler deploy             # Deploy to production

# D1 commands
npx wrangler d1 create my-db
npx wrangler d1 migrations create my-db migration-name
npx wrangler d1 migrations apply my-db --local
npx wrangler d1 migrations apply my-db --remote
npx wrangler d1 execute my-db --command "SELECT * FROM users" --local

# KV commands
npx wrangler kv namespace create MY_KV
npx wrangler kv key put --namespace-id <id> "key" "value"
npx wrangler kv key get --namespace-id <id> "key"

# R2 commands
npx wrangler r2 bucket create my-bucket
npx wrangler r2 object put my-bucket/file.txt --file ./file.txt

# Secrets
npx wrangler secret put API_KEY  # Prompts for value
npx wrangler secret list

# Tail logs (production)
npx wrangler tail
```

### wrangler.toml Configuration

```toml
name = "my-worker"
main = "src/index.ts"
compatibility_date = "2024-01-01"

# KV Namespace
[[kv_namespaces]]
binding = "MY_KV"
id = "abc123"

# D1 Database
[[d1_databases]]
binding = "DB"
database_name = "my-db"
database_id = "def456"

# R2 Bucket
[[r2_buckets]]
binding = "BUCKET"
bucket_name = "my-bucket"

# Queue Producer
[[queues.producers]]
binding = "MY_QUEUE"
queue = "my-queue"

# Queue Consumer
[[queues.consumers]]
queue = "my-queue"
max_batch_size = 10
max_retries = 3

# Durable Objects
[durable_objects]
bindings = [
  { name = "CHAT_ROOM", class_name = "ChatRoom" }
]

[[migrations]]
tag = "v1"
new_classes = ["ChatRoom"]

# Environment variables
[vars]
ENVIRONMENT = "production"

# Routes
routes = [
  { pattern = "api.example.com/*", zone_name = "example.com" }
]
```

## Performance Patterns

### Edge Caching with Cache API

```typescript
async function handleRequest(request: Request, env: Env): Promise<Response> {
  const cache = caches.default;
  const cacheKey = new Request(request.url, request);

  // Check cache
  let response = await cache.match(cacheKey);
  if (response) return response;

  // Fetch fresh data
  const data = await fetchData(env);
  response = new Response(JSON.stringify(data), {
    headers: {
      'Content-Type': 'application/json',
      'Cache-Control': 'public, max-age=60',
    },
  });

  // Store in cache (non-blocking)
  ctx.waitUntil(cache.put(cacheKey, response.clone()));

  return response;
}
```

### Streaming Responses

```typescript
app.get('/api/stream', async (c) => {
  const { readable, writable } = new TransformStream();
  const writer = writable.getWriter();
  const encoder = new TextEncoder();

  // Start streaming in background
  c.executionCtx.waitUntil((async () => {
    for (const chunk of generateChunks()) {
      await writer.write(encoder.encode(`data: ${JSON.stringify(chunk)}\n\n`));
    }
    await writer.close();
  })());

  return new Response(readable, {
    headers: {
      'Content-Type': 'text/event-stream',
      'Cache-Control': 'no-cache',
      'Connection': 'keep-alive',
    },
  });
});
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| String interpolation in D1 queries | Always use `.bind()` parameterized queries |
| Blocking on `ctx.waitUntil` | `waitUntil` is fire-and-forget — don't `await` it if response shouldn't wait |
| KV for high-write workloads | Use D1 or Durable Objects for write-heavy data |
| Large Durable Object state | Keep state small; use R2 for large objects |
| Missing `compatibility_date` | Always set to latest stable date in `wrangler.toml` |
| Not handling R2 `null` returns | `get()` returns `null` when object doesn't exist |
| Forgetting `--local` in dev | D1/KV commands default to remote without `--local` |

## Quick Reference

| Service | Best For | Limit |
|---------|----------|-------|
| **Workers** | Request handling, routing, API | 128 MB memory, 30s CPU (paid) |
| **KV** | Read-heavy config, cache | 25 MiB value, eventually consistent |
| **D1** | Relational data, queries | 10 GB database, SQLite |
| **R2** | Files, images, backups | S3-compatible, no egress fees |
| **Pages** | Static sites + Functions | Git-integrated deployment |
| **Durable Objects** | Stateful, WebSockets | Single-threaded per instance |
| **Queues** | Async processing | Guaranteed delivery |

## Related Skills

- `aws-expert` — AWS Lambda/serverless alternative
- `database-expert` — Advanced SQL/database patterns
- `web-performance-optimization` — General web performance
- `docker-expert` — Container-based deployment alternative
