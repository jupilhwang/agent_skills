---
name: stripe-integration
description: "Implements Stripe payment flows: Checkout Sessions, Payment Intents, subscriptions, webhooks, Customer Portal, and Connect marketplace payments. Use when integrating or debugging Stripe-specific code. Not for generic payment concepts."
---

# Stripe Integration

Stripe-specific implementation patterns for Checkout, subscriptions, webhooks, Customer Portal, and Connect marketplace payments.

## Contents

- When to Use / When NOT to Use — scope boundaries
- Checkout Sessions — hosted checkout flow
- Payment Intents (Custom Flows) — custom payment UI flow
- Webhook Handling — signature verification and event processing
- Subscription Lifecycle — creating, changing, and canceling subscriptions
- Customer Portal — self-service billing portal
- Products and Prices — catalog setup
- Stripe Connect (Marketplace) — multi-party payments
- Testing — test mode, CLI, and test cards
- Error Handling — Stripe error types and recovery
- Database Schema Pattern — storing Stripe data
- Common Mistakes — pitfalls to avoid
- Environment Variables — required configuration
- Related Skills — adjacent skills

## When to Use

- Implementing Stripe Checkout Sessions (one-time or subscription)
- Building custom payment flows with Payment Intents
- Setting up subscription billing (trials, upgrades, cancellation)
- Handling Stripe webhooks with signature verification
- Configuring Customer Portal for self-service billing
- Implementing Stripe Connect for marketplace payments
- Testing Stripe integration (test mode, test cards, webhook CLI)
- Handling SCA/3D Secure authentication flows

## When NOT to Use

- Generic payment processing concepts (use `payment-integration`)
- PayPal, Square, or other processor integration (use `payment-integration`)
- Billing system design without Stripe specifics (use `billing-automation`)
- PCI compliance concepts unrelated to Stripe implementation

## Checkout Sessions

### One-Time Payment

```typescript
// Server-side: Create Checkout Session
import Stripe from 'stripe';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

// Next.js API route / Server Action
export async function createCheckoutSession(priceId: string, userId: string) {
  const session = await stripe.checkout.sessions.create({
    mode: 'payment',
    payment_method_types: ['card'],
    line_items: [{ price: priceId, quantity: 1 }],
    success_url: `${process.env.NEXT_PUBLIC_URL}/success?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${process.env.NEXT_PUBLIC_URL}/pricing`,
    client_reference_id: userId,
    metadata: { userId }, // Available in webhooks
  });
  return session.url;
}
```

### Subscription Checkout

```typescript
export async function createSubscriptionCheckout(
  priceId: string,
  customerId: string
) {
  const session = await stripe.checkout.sessions.create({
    mode: 'subscription',
    customer: customerId,
    line_items: [{ price: priceId, quantity: 1 }],
    success_url: `${process.env.NEXT_PUBLIC_URL}/dashboard?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${process.env.NEXT_PUBLIC_URL}/pricing`,
    subscription_data: {
      trial_period_days: 14,
      metadata: { plan: 'pro' },
    },
    payment_method_collection: 'if_required', // Skip if trial
    allow_promotion_codes: true,
  });
  return session.url;
}
```

## Payment Intents (Custom Flows)

```typescript
// Server: Create Payment Intent
export async function createPaymentIntent(amount: number, currency: string = 'usd') {
  const paymentIntent = await stripe.paymentIntents.create({
    amount: Math.round(amount * 100), // Always in cents
    currency,
    automatic_payment_methods: { enabled: true },
    metadata: { orderId: 'order_123' },
  });
  return { clientSecret: paymentIntent.client_secret };
}

// Client: Confirm payment with Stripe Elements
import { useStripe, useElements, PaymentElement } from '@stripe/react-stripe-js';

function CheckoutForm({ clientSecret }: { clientSecret: string }) {
  const stripe = useStripe();
  const elements = useElements();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!stripe || !elements) return;

    const { error } = await stripe.confirmPayment({
      elements,
      confirmParams: {
        return_url: `${window.location.origin}/payment/complete`,
      },
    });

    if (error) {
      // Show error to customer (e.g., insufficient funds)
      console.error(error.message);
    }
    // If no error, customer is redirected to return_url
  };

  return (
    <form onSubmit={handleSubmit}>
      <PaymentElement />
      <button type="submit" disabled={!stripe}>Pay</button>
    </form>
  );
}
```

## Webhook Handling

### Critical: Signature Verification

```typescript
// app/api/webhooks/stripe/route.ts (Next.js App Router)
import Stripe from 'stripe';
import { headers } from 'next/headers';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);
const webhookSecret = process.env.STRIPE_WEBHOOK_SECRET!;

export async function POST(req: Request) {
  // CRITICAL: Use raw body — do NOT parse JSON first
  const body = await req.text();
  const headersList = await headers();
  const signature = headersList.get('stripe-signature')!;

  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(body, signature, webhookSecret);
  } catch (err) {
    console.error('Webhook signature verification failed:', err);
    return new Response('Webhook signature verification failed', { status: 400 });
  }

  // CRITICAL: Return 200 quickly, process async if needed
  try {
    switch (event.type) {
      case 'checkout.session.completed':
        await handleCheckoutComplete(event.data.object as Stripe.Checkout.Session);
        break;
      case 'customer.subscription.created':
      case 'customer.subscription.updated':
        await handleSubscriptionChange(event.data.object as Stripe.Subscription);
        break;
      case 'customer.subscription.deleted':
        await handleSubscriptionCanceled(event.data.object as Stripe.Subscription);
        break;
      case 'invoice.payment_succeeded':
        await handleInvoicePaid(event.data.object as Stripe.Invoice);
        break;
      case 'invoice.payment_failed':
        await handlePaymentFailed(event.data.object as Stripe.Invoice);
        break;
      default:
        console.log(`Unhandled event type: ${event.type}`);
    }
  } catch (err) {
    console.error(`Error processing ${event.type}:`, err);
    // Still return 200 to prevent Stripe from retrying
    // Log error for investigation
  }

  return new Response(JSON.stringify({ received: true }), { status: 200 });
}
```

### Idempotency

```typescript
async function handleCheckoutComplete(session: Stripe.Checkout.Session) {
  // CRITICAL: Check if already processed (idempotency)
  const existing = await db.orders.findByStripeSessionId(session.id);
  if (existing) {
    console.log(`Session ${session.id} already processed, skipping`);
    return;
  }

  // Process the order
  await db.orders.create({
    stripeSessionId: session.id,
    userId: session.client_reference_id!,
    amount: session.amount_total!,
    status: 'completed',
  });
}
```

### Webhook Events to Handle

| Event | When | Action |
|-------|------|--------|
| `checkout.session.completed` | Customer completes checkout | Provision access, create order |
| `customer.subscription.created` | New subscription starts | Update user plan |
| `customer.subscription.updated` | Plan change, renewal | Sync plan status |
| `customer.subscription.deleted` | Subscription ends | Revoke access |
| `invoice.payment_succeeded` | Recurring payment succeeds | Extend access period |
| `invoice.payment_failed` | Payment fails | Notify user, start grace period |
| `customer.subscription.trial_will_end` | Trial ending in 3 days | Send reminder email |

## Subscription Lifecycle

### Customer and Subscription Management

```typescript
// Create or retrieve Stripe customer
async function getOrCreateCustomer(userId: string, email: string): Promise<string> {
  const existingCustomerId = await db.users.getStripeCustomerId(userId);
  if (existingCustomerId) return existingCustomerId;

  const customer = await stripe.customers.create({
    email,
    metadata: { userId },
  });
  await db.users.updateStripeCustomerId(userId, customer.id);
  return customer.id;
}

// Upgrade/downgrade subscription
async function changeSubscriptionPlan(subscriptionId: string, newPriceId: string) {
  const subscription = await stripe.subscriptions.retrieve(subscriptionId);
  await stripe.subscriptions.update(subscriptionId, {
    items: [{
      id: subscription.items.data[0].id,
      price: newPriceId,
    }],
    proration_behavior: 'create_prorations', // or 'none' or 'always_invoice'
  });
}

// Cancel subscription (at period end)
async function cancelSubscription(subscriptionId: string) {
  await stripe.subscriptions.update(subscriptionId, {
    cancel_at_period_end: true, // Access continues until period ends
  });
}

// Cancel immediately
async function cancelSubscriptionImmediately(subscriptionId: string) {
  await stripe.subscriptions.cancel(subscriptionId, {
    prorate: true, // Issue credit for unused time
  });
}

// Resume canceled subscription (before period end)
async function resumeSubscription(subscriptionId: string) {
  await stripe.subscriptions.update(subscriptionId, {
    cancel_at_period_end: false,
  });
}
```

## Customer Portal

```typescript
// Create a portal session for self-service billing
export async function createPortalSession(customerId: string) {
  const session = await stripe.billingPortal.sessions.create({
    customer: customerId,
    return_url: `${process.env.NEXT_PUBLIC_URL}/dashboard/billing`,
  });
  return session.url;
}
```

**Portal configuration** (Dashboard or API):
- Update payment methods
- View invoice history
- Upgrade/downgrade plans
- Cancel subscription
- Update billing information

## Products and Prices

```typescript
// Create a product with recurring price
const product = await stripe.products.create({
  name: 'Pro Plan',
  description: 'Full access to all features',
  metadata: { plan_tier: 'pro' },
});

const monthlyPrice = await stripe.prices.create({
  product: product.id,
  unit_amount: 2900, // $29.00
  currency: 'usd',
  recurring: { interval: 'month' },
  metadata: { plan_tier: 'pro', billing_period: 'monthly' },
});

const yearlyPrice = await stripe.prices.create({
  product: product.id,
  unit_amount: 29000, // $290.00 (save ~17%)
  currency: 'usd',
  recurring: { interval: 'year' },
  metadata: { plan_tier: 'pro', billing_period: 'yearly' },
});
```

## Stripe Connect (Marketplace)

```typescript
// Create connected account (Express)
const account = await stripe.accounts.create({
  type: 'express',
  country: 'US',
  email: 'seller@example.com',
  capabilities: {
    card_payments: { requested: true },
    transfers: { requested: true },
  },
});

// Create onboarding link
const accountLink = await stripe.accountLinks.create({
  account: account.id,
  refresh_url: `${process.env.NEXT_PUBLIC_URL}/connect/refresh`,
  return_url: `${process.env.NEXT_PUBLIC_URL}/connect/complete`,
  type: 'account_onboarding',
});

// Create payment with platform fee
const paymentIntent = await stripe.paymentIntents.create({
  amount: 10000, // $100
  currency: 'usd',
  application_fee_amount: 1000, // $10 platform fee
  transfer_data: {
    destination: connectedAccountId,
  },
});
```

## Testing

### Test Cards

| Card Number | Scenario |
|-------------|----------|
| `4242 4242 4242 4242` | Successful payment |
| `4000 0025 0000 3155` | Requires 3D Secure |
| `4000 0000 0000 9995` | Declined (insufficient funds) |
| `4000 0000 0000 0341` | Declined (generic) |
| `4000 0000 0000 3220` | 3DS2 authentication required |

**Test expiry**: Any future date. **Test CVC**: Any 3 digits.

### Webhook CLI Testing

```bash
# Install and login
stripe login

# Listen to all events
stripe listen --forward-to localhost:3000/api/webhooks/stripe

# Trigger specific events
stripe trigger checkout.session.completed
stripe trigger customer.subscription.updated
stripe trigger invoice.payment_failed

# Listen with specific events only
stripe listen --events checkout.session.completed,customer.subscription.updated \
  --forward-to localhost:3000/api/webhooks/stripe
```

### Integration Test Pattern

```typescript
describe('Stripe webhook handler', () => {
  it('handles checkout.session.completed', async () => {
    const payload = {
      id: 'evt_test_123',
      type: 'checkout.session.completed',
      data: {
        object: {
          id: 'cs_test_123',
          client_reference_id: 'user_123',
          amount_total: 2900,
          mode: 'subscription',
          subscription: 'sub_test_123',
        }
      }
    };

    // Generate test signature
    const timestamp = Math.floor(Date.now() / 1000);
    const signature = stripe.webhooks.generateTestHeaderString({
      payload: JSON.stringify(payload),
      secret: process.env.STRIPE_WEBHOOK_SECRET!,
      timestamp,
    });

    const response = await fetch('/api/webhooks/stripe', {
      method: 'POST',
      body: JSON.stringify(payload),
      headers: { 'stripe-signature': signature },
    });

    expect(response.status).toBe(200);
    // Verify order was created in database
  });
});
```

## Error Handling

### Decline Codes

```typescript
try {
  await stripe.paymentIntents.confirm(paymentIntentId);
} catch (err) {
  if (err instanceof Stripe.errors.StripeCardError) {
    switch (err.code) {
      case 'card_declined':
        // Generic decline — ask for different card
        break;
      case 'insufficient_funds':
        // Specific — tell user about insufficient funds
        break;
      case 'expired_card':
        // Card expired — ask to update
        break;
      case 'incorrect_cvc':
        // Wrong CVC — ask to re-enter
        break;
      case 'authentication_required':
        // Need 3DS — redirect to authentication
        break;
      default:
        // Generic card error
        break;
    }
  } else if (err instanceof Stripe.errors.StripeRateLimitError) {
    // Too many requests — retry with backoff
  } else if (err instanceof Stripe.errors.StripeInvalidRequestError) {
    // Invalid parameters — developer error
  }
}
```

### Idempotency Keys

```typescript
// Use idempotency keys for safe retries
const paymentIntent = await stripe.paymentIntents.create(
  {
    amount: 2900,
    currency: 'usd',
    customer: customerId,
  },
  {
    idempotencyKey: `order_${orderId}_payment`, // Unique per operation
  }
);
```

## Database Schema Pattern

```sql
-- Users table with Stripe customer ID
ALTER TABLE users ADD COLUMN stripe_customer_id TEXT UNIQUE;

-- Subscriptions table synced via webhooks
CREATE TABLE subscriptions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE NOT NULL,
  stripe_subscription_id TEXT UNIQUE NOT NULL,
  stripe_price_id TEXT NOT NULL,
  status TEXT NOT NULL, -- 'active', 'trialing', 'past_due', 'canceled', 'unpaid'
  current_period_start TIMESTAMPTZ NOT NULL,
  current_period_end TIMESTAMPTZ NOT NULL,
  cancel_at_period_end BOOLEAN DEFAULT false,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_subscriptions_user_id ON subscriptions(user_id);
CREATE INDEX idx_subscriptions_stripe_id ON subscriptions(stripe_subscription_id);

-- Orders/payments table
CREATE TABLE orders (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) NOT NULL,
  stripe_session_id TEXT UNIQUE,
  stripe_payment_intent_id TEXT UNIQUE,
  amount INTEGER NOT NULL, -- cents
  currency TEXT DEFAULT 'usd',
  status TEXT NOT NULL, -- 'pending', 'completed', 'refunded', 'failed'
  created_at TIMESTAMPTZ DEFAULT now()
);
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Parsing JSON before signature verification | Use `req.text()` for raw body, verify first |
| Not handling webhook retries (idempotency) | Check event ID or session ID before processing |
| Trusting client-side price/amount | Always use Price IDs server-side, never amounts from client |
| Using `cancel` instead of `cancel_at_period_end` | Use `cancel_at_period_end: true` to let period finish |
| Missing webhook events | Handle all lifecycle events, not just `checkout.session.completed` |
| Hardcoding price amounts | Use Stripe Dashboard or API for price management |
| Not testing with 3DS cards | Always test with `4000 0025 0000 3155` for SCA flows |

## Environment Variables

```bash
# .env.local
STRIPE_SECRET_KEY=sk_test_...           # Server-side only
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_...  # Client-side
STRIPE_WEBHOOK_SECRET=whsec_...         # Webhook signature verification
```

## Related Skills

- `payment-integration` — Generic payment concepts, PCI compliance
- `billing-automation` — Billing system design, dunning, invoicing
- `supabase-expert` — Database schema for Stripe data sync
