---
name: vercel-nextjs
description: "Deploys and operates Next.js on Vercel: project setup, serverless functions, edge middleware, ISR, image optimization, cron jobs, analytics and monitoring, and deployment workflow. Use when deploying Next.js to Vercel or configuring edge middleware, ISR, serverless functions, image optimization, cron jobs, or production monitoring."
---

# Vercel + Next.js Deployment

Production deployment and platform optimization for Next.js on Vercel.

## Contents

- When to Use / When NOT to Use — scope boundaries
- Project Setup — vercel.json and project configuration
- Serverless Functions — API routes and function settings
- Edge Middleware — middleware at the edge
- Incremental Static Regeneration (ISR) — revalidation strategies
- Image Optimization — next/image on Vercel
- Cron Jobs — scheduled tasks
- Analytics & Monitoring — Web Vitals and logs
- Deployment Workflow — preview, production, and CLI usage
- Common Mistakes — pitfalls
- Quick Reference — command cheat sheet

## When to Use

- Deploying a Next.js application to Vercel
- Configuring serverless or edge functions
- Setting up ISR (Incremental Static Regeneration)
- Implementing edge middleware for A/B testing, geolocation, auth
- Optimizing images with `next/image` on Vercel CDN
- Configuring cron jobs or scheduled functions
- Setting up preview deployments and environment variables
- Monitoring Web Vitals and performance

## When NOT to Use

- Deploying to AWS, GCP, or self-hosted (use deployment-expert)
- General Next.js development patterns (use nextjs-app-router-patterns)
- Building UI components (use frontend-pro or react-expert)
- Non-Next.js frameworks on Vercel (refer to Vercel docs directly)

## Project Setup

### vercel.json

```json
{
  "framework": "nextjs",
  "buildCommand": "next build",
  "installCommand": "npm ci",
  "regions": ["iad1", "sfo1"],
  "crons": [
    {
      "path": "/api/cron/cleanup",
      "schedule": "0 2 * * *"
    }
  ],
  "headers": [
    {
      "source": "/api/(.*)",
      "headers": [
        { "key": "Cache-Control", "value": "no-store" }
      ]
    }
  ]
}
```

### Environment Variables

```bash
# Vercel CLI
vercel env add DATABASE_URL production
vercel env add DATABASE_URL preview
vercel env add DATABASE_URL development

# Pull to local .env.local
vercel env pull .env.local
```

| Scope | Description |
|-------|-------------|
| `production` | Only on production deployments |
| `preview` | On PR/branch preview deployments |
| `development` | `vercel dev` local development |

**System variables (auto-available):**
- `VERCEL_URL` — deployment URL (no protocol)
- `VERCEL_ENV` — `production`, `preview`, or `development`
- `VERCEL_GIT_COMMIT_SHA` — commit hash
- `VERCEL_GIT_COMMIT_REF` — branch name

## Serverless Functions

### API Routes (App Router)

```typescript
// app/api/users/route.ts
import { NextRequest, NextResponse } from 'next/server';

export const runtime = 'nodejs';       // or 'edge'
export const maxDuration = 30;         // seconds (Pro: 300, Enterprise: 900)
export const dynamic = 'force-dynamic';

export async function GET(request: NextRequest) {
  const { searchParams } = new URL(request.url);
  const page = parseInt(searchParams.get('page') ?? '1');

  const users = await db.users.findMany({ skip: (page - 1) * 20, take: 20 });
  return NextResponse.json(users, {
    headers: { 'Cache-Control': 's-maxage=60, stale-while-revalidate=300' },
  });
}

export async function POST(request: NextRequest) {
  const body = await request.json();
  const user = await db.users.create({ data: body });
  return NextResponse.json(user, { status: 201 });
}
```

### Edge Runtime

```typescript
// app/api/geo/route.ts
export const runtime = 'edge';

export async function GET(request: NextRequest) {
  const country = request.geo?.country ?? 'US';
  const city = request.geo?.city ?? 'Unknown';
  return NextResponse.json({ country, city });
}
```

| Feature | Node.js Runtime | Edge Runtime |
|---------|----------------|--------------|
| Cold start | ~250ms | ~0ms |
| Max duration | 30s (Hobby) | 30s |
| Node.js APIs | Full | Subset (no fs, net) |
| npm packages | All | Web API compatible only |
| Streaming | Yes | Yes |
| Use when | DB connections, heavy compute | Low latency, geolocation |

### Streaming Responses

```typescript
// app/api/stream/route.ts
export const runtime = 'edge';

export async function GET() {
  const encoder = new TextEncoder();
  const stream = new ReadableStream({
    async start(controller) {
      for (const chunk of ['Hello', ' ', 'World']) {
        controller.enqueue(encoder.encode(chunk));
        await new Promise((r) => setTimeout(r, 100));
      }
      controller.close();
    },
  });
  return new Response(stream, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
```

## Edge Middleware

```typescript
// middleware.ts (project root)
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;

  // Geolocation-based routing
  const country = request.geo?.country ?? 'US';
  if (pathname === '/' && country === 'KR') {
    return NextResponse.rewrite(new URL('/kr', request.url));
  }

  // A/B testing via cookie
  const bucket = request.cookies.get('ab-bucket')?.value;
  if (!bucket && pathname === '/pricing') {
    const variant = Math.random() < 0.5 ? 'control' : 'variant';
    const response = NextResponse.rewrite(
      new URL(`/pricing/${variant}`, request.url)
    );
    response.cookies.set('ab-bucket', variant, { maxAge: 60 * 60 * 24 * 30 });
    return response;
  }

  // Authentication guard
  const token = request.cookies.get('session')?.value;
  if (pathname.startsWith('/dashboard') && !token) {
    return NextResponse.redirect(new URL('/login', request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: ['/', '/pricing/:path*', '/dashboard/:path*'],
};
```

## Incremental Static Regeneration (ISR)

### Time-Based Revalidation

```typescript
// app/products/page.tsx
export const revalidate = 3600; // revalidate every hour

export default async function ProductsPage() {
  const products = await fetch('https://api.example.com/products', {
    next: { revalidate: 3600 },
  }).then((r) => r.json());

  return <ProductList products={products} />;
}
```

### On-Demand Revalidation

```typescript
// app/api/revalidate/route.ts
import { revalidatePath, revalidateTag } from 'next/cache';
import { NextRequest, NextResponse } from 'next/server';

export async function POST(request: NextRequest) {
  const secret = request.headers.get('x-revalidate-secret');
  if (secret !== process.env.REVALIDATION_SECRET) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  const { path, tag } = await request.json();

  if (tag) revalidateTag(tag);
  else if (path) revalidatePath(path);
  else return NextResponse.json({ error: 'path or tag required' }, { status: 400 });

  return NextResponse.json({ revalidated: true, now: Date.now() });
}
```

```typescript
// Usage in data fetching with tags
const products = await fetch('https://api.example.com/products', {
  next: { tags: ['products'] },
});
// Revalidate: POST /api/revalidate { "tag": "products" }
```

## Image Optimization

```typescript
// next.config.js
/** @type {import('next').NextConfig} */
module.exports = {
  images: {
    remotePatterns: [
      { protocol: 'https', hostname: 'cdn.example.com', pathname: '/images/**' },
      { protocol: 'https', hostname: '*.amazonaws.com' },
    ],
    formats: ['image/avif', 'image/webp'],
    minimumCacheTTL: 60 * 60 * 24 * 30, // 30 days
    deviceSizes: [640, 750, 828, 1080, 1200, 1920, 2048],
    imageSizes: [16, 32, 48, 64, 96, 128, 256, 384],
  },
};
```

```tsx
import Image from 'next/image';

// Responsive hero image
<Image
  src="/hero.jpg"
  alt="Hero banner"
  width={1920}
  height={1080}
  priority              // LCP image — preload
  sizes="100vw"
  quality={85}
/>

// Thumbnail with blur placeholder
<Image
  src={product.imageUrl}
  alt={product.name}
  width={300}
  height={300}
  placeholder="blur"
  blurDataURL={product.blurHash}
  sizes="(max-width: 768px) 50vw, 25vw"
/>
```

## Cron Jobs

```typescript
// app/api/cron/cleanup/route.ts
import { NextRequest, NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
  // Verify Vercel cron secret
  const authHeader = request.headers.get('authorization');
  if (authHeader !== `Bearer ${process.env.CRON_SECRET}`) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  const deleted = await db.sessions.deleteMany({
    where: { expiresAt: { lt: new Date() } },
  });

  return NextResponse.json({ deleted: deleted.count });
}
```

```json
// vercel.json
{ "crons": [{ "path": "/api/cron/cleanup", "schedule": "0 2 * * *" }] }
```

## Analytics & Monitoring

### Web Vitals

```tsx
// app/layout.tsx
import { SpeedInsights } from '@vercel/speed-insights/next';
import { Analytics } from '@vercel/analytics/react';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html>
      <body>
        {children}
        <Analytics />
        <SpeedInsights />
      </body>
    </html>
  );
}
```

### Custom Events

```typescript
import { track } from '@vercel/analytics';

function CheckoutButton({ plan }: { plan: string }) {
  return (
    <button onClick={() => track('checkout_started', { plan, value: 29 })}>
      Subscribe to {plan}
    </button>
  );
}
```

## Deployment Workflow

```bash
# Install CLI
npm i -g vercel

# Link project
vercel link

# Deploy preview
vercel                        # creates preview URL

# Deploy production
vercel --prod

# Promote preview to production
vercel promote <deployment-url>

# Rollback to previous
vercel rollback
```

### Preview Deployments

Every git push to a non-production branch creates a preview deployment:
- Unique URL: `project-git-branch-team.vercel.app`
- Uses `preview` environment variables
- Automatic PR comments with preview link
- Protected via Vercel Authentication (optional)

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Using `fs` in edge runtime | Edge has no filesystem — use fetch or KV |
| Missing `CRON_SECRET` check | Always verify `authorization` header in cron routes |
| ISR with user-specific data | ISR caches globally — use client-side fetch for user data |
| `next/image` without `sizes` | Always set `sizes` for responsive images to avoid oversized downloads |
| Hardcoded `VERCEL_URL` in code | Use `process.env.VERCEL_URL` or `headers().get('host')` |
| Long-running API routes on Hobby | Hobby plan = 10s max — upgrade or use background functions |

## Quick Reference

| Feature | Config | Limit (Hobby) | Limit (Pro) |
|---------|--------|---------------|-------------|
| Serverless timeout | `maxDuration` | 10s | 300s |
| Edge timeout | automatic | 30s | 30s |
| ISR revalidation | `revalidate` | ∞ | ∞ |
| Image optimization | `next.config.js` | 1000/month | 5000/month |
| Cron jobs | `vercel.json` | 2 | 40 |
| Bandwidth | automatic | 100GB/month | 1TB/month |
