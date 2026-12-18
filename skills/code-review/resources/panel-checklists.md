# Code Review Panel — 6-Panel Checklists

> Detailed check items for each panel. Includes descriptions, severity criteria, and detection methods per item.

---

## Panel 1: Code Refactor

> Code smells, naming, DRY principle, magic numbers, function/file size

### Check Items

#### 1.1 Excessive Function Length

- **Description:** Functions are too long, degrading readability and maintainability
- **Severity criteria:**
  - CRITICAL: Function exceeds 100 lines + performs multiple responsibilities
  - HIGH: Function exceeds 50 lines
  - MEDIUM: Function exceeds 20 lines
  - LOW: Function exceeds 15 lines (improvement recommended)
- **Detection Method:** Check function list via `serena get_symbols_overview` → calculate line counts

#### 1.2 Excessive File Size

- **Description:** File is too large, possibly violating the single responsibility principle
- **Severity criteria:**
  - HIGH: File exceeds 300 lines
  - MEDIUM: File exceeds 200 lines
  - LOW: File exceeds 150 lines (consider splitting)
- **Detection Method:** Check file line count

#### 1.3 Magic Numbers / Magic Strings

- **Description:** Meaningless literal values used directly in code
- **Severity criteria:**
  - HIGH: Magic numbers repeated 3+ times in business logic
  - MEDIUM: Magic numbers used 1–2 times
  - LOW: Magic numbers in test code
- **Detection Method:** `ast-grep` literal pattern search, scan for number/string literals in code

#### 1.4 Duplicate Code (DRY Violation)

- **Description:** Identical or similar code blocks repeated in multiple locations
- **Severity criteria:**
  - HIGH: 3+ lines of code repeated 3+ times
  - MEDIUM: 3+ lines of code repeated 2 times
  - LOW: Similar patterns exist (not exact duplication)
- **Detection Method:** `ast-grep` pattern matching, `search_hybrid` to find similar code

#### 1.5 Unclear Naming

- **Description:** Variable, function, or class names fail to convey intent
- **Severity criteria:**
  - HIGH: Public API names are ambiguous (`data`, `result`, `temp`, `x`)
  - MEDIUM: Internal variable names are ambiguous
  - LOW: Abbreviations used (within convention)
- **Detection Method:** Scan symbol list via `serena get_symbols_overview`, detect 1–2 character variable names

#### 1.6 Deep Nesting (Nesting Depth)

- **Description:** Conditional/loop nesting of 3 or more levels
- **Severity criteria:**
  - HIGH: 4+ levels of nesting
  - MEDIUM: 3 levels of nesting
  - LOW: 2 levels of nesting (consider early return)
- **Detection Method:** `ast-grep` nesting pattern search

#### 1.7 Dead Code

- **Description:** Unreachable or unused code
- **Severity criteria:**
  - MEDIUM: Unused functions/variables present
  - LOW: Commented-out code blocks
- **Detection Method:** Verify references via `serena find_referencing_symbols`, detect unused code with `ast-grep`

---

## Panel 2: Bug Hunter

> Null access, off-by-one, race conditions, error handling

### Check Items

#### 2.1 Null/Undefined Dereference

- **Description:** Property access or method invocation on null or undefined values
- **Severity criteria:**
  - CRITICAL: Certain null dereference in production path
  - HIGH: Conditional null dereference possibility (on specific input)
  - MEDIUM: Potential risk from not using optional chaining
  - LOW: Type system guarantees safety but defensive code is absent
- **Detection Method:** `ast-grep` null check patterns, type analysis

#### 2.2 Off-by-one Error

- **Description:** Array index, loop boundary, or range calculation errors
- **Severity criteria:**
  - CRITICAL: Index error in production path (possible data corruption)
  - HIGH: Loop boundary error (infinite loop or skipped element)
  - MEDIUM: Suspicious string/array slicing boundary
- **Detection Method:** Analyze loop conditions (`<` vs `<=`, `length` vs `length-1`)

#### 2.3 Race Condition

- **Description:** Results vary depending on execution order in asynchronous code
- **Severity criteria:**
  - CRITICAL: No synchronization on shared state mutation (possible data loss)
  - HIGH: Unhandled order dependency between async operations
  - MEDIUM: Incomplete Promise/async error handling
- **Detection Method:** `ast-grep` async/await patterns, track shared state variable references

#### 2.4 Missing Error Handling

- **Description:** Errors not caught, swallowed after catch, or improperly handled
- **Severity criteria:**
  - CRITICAL: Data loss or infinite wait due to swallowed errors
  - HIGH: Empty catch block or `catch(e) {}`, no handling inside `or {}`
  - MEDIUM: Default value returned without error logging
  - LOW: Error message is unclear
- **Detection Method:** `ast-grep` try-catch patterns, inspect `or {}` block contents

#### 2.5 Type Safety Violation

- **Description:** Type casting, `any` type usage, runtime type mismatches
- **Severity criteria:**
  - HIGH: `any` type used in public API, dangerous type casting
  - MEDIUM: `any` used in internal code, `as` casting overuse
  - LOW: Type narrowing not utilized
- **Detection Method:** `ast-grep` `any` type search, detect type casting patterns

#### 2.6 Resource Leak

- **Description:** Unreleased file handles, DB connections, event listeners, etc.
- **Severity criteria:**
  - CRITICAL: Unreleased DB connection or file handle (directly causes production outage)
  - HIGH: Event listener not removed, timer not cleared
  - MEDIUM: `defer`/`finally` not used
- **Detection Method:** Match resource open/close patterns, check `defer` usage

---

## Panel 3: Security Auditor

> OWASP Top 10, hardcoded secrets, input validation

### Check Items

#### 3.1 Injection Vulnerability

- **Description:** Possible SQL, NoSQL, OS Command, or LDAP injection
- **Severity criteria:**
  - CRITICAL: User input directly concatenated into query/command (no parameterization)
  - HIGH: ORM used but raw query includes user input
  - MEDIUM: Escaping applied but no whitelist validation
- **Detection Method:** `ast-grep` string concatenation + DB/exec pattern detection

#### 3.2 Hardcoded Secrets

- **Description:** API keys, passwords, or tokens directly included in source code
- **Severity criteria:**
  - CRITICAL: Production secrets hardcoded in source
  - HIGH: Development secrets included in source
  - MEDIUM: Secrets in config file but missing from .gitignore
- **Detection Method:** Regex patterns (`password=`, `api_key=`, `secret=`, `token=`), entropy analysis

#### 3.3 Broken Authentication/Authorization

- **Description:** Authentication bypass, insufficient permission checks, poor session management
- **Severity criteria:**
  - CRITICAL: Protected endpoint accessible without authentication
  - HIGH: Role-based access control missing or incomplete
  - MEDIUM: Session timeout not set, JWT expiration not verified
- **Detection Method:** Verify auth middleware attachment on routes/handlers

#### 3.4 XSS (Cross-Site Scripting)

- **Description:** User input inserted into HTML/DOM without escaping
- **Severity criteria:**
  - CRITICAL: User input passed directly to `dangerouslySetInnerHTML` or equivalent
  - HIGH: Only partial escaping applied when inserting user input into DOM
  - MEDIUM: CSP headers not configured
- **Detection Method:** `ast-grep` innerHTML/dangerouslySetInnerHTML patterns

#### 3.5 Missing Input Validation

- **Description:** No validation on user input
- **Severity criteria:**
  - HIGH: API endpoint processes input without validation
  - MEDIUM: Only partial validation performed (length only, format unchecked)
  - LOW: Client-side validation only (server-side unverified)
- **Detection Method:** Check for validation logic at API handler entry points

#### 3.6 Sensitive Data Exposure

- **Description:** Sensitive information included in logs, error responses, or API responses
- **Severity criteria:**
  - CRITICAL: Passwords or tokens logged
  - HIGH: Stack traces included in production error responses
  - MEDIUM: User PII unnecessarily included in API responses
- **Detection Method:** Trace variables in logging calls, check error handler response formats

#### 3.7 Insecure Dependencies

- **Description:** Libraries with known CVEs in use
- **Severity criteria:**
  - CRITICAL: Known remote code execution (RCE) CVE
  - HIGH: Known security CVE (XSS, SSRF, etc.)
  - MEDIUM: Library no longer maintained
- **Detection Method:** Verify package versions, cross-reference CVE databases

---

## Panel 4: Performance Analyst

> N+1 queries, memory leaks, O(n²) algorithms, bundle size

### Check Items

#### 4.1 N+1 Query Problem

- **Description:** DB queries executed repeatedly inside loops
- **Severity criteria:**
  - HIGH: DB queries inside loop grow proportionally to list size
  - MEDIUM: Potential N+1 from ORM lazy loading
  - LOW: N is small and fixed (< 10)
- **Detection Method:** Detect DB/API call patterns inside loops, `ast-grep` loop + query pattern

#### 4.2 Inefficient Algorithm Complexity

- **Description:** O(n²) or worse algorithms used on large datasets
- **Severity criteria:**
  - CRITICAL: O(n³)+ algorithm on production data (possible system outage)
  - HIGH: O(n²) nested loops (where n can be large)
  - MEDIUM: O(n²) but n is limited (< 1000)
  - LOW: More efficient alternative exists but current is sufficient
- **Detection Method:** Analyze nested loop patterns, estimate data size

#### 4.3 Potential Memory Leak

- **Description:** References not released, preventing garbage collection
- **Severity criteria:**
  - CRITICAL: Event listener/subscription not unsubscribed (OOM on long-running process)
  - HIGH: Closure retaining large scope, unbounded cache growth
  - MEDIUM: Potential issue from not using WeakRef/WeakMap
- **Detection Method:** Verify event subscribe/unsubscribe pairs, check cache size limits

#### 4.4 Unnecessary Re-rendering/Recomputation

- **Description:** Missing memoization, unnecessary state updates
- **Severity criteria:**
  - HIGH: Expensive computation repeated on every render
  - MEDIUM: Child re-renders from missing useMemo/useCallback
  - LOW: Minor optimization opportunity
- **Detection Method:** Analyze state/rendering patterns in React components

#### 4.5 Bundle Size Impact

- **Description:** Large library imports, tree-shaking incompatible patterns
- **Severity criteria:**
  - HIGH: Full library import (`import _ from 'lodash'`)
  - MEDIUM: Dynamic import (lazy loading) not utilized
  - LOW: Lighter alternative exists
- **Detection Method:** Analyze import statements, check library sizes

#### 4.6 Inefficient I/O Patterns

- **Description:** Serial I/O that could be parallelized, unnecessary I/O repetition
- **Severity criteria:**
  - HIGH: Parallelizable I/O executed serially (`await` serial chains)
  - MEDIUM: Batchable API calls executed individually
  - LOW: Caching possible but not applied
- **Detection Method:** `ast-grep` async/await serial pattern detection

---

## Panel 5: Structure Critic

> SOLID violations, cohesion/coupling, testability

### Check Items

#### 5.1 SRP Violation (Single Responsibility Principle)

- **Description:** Class/module must change for multiple reasons
- **Severity criteria:**
  - HIGH: Class with 5+ distinct responsibilities (God Class)
  - MEDIUM: 2–4 distinguishable responsibilities mixed together
  - LOW: Responsibilities slightly ambiguous but separable
- **Detection Method:** Check public method count via `serena get_symbols_overview`, classify responsibility areas

#### 5.2 OCP Violation (Open-Closed Principle)

- **Description:** Adding new features requires modifying existing code
- **Severity criteria:**
  - HIGH: switch/if-else chains used for type dispatch (modification needed per new type)
  - MEDIUM: Pattern of direct modification without extension points
  - LOW: Could improve with Strategy pattern, but current scale is appropriate
- **Detection Method:** `ast-grep` switch/if-else chain patterns, detect type dispatch

#### 5.3 LSP Violation (Liskov Substitution Principle)

- **Description:** Subtype violates the contract of its base type
- **Severity criteria:**
  - HIGH: Override method changes preconditions/postconditions
  - MEDIUM: Empty method override (ignoring functionality)
  - LOW: Return type subtly differs from expectation
- **Detection Method:** Analyze inheritance hierarchy, compare override methods

#### 5.4 ISP Violation (Interface Segregation Principle)

- **Description:** Class depends on interface methods it does not use
- **Severity criteria:**
  - HIGH: Interface with 10+ methods (fat interface)
  - MEDIUM: Implementing class has empty method implementations
  - LOW: Interface could be split but current scale is appropriate
- **Detection Method:** Check interface method count, detect empty methods in implementing classes

#### 5.5 DIP Violation (Dependency Inversion Principle)

- **Description:** High-level module directly depends on low-level implementation
- **Severity criteria:**
  - HIGH: `new ConcreteClass()` created directly in business logic
  - MEDIUM: Depending on concrete class without interface
  - LOW: Dependency injection possible but unnecessary in current structure
- **Detection Method:** Import analysis (check inward → outward dependency direction), detect constructor patterns

#### 5.6 Low Cohesion / High Coupling

- **Description:** Unrelated features grouped in one module, or excessive dependencies between modules
- **Severity criteria:**
  - HIGH: Changing one module requires modifying 5+ modules (high coupling)
  - MEDIUM: Methods within a module operate on different data (low cohesion)
  - LOW: Slightly high inter-module dependencies
- **Detection Method:** Analyze reference relationships via `serena find_referencing_symbols`

#### 5.7 Testability Defect

- **Description:** Code structure makes unit testing difficult
- **Severity criteria:**
  - HIGH: Dependency injection impossible, depends on global state, side effects cannot be isolated
  - MEDIUM: Structure requires excessive mocking
  - LOW: Testable without helpers but inconvenient
- **Detection Method:** Analyze constructor/function parameters, detect global state access

---

## Panel 6: Architecture Reviewer

> Layer separation, circular dependencies, API contracts

### Check Items

#### 6.1 Layer Boundary Violation

- **Description:** Inner layer directly references outer layer (Clean Architecture violation)
- **Severity criteria:**
  - CRITICAL: Domain layer directly imports framework/infrastructure
  - HIGH: Use case layer references UI/presentation layer
  - MEDIUM: Adapter layer directly references another adapter
- **Detection Method:** Import path analysis, verify dependency direction per layer

#### 6.2 Circular Dependency

- **Description:** Circular reference in the form Module A → B → C → A
- **Severity criteria:**
  - CRITICAL: Circular dependency among 3+ modules (system complexity explosion)
  - HIGH: Circular dependency between 2 modules
  - MEDIUM: Indirect circular dependency (can be circumvented via interfaces)
- **Detection Method:** Bidirectional check via `serena find_referencing_symbols`, import graph analysis

#### 6.3 API Contract Mismatch

- **Description:** Mismatch between interface and implementation, difference between documentation and actual behavior
- **Severity criteria:**
  - HIGH: Public API behaves differently from documentation/types
  - MEDIUM: Inconsistent error response format, inconsistent API design
  - LOW: No API versioning
- **Detection Method:** Compare type definitions with implementation, check API endpoint consistency

#### 6.4 Lack of Separation of Concerns

- **Description:** Business logic, data access, and presentation logic are mixed together
- **Severity criteria:**
  - HIGH: Business logic directly implemented in controller/handler
  - MEDIUM: Data access logic included in service layer
  - LOW: Domain logic included in utility functions
- **Detection Method:** Classify code by layer, verify business logic placement

#### 6.5 Configuration/Environment Management Defect

- **Description:** Environment-specific settings hardcoded in code, no configuration validation
- **Severity criteria:**
  - HIGH: Environment branching directly hardcoded in production code
  - MEDIUM: Environment variables not used, no config file validation
  - LOW: Default values not set
- **Detection Method:** Search for environment branching patterns, analyze configuration loading code

#### 6.6 Scalability Constraint

- **Description:** Current architecture makes horizontal scaling or feature addition difficult
- **Severity criteria:**
  - HIGH: State stored on local filesystem (horizontal scaling impossible)
  - MEDIUM: Overuse of singleton pattern, global state dependency
  - LOW: Refactoring may be needed for future scaling
- **Detection Method:** Analyze state management patterns, detect singletons/global variables
