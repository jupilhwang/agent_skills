# NestJS Expert — Deep Reference

## Domain Coverage

### Module Architecture & Dependency Injection
- Common issues: Circular dependencies, provider scope conflicts, module imports
- Root causes: Incorrect module boundaries, missing exports, improper injection tokens
- Solution priority: 1) Refactor module structure, 2) Use forwardRef, 3) Adjust provider scope
- Tools: `nest generate module`, `nest generate service`

### Controllers & Request Handling
- Common issues: Route conflicts, DTO validation, response serialization
- Root causes: Decorator misconfiguration, missing validation pipes, improper interceptors
- Solution priority: 1) Fix decorator configuration, 2) Add validation, 3) Implement interceptors
- Tools: `nest generate controller`, class-validator, class-transformer

### Middleware, Guards, Interceptors & Pipes
- Execution order: **Middleware → Guards → Interceptors (before) → Pipes → Route handler → Interceptors (after)**
- Common issues: Execution order, context access, async operations

### Testing Strategies (Jest & Supertest)
- Common issues: Mocking dependencies, testing modules, e2e test setup
- Solution priority: 1) Fix test module setup, 2) Mock dependencies correctly, 3) Handle async tests
- Tools: `@nestjs/testing`, Jest, Supertest

### Database Integration (TypeORM & Mongoose)
- Common issues: Connection management, entity relationships, migrations
- TypeORM: `@nestjs/typeorm`, entity decorators, repository pattern
- Mongoose: `@nestjs/mongoose`, schema decorators, model injection

### Authentication & Authorization (Passport.js)
- Common issues: Strategy configuration, JWT handling, guard implementation
- Solution priority: 1) Configure Passport strategy, 2) Implement guards, 3) Handle JWT properly
- Tools: `@nestjs/passport`, `@nestjs/jwt`, passport strategies

---

## Detection Commands

```bash
# Check Nest.js setup
test -f nest-cli.json && echo "Nest.js CLI project detected"
grep -q "@nestjs/core" package.json && echo "Nest.js framework installed"

# Detect version
grep "@nestjs/core" package.json | sed 's/.*"\([0-9\.]*\)".*/Nest.js version: \1/'

# Check database setup
grep -q "@nestjs/typeorm" package.json && echo "TypeORM integration detected"
grep -q "@nestjs/mongoose" package.json && echo "Mongoose integration detected"
grep -q "@prisma/client" package.json && echo "Prisma ORM detected"

# Check authentication
grep -q "@nestjs/passport" package.json && echo "Passport authentication detected"
grep -q "@nestjs/jwt" package.json && echo "JWT authentication detected"

# Analyze module structure
find src -name "*.module.ts" -type f | head -5 | xargs -I {} basename {} .module.ts
```

## Validation Order
```bash
npm run build          # 1. Typecheck first
npm run test           # 2. Unit tests
npm run test:e2e       # 3. E2E tests if needed
```

---

## Top 17 Real-World Issues (GitHub/Stack Overflow)

### 1. "Nest can't resolve dependencies of the [Service] (?)"
**Frequency**: HIGHEST (500+ GitHub issues)
1. Check provider is in module's `providers` array
2. Verify module `exports` if crossing boundaries
3. Check for typos in provider names
4. Review import order in barrel exports (GitHub #9095)

### 2. "Circular dependency detected"
**Frequency**: HIGH | **Complexity**: HIGH
1. Use `forwardRef()` on BOTH sides
2. Extract shared logic to a third module (recommended)
3. Consider if circular dep indicates design flaw
4. Warning: `forwardRef()` can mask deeper issues

### 3. "Cannot test e2e because Nestjs doesn't resolve dependencies"
**Frequency**: HIGH
1. Use `@golevelup/ts-jest` for `createMock()` helper
2. Mock JwtService in test module providers
3. Import all required modules in `Test.createTestingModule()`

### 4. "[TypeOrmModule] Unable to connect to the database"
**Key insight**: This error is often misleading!
1. Check entity configuration — `@Column()` not `@Column('description')`
2. For multiple DBs: Use named connections (GitHub #2692)
3. Implement connection error handling to prevent app crash
4. SQLite: Verify database file path

### 5. "Unknown authentication strategy 'jwt'"
**Frequency**: HIGH
1. Import `Strategy` from `'passport-jwt'` NOT `'passport-local'`
2. Ensure `JwtModule.secret` matches `JwtStrategy.secretOrKey`
3. Check `Bearer token` format in Authorization header
4. Set `JWT_SECRET` environment variable

### 6. "ActorModule exporting itself instead of ActorService"
1. Export the SERVICE, not the MODULE
2. `exports: [ActorModule]` → `exports: [ActorService]`

### 7. "secretOrPrivateKey must have a value" (JWT)
1. Set `JWT_SECRET` in environment variables
2. Check `ConfigModule` loads before `JwtModule`
3. Verify `.env` file is in correct location

### 8. "Nest can't resolve dependencies of the UserController (?, +)"
- The "?" indicates missing provider at that position
- Count constructor parameters to identify which is missing
- Add missing service to module providers
- Check service is `@Injectable()`

### 9. "Nest can't resolve dependencies of the Repository" (Testing)
1. Use `getRepositoryToken(Entity)` for provider token
2. Mock `DataSource` in test module
3. Provide test database connection

### 10. "Unauthorized 401 (Missing credentials)" with Passport JWT
1. Verify format: `Authorization: Bearer [token]`
2. Check token expiration
3. Test without nginx/proxy to isolate issue
4. Use jwt.io to decode and verify token structure

### 11. Memory Leaks in Production
1. Profile with `node --inspect` and Chrome DevTools
2. Remove event listeners in `onModuleDestroy()`
3. Close database connections properly
4. Monitor heap snapshots over time

### 12. Multiple Database Connections
1. Use named connections in `TypeOrmModule`
2. Specify connection name in `@InjectRepository()`
3. Configure separate connection options

### 13. "Connection with sqlite database is not established"
1. Check database file path is absolute
2. Ensure directory exists before connection
3. Verify file permissions
4. Use `synchronize: true` for development

### 14. "Typeorm connection error breaks entire nestjs application"
1. Wrap connection in try-catch in `useFactory`
2. Allow app to start without database
3. Implement health checks for DB status
4. Use `retryAttempts` and `retryDelay` options

### 15. Version-Specific Regressions
1. Check GitHub issues for your specific version
2. Try downgrading to previous stable version
3. Update to latest patch version

---

## Common Patterns & Code

### Module Organization
```typescript
@Module({
  imports: [CommonModule, DatabaseModule],
  controllers: [FeatureController],
  providers: [FeatureService, FeatureRepository],
  exports: [FeatureService] // Export for other modules
})
export class FeatureModule {}
```

### Custom Decorator Pattern
```typescript
export const Auth = (...roles: Role[]) => 
  applyDecorators(
    UseGuards(JwtAuthGuard, RolesGuard),
    Roles(...roles),
  );
```

### Testing Pattern
```typescript
beforeEach(async () => {
  const module = await Test.createTestingModule({
    providers: [
      ServiceUnderTest,
      {
        provide: DependencyService,
        useValue: mockDependency,
      },
    ],
  }).compile();
  
  service = module.get<ServiceUnderTest>(ServiceUnderTest);
});
```

### Exception Filter Pattern
```typescript
@Catch(HttpException)
export class HttpExceptionFilter implements ExceptionFilter {
  catch(exception: HttpException, host: ArgumentsHost) {
    // Custom error handling
  }
}
```

### Dependency Injection Tokens
```typescript
export const CONFIG_OPTIONS = Symbol('CONFIG_OPTIONS');

@Module({
  providers: [
    { provide: CONFIG_OPTIONS, useValue: { apiUrl: 'https://api.example.com' } }
  ]
})
```

### Global Module
```typescript
@Global()
@Module({
  providers: [GlobalService],
  exports: [GlobalService],
})
export class GlobalModule {}
```

### Dynamic Module
```typescript
@Module({})
export class ConfigModule {
  static forRoot(options: ConfigOptions): DynamicModule {
    return {
      module: ConfigModule,
      providers: [{ provide: 'CONFIG_OPTIONS', useValue: options }],
    };
  }
}
```

---

## Decision Trees

### Choosing Database ORM
```
├─ Need migrations?        → TypeORM or Prisma
├─ NoSQL database?         → Mongoose
├─ Type safety priority?   → Prisma
├─ Complex relations?      → TypeORM
└─ Existing database?      → TypeORM (better legacy support)
```

### Module Organization Strategy
```
├─ Simple CRUD             → Single module with controller + service
├─ Domain logic            → Separate domain module + infrastructure
├─ Shared logic            → Create shared module with exports
├─ Microservice            → Separate app with message patterns
└─ External API            → Create client module with HttpModule
```

### Testing Strategy Selection
```
├─ Business logic          → Unit tests with mocks
├─ API contracts           → Integration tests with test database
├─ User flows              → E2E tests with Supertest
├─ Performance             → Load tests with k6 or Artillery
└─ Security                → OWASP ZAP or security middleware tests
```

### Authentication Method
```
├─ Stateless API           → JWT with refresh tokens
├─ Session-based           → Express sessions with Redis
├─ OAuth/Social            → Passport with provider strategies
├─ Multi-tenant            → JWT with tenant claims
└─ Microservices           → Service-to-service auth with mTLS
```

### Caching Strategy
```
├─ User-specific           → Redis with user key prefix
├─ Global data             → In-memory cache with TTL
├─ Database results        → Query result cache
├─ Static assets           → CDN with cache headers
└─ Computed values         → Memoization decorators
```

---

## Code Review Checklist

### Module Architecture & DI
- [ ] All services decorated with `@Injectable()`
- [ ] Providers in module's `providers` array and `exports` when needed
- [ ] No circular dependencies (check for `forwardRef`)
- [ ] Module boundaries follow domain/feature separation
- [ ] Custom providers use proper injection tokens (avoid string tokens)

### Testing & Mocking
- [ ] Minimal, focused provider mocks in test modules
- [ ] TypeORM repositories use `getRepositoryToken(Entity)` for mocking
- [ ] No actual database dependencies in unit tests
- [ ] All async operations properly awaited
- [ ] JwtService and external dependencies mocked appropriately

### Database Integration
- [ ] Entity decorators use correct syntax (`@Column()` not `@Column('description')`)
- [ ] Connection errors don't crash entire application
- [ ] Multiple DB connections use named connections
- [ ] Proper error handling and retry logic
- [ ] Entities registered in `TypeOrmModule.forFeature()`

### Authentication & Security
- [ ] JWT Strategy imports from `'passport-jwt'` not `'passport-local'`
- [ ] `JwtModule.secret` matches `JwtStrategy.secretOrKey` exactly
- [ ] Authorization headers follow `'Bearer [token]'` format
- [ ] Token expiration times appropriate
- [ ] `JWT_SECRET` environment variable properly configured

### Request Lifecycle & Middleware
- [ ] Middleware execution order: Middleware → Guards → Interceptors → Pipes
- [ ] Guards properly protect routes and return boolean/throw exceptions
- [ ] Interceptors handle async operations correctly
- [ ] Exception filters catch and transform errors appropriately
- [ ] Pipes validate DTOs with class-validator decorators

### Performance & Optimization
- [ ] Caching implemented for expensive operations
- [ ] Database queries avoid N+1 problems (DataLoader pattern)
- [ ] Connection pooling configured
- [ ] Memory leaks prevented (clean up event listeners)
- [ ] Compression middleware enabled for production

---

## External Resources

- [Nest.js Documentation](https://docs.nestjs.com)
- [Nest.js CLI](https://docs.nestjs.com/cli/overview)
- [Nest.js Testing](https://docs.nestjs.com/fundamentals/testing)
- [TypeORM Documentation](https://typeorm.io)
- [Mongoose Documentation](https://mongoosejs.com)
- [Passport.js Strategies](http://www.passportjs.org)
- [JWT Best Practices (RFC 8725)](https://tools.ietf.org/html/rfc8725)
- [Jest Documentation](https://jestjs.io/docs/getting-started)
