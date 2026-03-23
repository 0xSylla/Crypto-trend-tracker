---
stepsCompleted: [1, 2, 3, 4]
status: 'complete'
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/architecture.md', '_bmad-output/planning-artifacts/ux-design-specification.md']
---

# Twitter Bot - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for Twitter Bot, decomposing the requirements from the PRD, UX Design, and Architecture into implementable stories.

## Requirements Inventory

### Functional Requirements

- FR1: System can scrape posts from a user-defined list of tracked KOL Twitter/X accounts on a scheduled basis
- FR2: System can detect trending topics across Crypto Twitter based on engagement velocity and volume
- FR3: System can rank and prioritize scraped content by relevance and recency
- FR4: System can cache scraped data so it remains available if a subsequent scrape fails
- FR5: System can execute scraping on a configurable schedule (morning and afternoon batches)
- FR6: System can use fallback scraping methods when the primary method fails
- FR7: System can generate suggested comments for specific KOL posts using scraped context
- FR8: System can generate suggested quote tweets for trending topics using scraped context
- FR9: System can generate suggested original tweets synthesized from trending CT activity
- FR10: System can produce a one-line context summary alongside each generated suggestion
- FR11: System can generate content in varied tones (funny, informative, contrarian) depending on topic context
- FR12: System can organize generated suggestions into batches for morning and afternoon review sessions
- FR13: User can view a batch of generated suggestions as a card-based interface
- FR14: User can approve a suggestion from a card
- FR15: User can edit a suggestion before approving it
- FR16: User can skip/reject a suggestion
- FR17: User can copy approved content to clipboard for manual posting
- FR18: User can distinguish between comment suggestions, QT suggestions, and original tweet suggestions
- FR19: User can see the original post context (who posted, what they said) alongside each suggestion
- FR20: User can switch between morning and afternoon batches
- FR21: User can add a Twitter/X account to the tracked KOL list
- FR22: User can remove a Twitter/X account from the tracked KOL list
- FR23: User can view the full list of currently tracked KOL accounts
- FR24: User can optionally categorize tracked KOL accounts
- FR25: User can view the status of recent scrape operations (success/failure, timestamp)
- FR26: User can view their approval rate statistics over time
- FR27: User can manually trigger a scrape cycle
- FR28: User can adjust topic filtering preferences to reduce unwanted content categories
- FR29: System can display clear error messages when scraping or generation fails
- FR30: User can view a system status overview (last scrape time, batch readiness, pipeline health)
- FR31: System can persist all scraped posts, generated suggestions, and approval decisions in a local database
- FR32: System can track which suggestions were approved, edited, or skipped for future quality improvement
- FR33: System can store KOL list and configuration settings persistently across sessions

### NonFunctional Requirements

- NFR1: Dashboard card interactions (approve/edit/skip) must complete in <100ms
- NFR2: Dashboard initial load must complete in <1 second
- NFR3: Full batch generation (scrape + LLM generation) must complete in <5 minutes
- NFR4: Individual scrape cycle must complete in <2 minutes
- NFR5: Copy-to-clipboard action must be instantaneous (<50ms)
- NFR6: Twitter/X credentials and API keys must be stored in environment variables
- NFR7: LLM API keys must be stored in environment variables
- NFR8: Local SQLite database must not be exposed to network access
- NFR9: No sensitive data (credentials, tokens) logged in application output
- NFR10: Scraping layer must be designed as a pluggable module
- NFR11: LLM integration must support multiple providers via a common interface
- NFR12: System must handle Twitter/X rate limits and API errors gracefully
- NFR13: System must handle LLM API timeouts and errors gracefully
- NFR14: System must successfully generate at least 1 batch per day on 95%+ of days
- NFR15: Cached data must survive scraper failures
- NFR16: Application must recover cleanly from crashes without data corruption
- NFR17: Scheduled scrape jobs must auto-restart after system reboot

### Additional Requirements

**From Architecture:**
- Monorepo project initialization: uv init (backend) + pnpm create vite (frontend)
- Database schema: 6 tables (kols, scraped_posts, suggestions, batches, reviews, scrape_logs) via SQLAlchemy + Alembic
- Pluggable module pattern: BaseScraper ABC + ScraperManager with fallback chain
- Pluggable module pattern: BaseLLMProvider ABC + LLMManager with fallback chain
- Service layer: batch_service, review_service, kol_service between routes and business logic
- APScheduler integration with FastAPI lifespan for scheduled batch generation
- Vite proxy config for frontend-to-backend dev communication
- FastAPI static file mount for production-local serving
- Pydantic camelCase alias_generator for API serialization
- OpenRouter as primary LLM provider, Groq as fallback
- Hybrid scraping: community scraper primary + Playwright fallback

**From UX Design:**
- Tinder-style card review flow with keyboard shortcuts (arrow keys, D/A, E, Ctrl+Z)
- Card stack visual effect + next card preview at 50% opacity
- Dashboard landing page with batch metrics and Start Review button
- Inline edit mode (E to enter, Enter to confirm+approve, Escape to cancel)
- Progress bar always visible during review (X/Y reviewed, Z approved)
- Color-coded content type badges (green=comment, purple=QT, amber=original)
- Approved items one-at-a-time copy flow with per-item Copy button
- Dark mode purple glow theme with Tailwind + shadcn/ui
- Card dimensions: max-width 600px, 24px padding, 12px border-radius
- Auto-advance after approve/skip, 150ms card transition animation
- Navigation hidden during review mode
- Completion screen: "Done! X/Y approved" with View Approved button

### FR Coverage Map

| FR | Epic | Description |
|----|------|-------------|
| FR1 | Epic 1 | Scrape KOL accounts |
| FR2 | Epic 1 | Detect trending topics |
| FR3 | Epic 1 | Rank and prioritize content |
| FR4 | Epic 1 | Cache scraped data |
| FR5 | Epic 1 | Scheduled scraping |
| FR6 | Epic 1 | Fallback scraping methods |
| FR7 | Epic 2 | Generate comments |
| FR8 | Epic 2 | Generate QTs |
| FR9 | Epic 2 | Generate originals |
| FR10 | Epic 2 | Context summaries |
| FR11 | Epic 2 | Varied tones |
| FR12 | Epic 2 | Batch organization |
| FR13 | Epic 3 | Card-based UI |
| FR14 | Epic 3 | Approve suggestion |
| FR15 | Epic 3 | Edit suggestion |
| FR16 | Epic 3 | Skip suggestion |
| FR17 | Epic 3 | Copy to clipboard |
| FR18 | Epic 3 | Content type badges |
| FR19 | Epic 3 | Original post context |
| FR20 | Epic 3 | Batch switching |
| FR21 | Epic 4 | Add KOL account |
| FR22 | Epic 4 | Remove KOL account |
| FR23 | Epic 4 | View KOL list |
| FR24 | Epic 4 | Categorize KOLs |
| FR25 | Epic 5 | Scrape status |
| FR26 | Epic 5 | Approval rate stats |
| FR27 | Epic 5 | Manual scrape trigger |
| FR28 | Epic 5 | Topic filtering |
| FR29 | Epic 5 | Error messages |
| FR30 | Epic 5 | System status overview |
| FR31 | Epic 1 | Persist data |
| FR32 | Epic 3 | Track review decisions |
| FR33 | Epic 1 | Store KOL list and config |

## Epic List

### Epic 1: Project Foundation & Data Pipeline
Establish the project infrastructure and enable the core data pipeline — scraping CT content and storing it reliably. After this epic, the system can scrape KOL posts and trending topics on a schedule, with data persisted and cached.
**FRs covered:** FR1, FR2, FR3, FR4, FR5, FR6, FR31, FR33

### Epic 2: Content Generation Engine
Transform scraped CT data into contextual engagement suggestions ready for review. After this epic, the system generates batches of comments, QTs, and original tweets with context summaries in varied tones.
**FRs covered:** FR7, FR8, FR9, FR10, FR11, FR12

### Epic 3: Review Dashboard & Engagement Flow
Enable the user to review, approve, edit, and copy engagement content through a fast Tinder-style card interface. After this epic, user opens the dashboard, reviews suggestions with keyboard shortcuts, and copies approved content for posting.
**FRs covered:** FR13, FR14, FR15, FR16, FR17, FR18, FR19, FR20, FR32

### Epic 4: KOL Management
Give the user full control over which CT accounts are tracked. After this epic, user can add, remove, view, and categorize KOL accounts.
**FRs covered:** FR21, FR22, FR23, FR24

### Epic 5: System Health & Configuration
Give the user visibility into pipeline health and control over content preferences. After this epic, user can monitor scraper status, view stats, trigger scrapes, and filter topics.
**FRs covered:** FR25, FR26, FR27, FR28, FR29, FR30

## Epic 1: Project Foundation & Data Pipeline

Establish the project infrastructure and enable the core data pipeline — scraping CT content and storing it reliably.

### Story 1.1: Project Initialization & Monorepo Setup

As a **developer**,
I want the project scaffolded with backend and frontend directories, dependencies installed, and database schema created,
So that I have a working development environment to build upon.

**Acceptance Criteria:**

**Given** a fresh checkout of the repository
**When** I run the backend and frontend initialization commands
**Then** the monorepo structure exists with backend/ (FastAPI + uv) and frontend/ (Vite + React + pnpm)
**And** SQLite database is created with all 6 tables (kols, scraped_posts, suggestions, batches, reviews, scrape_logs) via Alembic migration
**And** .env.example exists with placeholder values for OPENROUTER_KEY, GROQ_KEY
**And** backend starts on localhost:8000 with FastAPI docs at /docs
**And** frontend starts on localhost:3000 with Vite proxy to backend
**And** a health check endpoint GET /api/status returns 200

### Story 1.2: KOL Account Tracking (Backend)

As a **user**,
I want to add Twitter/X accounts to my tracked KOL list,
So that the system knows which accounts to scrape for content.

**Acceptance Criteria:**

**Given** the backend is running
**When** I POST to /api/kols with a handle (e.g., "@HsakaTrades")
**Then** the account is saved to the kols table with is_pinned=true
**And** GET /api/kols returns the full list of tracked accounts
**When** I DELETE /api/kols/{id}
**Then** the account is removed from the tracked list
**And** the kols table persists across application restarts

### Story 1.3: CT Scraper — Primary Implementation

As a **user**,
I want the system to scrape posts from my tracked KOL accounts,
So that I have fresh CT content to generate engagement from.

**Acceptance Criteria:**

**Given** at least one KOL account is tracked
**When** a scrape cycle is triggered
**Then** the system scrapes recent posts from each tracked KOL using the primary community scraper
**And** scraped posts are stored in scraped_posts table with author_handle, content, engagement_metrics, scraped_at
**And** the scraper implements BaseScraper ABC interface
**And** ScraperManager orchestrates the primary scraper
**And** scrape results are logged in scrape_logs table (timestamp, status, posts_scraped)

### Story 1.4: Trending Topic Detection

As a **user**,
I want the system to detect what's trending on Crypto Twitter,
So that I can engage with the hottest topics, not just specific accounts.

**Acceptance Criteria:**

**Given** the scraper is operational
**When** a scrape cycle runs
**Then** the system also scrapes/detects trending CT topics based on engagement velocity
**And** trending posts are stored in scraped_posts with trend_topic populated
**And** content is ranked by relevance and recency
**And** trending detection runs alongside KOL scraping in the same cycle

### Story 1.5: Scraper Fallback & Caching

As a **user**,
I want the scraper to fall back to an alternative method when the primary fails,
So that I still get content even when Twitter changes things.

**Acceptance Criteria:**

**Given** the primary scraper fails (error, timeout, blocked)
**When** the ScraperManager detects the failure
**Then** it automatically attempts the Playwright fallback scraper
**And** the fallback implements the same BaseScraper ABC interface
**And** partial results from fallback are still stored in scraped_posts
**And** scrape_logs records the failure, fallback method used, and result
**And** previously cached scraped_posts remain available regardless of scraper failure

### Story 1.6: Scheduled Scraping Pipeline

As a **user**,
I want scraping to run automatically on a morning and afternoon schedule,
So that fresh content is ready when I open the dashboard.

**Acceptance Criteria:**

**Given** the application is running
**When** the configured morning schedule time arrives (e.g., 6:00 AM)
**Then** APScheduler triggers a full scrape cycle (KOLs + trending)
**And** the same happens at the afternoon schedule time (e.g., 1:00 PM)
**And** schedule times are configurable via .env / config.py
**And** the scheduler integrates with FastAPI lifespan (starts/stops with app)
**And** POST /api/scrape/trigger allows manual scrape execution at any time

## Epic 2: Content Generation Engine

Transform scraped CT data into contextual engagement suggestions ready for review.

### Story 2.1: LLM Provider Integration

As a **developer**,
I want a pluggable LLM provider system with OpenRouter as primary and Groq as fallback,
So that the system can generate content reliably across multiple providers.

**Acceptance Criteria:**

**Given** the backend is running with LLM API keys configured in .env
**When** a generation request is made
**Then** LLMManager sends the request to OpenRouter first
**And** if OpenRouter fails (timeout, rate limit, error), it automatically falls back to Groq
**And** both providers implement BaseLLMProvider ABC interface
**And** the provider used is logged for debugging
**And** API keys are loaded from environment variables, never hardcoded

### Story 2.2: Comment Generation for KOL Posts

As a **user**,
I want the system to generate suggested comments for KOL posts I'm tracking,
So that I can engage with top accounts quickly.

**Acceptance Criteria:**

**Given** scraped_posts exist from tracked KOLs
**When** content generation runs
**Then** the system generates a contextual comment suggestion for each relevant KOL post
**And** each suggestion includes a one-line context summary explaining the original post
**And** suggestions are stored in the suggestions table with type="comment" and linked scraped_post_id
**And** the generated tone varies (funny, informative, contrarian) based on topic context

### Story 2.3: Quote Tweet & Original Tweet Generation

As a **user**,
I want the system to generate QTs for trending topics and original tweets from CT activity,
So that I can engage with trends and post my own takes.

**Acceptance Criteria:**

**Given** scraped trending topics exist in scraped_posts
**When** content generation runs
**Then** the system generates QT suggestions for trending topics (type="qt") with context summaries
**And** the system generates original tweet suggestions synthesized from overall CT activity (type="original")
**And** each suggestion has a one-line context summary
**And** tone varies across suggestions
**And** all suggestions are stored in the suggestions table with correct type

### Story 2.4: Batch Orchestration

As a **user**,
I want generated suggestions organized into morning and afternoon batches,
So that I have fresh content ready for each review session.

**Acceptance Criteria:**

**Given** a scheduled scrape has completed and scraped_posts are available
**When** batch_service runs the full pipeline (scrape then generate then batch)
**Then** a new batch is created in the batches table with period="morning" or "afternoon"
**And** all generated suggestions are linked to the batch via batch_id
**And** the batch contains a mix of comments, QTs, and originals
**And** GET /api/batches/current returns the most recent batch with suggestion counts by type
**And** GET /api/batches/{id}/suggestions returns all suggestions for that batch
**And** full batch generation (scrape + LLM) completes in <5 minutes

## Epic 3: Review Dashboard & Engagement Flow

Enable the user to review, approve, edit, and copy engagement content through a fast Tinder-style card interface.

### Story 3.1: Dashboard Landing Page

As a **user**,
I want to see a batch summary when I open the app,
So that I know what's ready for review before diving in.

**Acceptance Criteria:**

**Given** I open localhost:3000
**When** a batch is available
**Then** I see a greeting and batch summary with metrics (comments count, QTs count, originals count, total)
**And** I see a morning/afternoon batch toggle
**And** I see a preview list of top 4-5 suggestions (truncated with type badges)
**And** I see a "Start Review" button
**And** the dashboard loads in <1 second
**When** no batch is available
**Then** I see a message indicating the next batch is generating with ETA

### Story 3.2: Card Review Flow — Approve & Skip

As a **user**,
I want to review suggestions one at a time using keyboard shortcuts,
So that I can quickly decide which content to post.

**Acceptance Criteria:**

**Given** I click "Start Review" from the dashboard
**When** review mode loads
**Then** I see a centered card (max-width 600px) with: content type badge (color-coded), KOL avatar + handle, one-line context summary, suggestion text, keyboard hints
**And** a faded next card preview appears below at 50% opacity
**And** card stack visual effect shows behind the current card
**And** navigation is hidden — only the card and progress bar are visible
**When** I press right arrow or D
**Then** the current card slides right with green flash (150ms), suggestion is marked approved, next card appears
**When** I press left arrow or A
**Then** the current card fades left (150ms), suggestion is marked skipped, next card appears
**And** card interactions complete in <100ms
**And** each review decision is persisted to the reviews table via POST /api/suggestions/{id}/review

### Story 3.3: Card Review Flow — Edit & Undo

As a **user**,
I want to edit suggestions before approving and undo accidental actions,
So that I can add my personal touch and recover from mistakes.

**Acceptance Criteria:**

**Given** I am in review mode viewing a card
**When** I press E
**Then** the suggestion text becomes editable inline (no modal, no popup) with a blue border highlight
**And** the cursor is active in the text
**When** I press Enter while in edit mode
**Then** the edited text is saved, the suggestion is marked approved with edited_content, and the next card appears
**When** I press Escape while in edit mode
**Then** the edit is cancelled, text reverts, and I return to the normal card decision state
**When** I press Ctrl+Z at any point during review
**Then** the last action is undone — the previous card slides back in from the direction it left
**And** the undo calls POST /api/suggestions/{id}/undo to revert the review decision

### Story 3.4: Review Progress & Completion

As a **user**,
I want to see my progress during review and a clear completion state,
So that I feel momentum and know when I'm done.

**Acceptance Criteria:**

**Given** I am in review mode
**When** I approve or skip cards
**Then** the progress bar at the top updates showing "X/Y reviewed · Z approved"
**And** the progress bar fills left to right proportionally
**When** I process the last card
**Then** the screen shows "Done! Z/Y approved" with a "View Approved Items" button
**And** I can exit review at any time — progress is saved and I can resume later

### Story 3.5: Approved Items & Copy Flow

As a **user**,
I want to view my approved items and copy them one at a time for posting,
So that I can manually post approved content to Twitter.

**Acceptance Criteria:**

**Given** I have approved items from a review session
**When** I navigate to /approved (or click "View Approved Items")
**Then** I see a list of all approved items for the current batch
**And** each item shows: content type badge, KOL handle (or "Original Tweet"/"Trending: topic"), suggestion text (edited version if edited)
**And** each item has a "Copy" button
**When** I click "Copy" on an item
**Then** the suggestion text is copied to my clipboard
**And** the button briefly shows "Copied!" with green color for 2 seconds
**And** copy completes in <50ms
**And** I can close the view and return to dashboard

### Story 3.6: Batch Switching

As a **user**,
I want to switch between morning and afternoon batches,
So that I can review fresh content at different times of day.

**Acceptance Criteria:**

**Given** I am on the dashboard
**When** I click the morning/afternoon toggle
**Then** the dashboard metrics update to show the selected batch's data
**And** the preview list updates with suggestions from the selected batch
**When** I start a review session
**Then** it uses the currently selected batch
**And** switching batches preserves review progress on the other batch

## Epic 4: KOL Management

Give the user full control over which CT accounts are tracked.

### Story 4.1: KOL Management Page

As a **user**,
I want a dedicated page to manage my tracked KOL accounts,
So that I can control who I'm monitoring without touching config files.

**Acceptance Criteria:**

**Given** I navigate to /kols
**When** the page loads
**Then** I see a text input with placeholder "@handle" and an "Add" button
**And** I see a "Pinned Accounts" section showing all manually added KOLs as cards
**And** each KOL card shows: avatar (initials), name, @handle, "Pinned" badge in purple, and a remove button
**When** I type a handle and click "Add" or press Enter
**Then** the account is added to the pinned list via POST /api/kols
**And** the new KOL card appears in the pinned section immediately
**When** I click remove on a KOL card
**Then** the account is removed via DELETE /api/kols/{id}
**And** the card disappears from the list

### Story 4.2: KOL Categorization

As a **user**,
I want to optionally categorize my tracked KOL accounts,
So that I can organize them by type (DeFi, L1/L2, Trading, etc.).

**Acceptance Criteria:**

**Given** I am on the /kols page
**When** I view a KOL card
**Then** I can optionally assign a category label to the account
**And** categories are stored in the kols table
**When** I view the full KOL list
**Then** accounts can be visually grouped or filtered by category
**And** categorization is optional — accounts without a category still appear normally

## Epic 5: System Health & Configuration

Give the user visibility into pipeline health and control over content preferences.

### Story 5.1: System Status Panel

As a **user**,
I want to see the health of my scraping pipeline and batch generation,
So that I know if the tool is working correctly.

**Acceptance Criteria:**

**Given** I can access the system status (via dashboard or dedicated panel)
**When** the status loads
**Then** I see: last successful scrape timestamp, scrape history for last 7 days (success/fail indicators), current batch readiness status, pipeline health overview
**And** GET /api/status returns all status data
**When** the last scrape failed
**Then** I see a clear error message with: what failed, when it failed, and what method was used
**And** error states use yellow (warning) or red (error) styling per UX spec

### Story 5.2: Manual Scrape Trigger

As a **user**,
I want to manually trigger a scrape cycle,
So that I can get fresh content without waiting for the next scheduled run.

**Acceptance Criteria:**

**Given** I am viewing the system status
**When** I click a "Trigger Scrape" button
**Then** POST /api/scrape/trigger is called
**And** the scrape runs asynchronously
**And** the status panel updates to show the scrape is in progress
**When** the scrape completes
**Then** the status panel refreshes with updated results
**When** the scrape fails
**Then** I see a clear error message and the fallback result if applicable

### Story 5.3: Approval Rate Statistics

As a **user**,
I want to see my approval rate over time,
So that I can gauge whether the tool's suggestions are improving.

**Acceptance Criteria:**

**Given** I have completed at least one review session
**When** I view the stats
**Then** I see: overall approval rate (approved / total reviewed), weekly approval rate trend, total suggestions reviewed, total approved, total skipped
**And** stats are calculated from the reviews table
**And** data updates after each review session

### Story 5.4: Topic Filtering Preferences

As a **user**,
I want to adjust topic filtering to reduce unwanted content categories,
So that the tool doesn't suggest engagement on topics I want to avoid.

**Acceptance Criteria:**

**Given** I access topic filtering settings
**When** I view the filter options
**Then** I see content categories I can enable/disable (e.g., memecoins, NFTs, regulatory, DeFi, L1/L2, trading)
**When** I disable a category (e.g., memecoins)
**Then** future batch generation excludes or reduces suggestions related to that category
**And** filter preferences are persisted in the database across sessions
**And** existing batches are not retroactively affected — only new batches respect the filter
