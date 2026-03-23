---
project_name: 'Twitter Bot'
user_name: 'Milord'
date: '2026-03-21'
sections_completed: ['technology_stack', 'language_rules', 'framework_rules', 'testing_rules', 'code_quality', 'workflow_rules', 'critical_rules']
status: 'complete'
rule_count: 42
optimized_for_llm: true
---

# Project Context for AI Agents

_This file contains critical rules and patterns that AI agents must follow when implementing code in this project. Focus on unobvious details that agents might otherwise miss._

---

## Technology Stack & Versions

**Backend (Python):**
- Python 3.13+ (managed by uv)
- FastAPI (async, ASGI)
- SQLAlchemy 2.0 (async mode with aiosqlite)
- Alembic (migrations)
- Pydantic v2 (validation + camelCase serialization)
- APScheduler (in-process scheduling)
- pytest + pytest-asyncio (testing)

**Frontend (TypeScript):**
- React 19 + TypeScript strict (managed by pnpm)
- Vite (build + dev server)
- Tailwind CSS + shadcn/ui (Radix primitives)
- TanStack Query (server state)
- React Router v7 (SPA routing)
- Vitest (testing)

**Database:** SQLite (local file, async via aiosqlite)

## Critical Implementation Rules

### API Serialization (MOST IMPORTANT)
- Python code uses `snake_case` internally
- ALL API JSON responses use `camelCase` via Pydantic `alias_generator=to_camel` + `populate_by_name=True`
- Frontend sends and receives `camelCase` — never snake_case in JSON
- This means: Python model field `scraped_post_id` becomes `scrapedPostId` in API responses

### Service Layer Pattern
- API route handlers MUST delegate to service layer — no business logic in routes
- Services: `batch_service.py`, `review_service.py`, `kol_service.py`
- Services call manager classes, never concrete scraper/LLM implementations
- Route handler pattern: validate input → call service → return response

### Pluggable Module Pattern (Scraper + LLM)
- Both scraper and LLM use identical architecture: `base.py` (ABC) → `{impl}.py` → `manager.py`
- NEVER import or instantiate concrete scrapers/providers outside of their manager
- Manager handles: primary attempt → fallback → error reporting
- New providers: create file implementing ABC, register in manager — zero changes to routes or services
- FastAPI dependency injection provides manager instances to routes

### Frontend State Rules
- API/server state: TanStack Query ONLY — no manual fetch, no useState for API data
- Review session state: `useReducer` in `useReviewSession` hook — not useState, not global store
- Query keys: `["resource", id]` pattern (e.g., `["batches", "current"]`)
- NO prop drilling beyond 2 levels — extract to hook or React context

### Error Handling
- Backend: All errors return standardized JSON: `{ error: true, code: string, message: string, detail: string }`
- Scraper/LLM failures: Manager catches, attempts fallback, returns partial results with warning — NEVER throws to route
- Frontend: TanStack Query `onError` shows Alert component — no silent failures
- Rule: the app must NEVER crash. Degrade gracefully. Partial data > no data.

### Database Rules
- All DB access through SQLAlchemy ORM — no raw SQL
- Async sessions from `db/database.py` via FastAPI dependency injection
- Primary keys: always `id` (integer, autoincrement)
- Foreign keys: `{table_singular}_id` (e.g., `suggestion_id`)
- Tables: snake_case, plural (`scraped_posts`, not `scraped_post`)

### Frontend Component Rules
- shadcn/ui components live in `components/ui/` — do not modify originals
- Custom components: `PascalCase.tsx` with co-located `PascalCase.test.tsx`
- During review mode: navigation is hidden, only progress bar + card visible
- All keyboard shortcuts handled in `useKeyboard` hook — not in component event handlers
- Clipboard operations use `lib/utils.ts` — not inline in components

### File Naming
- Python: `snake_case.py` always
- React components: `PascalCase.tsx`
- Hooks/utilities: `camelCase.ts`
- Tests (backend): `test_*.py` in `tests/` directory mirror
- Tests (frontend): `*.test.tsx` co-located with component

### Anti-Patterns — NEVER DO
- Direct database access from route handlers (use services)
- Import concrete scraper/LLM provider outside its manager module
- Use `fetch()` directly in React components (use TanStack Query hooks)
- Put business logic in React components (extract to hooks)
- Mix snake_case and camelCase in API responses
- Hardcode API URLs or LLM provider endpoints (use config.py / .env)
- Add confirmation modals in the review flow (use undo instead)
- Log API keys or credentials

### Security
- All secrets in `.env` file (gitignored), loaded via Pydantic BaseSettings
- `.env.example` committed with placeholder values
- SQLite file in `backend/data/` (gitignored)
- No network binding beyond localhost in V1

---

## Usage Guidelines

**For AI Agents:**
- Read this file before implementing any code
- Follow ALL rules exactly as documented
- When in doubt, prefer the more restrictive option
- Refer to architecture.md for full decision rationale

**For Humans:**
- Keep this file lean and focused on agent needs
- Update when technology stack changes
- Review periodically for outdated rules
- Remove rules that become obvious over time

Last Updated: 2026-03-21
