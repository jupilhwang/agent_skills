---
name: security-auditor
description: "Performs security reviews and audits: OWASP Top 10 code checks, vulnerability assessments, pen-test planning, pre-deployment audits, auth/JWT/OAuth review, input validation, secrets management, security headers, and SAST/dependency-scanning pipeline setup. Use when reviewing code or systems for vulnerabilities or setting up security tooling."
---

# Security Auditor

Comprehensive security auditing skill for application security review, vulnerability assessment, and penetration testing methodology.

## Contents

- When to Use / When NOT to Use — scope
- Severity Classification — rating findings
- OWASP Top 10 Checklist (2021) — A01-A10 checks
- SAST Patterns and Tools — static analysis setup, tool stack, pre-commit secrets hook
- Authentication & Authorization Review — JWT and OAuth 2.0 checklists
- Input Validation and Output Encoding — injection and XSS defenses
- Secrets Management — env hierarchy, checklist, git-history scanning
- Security Headers — recommended headers and verification
- Penetration Testing Methodology — recon, assessment, controlled exploitation, reporting
- Quick Security Review Checklist — authentication, authorization and other final checks

## When to Use

- Security review of application code (backend, frontend, API)
- Pre-deployment security audit
- Vulnerability assessment and penetration testing planning
- OWASP Top 10 compliance checking
- Setting up SAST/DAST pipelines
- Reviewing authentication/authorization implementation
- Secrets management and rotation setup
- Dependency vulnerability scanning
- Security incident response investigation

## When NOT to Use

- Network infrastructure security (use `network-engineer`)
- Kubernetes/container security hardening (use `kubernetes-expert` or `docker-expert`)
- General code review without security focus (use `code-review-panel`)
- Compliance-only audits (SOC2, HIPAA) without technical review
- Cryptography algorithm design (recommend domain expert)

## Severity Classification

| Severity | Description | Examples | SLA |
|----------|-------------|----------|-----|
| **Critical** | Actively exploitable, data breach imminent | SQL injection, RCE, auth bypass, exposed secrets in repo | Fix immediately, block deployment |
| **High** | Exploitable with moderate effort | XSS (stored), CSRF on state-changing ops, broken access control | Fix before next release |
| **Medium** | Requires specific conditions to exploit | XSS (reflected), missing rate limiting, verbose error messages | Fix within sprint |
| **Low** | Minor risk, defense-in-depth | Missing security headers, outdated non-vulnerable deps | Track in backlog |

## OWASP Top 10 Checklist (2021)

### A01: Broken Access Control (Critical/High)

```typescript
// ❌ BAD: No authorization check
app.get('/api/users/:id', async (req, res) => {
  const user = await db.users.findById(req.params.id);
  res.json(user); // Any authenticated user can access any profile
});

// ✅ GOOD: Verify ownership or role
app.get('/api/users/:id', authenticate, async (req, res) => {
  if (req.user.id !== req.params.id && req.user.role !== 'admin') {
    return res.status(403).json({ error: 'Forbidden' });
  }
  const user = await db.users.findById(req.params.id);
  res.json(user);
});
```

**Checklist:**
- [ ] Every endpoint has authorization checks (not just authentication)
- [ ] IDOR protection: users cannot access other users' resources by changing IDs
- [ ] Role-based access control enforced server-side
- [ ] Directory listing disabled
- [ ] CORS configured with specific origins (not `*` for authenticated APIs)
- [ ] JWT claims validated server-side, not trusted blindly

### A02: Cryptographic Failures (Critical/High)

**Checklist:**
- [ ] Passwords hashed with bcrypt/scrypt/argon2 (NOT MD5/SHA1/SHA256)
- [ ] TLS 1.2+ enforced for all data in transit
- [ ] Sensitive data encrypted at rest (PII, financial data)
- [ ] No hardcoded secrets, API keys, or credentials in source code
- [ ] Cryptographic keys rotated on schedule
- [ ] No sensitive data in URLs or query parameters

### A03: Injection (Critical)

```typescript
// ❌ BAD: SQL injection
const query = `SELECT * FROM users WHERE id = '${req.params.id}'`;

// ✅ GOOD: Parameterized query
const user = await db.query('SELECT * FROM users WHERE id = $1', [req.params.id]);

// ❌ BAD: Command injection
exec(`convert ${req.body.filename} output.pdf`);

// ✅ GOOD: Sanitized input, no shell
execFile('convert', [sanitizedFilename, 'output.pdf']);
```

**Checklist:**
- [ ] All SQL uses parameterized queries or ORM (no string concatenation)
- [ ] No `eval()`, `Function()`, or dynamic code execution with user input
- [ ] Command injection prevented (use `execFile`, not `exec`)
- [ ] LDAP, XPath, NoSQL injection vectors reviewed
- [ ] Template injection prevented (server-side template engines)

### A04: Insecure Design (Medium/High)

**Checklist:**
- [ ] Rate limiting on authentication endpoints
- [ ] Account lockout after failed attempts
- [ ] Business logic abuse prevented (e.g., negative quantities, price manipulation)
- [ ] Multi-step workflows validate state at each step server-side

### A05: Security Misconfiguration (Medium/High)

**Checklist:**
- [ ] Default credentials changed
- [ ] Debug mode disabled in production
- [ ] Stack traces not exposed to users
- [ ] Unnecessary features/services disabled
- [ ] Security headers configured (see Security Headers section)
- [ ] Directory listing disabled

### A06: Vulnerable and Outdated Components (Medium/High)

**Checklist:**
- [ ] `npm audit` / `yarn audit` runs in CI pipeline
- [ ] Dependabot or Renovate configured for automatic updates
- [ ] No known CVEs in production dependencies
- [ ] Lockfile committed and reviewed for integrity
- [ ] License compliance verified

### A07: Identification and Authentication Failures (High)

```typescript
// ❌ BAD: Weak session management
app.use(session({
  secret: 'mysecret', // Hardcoded, weak
  cookie: { secure: false } // Sent over HTTP
}));

// ✅ GOOD: Secure session configuration
app.use(session({
  secret: process.env.SESSION_SECRET, // From env
  cookie: {
    secure: true,      // HTTPS only
    httpOnly: true,     // No JS access
    sameSite: 'strict', // CSRF protection
    maxAge: 3600000     // 1 hour
  },
  resave: false,
  saveUninitialized: false
}));
```

**Checklist:**
- [ ] Multi-factor authentication available for sensitive operations
- [ ] Password policy enforced (min length, complexity)
- [ ] Session invalidated on logout
- [ ] Session tokens rotated after authentication
- [ ] Brute force protection (rate limiting, CAPTCHA)

### A08: Software and Data Integrity Failures (High)

**Checklist:**
- [ ] CI/CD pipeline secured (no unsigned artifacts)
- [ ] Subresource Integrity (SRI) for CDN scripts
- [ ] Deserialization of untrusted data avoided
- [ ] Package integrity verified (lockfile, checksums)

### A09: Security Logging and Monitoring Failures (Medium)

**Checklist:**
- [ ] Authentication events logged (success and failure)
- [ ] Authorization failures logged
- [ ] Input validation failures logged
- [ ] Logs do NOT contain sensitive data (passwords, tokens, PII)
- [ ] Log injection prevented (sanitize user input in logs)
- [ ] Alerting configured for suspicious patterns

### A10: Server-Side Request Forgery (High)

```typescript
// ❌ BAD: Unvalidated URL from user
const response = await fetch(req.body.url);

// ✅ GOOD: Allowlist validation
const ALLOWED_HOSTS = ['api.example.com', 'cdn.example.com'];
const url = new URL(req.body.url);
if (!ALLOWED_HOSTS.includes(url.hostname)) {
  return res.status(400).json({ error: 'Host not allowed' });
}
// Also block internal IPs: 127.0.0.1, 10.x, 172.16-31.x, 192.168.x
const response = await fetch(url.toString());
```

## SAST Patterns and Tools

### Static Analysis Setup

```json
// .eslintrc.json - Security rules
{
  "plugins": ["security"],
  "extends": ["plugin:security/recommended"],
  "rules": {
    "security/detect-object-injection": "error",
    "security/detect-non-literal-regexp": "warn",
    "security/detect-unsafe-regex": "error",
    "security/detect-buffer-noassert": "error",
    "security/detect-eval-with-expression": "error",
    "security/detect-no-csrf-before-method-override": "error",
    "security/detect-possible-timing-attacks": "warn"
  }
}
```

### Recommended Tool Stack

| Tool | Purpose | Integration |
|------|---------|-------------|
| **ESLint security plugin** | JS/TS static analysis | CI pipeline |
| **Semgrep** | Multi-language SAST | CI pipeline, pre-commit |
| **Snyk** | Dependency + code scanning | GitHub integration |
| **npm audit** | Node.js dependency vulnerabilities | CI pipeline |
| **truffleHog** | Secrets detection in git history | Pre-commit hook |
| **OWASP ZAP** | DAST (dynamic testing) | Staging environment |
| **SonarQube** | Code quality + security | CI pipeline |

### Pre-commit Hook for Secrets

```bash
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/trufflesecurity/trufflehog
    rev: main
    hooks:
      - id: trufflehog
        entry: trufflehog git file://. --since-commit HEAD --only-verified
```

## Authentication & Authorization Review

### JWT Security

```typescript
// ❌ BAD: Weak JWT configuration
jwt.sign(payload, 'secret'); // Weak secret
jwt.verify(token, secret, { algorithms: ['HS256', 'none'] }); // 'none' allows bypass

// ✅ GOOD: Secure JWT configuration
const token = jwt.sign(payload, process.env.JWT_SECRET, {
  algorithm: 'HS256',
  expiresIn: '15m',     // Short-lived access tokens
  issuer: 'myapp',
  audience: 'myapp-api'
});

jwt.verify(token, process.env.JWT_SECRET, {
  algorithms: ['HS256'], // Explicit algorithm, never 'none'
  issuer: 'myapp',
  audience: 'myapp-api'
});
```

### OAuth 2.0 Review Checklist

- [ ] Authorization Code flow used (not Implicit for server apps)
- [ ] PKCE implemented for public clients (SPAs, mobile)
- [ ] State parameter validated to prevent CSRF
- [ ] Redirect URIs strictly validated (no open redirects)
- [ ] Token storage: access tokens in memory, refresh tokens in httpOnly cookies
- [ ] Scopes follow principle of least privilege

## Input Validation and Output Encoding

```typescript
// Input validation with Zod
import { z } from 'zod';

const UserInput = z.object({
  email: z.string().email().max(255),
  name: z.string().min(1).max(100).regex(/^[a-zA-Z\s'-]+$/),
  age: z.number().int().min(0).max(150),
});

// Output encoding for XSS prevention
import DOMPurify from 'dompurify';

// For HTML content that must allow some markup
const sanitized = DOMPurify.sanitize(userInput, {
  ALLOWED_TAGS: ['b', 'i', 'em', 'strong', 'p'],
  ALLOWED_ATTR: []
});

// For plain text contexts - always escape
function escapeHtml(str: string): string {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}
```

## Secrets Management

### Environment Variable Hierarchy

1. **Development**: `.env.local` (gitignored)
2. **CI/CD**: Pipeline secrets (GitHub Secrets, GitLab CI variables)
3. **Production**: Vault / AWS Secrets Manager / GCP Secret Manager

### Secrets Checklist

- [ ] No secrets in source code or git history
- [ ] `.env` files in `.gitignore`
- [ ] Secrets rotated on schedule (90 days for API keys)
- [ ] Separate secrets per environment
- [ ] Audit log for secret access
- [ ] Least-privilege access to secret stores

```bash
# Scan git history for leaked secrets
trufflehog git file://. --only-verified
# or
gitleaks detect --source . --verbose
```

## Security Headers

```typescript
// Express.js security headers with Helmet
import helmet from 'helmet';

app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      scriptSrc: ["'self'"],        // No 'unsafe-inline' or 'unsafe-eval'
      styleSrc: ["'self'", "'unsafe-inline'"], // Inline styles if needed
      imgSrc: ["'self'", "data:", "https:"],
      connectSrc: ["'self'", "https://api.example.com"],
      frameSrc: ["'none'"],
      objectSrc: ["'none'"],
      upgradeInsecureRequests: [],
    },
  },
  crossOriginEmbedderPolicy: true,
  crossOriginOpenerPolicy: true,
  crossOriginResourcePolicy: { policy: "same-site" },
  hsts: { maxAge: 31536000, includeSubDomains: true, preload: true },
  referrerPolicy: { policy: "strict-origin-when-cross-origin" },
}));
```

### Header Verification Checklist

- [ ] `Content-Security-Policy` — prevents XSS, data injection
- [ ] `Strict-Transport-Security` — enforces HTTPS
- [ ] `X-Content-Type-Options: nosniff` — prevents MIME sniffing
- [ ] `X-Frame-Options: DENY` — prevents clickjacking
- [ ] `Referrer-Policy` — controls referer header
- [ ] `Permissions-Policy` — restricts browser features
- [ ] `Cross-Origin-*` headers — isolation policies

## Penetration Testing Methodology

### Phase 1: Reconnaissance
- Enumerate endpoints (API docs, sitemap, robots.txt)
- Identify technology stack (headers, error pages)
- Map authentication and authorization flows
- Identify input vectors (forms, APIs, file uploads)

### Phase 2: Vulnerability Assessment
- Run automated DAST scan (OWASP ZAP, Burp Suite)
- Test each OWASP Top 10 category manually
- Review business logic for abuse vectors
- Test rate limiting and brute force protections

### Phase 3: Exploitation (Controlled)
- Attempt SQL injection on identified inputs
- Test XSS payloads on all reflection points
- Verify CSRF protections on state-changing operations
- Test IDOR on resource-access endpoints
- Attempt privilege escalation (horizontal and vertical)

### Phase 4: Reporting

```markdown
## Finding: [Title]
**Severity:** Critical/High/Medium/Low
**CVSS Score:** X.X
**Location:** [endpoint/file/component]
**Description:** [What the vulnerability is]
**Impact:** [What an attacker could achieve]
**Steps to Reproduce:**
1. ...
2. ...
**Evidence:** [screenshots, request/response]
**Remediation:** [Specific fix recommendation]
**References:** [CWE/CVE/OWASP reference]
```

## Quick Security Review Checklist

Use this for rapid assessment of any application:

```markdown
### Authentication
- [ ] Passwords hashed (bcrypt/argon2)
- [ ] Session management secure
- [ ] MFA available
- [ ] Rate limiting on auth endpoints

### Authorization  
- [ ] Server-side enforcement
- [ ] IDOR protection
- [ ] Role-based access control
- [ ] Principle of least privilege

### Data Protection
- [ ] Input validation on all user input
- [ ] Output encoding (XSS prevention)
- [ ] Parameterized queries (injection prevention)
- [ ] Sensitive data encrypted at rest and in transit

### Infrastructure
- [ ] Security headers configured
- [ ] HTTPS enforced
- [ ] Dependencies scanned and updated
- [ ] Secrets managed properly (no hardcoded)

### Monitoring
- [ ] Auth events logged
- [ ] Anomaly detection configured
- [ ] Incident response plan exists
```

## Related Skills

- `codebase-cleanup-deps-audit` — Dependency vulnerability scanning
- `backend-pro` — Secure backend coding patterns
- `frontend-pro` — XSS prevention and client-side security
- `code-review-panel` — General code review (non-security focused)
