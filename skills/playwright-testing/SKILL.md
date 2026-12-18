---
name: playwright-testing
description: "Guides Playwright end-to-end, visual regression, cross-browser, component, and API testing: test setup, locators, Page Object Model, authentication, parallel execution, CI/CD integration, and debugging. Use when writing, reviewing, or debugging Playwright tests."
---

# Playwright Testing

Comprehensive end-to-end testing with Playwright — from test setup through CI/CD integration.

## Contents

- When to Use / When NOT to Use — scope of the skill
- Project Setup — configuration and directory structure
- Locator Strategies — choosing resilient selectors
- Page Object Model — structuring page classes
- Authentication Handling — storage state reuse and multi-user tests
- API Testing — request tests and request mocking
- Visual Regression Testing — screenshot comparison
- Parallel Execution & Sharding — speeding up runs
- CI/CD Integration — GitHub Actions and Docker
- Debugging — trace viewer, headed mode/inspector, in-test debugging
- Common Mistakes — frequent pitfalls

## When to Use

- Writing E2E tests for web applications
- Setting up cross-browser test suites
- Implementing visual regression testing
- Testing API endpoints alongside UI
- Component testing for React, Vue, or Svelte
- Debugging flaky or failing Playwright tests
- Configuring Playwright in CI/CD pipelines

## When NOT to Use

- Unit testing pure functions (use Jest/Vitest)
- Load/stress testing (use k6, Artillery)
- Mobile native app testing (use Detox, Appium)
- Simple REST API testing without UI (use supertest)

## Project Setup

### Configuration

```typescript
// playwright.config.ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: [
    ['html', { open: 'never' }],
    ['json', { outputFile: 'test-results/results.json' }],
  ],
  use: {
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
    { name: 'mobile-chrome', use: { ...devices['Pixel 5'] } },
    { name: 'mobile-safari', use: { ...devices['iPhone 13'] } },
  ],
  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
    timeout: 120_000,
  },
});
```

### Directory Structure

```
e2e/
  fixtures/          # Custom fixtures and test data
    auth.fixture.ts
    db.fixture.ts
  pages/             # Page Object Models
    login.page.ts
    dashboard.page.ts
  tests/             # Test files
    auth.spec.ts
    dashboard.spec.ts
  support/           # Helpers and utilities
    api-helpers.ts
    test-data.ts
```

## Locator Strategies

**Priority order (most to least resilient):**

| Strategy | Example | Resilience |
|----------|---------|------------|
| Role-based | `getByRole('button', { name: 'Submit' })` | ★★★★★ |
| Label | `getByLabel('Email')` | ★★★★ |
| Placeholder | `getByPlaceholder('Enter email')` | ★★★ |
| Test ID | `getByTestId('submit-btn')` | ★★★ |
| Text | `getByText('Welcome back')` | ★★★ |
| CSS | `locator('.card >> button')` | ★★ |
| XPath | `locator('xpath=//button')` | ★ |

```typescript
// ✅ GOOD: Role-based — resilient to markup changes
await page.getByRole('button', { name: 'Sign in' }).click();
await page.getByRole('heading', { level: 1 }).toHaveText('Dashboard');
await page.getByRole('textbox', { name: 'Email' }).fill('user@test.com');

// ✅ GOOD: Chained locators for specificity
await page.getByRole('listitem').filter({ hasText: 'Product A' }).getByRole('button', { name: 'Add' }).click();

// ❌ BAD: Fragile selectors
await page.locator('#app > div:nth-child(3) > button').click();
await page.locator('.btn-primary').first().click();
```

## Page Object Model

```typescript
// e2e/pages/login.page.ts
import { type Locator, type Page, expect } from '@playwright/test';

export class LoginPage {
  readonly emailInput: Locator;
  readonly passwordInput: Locator;
  readonly submitButton: Locator;
  readonly errorMessage: Locator;

  constructor(private readonly page: Page) {
    this.emailInput = page.getByLabel('Email');
    this.passwordInput = page.getByLabel('Password');
    this.submitButton = page.getByRole('button', { name: 'Sign in' });
    this.errorMessage = page.getByRole('alert');
  }

  async goto() {
    await this.page.goto('/login');
  }

  async login(email: string, password: string) {
    await this.emailInput.fill(email);
    await this.passwordInput.fill(password);
    await this.submitButton.click();
  }

  async expectError(message: string) {
    await expect(this.errorMessage).toHaveText(message);
  }

  async expectLoggedIn() {
    await expect(this.page).toHaveURL('/dashboard');
  }
}
```

```typescript
// e2e/tests/auth.spec.ts
import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/login.page';

test.describe('Authentication', () => {
  let loginPage: LoginPage;

  test.beforeEach(async ({ page }) => {
    loginPage = new LoginPage(page);
    await loginPage.goto();
  });

  test('successful login redirects to dashboard', async () => {
    await loginPage.login('admin@test.com', 'password123');
    await loginPage.expectLoggedIn();
  });

  test('invalid credentials show error', async () => {
    await loginPage.login('bad@test.com', 'wrong');
    await loginPage.expectError('Invalid email or password');
  });
});
```

## Authentication Handling

### Storage State (Reuse Login Across Tests)

```typescript
// e2e/fixtures/auth.fixture.ts
import { test as base, expect } from '@playwright/test';

// Global setup: save auth state
// global-setup.ts
async function globalSetup() {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('http://localhost:3000/login');
  await page.getByLabel('Email').fill('admin@test.com');
  await page.getByLabel('Password').fill('password123');
  await page.getByRole('button', { name: 'Sign in' }).click();
  await page.waitForURL('/dashboard');
  await page.context().storageState({ path: '.auth/admin.json' });
  await browser.close();
}

// playwright.config.ts — add authenticated project
// projects: [
//   { name: 'setup', testMatch: /global-setup\.ts/ },
//   {
//     name: 'authenticated',
//     use: { storageState: '.auth/admin.json' },
//     dependencies: ['setup'],
//   },
// ]
```

### Multi-User Testing

```typescript
// Custom fixture for multiple roles
const test = base.extend<{ adminPage: Page; userPage: Page }>({
  adminPage: async ({ browser }, use) => {
    const ctx = await browser.newContext({ storageState: '.auth/admin.json' });
    const page = await ctx.newPage();
    await use(page);
    await ctx.close();
  },
  userPage: async ({ browser }, use) => {
    const ctx = await browser.newContext({ storageState: '.auth/user.json' });
    const page = await ctx.newPage();
    await use(page);
    await ctx.close();
  },
});

test('admin sees management panel, user does not', async ({ adminPage, userPage }) => {
  await adminPage.goto('/dashboard');
  await expect(adminPage.getByText('Management')).toBeVisible();

  await userPage.goto('/dashboard');
  await expect(userPage.getByText('Management')).not.toBeVisible();
});
```

## API Testing

```typescript
import { test, expect } from '@playwright/test';

test.describe('API Tests', () => {
  let apiContext: APIRequestContext;

  test.beforeAll(async ({ playwright }) => {
    apiContext = await playwright.request.newContext({
      baseURL: 'http://localhost:3000/api',
      extraHTTPHeaders: { Authorization: `Bearer ${process.env.TEST_TOKEN}` },
    });
  });

  test('create and retrieve user', async () => {
    const created = await apiContext.post('/users', {
      data: { name: 'Test User', email: 'test@example.com' },
    });
    expect(created.ok()).toBeTruthy();
    const { id } = await created.json();

    const fetched = await apiContext.get(`/users/${id}`);
    expect(fetched.ok()).toBeTruthy();
    expect(await fetched.json()).toMatchObject({ name: 'Test User' });
  });

  test.afterAll(async () => {
    await apiContext.dispose();
  });
});
```

### Request Mocking

```typescript
test('shows fallback on API failure', async ({ page }) => {
  await page.route('**/api/products', (route) =>
    route.fulfill({ status: 500, body: 'Internal Server Error' })
  );
  await page.goto('/products');
  await expect(page.getByText('Failed to load products')).toBeVisible();
});

test('mock specific response data', async ({ page }) => {
  await page.route('**/api/products', (route) =>
    route.fulfill({
      status: 200,
      contentType: 'application/json',
      body: JSON.stringify([{ id: 1, name: 'Mock Product', price: 9.99 }]),
    })
  );
  await page.goto('/products');
  await expect(page.getByText('Mock Product')).toBeVisible();
});
```

## Visual Regression Testing

```typescript
test('homepage matches snapshot', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveScreenshot('homepage.png', {
    maxDiffPixelRatio: 0.01,
    animations: 'disabled',
    mask: [page.locator('.dynamic-content')], // mask dynamic areas
  });
});

test('component visual test', async ({ page }) => {
  await page.goto('/components/card');
  const card = page.getByTestId('product-card');
  await expect(card).toHaveScreenshot('product-card.png', {
    maxDiffPixelRatio: 0.02,
  });
});

// Update snapshots: npx playwright test --update-snapshots
```

## Parallel Execution & Sharding

```typescript
// playwright.config.ts
export default defineConfig({
  fullyParallel: true,
  workers: process.env.CI ? 4 : undefined,
});

// CLI sharding across CI machines:
// Machine 1: npx playwright test --shard=1/3
// Machine 2: npx playwright test --shard=2/3
// Machine 3: npx playwright test --shard=3/3

// Serial execution for dependent tests
test.describe.serial('checkout flow', () => {
  test('add to cart', async ({ page }) => { /* ... */ });
  test('enter shipping', async ({ page }) => { /* ... */ });
  test('complete payment', async ({ page }) => { /* ... */ });
});
```

## CI/CD Integration

### GitHub Actions

```yaml
# .github/workflows/e2e.yml
name: E2E Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        shard: [1, 2, 3]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test --shard=${{ matrix.shard }}/3
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: playwright-report-${{ matrix.shard }}
          path: playwright-report/
          retention-days: 7
```

### Docker

```dockerfile
FROM mcr.microsoft.com/playwright:v1.48.0-jammy
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npx playwright install --with-deps
CMD ["npx", "playwright", "test"]
```

## Debugging

### Trace Viewer

```bash
# Record traces
npx playwright test --trace on

# Open trace viewer
npx playwright show-trace test-results/trace.zip
```

### Headed Mode & Inspector

```bash
# Run with visible browser
npx playwright test --headed

# Step-through debugger
npx playwright test --debug

# Target specific test
npx playwright test -g "login" --debug
```

### In-Test Debugging

```typescript
test('debug this test', async ({ page }) => {
  await page.goto('/');
  await page.pause();  // Opens inspector — step through interactively
  // Continue writing test after inspecting the page
});
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Hardcoded `sleep(3000)` | Use `waitForSelector`, `waitForURL`, `expect` auto-retry |
| CSS selectors for everything | Use role-based locators — `getByRole`, `getByLabel` |
| Not cleaning test data | Use `beforeEach`/`afterAll` hooks or API cleanup |
| Testing third-party UI | Mock external services at the network level |
| Flaky hover tests | Use `locator.hover()` then assert, not timing-based |
| Ignoring trace on CI | Always enable `trace: 'on-first-retry'` in CI |
| Screenshot comparison on different OS | Use Docker for consistent rendering |

## Quick Reference

```bash
# Run all tests
npx playwright test

# Run specific file
npx playwright test e2e/tests/auth.spec.ts

# Run by grep
npx playwright test -g "login"

# Specific project/browser
npx playwright test --project=chromium

# Generate tests via codegen
npx playwright codegen http://localhost:3000

# Update visual snapshots
npx playwright test --update-snapshots

# Show last HTML report
npx playwright show-report
```
