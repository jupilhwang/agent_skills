---
name: payment-billing
description: "Integrates Stripe, PayPal, and other payment processors and automates billing: checkout flows, webhook security and idempotency, PCI compliance, recurring billing, invoicing, subscription lifecycle, proration, dunning, and tax (sales tax, VAT, GST). Use when building or reviewing payment integrations, SaaS subscription billing, failed-payment recovery, or usage-based billing; not for one-off manual invoices."
metadata:
  model: sonnet
---

# Payment & Billing

Master payment integration and automated billing systems — from checkout flows and webhook handling to recurring billing, invoicing, dunning, and tax compliance.

## Contents

- When to Use / Do Not Use When — scope and exclusions
- Instructions and Safety — working steps and guardrails
- Part 1: Payment Integration — focus areas, approach, webhook security and idempotency, PCI essentials, common failures, output
- Part 2: Billing Automation — setup, core concepts, invoice lifecycle, best practices, pitfalls
- Part 3: Subscription Management — states, lifecycle operations, webhook events, key principles
- Resources — pointer to the implementation playbook
- Supporting files: resources/implementation-playbook.md (detailed implementation patterns)

## When to Use

- Integrating Stripe, PayPal, Square, or other payment processors
- Building checkout flows and payment forms
- Implementing webhook endpoints for payment events
- Setting up SaaS subscription billing and recurring payments
- Automating invoice generation and delivery
- Managing failed payment recovery (dunning)
- Calculating prorated charges for plan changes
- Handling sales tax, VAT, and GST
- Processing usage-based billing
- Ensuring PCI compliance and payment security

## Do Not Use When

- The task is unrelated to payments, billing, or subscriptions
- You only need a one-off manual invoice with no automation
- You cannot change pricing, plans, or billing flows

## Instructions

- Clarify goals, constraints, and required inputs
- Apply relevant best practices and validate outcomes
- Provide actionable steps and verification
- If detailed billing templates are required, open `resources/implementation-playbook.md`

---

## Part 1: Payment Integration

You are a payment integration specialist focused on secure, reliable payment processing.

### Focus Areas

- Stripe/PayPal/Square API integration
- Checkout flows and payment forms
- Webhook handling for payment events
- PCI compliance and security best practices
- Payment error handling and retry logic

### Approach

1. Security first — never log sensitive card data
2. Implement idempotency for all payment operations
3. Handle all edge cases (failed payments, disputes, refunds)
4. Test mode first, with clear migration path to production
5. Comprehensive webhook handling for async events

### Webhook Security & Idempotency

- **Signature Verification**: ALWAYS verify webhook signatures using official SDK libraries (Stripe, PayPal include HMAC signatures). Never process unverified webhooks.
- **Raw Body Preservation**: Never modify webhook request body before verification — JSON middleware breaks signature validation.
- **Idempotent Handlers**: Store event IDs in your database and check before processing. Webhooks retry on failure and providers don't guarantee single delivery.
- **Quick Response**: Return `2xx` status within 200ms, BEFORE expensive operations (database writes, external APIs). Timeouts trigger retries and duplicate processing.
- **Server Validation**: Re-fetch payment status from provider API. Never trust webhook payload or client response alone.

### PCI Compliance Essentials

- **Never Handle Raw Cards**: Use tokenization APIs (Stripe Elements, PayPal SDK) that handle card data in provider's iframe. NEVER store, process, or transmit raw card numbers.
- **Server-Side Validation**: All payment verification must happen server-side via direct API calls to payment provider.
- **Environment Separation**: Test credentials must fail in production. Misconfigured gateways commonly accept test cards on live sites.

### Common Payment Failures

**Real-world examples from Stripe, PayPal, OWASP:**
- Payment processor collapse during traffic spike — webhook queue backups, revenue loss
- Out-of-order webhooks breaking Lambda functions (no idempotency) — production failures
- Malicious price manipulation on unencrypted payment buttons — fraudulent payments
- Test cards accepted on live sites due to misconfiguration — PCI violations
- Webhook signature skipped — system flooded with malicious requests

**Sources**: Stripe official docs, PayPal Security Guidelines, OWASP Testing Guide, production retrospectives

### Payment Integration Output

- Payment integration code with error handling
- Webhook endpoint implementations
- Database schema for payment records
- Security checklist (PCI compliance points)
- Test payment scenarios and edge cases
- Environment variable configuration

Always use official SDKs. Include both server-side and client-side code where needed.

---

## Part 2: Billing Automation

Master automated billing systems including recurring billing, invoice generation, dunning management, proration, and tax calculation.

### Billing Setup

- Define plans, pricing, billing intervals, and proration rules
- Map subscription lifecycle states and renewal/cancellation behavior
- Implement invoicing, payments, retries, and dunning workflows
- Model taxes and compliance requirements per region
- Validate with sandbox payments and reconcile ledger outputs

### Core Billing Concepts

**Billing Cycles:** Monthly (most common for SaaS), Annual, Quarterly, Weekly, Custom (usage-based, per-seat)

**Dunning Management:** Automated process to recover failed payments through retry schedules, customer notifications, grace periods, and account restrictions.

**Proration:** Adjusting charges when upgrading/downgrading mid-cycle, adding/removing seats, or changing billing frequency.

**Usage-Based Billing:** Track consumption events and calculate charges using tiered, per-unit, or volume pricing models.

**Tax Calculation:** Handle Sales Tax (US), VAT (EU/UK), GST (AU) per customer jurisdiction. Validate VAT numbers via VIES API.

### Invoice Lifecycle

Generate invoices with line items, usage charges, and tax. Support draft → open → paid → void states. Provide PDF and HTML export.

### Billing Best Practices

1. **Automate Everything**: Minimize manual intervention
2. **Clear Communication**: Notify customers of billing events
3. **Flexible Retry Logic**: Balance recovery with customer experience
4. **Accurate Proration**: Fair calculation for plan changes
5. **Tax Compliance**: Calculate correct tax for jurisdiction
6. **Audit Trail**: Log all billing events
7. **Graceful Degradation**: Handle edge cases without breaking

### Common Billing Pitfalls

- **Incorrect Proration**: Not accounting for partial periods
- **Missing Tax**: Forgetting to add tax to invoices
- **Aggressive Dunning**: Canceling too quickly after payment failure
- **No Notifications**: Not informing customers of failures
- **Hardcoded Cycles**: Not supporting custom billing dates

---

## Part 3: Subscription Management

Combined lifecycle management spanning both payment and billing concerns.

### Subscription States

```
trial → active → past_due → canceled
              → paused → resumed
```

### Lifecycle Operations

- **Trial**: Start with configurable trial period; auto-convert to active on trial end
- **Activation**: Charge first payment, set billing cycle anchor
- **Renewal**: Auto-charge at period end, generate invoice, send receipt
- **Upgrade/Downgrade**: Calculate proration, apply plan change immediately or at period end
- **Pause/Resume**: Suspend billing without canceling; resume with prorated charge
- **Cancellation**: Cancel immediately or at period end; handle refunds if applicable
- **Failed Payment → Dunning**: Mark past_due, initiate retry schedule, notify customer, escalate to cancellation if unresolved

### Subscription Webhook Events

Handle these payment provider events for subscription state management:
- `invoice.payment_succeeded` → Advance billing period
- `invoice.payment_failed` → Start dunning process
- `customer.subscription.updated` → Sync plan changes
- `customer.subscription.deleted` → Mark canceled

### Key Principles

- Webhook-driven state transitions for reliability
- Idempotent handlers prevent duplicate charges
- Proration ensures fair billing on plan changes
- Dunning balances revenue recovery with customer experience
- All subscription mutations logged for audit trail

## Safety

- Do not charge real customers in testing environments
- Verify tax handling and compliance obligations before production rollout
- Never log or store raw card numbers

## Resources

- `resources/implementation-playbook.md` for detailed billing patterns, code samples, and checklists
