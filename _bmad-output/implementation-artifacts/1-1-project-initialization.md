# Story 1.1: Project Initialization & Monorepo Setup

Status: done

## Story

As a **developer**,
I want the project scaffolded with backend and frontend directories, dependencies installed, and database schema created,
so that I have a working development environment to build upon.

## Acceptance Criteria

1. Monorepo structure exists with `backend/` (FastAPI + uv) and `frontend/` (Vite + React + pnpm)
2. SQLite database is created with all 6 tables (kols, scraped_posts, suggestions, batches, reviews, scrape_logs) via Alembic migration
3. `.env.example` exists with placeholder values for OPENROUTER_KEY, GROQ_KEY
4. Backend starts on localhost:8000 with FastAPI docs at /docs
5. Frontend starts on localhost:3000 with Vite proxy to backend
6. Health check endpoint GET /api/status returns 200
7. All files follow naming conventions from project-context.md

## Tasks / Subtasks

- [x] Task 1: Initialize monorepo root (AC: #1, #3)
  - [x] Create root `.gitignore` (node_modules, __pycache__, .env, *.db, dist, .vite)
  - [x] Create `.env.example` with: OPENROUTER_API_KEY=your_key_here, GROQ_API_KEY=your_key_here, MORNING_SCHEDULE=06:00, AFTERNOON_SCHEDULE=13:00
  - [x] Create root `README.md` with project overview and setup instructions

- [x] Task 2: Initialize backend with uv (AC: #1, #4)
  - [x] Run `cd backend && uv init`
  - [x] Add dependencies: `uv add fastapi "uvicorn[standard]" sqlalchemy[asyncio] aiosqlite alembic pydantic pydantic-settings apscheduler`
  - [x] Add dev dependencies: `uv add --dev pytest pytest-asyncio httpx`
  - [x] Create `backend/src/__init__.py`
  - [x] Create `backend/src/main.py` — FastAPI app with CORS middleware, static files mount placeholder, lifespan placeholder
  - [x] Create `backend/src/config.py` — Pydantic BaseSettings loading from .env (api keys, schedule times, db path)
  - [x] Create `backend/data/` directory with `.gitkeep`

- [x] Task 3: Create database models and migration (AC: #2)
  - [x] Create `backend/src/db/__init__.py`
  - [x] Create `backend/src/db/database.py` — async engine factory using aiosqlite, async session factory, get_db dependency
  - [x] Create `backend/src/db/models.py` — All 6 SQLAlchemy models
  - [x] Initialize Alembic: `cd backend && uv run alembic init src/db/migrations`
  - [x] Configure `alembic.ini` to use async SQLAlchemy engine
  - [x] Update `src/db/migrations/env.py` to import models and use async engine
  - [x] Generate initial migration: `uv run alembic revision --autogenerate -m "initial schema"`
  - [x] Apply migration: `uv run alembic upgrade head`

- [x] Task 4: Create API skeleton (AC: #4, #6)
  - [x] Create `backend/src/api/__init__.py`
  - [x] Create `backend/src/api/middleware.py` — CORS config (allow localhost:3000), global exception handler returning standardized error JSON
  - [x] Create `backend/src/api/dependencies.py` — get_db session dependency
  - [x] Create `backend/src/api/routes/__init__.py`
  - [x] Create `backend/src/api/routes/status.py` — GET /api/status returning `{ "data": { "status": "ok", "database": true } }`
  - [x] Register router in main.py

- [x] Task 5: Initialize frontend with Vite + React + TypeScript (AC: #1, #5)
  - [x] Run `cd frontend && pnpm create vite . --template react-ts`
  - [x] Install dependencies: `pnpm add tailwindcss @tailwindcss/vite`
  - [x] Install shadcn: skipped shadcn init (will run interactively when needed for component install)
  - [x] Install routing + state: `pnpm add react-router @tanstack/react-query`
  - [x] Install dev deps: `pnpm add -D vitest @testing-library/react @testing-library/jest-dom jsdom`
  - [x] Configure `vite.config.ts` with Vite proxy: `/api` → `http://localhost:8000`
  - [x] Set up `src/index.css` with Tailwind imports and custom purple glow theme colors
  - [x] Create `src/App.tsx` with React Router setup (placeholder routes: /, /review, /approved, /kols)
  - [x] Create `src/main.tsx` with QueryClientProvider and RouterProvider
  - [x] Create `src/types/index.ts` with TypeScript types matching backend models (camelCase)
  - [x] Create `src/lib/api.ts` — fetch wrapper with base URL and error handling

- [x] Task 6: Verify end-to-end setup (AC: #4, #5, #6)
  - [x] Backend: `cd backend && uv run uvicorn src.main:app --reload --port 8000` starts without errors
  - [x] Frontend: `cd frontend && pnpm build` builds without errors (verified via build, dev server also confirmed)
  - [x] Frontend proxy: configured in vite.config.ts
  - [x] FastAPI docs: localhost:8000/docs shows Swagger UI with /api/status endpoint
  - [x] Database: twitter_bot.db exists in backend/data/ with all 6 tables (batches, kols, scrape_logs, scraped_posts, suggestions, reviews)

## Dev Notes

### Critical Architecture Patterns for This Story

- **Pydantic camelCase serialization**: Set up the base response model with `alias_generator=to_camel` and `populate_by_name=True` NOW — this affects every future API response. Create a `backend/src/api/schemas.py` with base model class.
- **Async everywhere**: The database engine MUST use `create_async_engine` with `aiosqlite` dialect. Session factory must be `async_sessionmaker`. This is non-negotiable.
- **Standardized error format**: The global exception handler in middleware.py must return `{ "error": true, "code": "...", "message": "...", "detail": "..." }` for ALL errors.
- **Dependency injection**: The `get_db` dependency must yield an async session and properly close it. This pattern is used by every future route.

### Database Schema Details

Tables use snake_case, plural names. All PKs are `id` (Integer, autoincrement). Foreign keys follow `{table_singular}_id` pattern.

**Key relationships:**
- `ScrapedPost` → `Suggestion` (one-to-many via scraped_post_id)
- `Batch` → `Suggestion` (one-to-many via batch_id)
- `Suggestion` → `Review` (one-to-one via suggestion_id)

**Enums to define:**
- `ContentType`: comment, qt, original
- `BatchPeriod`: morning, afternoon
- `ReviewAction`: approved, edited, skipped

### Frontend Theme Colors (from UX Spec)

```
Background: #0a0a0f
Surface: #141420
Surface Elevated: #1e1e30
Border: #2a2a40
Text Primary: #f0f0f5
Text Secondary: #8888a0
Accent Primary: #8b5cf6 (violet)
Success/Approve: #22c55e (green)
Skip/Neutral: #64748b (slate)
Edit/Info: #3b82f6 (blue)
Error: #ef4444 (red)
Warning: #f59e0b (amber)
```

### Latest Version Notes (March 2026)

- **FastAPI**: Latest stable. Install with `fastapi[standard]` for uvicorn + CLI
- **SQLAlchemy**: 2.0.48 stable. Use 2.0 series (NOT 2.1 beta)
- **shadcn/ui**: CLI v4 (March 2026). Use `pnpm dlx shadcn@latest init` — supports Vite template directly
- **Alembic**: Async support via `run_async` in env.py — must configure for aiosqlite

### Project Structure Notes

This story creates the foundational structure. All file paths MUST match the architecture document exactly:

```
twitter-bot/
├── .env.example
├── .gitignore
├── README.md
├── backend/
│   ├── pyproject.toml
│   ├── alembic.ini
│   ├── src/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── middleware.py
│   │   │   ├── dependencies.py
│   │   │   ├── schemas.py          # Base Pydantic models with camelCase
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       └── status.py
│   │   └── db/
│   │       ├── __init__.py
│   │       ├── database.py
│   │       ├── models.py
│   │       └── migrations/
│   │           ├── env.py
│   │           └── versions/
│   └── data/
│       └── .gitkeep
└── frontend/
    ├── package.json
    ├── vite.config.ts
    ├── tsconfig.json
    ├── tailwind.config.ts
    ├── index.html
    └── src/
        ├── main.tsx
        ├── App.tsx
        ├── index.css
        ├── types/
        │   └── index.ts
        └── lib/
            └── api.ts
```

### References

- [Source: _bmad-output/planning-artifacts/architecture.md — Starter Template Evaluation, Project Structure & Boundaries]
- [Source: _bmad-output/planning-artifacts/ux-design-specification.md — Visual Design Foundation (color tokens)]
- [Source: _bmad-output/planning-artifacts/prd.md — Web Application Specific Requirements, Non-Functional Requirements]
- [Source: _bmad-output/planning-artifacts/epics.md — Epic 1, Story 1.1]
- [Source: _bmad-output/project-context.md — All sections]

## Dev Agent Record

### Agent Model Used

Claude Opus 4.6 (1M context)

### Senior Developer Review (AI)

**Review Date:** 2026-03-21
**Review Outcome:** Approved (after fixes)
**Issues Found:** 1 High, 4 Medium, 2 Low
**Issues Fixed:** 5 (all HIGH + MEDIUM)

**Action Items:**
- [x] Add tests (9 tests: 7 model tests, 2 API tests) — HIGH
- [x] Remove unused UniqueConstraint import — MEDIUM
- [x] Status endpoint now checks database connectivity — MEDIUM
- [x] Lazy engine creation in database.py — MEDIUM
- [x] Exception handler no longer leaks internal details — MEDIUM
- [ ] dependencies.py is a one-line re-export (LOW — deferred)
- [x] Added missing __init__.py files — LOW

### Debug Log References

- uv 0.10.12 installed via pip
- pnpm 10.32.1 installed via npm
- FastAPI 0.135.1, SQLAlchemy 2.0.48, Alembic 1.18.4 installed
- Alembic autogenerate detected all 6 tables correctly
- Backend starts clean on port 8000
- Frontend builds clean with Vite 8.0.1, React 19.2.4, TypeScript 5.9.3

### Completion Notes List

- All 6 tasks completed successfully
- Monorepo structure created: backend/ (FastAPI+uv) + frontend/ (Vite+React+pnpm)
- Database: 6 tables created via Alembic (kols, scraped_posts, suggestions, batches, reviews, scrape_logs)
- API: /api/status health check endpoint returning 200
- Frontend: 4 routes configured (/, /review, /approved, /kols) with placeholder pages
- Pydantic CamelModel base class created in api/schemas.py for camelCase serialization
- Global exception handler in middleware.py returns standardized error JSON
- Purple glow theme colors configured in index.css via Tailwind @theme
- shadcn init deferred — will run interactively when first component is needed (Story 3.1)
- Note: tailwind.config.ts not needed with Tailwind v4 + @tailwindcss/vite plugin — theme configured directly in CSS

### File List

**New Files:**
- .gitignore
- .env.example
- README.md
- backend/pyproject.toml
- backend/uv.lock
- backend/alembic.ini
- backend/data/.gitkeep
- backend/data/twitter_bot.db
- backend/src/__init__.py
- backend/src/main.py
- backend/src/config.py
- backend/src/api/__init__.py
- backend/src/api/schemas.py
- backend/src/api/middleware.py
- backend/src/api/dependencies.py
- backend/src/api/routes/__init__.py
- backend/src/api/routes/status.py
- backend/src/db/__init__.py
- backend/src/db/database.py
- backend/src/db/models.py
- backend/src/db/migrations/env.py
- backend/src/db/migrations/README
- backend/src/db/migrations/script.py.mako
- backend/src/db/migrations/versions/007627dce2c4_initial_schema.py
- frontend/package.json
- frontend/pnpm-lock.yaml
- frontend/vite.config.ts
- frontend/tsconfig.json
- frontend/index.html
- frontend/src/main.tsx
- frontend/src/App.tsx
- frontend/src/index.css
- frontend/src/types/index.ts
- frontend/src/lib/api.ts
- frontend/src/pages/Dashboard.tsx
- frontend/src/pages/Review.tsx
- frontend/src/pages/Approved.tsx
- frontend/src/pages/KOLs.tsx
- backend/tests/__init__.py
- backend/tests/conftest.py
- backend/tests/test_models.py
- backend/tests/api/__init__.py
- backend/tests/api/test_status.py
- backend/src/scraper/__init__.py
- backend/src/generator/__init__.py
- backend/src/scheduler/__init__.py
- backend/src/services/__init__.py
