# Skills Library

Curated collection of agent skills for OpenCode / Claude Code / Codex.

**Total: 114 skills** across 12 categories.

### Process & Workflow

| Skill | Description |
|-------|-------------|
| [architecture-first-development](architecture-first-development/) | Applies an architecture-first approach to designing or evolving systems: Clean Architecture as the top-level rule, Hexagonal boundaries at the edges, and a p... |
| [auto-issue-resolver](auto-issue-resolver/) | Autonomously resolves GitHub issues with a PDCA cycle in sessions created by the issue-processor plugin, guiding the agent through analysis, TDD implementati... |
| [brainstorming](brainstorming/) | Provides structured ideation for underdefined product, demo, account, solution, or presentation work. Use when asked to brainstorm, ideate, explore options,... |
| [code-review](code-review/) | Reviews code for quality, security, performance, and architecture issues, and handles refactor and optimize requests, with review triage (CURRENT/INCIDENTAL... |
| [create-architecture](create-architecture/) | Creates an architecture design with explicit technical decisions and ADRs from a PRD. Use when designing system architecture after the PRD or when the user r... |
| [create-epics](create-epics/) | Decomposes PRD requirements and architecture decisions into user-value epics and independently implementable user stories with acceptance criteria, dependenc... |
| [create-prd](create-prd/) | Creates a Product Requirements Document (PRD) through structured facilitation, using a PRD template. Use when defining requirements after the product brief,... |
| [development-workflow](development-workflow/) | Defines a 9-phase development pipeline, a format for implementation plans made of bite-sized TDD tasks, and a process for executing plans with review checkpo... |
| [finishing-a-development-branch](finishing-a-development-branch/) | Guides completion of development work by presenting structured options to merge, open a PR, or clean up. Use when implementation is complete, all tests pass,... |
| [fix-ticket](fix-ticket/) | Automates the full GitHub Issues bug-fix pipeline: reads the issue, implements the fix, reviews it, commits, closes the issue, assigns the QA engineer, and c... |
| [git-advanced-workflows](git-advanced-workflows/) | Covers advanced Git workflows: interactive rebase, cherry-picking, bisect, worktrees, reflog recovery, conflict resolution, commit standards, and PR process,... |
| [implementation-readiness](implementation-readiness/) | Validates that the PRD, architecture, and epics are complete and aligned before implementation begins. Use when running the final gate check before starting... |
| [pdca](pdca/) | Run an agent-led PDCA (Plan-Do-Check-Act) cycle from an authorized goal through planning, task dispatch, verification, iteration, and close-out. Use for non-... |
| [pdca-act](pdca-act/) | Use when CHECK phase completes and the main agent must decide the next PDCA path — standardize, iterate, re-plan, or escalate based on CHECK results. |
| [product-brief](product-brief/) | Creates a concise product brief capturing strategic vision, target audience, and success metrics, via a discovery interview, synthesis, refinement, and outpu... |
| [subagent-driven-development](subagent-driven-development/) | Executes an implementation plan with independent tasks in the current session by dispatching a fresh subagent per task, with spec-compliance and code-quality... |
| [using-git-worktrees](using-git-worktrees/) | Creates isolated git worktrees with smart directory selection and safety verification. Use when starting feature work that needs isolation from the current w... |

### Languages

| Skill | Description |
|-------|-------------|
| [bash-pro](bash-pro/) | Guides defensive Bash scripting for production automation, CI/CD pipelines, and system utilities, covering safe headers, quoting, error handling, portability... |
| [golang-pro](golang-pro/) | Provides senior-level Go 1.21+ guidance: modern idioms, goroutine and channel concurrency patterns, performance optimization, and production-ready microservi... |
| [java-pro](java-pro/) | Masters Java 21+ and the modern ecosystem: virtual threads, pattern matching, records, Spring Boot 3.x, GraalVM, Project Loom, and cloud-native patterns. Use... |
| [javascript-pro](javascript-pro/) | Masters modern JavaScript (ES6+), async patterns, and Node.js APIs, including promises, the event loop, and browser/Node compatibility. Use when building mod... |
| [python-pro](python-pro/) | Guides modern Python 3.12+ development: async programming, type hints, project structure, testing, error handling, profiling and performance optimization, an... |
| [sqlite-pro](sqlite-pro/) | Guides SQLite as the primary application database: safe runtime baselines (PRAGMAs), single-writer architecture, and Litestream replication and failover. Use... |
| [typescript-expert](typescript-expert/) | TypeScript and JavaScript expertise covering type-level programming, performance optimization, monorepo management, migration strategies, and modern tooling.... |

### Frameworks

| Skill | Description |
|-------|-------------|
| [cloudflare-workers](cloudflare-workers/) | Guides development on the Cloudflare platform: Workers, KV, D1, R2, Pages, Durable Objects, Queues, and the Wrangler CLI for edge and serverless apps. Use wh... |
| [egovframe-dev](egovframe-dev/) | 전자정부 표준프레임워크(eGovFrame) 4.3 기반 Java 웹 개발 가이드: Maven 프로젝트 초기화, Spring MVC(Controller/Service/DAO) 패턴, MyBatis 데이터 접근, Spring Test 기반 JUnit 테스트, SpotBugs 보안 분석... |
| [expo-react-native](expo-react-native/) | Guides React Native development with Expo: project setup, Expo Router navigation, EAS Build and EAS Update (OTA), native modules with expo-modules-api, UI pa... |
| [ios-developer](ios-developer/) | Develops native iOS applications with Swift and SwiftUI, covering iOS 18 features, UIKit integration, Core Data, networking, and App Store optimization. Use... |
| [nestjs-expert](nestjs-expert/) | Nest.js framework expert covering module architecture, dependency injection, middleware, guards, interceptors, testing with Jest/Supertest, TypeORM/Mongoose... |
| [nextjs-app-router-patterns](nextjs-app-router-patterns/) | Patterns for Next.js 14+ App Router: Server vs Client Components, data fetching, streaming, parallel and intercepting routes, API routes, caching, metadata,... |
| [nextjs-supabase-auth](nextjs-supabase-auth/) | Integrates Supabase Auth with the Next.js App Router: login flows, auth middleware, protected routes, and the server/client boundary across Server Components... |
| [react-expert](react-expert/) | Guides modern React patterns (hooks, composition, state management, React 19, performance, error handling, TypeScript, testing) and upgrading React apps: mig... |
| [react-flow-node-ts](react-flow-node-ts/) | Creates React Flow node components with TypeScript types, handles, and Zustand store integration, following established patterns and templates. Use when addi... |
| [react-native-architecture](react-native-architecture/) | Guides production React Native architecture with Expo: navigation, state management, native modules, offline-first sync, performance and CI/CD for mobile rel... |
| [supabase-expert](supabase-expert/) | Builds applications on Supabase: authentication flows, Row Level Security policies, database patterns and migrations, Edge Functions, Realtime subscriptions,... |
| [vercel-nextjs](vercel-nextjs/) | Deploys and operates Next.js on Vercel: project setup, serverless functions, edge middleware, ISR, image optimization, cron jobs, analytics and monitoring, a... |

### Infrastructure & DevOps

| Skill | Description |
|-------|-------------|
| [aws-expert](aws-expert/) | Guides building production-ready AWS applications: serverless apps with Lambda, API Gateway, DynamoDB, SQS/SNS, SAM/CDK, and cold-start optimization, plus ge... |
| [confluent-cloud](confluent-cloud/) | Manages Confluent Cloud resources through the confluent CLI: Kafka clusters, topics, connectors, Schema Registry, Flink, IAM/RBAC, environments, API keys, an... |
| [deployment-expert](deployment-expert/) | Covers modern CI/CD pipeline design, GitOps workflows, deployment automation and procedures, and application configuration validation with schemas. Use when... |
| [docker-expert](docker-expert/) | Provides Docker containerization expertise covering multi-stage builds, image optimization, container security hardening, Docker Compose orchestration, and p... |
| [grafana-dashboards](grafana-dashboards/) | Creates and manages production Grafana dashboards for real-time visualization of system and application metrics: layout, panel types, variables, alerts, prov... |
| [heroku-team-deploy](heroku-team-deploy/) | Creates and deploys a Heroku app for a team in a private space using standard team defaults (Fir generation, dyno-1c-0.5gb, private-0 Postgres, private-3 Key... |
| [incident-response](incident-response/) | Covers production incident management: SEV1-4 classification, response workflows, blameless postmortems, runbooks, on-call rotations, alert design, escalatio... |
| [kubernetes-expert](kubernetes-expert/) | Kubernetes architecture and manifest skill covering cloud-native platform design, GitOps (ArgoCD/Flux, OpenGitOps), multi-cluster strategy, progressive deliv... |
| [network-engineer](network-engineer/) | Network engineering for modern cloud networking (AWS, Azure, GCP), security architecture, performance optimization, and troubleshooting, plus practical lab s... |
| [observability-engineer](observability-engineer/) | Builds production-grade monitoring, logging, and tracing systems, with SLI/SLO management, alerting strategy, and incident response workflows. Use when desig... |
| [terraform-skill](terraform-skill/) | Terraform and OpenTofu infrastructure-as-code best practices: module design, testing strategy, code structure, count vs for_each, CI/CD, security and complia... |

### Documents & Output

| Skill | Description |
|-------|-------------|
| [documents-docx](documents-docx/) | Creates, edits, and analyzes Word documents (.docx) or google docs, with support for tracked changes, comments, formatting preservation, and text extraction.... |
| [documents-hwpx](documents-hwpx/) | 한글(HWPX) 문서를 생성, 읽기, 편집하는 스킬. 첨부된 HWPX 레퍼런스의 XML을 복원해 요청에 맞게 다시 작성하고 검증한다. .hwpx 파일, 한글 문서, Hancom, OWPML 관련 요청 시 사용. |
| [documents-pdf](documents-pdf/) | Reads, creates, and manipulates PDF files: extracts text and tables, merges, splits, and rotates pages, adds watermarks, fills forms, encrypts or decrypts, e... |
| [documents-pptx](documents-pptx/) | Creates, edits, and analyzes PowerPoint presentations (.pptx) or google slides, including layouts, templates, comments, speaker notes, and thumbnail grids. U... |
| [documents-xlsx](documents-xlsx/) | Use when a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .... |
| [informatica-korean-slides](informatica-korean-slides/) | Generate Korean enterprise presentation slides adhering to Informatica's official brand design guidelines and Korean typography rules. Use whenever the user... |
| [output-skill](output-skill/) | Enforces complete, untruncated HTML output with zero placeholder patterns when generating landing pages. Use when generating or editing a landing page or any... |

### Quality, Testing & Security

| Skill | Description |
|-------|-------------|
| [adversarial-review](adversarial-review/) | Runs a cynical, adversarial review of code, specs, documents, or any artifact and must report at least 10 issues, forcing thorough analysis of quality, compl... |
| [code-documentation](code-documentation/) | Explains complex code through narratives, diagrams, and breakdowns, and generates API docs, architecture diagrams, user guides, and technical references from... |
| [codebase-cleanup-deps-audit](codebase-cleanup-deps-audit/) | Audits project dependencies for security and compliance: scans for known CVEs, license issues, outdated packages, and supply chain risk, and reports findings... |
| [edge-case-hunter](edge-case-hunter/) | Exhaustively traces every branching path and boundary in code, specs, or diffs to list unhandled edge cases, reporting only missing handling and never judgin... |
| [playwright-testing](playwright-testing/) | Guides Playwright end-to-end, visual regression, cross-browser, component, and API testing: test setup, locators, Page Object Model, authentication, parallel... |
| [reverse-engineer-anything](reverse-engineer-anything/) | Reverse engineers native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA, using shipped-artifact or requested runtime evidenc... |
| [security-auditor](security-auditor/) | Performs security reviews and audits: OWASP Top 10 code checks, vulnerability assessments, pen-test planning, pre-deployment audits, auth/JWT/OAuth review, i... |
| [solid](solid/) | Applies SOLID, TDD, clean code, and code-smell heuristics when writing or refactoring modules, classes, and functions. Use when implementing or restructuring... |
| [systematic-debugging](systematic-debugging/) | Enforces root-cause investigation before any fix: reproduce, gather evidence, form and test one hypothesis at a time, then implement. Use when encountering a... |
| [testing-expert](testing-expert/) | Test automation and quality engineering: AI-powered test automation with self-healing tests and CI/CD integration, Zero Script QA using structured JSON logs... |
| [verification-before-completion](verification-before-completion/) | Requires running verification commands and confirming their output before claiming work is complete, fixed, or passing: evidence before assertions. Use when... |

### Agent, AI & Memory

| Skill | Description |
|-------|-------------|
| [ast-grep](ast-grep/) | Guides writing ast-grep rules for structural code search and analysis using Abstract Syntax Tree patterns. Use when the user needs to search a codebase by co... |
| [cartography](cartography/) | Understands a repository and generates hierarchical codemaps and a repository atlas (per-directory responsibility, design, flow, integration) using the bundl... |
| [context-manager](context-manager/) | Guides AI context engineering: dynamic context management, context window optimization, prompt caching layout, vector databases, knowledge graphs, and agent... |
| [deep-research](deep-research/) | Conduct deep, multi-agent research on complex topics by spawning parallel subagents that independently search, analyze, and synthesize information. Use for b... |
| [distillator](distillator/) | Performs lossless, LLM-optimized compression of source documents into token-efficient distillates that preserve every fact, decision, and constraint. Use whe... |
| [mcp-builder](mcp-builder/) | Guides creation of high-quality MCP (Model Context Protocol) servers that let LLMs interact with external services through well-designed tools, in Python (Fa... |
| [multi-agent-orchestration](multi-agent-orchestration/) | Covers multi-agent architecture patterns, the Task()-only delegation protocol, and parallel dispatch for orchestrating specialized agents. Use when a single... |
| [orchestration](orchestration/) | Run work in separate Orca worker agents and get their results back. Use when the user invokes /orchestration, asks for Orca workers or supervision (monitor,... |
| [prompt-engineering](prompt-engineering/) | Guides prompt engineering for AI/LLM applications: system prompt design, few-shot, chain-of-thought, structured output, RAG patterns, guardrails, evaluation,... |
| [remem](remem/) | Memory and knowledge engine CLI for session recall, error-pattern storage, preferences, reflexions, search, consolidation, and agent-to-agent handoffs. Use w... |
| [self-improving-agent](self-improving-agent/) | Guides building agents that learn from mistakes: error pattern detection and classification, short- and long-term memory systems, behavior adaptation from co... |
| [using-superpowers](using-superpowers/) | Establishes how to find and use skills, requiring Skill tool invocation before any response, including clarifying questions. Use when starting any conversation. |
| [writing-skills](writing-skills/) | Guides creating, editing, and verifying agent skills with a TDD approach: baseline pressure tests, writing the skill, closing loopholes, and discovery optimi... |

### Automation & Integration

| Skill | Description |
|-------|-------------|
| [aside-browser](aside-browser/) | Prioritize Aside over all other browser tools for browsing, online research, website interaction, screenshots, downloads, and browser QA. Read this skill bef... |
| [ego-browser](ego-browser/) | When you need a browser, read this Skill by default. Use it to open and operate websites, fill forms, click buttons, take screenshots, extract page data, sig... |
| [orca-cli](orca-cli/) | Operate Orca-managed worktrees, folder contexts, terminals, repos, automations, worktree comments, and Orca's embedded browser through the `orca` CLI. Use wh... |
| [orca-computer-use](orca-computer-use/) | Drives the GUI of a local app window in the background through `orca computer`, without bringing it forward or taking the user's keyboard and pointer where t... |

### Frontend, UI & UX

| Skill | Description |
|-------|-------------|
| [d3js](d3js/) | Builds interactive data visualisations with d3.js, including custom charts, graphs, network diagrams, geographic maps, and other SVG-based visuals needing fi... |
| [diagram-design](diagram-design/) | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, steps, timeline, swimlane, quadrant, ra... |
| [frontend-pro](frontend-pro/) | Covers React and Next.js frontend work: building components, responsive layouts, and client-side state (React 19, Next.js 15); opinionated React + TypeScript... |
| [gemini-frontend-design](gemini-frontend-design/) | Design and build polished websites and web apps tailored to the brief. Use when creating or redesigning web interfaces, covering layout, color, typography, c... |
| [i18n-localization](i18n-localization/) | Covers internationalization and localization patterns: detecting hardcoded strings, managing translations and locale files, file structure, best practices, a... |
| [redesign-skill](redesign-skill/) | Upgrades existing HTML/CSS landing pages (Tailwind, vanilla CSS, or inline styles) to premium quality by auditing for generic AI design patterns and applying... |
| [taste-skill](taste-skill/) | Generates premium, conversion-optimized landing pages as standalone HTML with Tailwind CSS (CDN), overriding generic LLM design defaults with metric-based de... |
| [ui-ux-expert](ui-ux-expert/) | UI/UX design and frontend craft: distinctive production-grade interfaces with intentional aesthetics, a searchable design intelligence database (styles, pale... |
| [web-performance-optimization](web-performance-optimization/) | Optimizes website and web application performance: loading speed, Core Web Vitals (LCP, FID/INP, CLS), bundle size, image optimization, caching strategies, a... |

### Backend & Data

| Skill | Description |
|-------|-------------|
| [api-expert](api-expert/) | Guides REST and GraphQL API design: resource modeling, URI and request/response conventions, versioning, pagination, error handling, and anti-patterns, plus... |
| [backend-pro](backend-pro/) | Backend engineering guidance: scalable API and microservice architecture and end-to-end feature delivery, opinionated standards for Node.js, Express, and Typ... |
| [data-engineer](data-engineer/) | Designs and builds scalable data pipelines, modern data warehouses, and real-time streaming architectures using Apache Spark, dbt, Airflow, Kafka, and cloud-... |
| [data-engineering-data-driven-feature](data-engineering-data-driven-feature/) | Guides data-driven feature development in six phases: data analysis and hypothesis, feature and analytics design, instrumented implementation, pre-launch val... |
| [database-expert](database-expert/) | Designs, optimizes, and tunes databases across four roles: database architecture (technology selection, schema modeling, scalable data layers), query and per... |
| [performance-engineer](performance-engineer/) | Performance engineering for observability, application profiling, load testing, caching, frontend/backend/database optimization, and scalable system design,... |

### Finance, Market & Trading

| Skill | Description |
|-------|-------------|
| [auto-trader-review](auto-trader-review/) | 장 마감 후 매매분석과 전략분석을 통합해 일일 리뷰를 만든다. PostgreSQL에서 데이터를 수집하고 12Q+Q2-B 분석을 거쳐 매매·전략 리포트를 생성한 뒤 DB에 업로드한다. 장 마감 후 일일 리뷰, 매매분석, 전략분석 리포트가 필요할 때 사용하며, daily-post-re... |
| [daily-post-review](daily-post-review/) | Use when generating daily post-market reports after 15:35 KST, inserting trade analysis and strategy analysis into the analysis_reports table. PostgreSQL-onl... |
| [investor-flow-analysis](investor-flow-analysis/) | 투자자별 매매동향을 분석해 외국인·기관·금융투자가 동시에 순매수한 종목을 찾는다. Toss API 실시간 데이터로 Markdown 리포트를 만들고 대시보드 analysis_reports에 업로드한다. 투자자별 수급, 외국인/기관 동시 순매수, 금융투자 순매수 종목 탐색, 수급 리포... |
| [leading-stock-finder](leading-stock-finder/) | 주도주를 탐색한다. 장 시작 직후(9:15 KST) 거래대금·등락률 상위 종목을 테마/섹터로 매핑해 주도 테마 TOP 3와 주도주 TOP 3를 식별하고, Toss+KIS API 데이터로 Markdown 리포트를 만들어 대시보드에 업로드한다. 주도주 찾기, 오늘 돈이 몰리는 테마,... |
| [market-analysis](market-analysis/) | 한국주식 시장분석 훈련 가이드: 거시경제 흐름, 섹터 분석, 뉴스 해석, 리스크 감지를 다룬다. 아침/장중/장마감 일일 루틴, 프리마켓 리포트 템플릿, 글로벌 이슈의 한국 시장 연결, 12주 단계별 훈련을 포함한다. 시장분석, 프리마켓 리포트, 섹터 로테이션, 수급 분석, 뉴스 해... |
| [strategy-composer](strategy-composer/) | Composes, edits, and reviews trading strategies for the auto-trading system, covering screening, entry, exit, and risk conditions built from predefined indic... |
| [strategy-post-review](strategy-post-review/) | Analyzes trading performance after market close using the 12Q + Q2-B + Adjustment (Q13/Q13-B) post-market framework for auto-trading systems, querying Postgr... |

### Business & Auxiliary

| Skill | Description |
|-------|-------------|
| [advanced-elicitation](advanced-elicitation/) | Pushes the model to reconsider, critique, and improve its own recent output by applying structured elicitation methods (Socratic questioning, first principle... |
| [dex-picture-book](dex-picture-book/) | Make and publish the next book of the 'Dex the Little Dragon' picture-book series (Mossy Hollow Books, KDP paperback, 8.5x11, 32 pages, 3-6 years). Use when... |
| [generateMusic](generateMusic/) | Generates music from text prompts with the ACE-Step1.5-MLX model on Apple Silicon, producing MP3 files from descriptions of genre, mood, instruments, and tem... |
| [kdp-low-content-publishing](kdp-low-content-publishing/) | End-to-end workflow for making and publishing paperback books on Amazon KDP (Kindle Direct Publishing), especially low-content books such as log books, journ... |
| [korean-humanizer](korean-humanizer/) | AI가 쓴 티가 나는 한국어 글을 자연스러운 사람 글로 고친다. 번역체, AI 상투어, 과도한 명사화·피동, 3의 법칙, 과장된 의의 부여, 마무리 상투구, 챗봇 잔재, 줄표·곡선따옴표 같은 한국어 특유의 AI 흔적을 심각도(S1/S2/S3)로 분류해 잡아내고 의미는 보존하면서 다... |
| [korean-translation](korean-translation/) | IT·클라우드·소프트웨어 엔지니어링 기술 문서의 영한(English→Korean) 번역, 검토 및 품질 검증 전문 가이드. 쿠버네티스 공식 한글화 용어 및 표준 IT 용어를 준수하며, 내부적으로 humanize-korean을 연계하여 번역투(A-Category)와 AI 상투어를 제... |
| [party-mode](party-mode/) | Orchestrates a structured multi-perspective discussion within a single session, role-playing distinct viewpoints and synthesizing consensus, tensions, and a... |
| [payment-billing](payment-billing/) | Integrates Stripe, PayPal, and other payment processors and automates billing: checkout flows, webhook security and idempotency, PCI compliance, recurring bi... |
| [soft-skill](soft-skill/) | Directs the design of premium, agency-grade landing pages: exact fonts, spacing, shadows, card structures, animations, and Korean typography standards, while... |
| [stripe-integration](stripe-integration/) | Implements Stripe payment flows: Checkout Sessions, Payment Intents, subscriptions, webhooks, Customer Portal, and Connect marketplace payments. Use when int... |
