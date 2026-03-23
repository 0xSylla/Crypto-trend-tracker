---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
status: 'complete'
completedAt: '2026-03-21'
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/ux-design-specification.md', '_bmad-output/planning-artifacts/product-brief-Twitter-Bot-2026-03-20.md']
workflowType: 'architecture'
project_name: 'Twitter Bot'
user_name: 'Milord'
date: '2026-03-21'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**
33 functional requirements organized into 5 categories:
- **CT Scraping & Trend Detection (FR1-FR6):** Scheduled scraping of KOL accounts, CT-wide trend detection, content ranking, caching, fallback methods. Architecturally implies a pluggable scraping module with scheduler, cache layer, and scoring engine.
- **LLM Content Generation (FR7-FR12):** Generate comments, QTs, and originals with context summaries in varied tones, organized into morning/afternoon batches. Implies a multi-provider LLM adapter layer with prompt management and batch orchestration.
- **Review Dashboard (FR13-FR20):** Card-based Tinder-style UI with approve/edit/skip, copy-to-clipboard, content type badges, batch switching. Implies a React SPA that loads pre-generated batch data via REST API.
- **KOL List Management (FR21-FR24):** CRUD operations for tracked accounts with optional categorization. Standard database-backed CRUD via API endpoints.
- **System Health & Configuration (FR25-FR30):** Scrape status display, approval stats, manual scrape trigger, topic filtering, error reporting. Implies a status/metrics layer in the backend exposed via API.
- **Data & Storage (FR31-FR33):** Persist posts, suggestions, approvals, KOL list, and configuration. SQLite for V1 with migration path to PostgreSQL.

**Non-Functional Requirements:**
17 NFRs across 4 categories:
- **Performance (NFR1-5):** <100ms card interactions, <1s dashboard load, <5min batch generation, <2min scrape cycle, <50ms clipboard. Frontend must be decoupled from backend during review sessions.
- **Security (NFR6-9):** Env vars for credentials, no hardcoded secrets, SQLite not network-exposed, no sensitive logging. Standard security practices for a local tool.
- **Integration (NFR10-13):** Pluggable scraping module, multi-provider LLM with common interface, graceful rate limit and timeout handling. Key architectural driver: adapter pattern for both scraping and LLM layers.
- **Reliability (NFR14-17):** 95%+ daily batch success rate, cached data survives failures, clean crash recovery, auto-restart after reboot. Implies persistent scheduling and robust error handling.

**Scale & Complexity:**
- Primary domain: Full-stack web application (Python backend + React SPA)
- Complexity level: Medium
- Estimated architectural components: 8-10 (scraper, trend detector, LLM adapter, batch orchestrator, REST API, database layer, React SPA, scheduler, cache)

### Technical Constraints & Dependencies

- **Hardware:** Dell Latitude laptop — not suitable for local LLMs, must use remote API providers
- **Cost:** Minimal/free — free API tiers for LLM (Groq, OpenAI), no paid scraping services preferred
- **Runtime:** Local-first, runs on localhost. No cloud hosting for V1.
- **Tech stack:** Python backend (confirmed), TypeScript/React frontend (confirmed), SQLite database (confirmed)
- **Browser:** Chrome/Chromium only for V1
- **Solo developer:** Architecture must be simple enough for one person to build and maintain alongside a day job
- **SaaS-ready:** Code structure must support future migration to hosted multi-tenant platform

### Cross-Cutting Concerns Identified

1. **Pluggable providers** — Both scraping and LLM layers must support swappable implementations via adapter pattern. This is the most important architectural pattern in the system.
2. **Error handling & graceful degradation** — Every layer must fail gracefully: scraper fails → use cache, LLM fails → try fallback provider, batch incomplete → serve what's available.
3. **Scheduled execution** — Pipeline must run reliably on a schedule, survive reboots, and be manually triggerable.
4. **Data caching** — Scraped data and generated suggestions must persist across failures. Cache is not optional — it's a core reliability mechanism.
5. **Separation of concerns** — Clear boundaries between scraping, generation, API, and UI layers to enable SaaS migration later.

## Starter Template Evaluation

### Primary Technology Domain

Full-stack web application: Python backend (API + pipeline) serving a TypeScript/React SPA frontend. Monorepo structure with separate backend/ and frontend/ directories.

### Technology Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| **Backend framework** | FastAPI | Async support (critical for scraping), auto-generated API docs via Swagger/ReDoc, Pydantic validation, modern Python. Best fit for API-first backend serving a SPA. |
| **Frontend tooling** | Vite + React + TypeScript | 40x faster builds than CRA, first-class TypeScript support, minimal configuration, HMR for rapid development. |
| **Python package manager** | uv | Written in Rust, fastest Python package manager (3s cold install vs Poetry's 11s), manages Python versions, 75M+ monthly downloads — the 2026 standard. |
| **JS package manager** | pnpm | Fastest JS package manager, best disk efficiency via content-addressable storage, excellent monorepo support. |
| **Project structure** | Monorepo | Single repo with backend/ and frontend/ directories. Solo developer, tightly coupled system — no reason to split repos. |
| **Database** | SQLite (via SQLAlchemy + aiosqlite) | Perfect for single-user local tool. SQLAlchemy provides ORM and migration path to PostgreSQL for SaaS. |
| **Styling** | Tailwind CSS + shadcn/ui | As defined in UX spec. Dark theme, keyboard-accessible Radix primitives, copy-paste components. |

### Project Structure

```
twitter-bot/
├── backend/                  # Python (FastAPI + uv)
│   ├── pyproject.toml
│   ├── src/
│   │   ├── api/              # REST endpoints
│   │   ├── scraper/          # Pluggable scraping module
│   │   ├── generator/        # LLM content generation
│   │   ├── scheduler/        # Batch scheduling
│   │   └── db/               # SQLite models & migrations
│   └── tests/
├── frontend/                 # TypeScript/React (Vite + pnpm)
│   ├── package.json
│   ├── src/
│   │   ├── components/       # shadcn/ui + custom components
│   │   ├── pages/            # Dashboard, Review, Approved, KOLs
│   │   └── hooks/            # Keyboard handler, API calls
│   └── tests/
├── .env                      # API keys (gitignored)
└── README.md
```

### Initialization Commands

```bash
# Backend
cd backend && uv init && uv add fastapi uvicorn sqlalchemy pydantic aiosqlite

# Frontend
cd frontend && pnpm create vite . --template react-ts && pnpm add tailwindcss @tailwindcss/vite
```

### Architectural Decisions Provided by Starter

**Language & Runtime:**
- Backend: Python 3.13+ with type hints, managed by uv
- Frontend: TypeScript strict mode, React 19, managed by pnpm

**Build Tooling:**
- Backend: uvicorn dev server with hot reload
- Frontend: Vite with SWC for fast builds and HMR

**Code Organization:**
- Backend: Module-based organization (api/, scraper/, generator/, scheduler/, db/)
- Frontend: Page-based routing with shared components and hooks

**Note:** Project initialization using these commands should be the first implementation story.

## Core Architectural Decisions

### Decision Priority Analysis

**Critical Decisions (Block Implementation):**
1. Scraping approach — Hybrid (community scraper + browser automation fallback)
2. LLM provider strategy — OpenRouter primary, Groq fallback
3. Database schema — 6 core tables via SQLAlchemy 2.0 + Alembic migrations
4. API design — RESTful with 8 endpoint groups
5. Scheduling — APScheduler in-process + auto-start on boot

**Important Decisions (Shape Architecture):**
6. Frontend state — TanStack Query for API + useReducer for review session
7. Frontend routing — React Router v7
8. Error handling — Standardized error response format across all endpoints

**Deferred Decisions (Post-MVP):**
- Authentication (not needed for local V1, required for SaaS)
- CI/CD pipeline (manual for V1)
- Monitoring/logging (console logs for V1, structured logging for SaaS)
- WebSocket for real-time (V2+)

### Data Architecture

**ORM:** SQLAlchemy 2.0 with async support (aiosqlite)
**Migrations:** Alembic for schema versioning
**Migration path:** SQLite to PostgreSQL via SQLAlchemy dialect swap

**Schema:**

| Table | Key Columns | Relationships |
|-------|-------------|---------------|
| `kols` | id, handle, name, is_pinned, category, added_at | to scraped_posts |
| `scraped_posts` | id, author_handle, content, engagement_metrics, trend_topic, scraped_at, source_method | to suggestions |
| `suggestions` | id, batch_id, type (comment/QT/original), content, context_summary, scraped_post_id, tone | to reviews |
| `batches` | id, period (morning/afternoon), status, created_at, suggestion_count | to suggestions |
| `reviews` | id, suggestion_id, action (approved/edited/skipped), edited_content, reviewed_at | from suggestions |
| `scrape_logs` | id, timestamp, status, method_used, error_message, posts_scraped | standalone |

### Authentication & Security

**V1:** No authentication — localhost only, single user
**Security measures:**
- All API keys and credentials in `.env` file (gitignored)
- SQLite file not network-accessible
- No sensitive data in logs
- `.env.example` file committed with placeholder values

**SaaS migration:** Add JWT auth + user sessions when multi-tenant is needed

### API & Communication Patterns

**Pattern:** RESTful JSON API
**Documentation:** Auto-generated via FastAPI Swagger UI (available at /docs)

**Endpoints:**

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/batches/current` | GET | Current batch with metrics |
| `/api/batches/{id}/suggestions` | GET | All suggestions for a batch |
| `/api/suggestions/{id}/review` | POST | Submit review (approve/edit/skip) |
| `/api/suggestions/{id}/undo` | POST | Undo last review |
| `/api/approved` | GET | Approved items for current batch |
| `/api/kols` | GET/POST/DELETE | KOL list CRUD |
| `/api/status` | GET | System health and stats |
| `/api/scrape/trigger` | POST | Manual scrape trigger |

**Error handling standard:**
```json
{
  "error": true,
  "code": "SCRAPE_FAILED",
  "message": "Human-readable description",
  "detail": "Technical detail for debugging"
}
```

### Frontend Architecture

**State management:**
- API state: TanStack Query — handles caching, loading, refetching
- Review session state: useReducer local to review page — cards, currentIndex, approved, skipped, editHistory
- No global state library — unnecessary for V1

**Routing:** React Router v7 — createBrowserRouter with 4 routes (/, /review, /approved, /kols)

**Component architecture:** As defined in UX spec — shadcn/ui primitives + 6 custom components (ReviewCard, CardStack, BatchSummary, ApprovedItemCard, KOLCard, SystemStatusPanel)

### Infrastructure & Deployment

**V1 (Local):**
- Backend: uvicorn serving FastAPI on localhost:8000
- Frontend: Vite dev server on localhost:3000 (dev) or built static files served by FastAPI (prod-local)
- Database: SQLite file in backend/data/ directory
- Scheduling: APScheduler running inside FastAPI process
- Auto-start: Startup script or Windows Task Scheduler entry

**SaaS migration path:**
- Backend to Docker container on Railway/Fly.io
- Database to PostgreSQL (SQLAlchemy dialect swap)
- Frontend to static build on Vercel/Netlify or served by backend
- Scheduler to Celery + Redis or cloud-native cron

### Decision Impact Analysis

**Implementation Sequence:**
1. Database schema + models (foundation for everything)
2. Scraping module (highest risk — validate first)
3. LLM generation module (depends on scraped data)
4. Scheduler (orchestrates scraping + generation)
5. REST API endpoints (exposes data to frontend)
6. Frontend dashboard + review flow (consumes API)
7. KOL management UI (lowest risk, build last)

**Cross-Component Dependencies:**
- Scraper writes to scraped_posts, consumed by Generator
- Generator writes to suggestions + batches, consumed by API
- API reads all tables, consumed by Frontend
- Scheduler triggers Scraper + Generator, status shown in API
- Reviews written by Frontend via API, used for future quality tuning

## Implementation Patterns & Consistency Rules

### Naming Patterns

**Database Naming:**
- Tables: snake_case, plural (kols, scraped_posts, suggestions, batches, reviews, scrape_logs)
- Columns: snake_case (author_handle, created_at, is_pinned)
- Foreign keys: {referenced_table_singular}_id (suggestion_id, batch_id, scraped_post_id)
- Indexes: ix_{table}_{column} (ix_suggestions_batch_id)
- Primary keys: always id (integer, autoincrement)

**API Naming:**
- Endpoints: /api/{resource} plural, lowercase, kebab-case for multi-word (/api/scrape-logs)
- Route params: {id} style (FastAPI default)
- Query params: camelCase (batchId, contentType)
- JSON response fields: camelCase (Pydantic alias_generator=to_camel)
- JSON request fields: camelCase

**Python Code:**
- Files: snake_case.py
- Classes: PascalCase (ScrapedPost, BatchSummary)
- Functions/methods: snake_case (get_current_batch, generate_suggestions)
- Variables: snake_case
- Constants: UPPER_SNAKE_CASE (MAX_SUGGESTIONS_PER_BATCH)

**TypeScript/React Code:**
- Files: PascalCase.tsx for components (ReviewCard.tsx), camelCase.ts for utilities (useKeyboard.ts)
- Components: PascalCase (ReviewCard, BatchSummary)
- Functions/hooks: camelCase (useReviewSession, fetchBatch)
- Variables: camelCase
- Constants: UPPER_SNAKE_CASE
- Types/interfaces: PascalCase (Suggestion, BatchResponse)

### Structure Patterns

**Backend Organization:**
```
backend/src/
├── api/
│   ├── routes/          # One file per resource (batches.py, kols.py, suggestions.py)
│   ├── dependencies.py  # FastAPI dependency injection
│   └── middleware.py     # CORS, error handling
├── scraper/
│   ├── base.py          # Abstract scraper interface
│   ├── community.py     # Community scraper implementation
│   ├── playwright.py    # Browser automation fallback
│   └── manager.py       # Scraper orchestration + fallback logic
├── generator/
│   ├── base.py          # Abstract LLM provider interface
│   ├── openrouter.py    # OpenRouter implementation
│   ├── groq.py          # Groq fallback implementation
│   ├── prompts.py       # Prompt templates
│   └── manager.py       # Generation orchestration
├── scheduler/
│   └── jobs.py          # APScheduler job definitions
├── db/
│   ├── models.py        # SQLAlchemy models
│   ├── database.py      # Session factory + engine
│   └── migrations/      # Alembic migrations
├── config.py            # Settings via Pydantic BaseSettings
└── main.py              # FastAPI app entry point
```

**Frontend Organization:**
```
frontend/src/
├── components/
│   ├── ui/              # shadcn/ui components (Button, Card, Badge, etc.)
│   ├── ReviewCard.tsx
│   ├── CardStack.tsx
│   ├── BatchSummary.tsx
│   ├── ApprovedItemCard.tsx
│   ├── KOLCard.tsx
│   └── SystemStatusPanel.tsx
├── pages/
│   ├── Dashboard.tsx
│   ├── Review.tsx
│   ├── Approved.tsx
│   └── KOLs.tsx
├── hooks/
│   ├── useReviewSession.ts   # useReducer for card review state
│   ├── useKeyboard.ts        # Keyboard event handler
│   └── useApi.ts             # TanStack Query hooks
├── lib/
│   ├── api.ts           # API client (fetch wrapper)
│   └── utils.ts         # Shared utilities
├── types/
│   └── index.ts         # Shared TypeScript types
├── App.tsx
└── main.tsx
```

**Test Location:**
- Backend: backend/tests/ mirror of src/ structure (tests/api/, tests/scraper/, etc.)
- Frontend: Co-located — ReviewCard.test.tsx next to ReviewCard.tsx

### Format Patterns

**API Response Format:**

Success:
```json
{
  "data": { },
  "meta": { "total": 44, "approved": 28 }
}
```

Error:
```json
{
  "error": true,
  "code": "SCRAPE_FAILED",
  "message": "Human-readable description",
  "detail": "Technical detail for debugging"
}
```

**HTTP Status Codes:**
- 200: Success (GET, POST review actions)
- 201: Created (POST new KOL)
- 204: Deleted (DELETE KOL)
- 400: Bad request (invalid input)
- 404: Not found (invalid batch/suggestion ID)
- 500: Server error (scraper crash, LLM timeout)

**Date/Time:** ISO 8601 strings in API (2026-03-21T07:00:00Z), stored as UTC in database

**Null Handling:** Omit null fields from API responses rather than sending null values

### Communication Patterns

**Frontend-Backend Communication:**
- All API calls go through lib/api.ts — never call fetch directly from components
- TanStack Query wraps all API calls — components never manage loading/error states manually
- Query keys follow pattern: ["resource", id] (e.g., ["batches", "current"], ["suggestions", batchId])

**State Management:**
- API/server state: TanStack Query (fetch, cache, refetch)
- Review session state: useReducer in useReviewSession hook
- No prop drilling beyond 2 levels — if deeper, extract to a hook or use React context

**Review Session Reducer Actions:**
- NEXT_CARD — advance to next card
- APPROVE — mark current card approved, advance
- SKIP — mark current card skipped, advance
- EDIT — enter edit mode on current card
- CONFIRM_EDIT — save edit, approve, advance
- CANCEL_EDIT — exit edit mode
- UNDO — revert last action

### Process Patterns

**Error Handling:**
- Backend: All exceptions caught by FastAPI exception handler middleware, returned as standardized error JSON
- Scraper errors: Caught in manager, fallback attempted, partial results returned with warning
- LLM errors: Caught in manager, fallback provider attempted, partial batch generated
- Frontend: TanStack Query onError callbacks display error via Alert component — never silent failures
- Never crash the app — always degrade gracefully

**Loading States:**
- Dashboard: Skeleton cards while batch loads (TanStack Query isLoading)
- Review: Cards pre-loaded before entering review mode — no loading during review
- API calls: Loading state managed by TanStack Query, displayed via component states

**Pluggable Module Pattern (scraper + LLM):**

Abstract base class defines the interface. Concrete implementations (CommunityScraper, PlaywrightScraper, OpenRouterProvider, GroqProvider) implement the interface. Manager class orchestrates primary + fallback with error handling.

Same pattern for both scraper and LLM layers:
- base.py — abstract interface
- {implementation}.py — concrete provider
- manager.py — orchestration with fallback chain

### Enforcement Guidelines

**All AI Agents MUST:**
1. Follow naming conventions exactly — no exceptions for "just this one file"
2. Use the pluggable module pattern for scraper and LLM — never hardcode a specific provider
3. Return standardized error format from all API endpoints
4. Use TanStack Query for all API calls in frontend — no raw fetch in components
5. Keep review session state in useReducer, not in component state or global store
6. Place files in the correct directory per the structure patterns above
7. Use Pydantic models for all API request/response validation with camelCase aliases

### Anti-Patterns to Avoid

- Direct database access from API route handlers — always go through a service/repository layer
- Mixing snake_case and camelCase in API responses
- Putting business logic in React components — extract to hooks or API layer
- Creating God components — ReviewCard handles display, useReviewSession handles logic
- Catching exceptions silently — always log and/or surface to user
- Hardcoding API URLs — use environment config

## Project Structure & Boundaries

### Complete Project Directory Structure

```
twitter-bot/
├── .env                          # API keys: OPENROUTER_KEY, GROQ_KEY (gitignored)
├── .env.example                  # Template with placeholder values (committed)
├── .gitignore
├── README.md
│
├── backend/
│   ├── pyproject.toml            # uv project config + dependencies
│   ├── uv.lock
│   ├── alembic.ini               # Alembic migration config
│   ├── src/
│   │   ├── __init__.py
│   │   ├── main.py               # FastAPI app entry point + lifespan (scheduler start)
│   │   ├── config.py             # Pydantic BaseSettings (env vars, schedule times)
│   │   │
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── middleware.py     # CORS, global error handler
│   │   │   ├── dependencies.py  # DB session, scraper/generator injection
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       ├── batches.py   # GET /api/batches/current, GET /api/batches/{id}/suggestions
│   │   │       ├── suggestions.py # POST /api/suggestions/{id}/review, POST /api/suggestions/{id}/undo
│   │   │       ├── approved.py  # GET /api/approved
│   │   │       ├── kols.py      # GET/POST/DELETE /api/kols
│   │   │       ├── status.py    # GET /api/status
│   │   │       └── scrape.py    # POST /api/scrape/trigger
│   │   │
│   │   ├── scraper/
│   │   │   ├── __init__.py
│   │   │   ├── base.py          # BaseScraper ABC
│   │   │   ├── community.py     # CommunityScraper (primary)
│   │   │   ├── playwright_.py   # PlaywrightScraper (fallback)
│   │   │   └── manager.py       # ScraperManager (primary + fallback orchestration)
│   │   │
│   │   ├── generator/
│   │   │   ├── __init__.py
│   │   │   ├── base.py          # BaseLLMProvider ABC
│   │   │   ├── openrouter.py    # OpenRouterProvider (primary)
│   │   │   ├── groq.py          # GroqProvider (fallback)
│   │   │   ├── prompts.py       # Prompt templates for each content type + tone
│   │   │   └── manager.py       # LLMManager (provider fallback + batch orchestration)
│   │   │
│   │   ├── scheduler/
│   │   │   ├── __init__.py
│   │   │   └── jobs.py          # APScheduler jobs: morning_batch, afternoon_batch
│   │   │
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── batch_service.py # Orchestrates scrape + generate + batch creation
│   │   │   ├── review_service.py # Handles approve/edit/skip/undo logic
│   │   │   └── kol_service.py   # KOL CRUD + auto-discovery logic
│   │   │
│   │   └── db/
│   │       ├── __init__.py
│   │       ├── database.py      # Async engine + session factory
│   │       ├── models.py        # SQLAlchemy models (all 6 tables)
│   │       └── migrations/
│   │           ├── env.py
│   │           └── versions/    # Alembic migration files
│   │
│   ├── data/
│   │   └── twitter_bot.db       # SQLite database file (gitignored)
│   │
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py          # Fixtures: test DB, mock scraper, mock LLM
│       ├── api/
│       │   ├── test_batches.py
│       │   ├── test_suggestions.py
│       │   └── test_kols.py
│       ├── scraper/
│       │   ├── test_community.py
│       │   └── test_manager.py
│       ├── generator/
│       │   ├── test_openrouter.py
│       │   └── test_manager.py
│       └── services/
│           ├── test_batch_service.py
│           └── test_review_service.py
│
└── frontend/
    ├── package.json
    ├── pnpm-lock.yaml
    ├── vite.config.ts
    ├── tsconfig.json
    ├── tailwind.config.ts
    ├── index.html
    ├── src/
    │   ├── main.tsx              # React entry point + router setup
    │   ├── App.tsx               # Root component + route definitions
    │   ├── index.css             # Tailwind imports + global styles
    │   │
    │   ├── components/
    │   │   ├── ui/               # shadcn/ui: Button, Card, Badge, Input, Progress, Alert, Tooltip
    │   │   ├── ReviewCard.tsx
    │   │   ├── ReviewCard.test.tsx
    │   │   ├── CardStack.tsx
    │   │   ├── CardStack.test.tsx
    │   │   ├── BatchSummary.tsx
    │   │   ├── ApprovedItemCard.tsx
    │   │   ├── KOLCard.tsx
    │   │   ├── SystemStatusPanel.tsx
    │   │   └── Layout.tsx        # Nav bar (hidden during review)
    │   │
    │   ├── pages/
    │   │   ├── Dashboard.tsx
    │   │   ├── Review.tsx
    │   │   ├── Approved.tsx
    │   │   └── KOLs.tsx
    │   │
    │   ├── hooks/
    │   │   ├── useReviewSession.ts
    │   │   ├── useKeyboard.ts
    │   │   └── useApi.ts         # TanStack Query hooks per resource
    │   │
    │   ├── lib/
    │   │   ├── api.ts            # Fetch wrapper (base URL, error handling)
    │   │   └── utils.ts          # Clipboard, date formatting
    │   │
    │   └── types/
    │       └── index.ts          # Suggestion, Batch, KOL, Review, Status types
    │
    └── public/
        └── favicon.svg
```

### Architectural Boundaries

**API Boundary:**
- Frontend ONLY communicates with backend via REST API at /api/*
- No direct database access from frontend
- API routes delegate to services — no business logic in route handlers
- Services handle orchestration — they call scrapers, generators, and DB

**Service Layer Boundary:**
- batch_service.py — owns the scrape-generate-batch pipeline
- review_service.py — owns approve/edit/skip/undo logic
- kol_service.py — owns KOL CRUD
- Services call scraper/generator managers, never concrete implementations

**Pluggable Module Boundary:**
- Scraper: Only manager.py decides which scraper to use. Routes/services never instantiate scrapers directly.
- Generator: Only manager.py decides which LLM provider to use. Routes/services never instantiate providers directly.
- New scrapers/providers added by: create new file implementing base class, register in manager.

**Data Boundary:**
- All database access goes through SQLAlchemy models in db/models.py
- Services use async sessions from db/database.py
- No raw SQL — always use SQLAlchemy ORM
- Migrations via Alembic — never modify schema manually

### Requirements to Structure Mapping

| FR Category | Backend Location | Frontend Location |
|-------------|-----------------|-------------------|
| Scraping and Trends (FR1-6) | scraper/, services/batch_service.py, scheduler/jobs.py | — |
| LLM Generation (FR7-12) | generator/, services/batch_service.py | — |
| Review Dashboard (FR13-20) | api/routes/batches.py, suggestions.py, approved.py, services/review_service.py | pages/Dashboard, Review, Approved + ReviewCard, CardStack, BatchSummary |
| KOL Management (FR21-24) | api/routes/kols.py, services/kol_service.py | pages/KOLs + KOLCard |
| System Health (FR25-30) | api/routes/status.py, scrape.py | SystemStatusPanel |
| Data and Storage (FR31-33) | db/models.py, db/database.py, db/migrations/ | — |

### Data Flow

```
[Scheduler] -> [ScraperManager] -> [scraped_posts table]
                                        |
                                        v
                                  [LLMManager] -> [suggestions + batches tables]
                                                        |
                                                        v
                                                  [REST API] -> [React SPA]
                                                        |
                                                        v
                                                  [ReviewService] -> [reviews table]
```

### Development Workflow

**Start development:**
```bash
# Terminal 1: Backend
cd backend && uv run uvicorn src.main:app --reload --port 8000

# Terminal 2: Frontend
cd frontend && pnpm dev --port 3000
```

Frontend proxies API calls to backend via Vite proxy config in vite.config.ts.

**Production-local:**
```bash
# Build frontend
cd frontend && pnpm build

# Serve built frontend from FastAPI (static files mount)
cd backend && uv run uvicorn src.main:app --port 8000
```

## Architecture Validation Results

### Coherence Validation ✅

**Decision Compatibility:** All technology choices are fully compatible. FastAPI + SQLAlchemy 2.0 async + aiosqlite work together natively. Vite + React 19 + TypeScript + Tailwind + shadcn/ui is a standard modern stack with no conflicts. APScheduler integrates with FastAPI async lifecycle. Pydantic camelCase aliasing works natively with FastAPI response models.

**Pattern Consistency:** Naming conventions are internally consistent across all layers. Pluggable module pattern is applied uniformly to both scraper and LLM. Service layer pattern is consistent across all domain areas.

**Structure Alignment:** Every architectural decision maps to a specific directory and file. Boundaries are clean and well-defined. No orphaned decisions or unmapped requirements.

### Requirements Coverage ✅

**Functional Requirements:** 33/33 FRs fully covered by architectural decisions and mapped to specific files/directories.

**Non-Functional Requirements:** 17/17 NFRs addressed through architectural patterns, technology choices, and design decisions.

### Implementation Readiness ✅

**Decision Completeness:** All critical decisions documented with specific technology choices. Implementation patterns are comprehensive with concrete examples. Consistency rules are clear and enforceable.

**Structure Completeness:** Complete file tree defined down to individual files. All integration points specified. Component boundaries well-defined.

**Testing Frameworks:**
- Backend: pytest + pytest-asyncio (async test support)
- Frontend: Vitest (Vite-native, Jest-compatible)

### Architecture Completeness Checklist

**Requirements Analysis:**
- [x] Project context thoroughly analyzed
- [x] Scale and complexity assessed (Medium)
- [x] Technical constraints identified (Dell Latitude, free tier, local-first)
- [x] Cross-cutting concerns mapped (5 identified)

**Architectural Decisions:**
- [x] Critical decisions documented (5 critical, 3 important)
- [x] Technology stack fully specified with rationale
- [x] Integration patterns defined (pluggable modules, REST API)
- [x] Performance considerations addressed (pre-loaded data, async pipeline)

**Implementation Patterns:**
- [x] Naming conventions established (database, API, Python, TypeScript)
- [x] Structure patterns defined (backend modules, frontend pages/components/hooks)
- [x] Communication patterns specified (TanStack Query, reducer actions, error format)
- [x] Process patterns documented (error handling, loading states, pluggable modules)

**Project Structure:**
- [x] Complete directory structure defined
- [x] Component boundaries established (API, service, pluggable, data)
- [x] Integration points mapped (data flow diagram)
- [x] Requirements to structure mapping complete (FR categories to files)

### Architecture Readiness Assessment

**Overall Status:** READY FOR IMPLEMENTATION

**Confidence Level:** High

**Key Strengths:**
- Clean separation of concerns enables parallel development of backend pipeline and frontend
- Pluggable module pattern de-risks the two highest-risk components (scraping + LLM)
- Service layer prevents tight coupling between API routes and business logic
- SaaS migration path is clear (SQLite to PostgreSQL, add auth, containerize)
- Pre-loaded batch data ensures the core UX (card review) is never blocked by backend

**Areas for Future Enhancement:**
- Specific scraper library selection (first implementation task)
- Prompt template refinement (iterative during development)
- Authentication layer (when SaaS migration begins)
- CI/CD pipeline (when moving beyond solo development)
- Structured logging (when monitoring becomes important)

### Implementation Handoff

**AI Agent Guidelines:**
- Follow all architectural decisions exactly as documented
- Use implementation patterns consistently across all components
- Respect project structure and boundaries
- Refer to this document for all architectural questions
- When in doubt, check the Enforcement Guidelines section

**Testing Frameworks:**
- Backend: pytest + pytest-asyncio
- Frontend: Vitest

**First Implementation Priority:**
1. Project initialization (monorepo setup, dependencies)
2. Database schema + models (foundation)
3. Scraper research + prototype (highest risk validation)
