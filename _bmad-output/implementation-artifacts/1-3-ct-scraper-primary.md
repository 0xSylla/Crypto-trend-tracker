# Story 1.3: CT Scraper — Primary Implementation

Status: done

## Story

As a **user**,
I want the system to scrape posts from my tracked KOL accounts,
so that I have fresh CT content to generate engagement from.

## Acceptance Criteria

1. Scraping is triggered and scrapes recent posts from tracked KOLs
2. Scraped posts are stored in scraped_posts table with author_handle, content, engagement_metrics, scraped_at
3. The scraper implements BaseScraper ABC interface
4. ScraperManager orchestrates the primary scraper
5. Scrape results are logged in scrape_logs table (timestamp, status, posts_scraped)
6. POST /api/scrape/trigger triggers a manual scrape cycle

## Tasks / Subtasks

- [x] Task 1: Create BaseScraper ABC (AC: #3)
  - [x] Create `backend/src/scraper/base.py` with abstract methods: scrape_kol(handle) -> list[dict], scrape_trending() -> list[dict]

- [x] Task 2: Create twikit-based community scraper (AC: #1, #2, #3)
  - [x] Install twikit 2.3.3: `uv add twikit`
  - [x] Create `backend/src/scraper/community.py` implementing BaseScraper
  - [x] scrape_kol: search tweets from user, return structured data with engagement metrics
  - [x] Handle errors gracefully (return empty list, log error, don't crash)

- [x] Task 3: Create ScraperManager (AC: #4, #5)
  - [x] Create `backend/src/scraper/manager.py`
  - [x] Orchestrate primary + optional fallback scraper
  - [x] scrape_all_kols(db): load KOL list, scrape each, store in scraped_posts
  - [x] scrape_trending(db): scrape trending CT content
  - [x] Log success/failure/skipped to scrape_logs table

- [x] Task 4: Create scrape service and API route (AC: #6)
  - [x] Create `backend/src/services/batch_service.py` with run_scrape orchestration
  - [x] Create `backend/src/api/routes/scrape.py` — POST /api/scrape/trigger
  - [x] Register router in main.py

- [x] Task 5: Write tests (AC: all)
  - [x] Test BaseScraper ABC can't be instantiated directly
  - [x] Test ScraperManager scrapes KOLs and stores posts (MockScraper)
  - [x] Test ScraperManager logs results to scrape_logs
  - [x] Test ScraperManager fallback on primary failure
  - [x] Test ScraperManager handles no KOLs gracefully
  - [x] Test ScraperManager trending scrape
  - [x] Test scrape trigger API endpoint returns 200

## Dev Notes

### Scraper Research (March 2026)
- **twikit**: Free, no API key needed, uses Twitter internal API. Supports search tweets, get user tweets, trending topics.
- Requires Twitter/X account cookies for authentication (store in .env)
- May break if Twitter changes internal API — this is expected and mitigated by pluggable architecture
- For V1: use twikit as primary. Playwright fallback comes in Story 1.5.

### Architecture Compliance
- BaseScraper ABC in scraper/base.py — concrete scrapers NEVER imported outside manager
- ScraperManager handles orchestration — services call manager, not scrapers
- All scraper errors caught in manager, logged, partial results returned
- scrape_logs table tracks every scrape attempt

### Key Files from Previous Stories
- backend/src/db/models.py — ScrapedPost, ScrapeLog models
- backend/src/services/kol_service.py — list_kols for getting tracked accounts
- backend/src/db/database.py — get_db, get_session_factory

### References
- [Source: _bmad-output/planning-artifacts/architecture.md — Pluggable Module Pattern, Scraping Approach]
- [Source: _bmad-output/planning-artifacts/epics.md — Epic 1, Story 1.3]
- [Source: _bmad-output/project-context.md — Pluggable Module Pattern]

## Dev Agent Record

### Agent Model Used

Claude Opus 4.6 (1M context)

### Debug Log References

- twikit 2.3.3 installed with 12 sub-dependencies
- js2py deprecation warnings in tests (co_lnotab) — cosmetic, from twikit dependency

### Completion Notes List

- BaseScraper ABC with scrape_kol and scrape_trending abstract methods
- CommunityScraper using twikit: searches tweets by user handle, extracts engagement metrics
- ScraperManager with primary + fallback orchestration, scrape_logs tracking
- batch_service.py orchestrates full scrape (KOLs + trending)
- POST /api/scrape/trigger endpoint for manual scraping
- 7 new tests (6 scraper unit tests with MockScraper + 1 API test), total suite: 28 passing
- Note: twikit requires Twitter cookies for auth — will need setup before live scraping

### File List

**New Files:**
- backend/src/scraper/base.py
- backend/src/scraper/community.py
- backend/src/scraper/manager.py
- backend/src/services/batch_service.py
- backend/src/api/routes/scrape.py
- backend/tests/scraper/__init__.py
- backend/tests/scraper/test_scraper.py
- backend/tests/api/test_scrape.py

**Modified Files:**
- backend/src/main.py (added scrape router)
- backend/pyproject.toml (added twikit dependency)
