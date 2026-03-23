---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['_bmad-output/analysis/brainstorming-session-2026-03-20.md']
date: 2026-03-20
author: Milord
---

# Product Brief: Twitter Bot

## Executive Summary

Twitter Bot (working title) is a personal Crypto Twitter engagement engine that keeps you visible and relevant across CT without requiring hours of daily scrolling. It monitors trending topics and top KOL activity, generates contextual comments, quote tweets, and original posts via LLM, and serves them through a fast review dashboard for human-approved drip-posting. Designed for crypto professionals whose day jobs prevent full-time CT participation, it targets ~50 quality engagements per day to accelerate audience growth for job and KOL/sponsorship opportunities.

---

## Core Vision

### Problem Statement

Crypto professionals who want to build their Twitter presence face an impossible time equation: effective CT growth requires ~50 daily engagements on trending topics and top KOL posts, but staying current with the fast-moving CT landscape (breaking news, drama, token launches, market events) demands hours of daily scrolling that a day job simply doesn't allow.

### Problem Impact

Without consistent, timely engagement, crypto professionals remain invisible on CT — missing out on job opportunities, KOL sponsorship deals, and industry network effects. The window for relevant engagement is short (hours, not days), making sporadic manual effort largely ineffective. The result: talented people with real crypto knowledge stay unknown while less knowledgeable but more active accounts capture the audience.

### Why Existing Solutions Fall Short

Current CT tools (TweetDeck, Typefully, Hypefury, etc.) focus on **scheduling and analytics** — they help you post content you've already created. None solve the upstream problem: **knowing what to engage with and generating contextually relevant responses.** The gap is a tool that acts as your CT intelligence layer — monitoring, digesting, and drafting engagement content so the user only needs to approve.

### Proposed Solution

A minimal-cost, self-hosted personal tool with four core pillars:

1. **CT Pulse Engine** — Continuously scrapes and detects trending topics across all of Crypto Twitter + monitors tracked KOL accounts (auto-discovered + manually pinned)
2. **LLM Content Generator** — Produces contextual comments, quote tweets, and original posts with a mixed voice (funny, informative, contrarian) tailored to each topic, with one-line context summaries so the user instantly understands what they're replying to
3. **Fast Review Dashboard** — Card-based web UI for 2-3 minute morning and afternoon review sessions — approve/edit/skip with context visible at a glance. Target: >50% approval rate on suggestions
4. **Telegram Notifications** — Alerts when batches are ready for review with quick stats

### Key Differentiators

- **Contextual generation, not just scheduling** — the only tool that generates *what* to say, not just *when* to say it
- **CT-wide trend detection** — not locked to a niche; follows whatever CT is talking about right now
- **Human-in-the-loop** — never fully autopilot; user curates every post, maintaining authenticity
- **Minimal cost, self-hosted** — runs locally with no subscription lock-in; you own your data and pipeline
- **5-minute daily commitment** — designed for busy professionals, not full-time influencers

### Future Considerations

- **Voice authenticity at scale** — V1 relies on human editing as the voice layer. If the tool scales to multiple users, LLM voice profiles trained on each user's existing tweets will be needed
- **Telegram-based quick approve** — potential V2 feature allowing approve/edit directly from Telegram without opening the dashboard

## Target Users

### Primary Users

**Persona: "The Builder Who Wants a Voice"**

- **Name:** Milord (based on real user)
- **Role:** Blockchain developer, full-time
- **CT Status:** Inactive/dormant account, minimal following
- **Day:** 8+ hours of development work — code reviews, smart contracts, deployments. Zero time for CT scrolling between standups and shipping.
- **Motivation:** Transition from invisible builder to recognized crypto voice (KOL) for career opportunities, sponsorship deals, and industry influence
- **Pain:** Deeply knowledgeable about the space but invisible on CT. Knows branding is crucial but can't justify 2-3 hours/day of scrolling and engaging. Current approach (manual, sporadic) produces no results.
- **Workaround:** Occasionally scrolls CT when time allows, comments here and there — but inconsistent engagement means the algorithm buries them
- **Success Vision:** "I wake up, spend 2 minutes approving sharp takes over coffee, and by lunch my notifications are blowing up with replies and new followers. I'm in every important conversation without trying."
- **Aha Moment:** The first time a suggested comment gets significant engagement and new followers — proof the system works

### Secondary Users (Future Segments)

**Crypto Project Builders** — Founders and team leads who need their team visible on CT for project credibility and growth. May need multi-account support and brand voice guidelines in future versions.

**Traders & Analysts** — Active in markets but time-constrained by trading hours. Want to share alpha and build following around market takes without spending all day composing tweets.

**CT Ghostwriters** — People who manage CT presence for others. Could use the tool as an efficiency multiplier for their existing workflow.

*Note: V1 is built exclusively for the primary persona. Secondary segments inform future product direction but do not drive MVP decisions.*

### User Journey

**Discovery:** Milord finds the tool through crypto dev communities, GitHub, or a viral "how I grew my CT" thread (potential content marketing angle)

**Onboarding:**
1. Install locally, connect Twitter/X credentials
2. Seed initial KOL watchlist (tool suggests top accounts, user pins favorites)
3. First scrape runs — tool detects what's trending and generates first batch
4. Review tutorial: learn the approve/edit/skip flow

**Core Daily Usage:**
- **Morning (~7am):** Telegram notification → "22 comments, 14 QTs, 3 originals ready." Open dashboard, spend 2-3 min reviewing. Approve ~25 items. Close.
- **Drip posting:** Tool posts approved content spread across the morning hours
- **Afternoon (~2pm):** Fresh batch notification → review new trending topics and KOL posts. Another 2-3 min. Approve ~25 items.
- **Evening:** Content drips out. Engagement rolls in.

**Success Moment:** Week 2-3 — first noticeable uptick in followers and replies. A KOL replies to one of your comments. The flywheel starts.

**Long-term Routine:** CT engagement becomes a 5-minute daily habit, like checking email. Account grows steadily. Sponsorship DMs start arriving. Job recruiters notice. The tool fades into the background — it just works.

## Success Metrics

### User Success Metrics (CT Growth)

| Metric | Target | Timeframe |
|--------|--------|-----------|
| **Follower count** | 5,000 | 6 months |
| **Follower milestone** | 1,000 | ~2 months |
| **Daily engagements posted** | ~50 | Ongoing |
| **Engagement rate on posts** | Increasing month-over-month | Monthly |
| **Inbound DMs (recruiters/sponsors)** | First DM within 3 months | Quarterly |
| **KOL interactions** | Replies/follows from tracked KOLs | Monthly |

**Leading Indicators:**
- Impressions per tweet trending upward
- Reply/like ratio improving on comments
- Being quoted or mentioned by others
- Follower growth rate accelerating (not just linear)

### Business Objectives

Since V1 is a personal tool, "business" objectives are personal brand milestones:

- **Month 1:** Establish consistent daily presence — 50 engagements/day, every day
- **Month 2:** Visible traction — cross 1K followers, first notable KOL interaction
- **Month 3:** Recognition — first inbound DM (job or sponsorship inquiry)
- **Month 6:** Established voice — 5K followers, regular KOL engagement, sponsorship opportunities active

**Future (if productized):** User acquisition, retention, and revenue metrics would apply but are out of scope for V1.

### Key Performance Indicators (Tool Effectiveness)

| KPI | Target | Why It Matters |
|-----|--------|---------------|
| **Approval rate** | >50% of suggestions approved | Tool understands what you'd say |
| **Review time per session** | <3 minutes | Fits the 5-min daily budget |
| **Trend relevance** | >80% of detected trends are actually trending | Tool isn't surfacing noise |
| **Post consistency** | 50 engagements posted every day | No missed days |
| **Time to trend** | <4 hours from trend emerging to content ready | Staying timely, not late |
| **Content diversity** | Mix of comments, QTs, originals per batch | Not one-dimensional engagement |

## MVP Scope

### Core Features (V1)

**1. CT Pulse Engine — Scraping & Trend Detection**
- Scrape Crypto Twitter for trending topics, breaking news, and viral moments
- Detect what's hot in the last few hours (not yesterday's news)
- Run on a schedule — fresh data ready for morning and afternoon sessions
- Support manual KOL pinning — user adds specific accounts to track

**2. LLM Content Generator**
- Ingest scraped content and generate contextual engagement suggestions
- Three content streams: comments (for KOL posts), QTs (for trending topics), originals (your own takes)
- Mixed tone: funny, informative, contrarian depending on context
- One-line context summary with each suggestion so user instantly understands what they're responding to
- Target: >50% approval rate

**3. Review Dashboard**
- Card-based web UI — each card shows: context summary, original post reference, suggested content
- Three actions per card: approve / edit / skip
- Batch view for morning and afternoon sessions
- Designed for <3 minute review sessions
- Approved content is copied to clipboard for manual posting

**4. Manual KOL List Management**
- Add/remove Twitter accounts to track
- View list of tracked accounts
- Basic categorization (optional)

### Out of Scope for MVP

| Feature | Why Deferred | When |
|---------|-------------|------|
| **Drip posting / auto-posting** | Avoids Twitter API auth complexity; manual copy-paste is acceptable for V1 | V2 |
| **Telegram notifications** | Dashboard-only is sufficient for two sessions/day | V2 |
| **KOL auto-discovery** | Manual curation is fine to start; auto-discovery needs engagement scoring logic | V2 |
| **Voice profiles / training** | Human editing pass handles authenticity in V1 | V2+ (needed for SaaS) |
| **Multi-user / multi-account** | Single user only for V1 | SaaS version |
| **Analytics / engagement tracking** | Use Twitter's native analytics for now | V2 |
| **Mobile-responsive UI** | Desktop-first is fine for review sessions | V2 |

### MVP Success Criteria

The MVP is validated when:

- **Pipeline works end-to-end:** Scrape → Generate → Review → Post (manually) every day for 2+ weeks
- **Content quality:** >50% approval rate on generated suggestions
- **Time budget holds:** <5 minutes total daily review time
- **Growth signal:** Measurable uptick in followers/engagement within first month
- **Reliability:** No missed days due to tool failure

**Go/No-Go for V2:** If after 1 month of daily use, follower growth rate is measurably higher than pre-tool baseline → proceed to V2 with auto-posting and Telegram.

### Future Vision

**V2 — Automation Layer:**
- Auto-posting with drip scheduling
- Telegram notifications + quick stats
- KOL auto-discovery based on engagement scoring
- Basic engagement analytics built into dashboard

**V3 — Intelligence Layer:**
- Voice profile training from user's tweet history
- Smart scheduling (post when your audience is most active)
- Engagement tracking and content performance analytics
- Trend prediction (catch trends before they peak)

**SaaS — The Product:**
- Multi-tenant platform with user onboarding
- Per-user voice profiles and niche configuration
- Team dashboards for crypto projects
- Subscription billing (freemium or tiered)
- Marketing angle: "I grew from 0 to 5K followers in 6 months — here's the tool I built to do it"
