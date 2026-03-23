# Story 1.6: Scheduled Scraping Pipeline

Status: done

## Story

As a **user**,
I want scraping to run automatically on a morning and afternoon schedule,
so that fresh content is ready when I open the dashboard.

## Acceptance Criteria

1. APScheduler triggers scrape at configured morning time - IMPLEMENTED
2. APScheduler triggers scrape at configured afternoon time - IMPLEMENTED
3. Schedule times configurable via .env / config.py - IMPLEMENTED
4. Scheduler integrates with FastAPI lifespan (starts/stops with app) - IMPLEMENTED
5. POST /api/scrape/trigger allows manual scrape at any time - IMPLEMENTED (Story 1.3)

## Tasks / Subtasks

- [x] Task 1: Create scheduler jobs module
  - [x] Create backend/src/scheduler/jobs.py with AsyncIOScheduler
  - [x] scheduled_scrape() async job that creates DB session and runs full scrape
  - [x] setup_scheduler() configures morning + afternoon cron jobs from settings
  - [x] shutdown_scheduler() for graceful cleanup

- [x] Task 2: Wire scheduler into FastAPI lifespan
  - [x] Import setup_scheduler/shutdown_scheduler in main.py
  - [x] Call setup in lifespan startup, shutdown in lifespan cleanup

- [x] Task 3: Verify all tests still pass
  - [x] 30/30 tests passing — no regressions

## Dev Agent Record

### Agent Model Used
Claude Opus 4.6 (1M context)
### Completion Notes List
- APScheduler AsyncIOScheduler configured with two cron jobs
- Morning/afternoon times parsed from Settings (MORNING_SCHEDULE, AFTERNOON_SCHEDULE)
- Jobs use replace_existing=True for idempotent restarts
- Scheduler creates its own DB session via get_session_factory() (not FastAPI dependency injection)
- FastAPI lifespan starts scheduler on startup, shuts down on app exit
- Total test suite: 30 tests, all passing
### File List
**New:** backend/src/scheduler/jobs.py
**Modified:** backend/src/main.py (lifespan wired to scheduler)
