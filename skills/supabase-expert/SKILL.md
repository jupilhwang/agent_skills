---
name: supabase-expert
description: "Builds applications on Supabase: authentication flows, Row Level Security policies, database patterns and migrations, Edge Functions, Realtime subscriptions, Storage, and Next.js App Router integration. Use when designing RLS policies, setting up auth, writing Edge Functions, or integrating Supabase with Next.js. For Next.js auth middleware and protected routes, use nextjs-supabase-auth."
---

# Supabase Expert

Comprehensive Supabase development skill covering authentication, Row Level Security, database patterns, Edge Functions, Realtime, Storage, and Next.js integration.

## Contents

- When to Use / When NOT to Use — scope boundaries
- Authentication — sign-in flows, sessions, and Next.js integration
- Row Level Security (RLS) — policy design and testing
- Database Patterns — schema, migrations, and queries
- Edge Functions — Deno functions and deployment
- Realtime — subscriptions and broadcast
- Storage — buckets and access policies
- Quick Reference — command and API cheat sheet
- Common Mistakes — pitfalls to avoid
- Related Skills — adjacent skills

## When to Use

- Building applications with Supabase as backend
- Setting up authentication (email/password, OAuth, magic links, SSR)
- Designing Row Level Security (RLS) policies
- Writing database migrations, functions, and triggers
- Developing Edge Functions (Deno runtime)
- Implementing Realtime features (channels, presence, broadcast)
- Configuring Storage with access control
- Integrating Supabase with Next.js App Router (server/client)

## When NOT to Use

- Generic PostgreSQL optimization without Supabase context (use `database-expert`)
- Firebase or other BaaS platforms
- Authentication concepts without Supabase (use `backend-pro`)
- Next.js patterns unrelated to Supabase (use `nextjs-app-router-patterns`)

## Authentication

### Client Setup (Next.js App Router)

```typescript
// lib/supabase/server.ts — Server-side client
import { createServerClient } from '@supabase/ssr';
import { cookies } from 'next/headers';

export async function createClient() {
  const cookieStore = await cookies();
  return createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      cookies: {
        getAll() { return cookieStore.getAll(); },
        setAll(cookiesToSet) {
          try {
            cookiesToSet.forEach(({ name, value, options }) =>
              cookieStore.set(name, value, options)
            );
          } catch { /* Called from Server Component — ignore */ }
        },
      },
    }
  );
}

// lib/supabase/client.ts — Browser client
import { createBrowserClient } from '@supabase/ssr';

export function createClient() {
  return createBrowserClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!
  );
}
```

### Auth Middleware

```typescript
// middleware.ts
import { createServerClient } from '@supabase/ssr';
import { NextResponse, type NextRequest } from 'next/server';

export async function middleware(request: NextRequest) {
  let response = NextResponse.next({ request });
  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      cookies: {
        getAll() { return request.cookies.getAll(); },
        setAll(cookiesToSet) {
          cookiesToSet.forEach(({ name, value }) =>
            request.cookies.set(name, value)
          );
          response = NextResponse.next({ request });
          cookiesToSet.forEach(({ name, value, options }) =>
            response.cookies.set(name, value, options)
          );
        },
      },
    }
  );

  // IMPORTANT: Always call getUser() to refresh the session
  const { data: { user } } = await supabase.auth.getUser();

  // Protect routes
  if (!user && request.nextUrl.pathname.startsWith('/dashboard')) {
    return NextResponse.redirect(new URL('/login', request.url));
  }

  return response;
}

export const config = {
  matcher: ['/((?!_next/static|_next/image|favicon.ico|.*\\.(?:svg|png|jpg)$).*)'],
};
```

### Auth Patterns

```typescript
// Sign up with email
const { data, error } = await supabase.auth.signUp({
  email: 'user@example.com',
  password: 'securepassword',
  options: {
    data: { full_name: 'John Doe' }, // Goes to auth.users.raw_user_meta_data
    emailRedirectTo: `${origin}/auth/callback`,
  }
});

// OAuth login
const { data, error } = await supabase.auth.signInWithOAuth({
  provider: 'google',
  options: {
    redirectTo: `${origin}/auth/callback`,
    queryParams: { access_type: 'offline', prompt: 'consent' },
  }
});

// Magic link
const { error } = await supabase.auth.signInWithOtp({
  email: 'user@example.com',
  options: { emailRedirectTo: `${origin}/auth/callback` },
});

// Auth callback route handler: app/auth/callback/route.ts
import { NextResponse } from 'next/server';
import { createClient } from '@/lib/supabase/server';

export async function GET(request: Request) {
  const { searchParams, origin } = new URL(request.url);
  const code = searchParams.get('code');
  const next = searchParams.get('next') ?? '/dashboard';

  if (code) {
    const supabase = await createClient();
    const { error } = await supabase.auth.exchangeCodeForSession(code);
    if (!error) return NextResponse.redirect(`${origin}${next}`);
  }
  return NextResponse.redirect(`${origin}/auth/error`);
}
```

### Auth Anti-Patterns

- **Never use `getSession()` in Server Components** — it reads from cookies which could be tampered. Always use `getUser()` which validates the JWT with Supabase.
- **Never store tokens manually** — `@supabase/ssr` handles cookie-based sessions automatically.
- **Never skip middleware** — Session refresh must happen on every request to prevent stale tokens.

## Row Level Security (RLS)

### Essential RLS Patterns

```sql
-- ALWAYS enable RLS on every table
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;

-- Pattern 1: Users can only read/write their own data
CREATE POLICY "Users manage own profile"
  ON public.profiles FOR ALL
  USING (auth.uid() = user_id)
  WITH CHECK (auth.uid() = user_id);

-- Pattern 2: Public read, authenticated write
CREATE POLICY "Anyone can read posts"
  ON public.posts FOR SELECT
  USING (published = true);

CREATE POLICY "Authors manage own posts"
  ON public.posts FOR ALL
  USING (auth.uid() = author_id)
  WITH CHECK (auth.uid() = author_id);

-- Pattern 3: Team/org-based access
CREATE POLICY "Team members can view team data"
  ON public.team_data FOR SELECT
  USING (
    EXISTS (
      SELECT 1 FROM public.team_members
      WHERE team_members.team_id = team_data.team_id
      AND team_members.user_id = auth.uid()
    )
  );

-- Pattern 4: Role-based access using JWT claims
CREATE POLICY "Admins have full access"
  ON public.settings FOR ALL
  USING (
    (auth.jwt() -> 'app_metadata' ->> 'role') = 'admin'
  );

-- Pattern 5: Row-level insert validation
CREATE POLICY "Users can only insert as themselves"
  ON public.comments FOR INSERT
  WITH CHECK (auth.uid() = user_id);
```

### RLS Common Pitfalls

| Pitfall | Consequence | Fix |
|---------|-------------|-----|
| RLS not enabled on table | Anyone with anon key can read/write all data | `ALTER TABLE ... ENABLE ROW LEVEL SECURITY` |
| Missing `WITH CHECK` | Users can insert rows they can't read | Add `WITH CHECK` clause to INSERT/UPDATE policies |
| `USING (true)` on sensitive table | All authenticated users see all data | Restrict with `auth.uid()` or role checks |
| Expensive subqueries in policies | Slow queries on every request | Use indexes, materialized views, or JWT claims |
| `service_role` key in client code | Bypasses all RLS | Only use `anon` key in frontend |

### Testing RLS Policies

```sql
-- Test as a specific user
SET request.jwt.claims = '{"sub": "user-uuid-here", "role": "authenticated"}';
SET role = 'authenticated';

-- Verify SELECT policy
SELECT * FROM profiles; -- Should only return user's own profile

-- Verify INSERT policy
INSERT INTO profiles (user_id, name) VALUES ('other-user-id', 'Hacker'); -- Should fail

-- Reset
RESET role;
RESET request.jwt.claims;
```

## Database Patterns

### Migrations

```bash
# Create new migration
supabase migration new create_profiles_table

# Apply locally
supabase db reset

# Push to remote
supabase db push
```

```sql
-- supabase/migrations/20240101000000_create_profiles_table.sql
CREATE TABLE public.profiles (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
  full_name TEXT,
  avatar_url TEXT,
  created_at TIMESTAMPTZ DEFAULT now() NOT NULL,
  updated_at TIMESTAMPTZ DEFAULT now() NOT NULL,
  CONSTRAINT unique_user_id UNIQUE (user_id)
);

-- Index for RLS policy lookups
CREATE INDEX idx_profiles_user_id ON public.profiles(user_id);

-- Enable RLS
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;

-- Auto-create profile on signup
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER AS $$
BEGIN
  INSERT INTO public.profiles (user_id, full_name, avatar_url)
  VALUES (
    NEW.id,
    NEW.raw_user_meta_data ->> 'full_name',
    NEW.raw_user_meta_data ->> 'avatar_url'
  );
  RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

CREATE TRIGGER on_auth_user_created
  AFTER INSERT ON auth.users
  FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- Auto-update updated_at
CREATE OR REPLACE FUNCTION public.handle_updated_at()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = now();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER set_updated_at
  BEFORE UPDATE ON public.profiles
  FOR EACH ROW EXECUTE FUNCTION public.handle_updated_at();
```

### Type Generation

```bash
# Generate TypeScript types from your database schema
supabase gen types typescript --project-id YOUR_PROJECT_ID > src/types/database.ts

# Use in code
import { Database } from '@/types/database';
type Profile = Database['public']['Tables']['profiles']['Row'];
type ProfileInsert = Database['public']['Tables']['profiles']['Insert'];
```

## Edge Functions

```typescript
// supabase/functions/hello-world/index.ts
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';
import { corsHeaders } from '../_shared/cors.ts';

Deno.serve(async (req: Request) => {
  // Handle CORS preflight
  if (req.method === 'OPTIONS') {
    return new Response('ok', { headers: corsHeaders });
  }

  try {
    // Create authenticated client from request
    const supabase = createClient(
      Deno.env.get('SUPABASE_URL')!,
      Deno.env.get('SUPABASE_ANON_KEY')!,
      {
        global: {
          headers: { Authorization: req.headers.get('Authorization')! }
        }
      }
    );

    const { data: { user }, error } = await supabase.auth.getUser();
    if (error || !user) {
      return new Response(JSON.stringify({ error: 'Unauthorized' }),
        { status: 401, headers: { ...corsHeaders, 'Content-Type': 'application/json' } }
      );
    }

    // Business logic here
    const { data } = await supabase.from('profiles').select('*').eq('user_id', user.id).single();

    return new Response(JSON.stringify({ profile: data }),
      { headers: { ...corsHeaders, 'Content-Type': 'application/json' } }
    );
  } catch (err) {
    return new Response(JSON.stringify({ error: err.message }),
      { status: 500, headers: { ...corsHeaders, 'Content-Type': 'application/json' } }
    );
  }
});

// supabase/functions/_shared/cors.ts
export const corsHeaders = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
};
```

```bash
# Local development
supabase functions serve hello-world --env-file .env.local

# Deploy
supabase functions deploy hello-world

# Set secrets
supabase secrets set MY_SECRET=value
```

## Realtime

```typescript
// Channel subscription with typed events
const channel = supabase
  .channel('room-1')
  .on('postgres_changes',
    { event: 'INSERT', schema: 'public', table: 'messages', filter: 'room_id=eq.1' },
    (payload) => {
      console.log('New message:', payload.new);
    }
  )
  .subscribe();

// Presence (who's online)
const presenceChannel = supabase.channel('online-users');
presenceChannel
  .on('presence', { event: 'sync' }, () => {
    const state = presenceChannel.presenceState();
    console.log('Online:', Object.keys(state));
  })
  .on('presence', { event: 'join' }, ({ key, newPresences }) => {
    console.log('Joined:', key, newPresences);
  })
  .subscribe(async (status) => {
    if (status === 'SUBSCRIBED') {
      await presenceChannel.track({ user_id: currentUser.id, online_at: new Date().toISOString() });
    }
  });

// Broadcast (ephemeral messages, no persistence)
const broadcastChannel = supabase.channel('cursor-positions');
broadcastChannel
  .on('broadcast', { event: 'cursor' }, ({ payload }) => {
    updateCursorPosition(payload.userId, payload.x, payload.y);
  })
  .subscribe();

// Send broadcast
broadcastChannel.send({
  type: 'broadcast',
  event: 'cursor',
  payload: { userId: currentUser.id, x: mouseX, y: mouseY }
});

// Cleanup
supabase.removeChannel(channel);
```

### Realtime Requirements

- **RLS applies to Realtime** — users only receive changes they're authorized to see
- **Enable Realtime** per table in Supabase Dashboard or via SQL:
  ```sql
  ALTER PUBLICATION supabase_realtime ADD TABLE public.messages;
  ```

## Storage

```typescript
// Upload file
const { data, error } = await supabase.storage
  .from('avatars')
  .upload(`${userId}/profile.png`, file, {
    cacheControl: '3600',
    upsert: true,
    contentType: file.type
  });

// Get public URL
const { data: { publicUrl } } = supabase.storage
  .from('avatars')
  .getPublicUrl('user123/profile.png');

// Get signed URL (private bucket)
const { data: { signedUrl } } = await supabase.storage
  .from('private-docs')
  .createSignedUrl('report.pdf', 3600); // 1 hour expiry

// Image transformations
const { data: { publicUrl } } = supabase.storage
  .from('avatars')
  .getPublicUrl('user123/profile.png', {
    transform: { width: 200, height: 200, resize: 'cover' }
  });
```

### Storage RLS

```sql
-- Storage policies use storage.objects table
CREATE POLICY "Users can upload own avatar"
  ON storage.objects FOR INSERT
  WITH CHECK (
    bucket_id = 'avatars'
    AND (storage.foldername(name))[1] = auth.uid()::text
  );

CREATE POLICY "Avatars are publicly readable"
  ON storage.objects FOR SELECT
  USING (bucket_id = 'avatars');

CREATE POLICY "Users can update own avatar"
  ON storage.objects FOR UPDATE
  USING (
    bucket_id = 'avatars'
    AND (storage.foldername(name))[1] = auth.uid()::text
  );
```

## Quick Reference

| Task | Command / Pattern |
|------|-------------------|
| Start local dev | `supabase start` |
| Create migration | `supabase migration new <name>` |
| Reset local DB | `supabase db reset` |
| Push migrations | `supabase db push` |
| Generate types | `supabase gen types typescript --project-id <id>` |
| Serve functions | `supabase functions serve <name>` |
| Deploy function | `supabase functions deploy <name>` |
| Set secrets | `supabase secrets set KEY=value` |
| Link project | `supabase link --project-ref <ref>` |
| Get user (server) | `await supabase.auth.getUser()` |
| Get user (client) | `await supabase.auth.getUser()` |

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Using `getSession()` to verify auth | Use `getUser()` — it validates the JWT server-side |
| `service_role` key in client code | Only use `anon` key in browser/client code |
| RLS not enabled on new tables | Always `ALTER TABLE ... ENABLE ROW LEVEL SECURITY` |
| Missing auth middleware | Session tokens expire; middleware refreshes them |
| Direct SQL without migration | Always use `supabase migration new` for schema changes |
| No type generation | Run `supabase gen types` after every migration |

## Related Skills

- `nextjs-supabase-auth` — Focused auth integration patterns
- `nextjs-app-router-patterns` — Next.js App Router patterns
- `database-expert` — Advanced PostgreSQL optimization
