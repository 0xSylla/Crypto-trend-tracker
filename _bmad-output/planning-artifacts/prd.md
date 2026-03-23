---
stepsCompleted: [1, 2, 3, 4, 5-skipped, 6, 7, 8, 9, 10, 11-complete]
inputDocuments: ['_bmad-output/planning-artifacts/product-brief-Twitter-Bot-2026-03-20.md', '_bmad-output/analysis/brainstorming-session-2026-03-20.md']
workflowType: 'prd'
lastStep: 1
briefCount: 1
brainstormingCount: 1
researchCount: 0
projectDocsCount: 0
---

# Product Requirements Document - Twitter Bot

**Author:** Milord
**Date:** 2026-03-20

## Executive Summary

Twitter Bot is a personal Crypto Twitter engagement engine that automates the discovery, digestion, and content generation pipeline for CT growth. It solves a specific time-value problem: crypto professionals need ~50 quality daily engagements across trending topics and top KOL posts to grow their presence, but staying current with CT's fast-moving landscape demands hours of scrolling that a day job doesn't allow.

The tool operates as a three-stage pipeline: (1) a CT Pulse Engine that scrapes and detects trending topics across all of Crypto Twitter while monitoring pinned KOL accounts, (2) an LLM Content Generator that produces contextual comments, quote tweets, and original posts with one-line context summaries, and (3) a card-based Review Dashboard designed for <3 minute sessions where the user approves, edits, or skips suggestions before manually posting to Twitter.

The MVP targets a single user (the builder) with two daily review sessions totaling ~5 minutes. Approved content is copy-pasted manually — no Twitter API posting in V1. The long-term vision is a SaaS platform serving the broader crypto professional community.

### What Makes This Special

- **Contextual generation, not just scheduling** — the only tool that generates *what* to say, not just *when* to say it. Existing CT tools (Typefully, Hypefury, TweetDeck) help post content you've already created. This tool creates the content.
- **CT-wide trend detection** — not locked to a single crypto vertical. Follows whatever CT is talking about right now — from a $50M fat-finger swap to a new chain launch to geopolitical events affecting markets.
- **Human-in-the-loop by design** — never fully autopilot. Every post is reviewed and approved, maintaining voice authenticity without requiring voice profile training in V1.
- **5-minute daily commitment** — built for busy professionals, not full-time influencers. The entire engagement workflow fits between standups.
- **Personal tool to SaaS pipeline** — V1 proves the concept on the builder's own account; growth results become the marketing story for the SaaS product.

## Project Classification

**Technical Type:** Web Application (dashboard + backend pipeline)
**Domain:** Crypto/Social Media (fintech-adjacent, content-focused)
**Complexity:** Medium
**Project Context:** Greenfield — new project

The project combines web scraping, LLM integration, and a lightweight web frontend. No financial transactions, custody, or KYC/AML requirements reduce fintech-typical compliance overhead. Primary technical risks center on Twitter/X scraping reliability and LLM content quality rather than regulatory concerns.

## Success Criteria

### User Success

**The "Aha!" Moment:** The user realizes they're appearing in every major CT conversation with just 5 minutes of daily effort. Notifications are active, followers are growing, and it feels effortless.

**Measurable User Outcomes:**
- Follower growth: 0 → 1K (month 2), 1K → 5K (month 6)
- Daily engagement consistency: 50 posts/day, zero missed days
- Review experience: <3 minutes per session, twice daily
- Approval rate: >50% of suggestions approved (tool understands context)
- KOL visibility: Replies or follows from tracked KOLs within first month
- Inbound opportunities: First job/sponsorship DM within 3 months

### Business Success

**V1 Validation (Personal Tool):**
- Tool runs reliably end-to-end for 2+ weeks without failure
- Measurable follower growth rate increase vs. pre-tool baseline within 1 month
- Organic demand signal: people start asking "how are you doing this?"

**SaaS Go/No-Go Trigger:**
- People requesting access or asking how to replicate the results
- This is the organic demand validation — no artificial trigger needed

**SaaS Targets (Post-Validation):**
- Paying users within 3 months of SaaS launch
- Retention: users stay because the tool delivers measurable growth

### Technical Success

- **Scraping reliability:** CT Pulse Engine runs on schedule without failures, fresh data for every morning/afternoon session
- **Trend accuracy:** >80% of surfaced trends are genuinely trending on CT
- **Time to trend:** <4 hours from trend emerging to content ready for review
- **LLM quality:** Generated content is contextually relevant and tonally varied (not repetitive or generic)
- **Dashboard performance:** Cards load instantly, approve/edit/skip flow has zero friction
- **Content diversity:** Every batch contains a healthy mix of comments, QTs, and originals

### Measurable Outcomes

| Outcome | Metric | Target | Timeframe |
|---------|--------|--------|-----------|
| Follower growth | Followers | 1,000 | Month 2 |
| Follower growth | Followers | 5,000 | Month 6 |
| Tool quality | Approval rate | >50% | Ongoing |
| Time efficiency | Review time | <3 min/session | Ongoing |
| Consistency | Daily posts | 50/day, 0 missed | Ongoing |
| Trend detection | Relevance | >80% accurate | Ongoing |
| Opportunity | Inbound DMs | First within 3 months | Month 3 |
| SaaS signal | Organic demand | People asking "how?" | No fixed date |

## Product Scope

### MVP — Minimum Viable Product

1. **CT Pulse Engine** — Scrape trending topics + monitor manually pinned KOL accounts on a schedule
2. **LLM Content Generator** — Produce comments, QTs, and originals with context summaries
3. **Review Dashboard** — Card-based approve/edit/skip UI for <3 min sessions
4. **KOL List Management** — Add/remove tracked accounts

**Not in MVP:** Auto-posting, Telegram notifications, KOL auto-discovery, voice profiles, analytics, mobile UI

**MVP is proven when:** Pipeline runs daily for 2+ weeks, >50% approval rate, measurable follower growth within 1 month

### Growth Features (Post-MVP)

- **V2:** Drip posting (auto-post approved content), Telegram notifications, KOL auto-discovery, basic engagement analytics
- **V3:** Voice profile training, smart scheduling, trend prediction, content performance tracking

### Vision (Future)

**SaaS Platform** — Multi-tenant product with per-user voice profiles, niche configuration, team dashboards, and subscription billing. Marketing powered by the builder's own growth story: *"I went from 0 to 5K in 6 months — here's the tool."*

## User Journeys

### Journey 1: Milord — From Invisible Builder to CT Presence (Happy Path)

Milord is a blockchain developer who's been heads-down building for years. His Twitter account has been gathering dust — a few retweets from 2023 and a profile pic he keeps meaning to update. He knows the crypto space inside out, has opinions on every protocol launch and market event, but by the time he finishes his work day and opens Twitter, the conversation has moved on. He watches accounts with half his knowledge get sponsorship deals and speaking invitations, and thinks: *"That should be me."*

One evening, after reading yet another thread about CT growth hacking, he sets up his Twitter Bot tool. He spends 20 minutes on initial configuration — adds 30 KOL accounts he respects (Cobie, Hsaka, DefiIgnas, a few others), and kicks off the first scrape. The tool churns through CT overnight.

The next morning at 7am, his dashboard lights up: *"28 comments, 12 QTs, 4 originals ready for review."* He opens the card-based UI over coffee. The first card shows: **Context:** *"@CryptoKOL posted about the new Plasma chain launch getting 500M TVL in 24h"* — **Suggested comment:** *"The TVL velocity here reminds me of early Arbitrum. The question isn't whether people bridge — it's whether they stay after incentives dry up."* Milord smiles — that's actually sharp. He hits approve. The next card is about a memecoin drama — the suggestion is too generic. He hits skip. Another one about a DeFi exploit — he edits the suggestion to add a technical detail only a dev would know, then approves.

Three minutes later, he's approved 22 items. He closes the dashboard and opens VS Code for his day job.

By afternoon, a second batch is ready. Fresh trends from the morning — a whale wallet movement, a new governance proposal controversy. Another 2 minutes of review, 24 more approved. He copies them to Twitter throughout the day.

The breakthrough comes in week 3. A KOL he's been commenting under replies to one of his takes: *"Good point actually."* His follower count, which had been flat at 47 for two years, is now at 340 and climbing. By month 2, he crosses 1,000. People start DMing him: *"Your takes are always on point — how do you keep up with everything?"*

He grins. Five minutes a day.

### Journey 2: Milord — When the Pipeline Breaks (Edge Case)

It's a Tuesday morning. Milord opens his dashboard expecting the usual batch. Instead: *"0 suggestions ready."* The scraper failed overnight — Twitter changed something in their page structure and the scraping layer couldn't pull data.

Milord checks the system status on the dashboard. A clear error message: *"Scrape failed at 3:14am — Twitter page structure change detected. Last successful scrape: 11pm yesterday."* The KOL list data from yesterday is still cached.

He has two options: wait for a fix, or manually trigger a re-scrape with fallback methods. He hits "Retry with fallback" — the tool switches to an alternative scraping approach. It takes 10 minutes instead of the usual 2, and pulls fewer posts, but a batch of 18 suggestions appears. Not the full 44, but enough to keep his presence alive for the day.

That evening, he updates the scraper configuration to handle the new page structure. Tomorrow, it's back to normal.

The lesson: the tool degrades gracefully. A bad day means fewer suggestions, not zero engagement.

### Journey 3: Milord — The System Administrator (Config & Maintenance)

Once a week, Milord spends 10 minutes on system maintenance. He opens the KOL management page.

He notices a new account has been blowing up this week — a dev who just launched a viral thread about ZK proofs. He adds them to his tracked list. He also removes an account that went inactive last month — no point scraping dead posts.

He checks the scraper health panel: last 7 days, 13 out of 14 scheduled scrapes succeeded. One failure on Thursday, auto-recovered. Trend detection accuracy feels high — almost everything surfaced was genuinely trending.

He glances at his approval stats: 58% approval rate this week, up from 52% last week. The LLM is getting better suggestions as it accumulates context about what he approves vs. skips.

He makes a mental note: the tool suggested too many memecoin takes this week. He adjusts a topic filter to reduce low-quality memecoin content. Back to building.

### Journey Requirements Summary

| Journey | Capabilities Revealed |
|---------|----------------------|
| **Happy Path** | Scraping pipeline, trend detection, LLM generation with context summaries, card-based review UI (approve/edit/skip), batch management (morning/afternoon), copy-to-clipboard for posting |
| **Edge Case** | Error reporting & status display, fallback scraping methods, cached data retention, graceful degradation, retry mechanisms |
| **Admin/Config** | KOL list management (add/remove), scraper health monitoring, approval rate tracking, topic filtering, system status dashboard |

## Innovation & Novel Patterns

### Detected Innovation Areas

**Integration Innovation:** Twitter Bot's novelty lies not in any single technology but in the unique pipeline that combines four distinct capabilities into one seamless workflow:

1. **CT-wide trend detection** (scraping + pattern recognition) — exists in isolation (e.g., trending tools)
2. **Contextual LLM content generation** (AI writing) — exists in isolation (e.g., ChatGPT, copy tools)
3. **Fast human review interface** (approval UX) — exists in isolation (e.g., content calendars)
4. **Social media engagement strategy** (growth hacking) — exists as advice, not as a tool

No existing product combines all four into a single pipeline purpose-built for CT growth. The innovation is the *wiring* — turning a multi-hour manual workflow into a 5-minute automated pipeline.

### Market Context & Competitive Landscape

- **Scheduling tools** (Typefully, Hypefury, Buffer) — help you post, not think
- **AI writing tools** (ChatGPT, Jasper, Copy.ai) — generate text but have no CT awareness or trend detection
- **CT aggregators** (TweetDeck, Nansen) — show you what's happening but don't generate engagement
- **Growth playbooks** (courses, threads) — teach the strategy but don't execute it

Twitter Bot sits in the gap between all of these.

### Validation Approach

- **V1 proves the pipeline works** on a single user (the builder) with measurable growth metrics
- **Approval rate** (>50%) validates that the LLM + trend detection combination produces useful output
- **Follower growth** validates that the strategy (50 engagements/day via this pipeline) actually works
- **Organic demand** ("how are you doing this?") validates market need beyond one user

### Risk Mitigation

- **Scraping fragility:** Twitter/X may block or change structure — mitigate with multiple fallback scraping methods and cached data
- **LLM quality plateau:** Generated content may feel generic over time — mitigate with topic filtering, tone variation, and the human editing pass
- **Platform risk:** Twitter/X policy changes could impact automated engagement — mitigate by keeping human-in-the-loop (no auto-posting in V1) to stay within terms of service
- **"Bot detection":** If content feels formulaic, CT community may notice — mitigate through human curation and editing layer

## Web Application Specific Requirements

### Project-Type Overview

Twitter Bot is a **Single Page Application (SPA)** with a Python backend. The frontend serves as a fast, card-based review dashboard; the backend handles scraping, trend detection, LLM orchestration, and data storage. V1 runs entirely locally — no cloud hosting, no public-facing URLs.

### Technical Architecture Considerations

**Frontend (SPA):**
- TypeScript/React SPA — reactive, no page reloads during review sessions
- Card-based UI optimized for rapid approve/edit/skip flow
- Batch view switching (morning/afternoon)
- Copy-to-clipboard for approved content
- KOL list management interface
- System status and scraper health panel

**Backend (Python):**
- Scraping pipeline with scheduled execution (morning + afternoon batches)
- Trend detection and scoring logic
- LLM integration layer (free API tiers — Groq, OpenAI, etc.)
- SQLite database for posts, suggestions, KOL list, approval history
- REST API serving the SPA

**Browser Support (V1):**
- Chrome/Chromium only — single user, local tool
- Cross-browser support deferred to SaaS version

**Real-time:**
- Not required for V1 — dashboard loads pre-generated batches
- Future: WebSocket for live trend alerts (V2+)

**SEO:** N/A — local tool, no public pages

**Accessibility:** Minimal for V1 — basic keyboard navigation. WCAG compliance deferred to SaaS version.

### Performance Targets

| Metric | Target | Rationale |
|--------|--------|-----------|
| **Dashboard load** | <1 second | Batch is pre-generated, just rendering cards |
| **Card interaction** | <100ms | Approve/edit/skip must feel instant |
| **Batch generation** | <5 minutes | Scrape + LLM generation completes before review session |
| **Scrape cycle** | <2 minutes | Fetch KOL posts and trending topics efficiently |

### Responsive Design

- **V1:** Desktop-only — optimized for laptop screen (Dell Latitude)
- **SaaS:** Responsive design for tablet/mobile review sessions

### Implementation Considerations

- **Local-first architecture:** Everything runs on localhost — no deployment, no auth, no HTTPS needed for V1
- **SaaS-ready patterns:** Structure code with separation of concerns (API layer, scraping layer, LLM layer, UI layer) so the transition to hosted SaaS is clean
- **Database:** SQLite for V1, easy migration path to PostgreSQL for SaaS
- **API design:** RESTful endpoints between frontend and backend — this becomes the SaaS API later

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-Solving MVP — solve the core problem with minimum features
**Resource Requirements:** Solo developer (Milord), evenings/weekends, Dell Latitude laptop
**Build Order:** Scraping layer first (highest risk, validates entire pipeline), then LLM generation, then dashboard, then KOL management

### MVP Feature Set (Phase 1)

**Core User Journeys Supported:**
- Happy Path (Journey 1) — full scrape → generate → review → copy-paste flow
- Admin/Config (Journey 3) — basic KOL list management

**Must-Have Capabilities:**

| Feature | Risk | Priority | Notes |
|---------|------|----------|-------|
| CT scraping & trend detection | HIGH | Build first | Validate before anything else. Research scraping approaches as first task. |
| LLM content generation | MEDIUM | Build second | Free API tiers (Groq, OpenAI). Test quality early. |
| Review dashboard | LOW | Build third | Standard React SPA. Card-based approve/edit/skip. |
| KOL list management | LOW | Build fourth | Simple CRUD. Add/remove tracked accounts. |

**Explicitly NOT in MVP:**
- Auto-posting / drip scheduling
- Telegram notifications
- KOL auto-discovery
- Voice profiles
- Analytics / engagement tracking
- Mobile-responsive UI
- Error recovery UI (Journey 2) — manual fix is acceptable for V1

### Post-MVP Features

**Phase 2 — Automation (after V1 validated):**
- Drip posting via Twitter API (auto-post approved content on schedule)
- Telegram notifications ("your batch is ready")
- KOL auto-discovery (track who's getting engagement right now)
- Basic engagement analytics in dashboard
- Graceful error handling and fallback scraping (Journey 2)

**Phase 3 — Intelligence (after growth proven):**
- Voice profile training from user's tweet history
- Smart scheduling (post when audience is most active)
- Trend prediction (catch trends before they peak)
- Content performance tracking

**Phase 4 — SaaS (after organic demand):**
- Multi-tenant architecture
- User onboarding and auth
- Per-user voice profiles and niche configuration
- Team dashboards for crypto projects
- Subscription billing
- Cross-browser and mobile support

### Risk Mitigation Strategy

**Technical Risks:**

| Risk | Impact | Mitigation |
|------|--------|------------|
| **Twitter scraping blocked** | Critical — kills entire pipeline | Research multiple approaches before committing. Prototype scraping first. Consider: browser automation, RSS, community APIs, third-party scraping services. |
| **LLM free tier limits** | High — can't generate 50 suggestions/day | Test actual token usage early. Have fallback to multiple providers. Batch requests efficiently. |
| **LLM quality too low** | Medium — <50% approval rate | Iterate on prompts. Include rich context (original post + trend summary). Accept that human editing bridges the gap. |
| **Scraper maintenance burden** | Medium — constant breakage | Design scraper as a pluggable module. Easy to swap scraping method without touching rest of pipeline. |

**Market Risks:**
- Strategy might not work (50 comments/day might not grow account) — mitigate by tracking metrics from week 1 and adjusting approach
- CT community might detect AI-generated content — mitigate through human curation and editing

**Resource Risks:**
- Solo developer with a day job — mitigate by building in strict priority order (scraping first). If time runs out, at least the riskiest piece is validated.
- **Absolute minimum viable version:** Python script that scrapes, generates suggestions in a text file, no UI. Dashboard is a nice-to-have on top of the core pipeline.

## Functional Requirements

### CT Scraping & Trend Detection

- **FR1:** System can scrape posts from a user-defined list of tracked KOL Twitter/X accounts on a scheduled basis
- **FR2:** System can detect trending topics across Crypto Twitter based on engagement velocity and volume
- **FR3:** System can rank and prioritize scraped content by relevance and recency
- **FR4:** System can cache scraped data so it remains available if a subsequent scrape fails
- **FR5:** System can execute scraping on a configurable schedule (morning and afternoon batches)
- **FR6:** System can use fallback scraping methods when the primary method fails

### LLM Content Generation

- **FR7:** System can generate suggested comments for specific KOL posts using scraped context
- **FR8:** System can generate suggested quote tweets for trending topics using scraped context
- **FR9:** System can generate suggested original tweets synthesized from trending CT activity
- **FR10:** System can produce a one-line context summary alongside each generated suggestion explaining what the user is responding to
- **FR11:** System can generate content in varied tones (funny, informative, contrarian) depending on topic context
- **FR12:** System can organize generated suggestions into batches for morning and afternoon review sessions

### Review Dashboard

- **FR13:** User can view a batch of generated suggestions as a card-based interface
- **FR14:** User can approve a suggestion from a card
- **FR15:** User can edit a suggestion before approving it
- **FR16:** User can skip/reject a suggestion
- **FR17:** User can copy approved content to clipboard for manual posting
- **FR18:** User can distinguish between comment suggestions, QT suggestions, and original tweet suggestions
- **FR19:** User can see the original post context (who posted, what they said) alongside each suggestion
- **FR20:** User can switch between morning and afternoon batches

### KOL List Management

- **FR21:** User can add a Twitter/X account to the tracked KOL list
- **FR22:** User can remove a Twitter/X account from the tracked KOL list
- **FR23:** User can view the full list of currently tracked KOL accounts
- **FR24:** User can optionally categorize tracked KOL accounts

### System Health & Configuration

- **FR25:** User can view the status of recent scrape operations (success/failure, timestamp)
- **FR26:** User can view their approval rate statistics over time
- **FR27:** User can manually trigger a scrape cycle
- **FR28:** User can adjust topic filtering preferences to reduce unwanted content categories
- **FR29:** System can display clear error messages when scraping or generation fails
- **FR30:** User can view a system status overview (last scrape time, batch readiness, pipeline health)

### Data & Storage

- **FR31:** System can persist all scraped posts, generated suggestions, and approval decisions in a local database
- **FR32:** System can track which suggestions were approved, edited, or skipped for future quality improvement
- **FR33:** System can store KOL list and configuration settings persistently across sessions

## Non-Functional Requirements

### Performance

- **NFR1:** Dashboard card interactions (approve/edit/skip) must complete in <100ms
- **NFR2:** Dashboard initial load must complete in <1 second
- **NFR3:** Full batch generation (scrape + LLM generation) must complete in <5 minutes
- **NFR4:** Individual scrape cycle must complete in <2 minutes
- **NFR5:** Copy-to-clipboard action must be instantaneous (<50ms)

### Security

- **NFR6:** Twitter/X credentials and API keys must be stored in environment variables, never hardcoded or committed to version control
- **NFR7:** LLM API keys must be stored in environment variables
- **NFR8:** Local SQLite database must not be exposed to network access
- **NFR9:** No sensitive data (credentials, tokens) logged in application output

### Integration

- **NFR10:** Scraping layer must be designed as a pluggable module — swappable without touching the rest of the pipeline
- **NFR11:** LLM integration must support multiple providers (Groq, OpenAI, etc.) via a common interface for fallback
- **NFR12:** System must handle Twitter/X rate limits and API errors gracefully without crashing
- **NFR13:** System must handle LLM API timeouts and errors gracefully with clear error reporting

### Reliability

- **NFR14:** System must successfully generate at least 1 batch per day on 95%+ of days (single day failure acceptable, consecutive failures are not)
- **NFR15:** Cached data must survive scraper failures — last successful scrape data remains available
- **NFR16:** Application must recover cleanly from crashes without data corruption
- **NFR17:** Scheduled scrape jobs must auto-restart after system reboot
