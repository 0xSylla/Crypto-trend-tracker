# Story 1.2: KOL Account Tracking (Backend)

Status: done

## Story

As a **user**,
I want to add Twitter/X accounts to my tracked KOL list,
so that the system knows which accounts to scrape for content.

## Acceptance Criteria

1. POST /api/kols with a handle saves the account to the kols table with is_pinned=true
2. GET /api/kols returns the full list of tracked accounts
3. DELETE /api/kols/{id} removes the account from the tracked list
4. The kols table persists across application restarts
5. API responses use camelCase JSON (CamelModel serialization)
6. Duplicate handles are rejected with appropriate error
7. Service layer pattern followed — no business logic in route handlers

## Tasks / Subtasks

- [x] Task 1: Create KOL Pydantic schemas (AC: #5)
  - [x] Create `backend/src/api/routes/kols.py` with request/response schemas using CamelModel
  - [x] KolCreate schema: handle (required), name (optional), category (optional)
  - [x] KolResponse schema: all fields from Kol model, camelCase aliases (datetime type for added_at)

- [x] Task 2: Create KOL service layer (AC: #1, #2, #3, #6, #7)
  - [x] Create `backend/src/services/kol_service.py`
  - [x] `create_kol(db, handle, name, category)` — check duplicate via IntegrityError, create, return
  - [x] `list_kols(db)` — return all KOLs ordered by added_at desc
  - [x] `delete_kol(db, kol_id)` — find and delete, raise KolNotFoundError if not found

- [x] Task 3: Create KOL API routes (AC: #1, #2, #3, #6)
  - [x] POST /api/kols — validate input, call service, return 201 with data wrapper
  - [x] GET /api/kols — call service, return list with data wrapper
  - [x] DELETE /api/kols/{id} — call service, return 204
  - [x] Register router in main.py

- [x] Task 4: Write tests (AC: all)
  - [x] Test POST creates KOL and returns camelCase response (6 API tests)
  - [x] Test GET returns list of KOLs
  - [x] Test DELETE removes KOL
  - [x] Test duplicate handle returns 409
  - [x] Test DELETE non-existent returns 404
  - [x] Service layer unit tests (6 tests)

## Dev Notes

### Architecture Compliance
- Route handlers delegate to kol_service — no SQLAlchemy queries in routes
- All response schemas extend CamelModel from api/schemas.py
- Error responses use standardized format: { error, code, message, detail }
- Use FastAPI Depends(get_db) for database session injection

### Key Files from Story 1.1
- `backend/src/api/schemas.py` — CamelModel base class (already created)
- `backend/src/db/models.py` — Kol model (already created)
- `backend/src/db/database.py` — get_db dependency (already created)
- `backend/src/main.py` — register new router here

### References
- [Source: _bmad-output/planning-artifacts/architecture.md — API & Communication Patterns, Implementation Patterns]
- [Source: _bmad-output/planning-artifacts/epics.md — Epic 1, Story 1.2]
- [Source: _bmad-output/project-context.md — Service Layer Pattern, API Serialization]

## Dev Agent Record

### Agent Model Used

Claude Opus 4.6 (1M context)

### Debug Log References

- KolResponse initially used `str` for added_at — fixed to `datetime` for proper Pydantic serialization
- API integration tests initially failed due to persistent DB state — fixed with unique handles per test via uuid

### Completion Notes List

- KOL CRUD fully implemented: POST (201), GET (200), DELETE (204)
- Service layer pattern followed: kol_service.py handles all business logic
- Custom exceptions: DuplicateHandleError (→ 409), KolNotFoundError (→ 404)
- CamelCase serialization working: isPinned, addedAt in responses
- 12 new tests (6 API integration + 6 service unit tests), all passing
- Total test suite: 21 tests passing

### File List

**New Files:**
- backend/src/services/kol_service.py
- backend/src/api/routes/kols.py
- backend/tests/api/test_kols.py
- backend/tests/services/__init__.py
- backend/tests/services/test_kol_service.py

**Modified Files:**
- backend/src/main.py (added kols router)
