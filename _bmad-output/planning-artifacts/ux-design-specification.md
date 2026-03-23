---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/product-brief-Twitter-Bot-2026-03-20.md']
---

# UX Design Specification Twitter Bot

**Author:** Milord
**Date:** 2026-03-20

---

## Executive Summary

### Project Vision

Twitter Bot is a personal CT Engagement Engine designed for a single power user — a blockchain developer who needs to maintain a consistent Twitter presence with minimal time investment. The UX must serve one core purpose: enable the review and approval of ~50 engagement suggestions in under 3 minutes, twice daily. Every design decision optimizes for speed, clarity, and zero friction.

### Target Users

**Primary User:** Tech-savvy blockchain developer, desktop-only (Dell Latitude), uses the tool at two specific daily moments (morning coffee, afternoon break). Comfortable with keyboard shortcuts, expects developer-grade efficiency. Zero tolerance for unnecessary clicks or slow interactions.

### Key Design Challenges

1. **The 3-minute constraint** — 50 items in ~3 minutes = ~3.6 seconds per card. The UI must have zero friction — no modals, no confirmations, no unnecessary clicks. Every millisecond counts.
2. **Context density** — each card needs to show: original post context, who posted it, the suggested response, and the content type — all without requiring scrolling or expansion.
3. **Edit flow** — editing a suggestion mid-review must be fast and inline. Cannot pop the user out of the review flow.

### Design Opportunities

1. **Keyboard-first interaction** — arrow keys to navigate, single keystrokes to approve (A), skip (S), edit (E). Power users are faster with keyboard than mouse.
2. **Visual batch scanning** — color-coded content types (comments, QTs, originals) let the user scan the batch at a glance and prioritize.
3. **Progress indicator** — "12/44 reviewed, 8 approved" gives a sense of momentum and completion, reinforcing the 3-minute commitment.

## Core User Experience

### Defining Experience

**The Core Loop:** Tinder-style card review — one suggestion at a time, full focus, instant action. The user sees a card, makes a snap decision (approve/edit/skip), and auto-advances to the next. The entire 50-card batch flows like swiping through a deck. No distractions, no navigation, just decisions.

**The Core Action:** Approve, edit, or skip a suggestion card in under 4 seconds.

### Platform Strategy

- **Platform:** Desktop web SPA (localhost), Chrome/Chromium
- **Input:** Keyboard-first with mouse as fallback
- **Keyboard Shortcuts:**
  - `→` or `D` — Approve
  - `←` or `A` — Skip
  - `E` — Edit (inline, then Enter to confirm)
- **Auto-advance:** After approve or skip, next card appears immediately — no manual navigation
- **Offline:** Not required — runs locally, always connected to own machine

### Effortless Interactions

- **Card review flow** — zero-click decision making via keyboard. See card, hit key, next card appears. No confirmation dialogs.
- **Inline editing** — pressing `E` makes the suggestion text editable in-place. Enter confirms and approves. Escape cancels edit and returns to the card.
- **Copy-to-clipboard** — per-card copy button appears on approved cards, AND a dedicated "Approved Items" view for bulk copying at end of session
- **Batch switching** — morning/afternoon batch toggle is visible but unobtrusive. One click to switch.
- **Content type recognition** — color-coded badges (comment/QT/original) visible at a glance without reading labels

### Critical Success Moments

1. **First card swipe** — the user must instantly understand the flow. No tutorial needed. Card appears, keyboard hint visible, first approve feels natural.
2. **The "I'm done" moment** — after ~3 minutes, progress bar shows "44/44 reviewed, 28 approved." User closes tab feeling accomplished.
3. **The copy flow** — user opens approved items, bulk copies content, and pastes to Twitter. This must feel seamless, not tedious.
4. **Edit precision** — when the user wants to add their own spin, the edit flow must be fast enough that it doesn't break the review rhythm.

### Experience Principles

1. **Speed is the feature** — every interaction optimized for minimum time. If it takes more than one keystroke, question it.
2. **One thing at a time** — Tinder-style focus. One card, one decision. No visual clutter.
3. **Keyboard-first, mouse-optional** — power user interface. Keyboard for speed, mouse for occasional precision.
4. **Progressive disclosure** — show only what's needed in the moment. Context summary on card, full post details on hover/expand.
5. **Never interrupt the flow** — no modals, no confirmations, no "are you sure?" dialogs. Undo is better than confirm.

## Desired Emotional Response

### Primary Emotional Goals

1. **Effortless power** — "I just loaded 25 sharp takes into the CT pipeline in the time it takes to drink my coffee." The tool should feel like a superpower, not a chore.
2. **Confidence** — "These suggestions are actually good. I'd say most of this myself." Trust in the tool's output quality.
3. **Momentum** — "My presence is growing and I'm barely doing anything." A sense of compounding progress with minimal effort.

### Emotional Journey Mapping

| Stage | Desired Emotion | Design Implication |
|-------|----------------|-------------------|
| **Opening the dashboard** | Anticipation, readiness | Clean batch summary: "32 suggestions ready." No clutter. |
| **First few cards** | Flow state entry | Instant card load, keyboard response feels snappy |
| **Mid-review** | Rhythm, autopilot | Auto-advance keeps momentum, progress bar shows movement |
| **Editing a card** | Creative ownership | Inline edit feels like adding your personal touch, not correcting AI mistakes |
| **Last card** | Accomplishment | Clear completion state: "Done! 28 approved." Satisfying closure. |
| **Closing the tab** | Effortless power | "That was it. 3 minutes. Back to building." |
| **Something breaks** | Calm, informed | Clear error message, not panic. "Scrape failed, 18 from cache available." |

### Micro-Emotions

**Cultivate:**
- **Confidence** over skepticism — suggestions should feel sharp, not generic
- **Accomplishment** over obligation — closing the tab should feel like winning, not finishing homework
- **Flow** over decision fatigue — the Tinder-style one-at-a-time prevents overwhelm

**Prevent:**
- **Guilt** — no "am I cheating?" feeling. The tool generates options; YOU curate and edit. That's your voice.
- **Anxiety** — no "will people notice?" fear. Human editing pass is the authenticity layer.
- **Overwhelm** — 50 cards must never feel like 50 tasks. One card at a time, auto-advance, progress visible.

### Design Implications

| Emotion to Create | UX Choice |
|-------------------|-----------|
| Effortless power | Single keystroke actions, auto-advance, <4 sec per card |
| Confidence | Show original post context so user can verify relevance instantly |
| Momentum | Progress bar always visible, running count of approved items |
| Flow state | No interruptions, no modals, no confirmations |
| Creative ownership | Edit flow that feels like polishing, not correcting |
| Calm during errors | Non-alarming error states, clear fallback options, cached data always available |

### Emotional Design Principles

1. **Tool, not crutch** — the UX should frame the product as "your CT intelligence assistant" not "your CT autopilot." You're the decision maker.
2. **Progress, not pressure** — show what's done, not what's left. "28 approved" not "22 remaining."
3. **Rhythm over speed** — the goal isn't to rush through cards. It's to enter a comfortable decision rhythm where 3 minutes feels like 1.
4. **Graceful degradation** — when things break, the emotional tone stays calm. Informative, not alarming.

## UX Pattern Analysis & Inspiration

### Inspiring Products Analysis

**Tinder — The Swipe Decision Engine**

What Tinder nails:
- **One card, one decision** — full screen focus, no distractions, no list overwhelm
- **Binary simplicity** — swipe right (yes) or left (no). Zero cognitive overhead.
- **Instant feedback** — card animates away immediately, next card is already there. No loading, no delay.
- **Muscle memory** — after 5 swipes, the interaction is subconscious. The brain focuses on content, not UI.
- **Progress is implicit** — you don't need a counter to feel like you're moving through the stack.
- **Undo exists but doesn't interrupt** — if you accidentally skip, you can recover without breaking flow.

What to learn for Twitter Bot:
- The card-at-a-time focus eliminates decision fatigue
- Auto-advance creates a natural rhythm
- The interaction must become invisible within seconds

### Transferable UX Patterns

| Tinder Pattern | Twitter Bot Adaptation |
|---------------|----------------------|
| Full-screen single card | Centered card with suggestion + context, nothing else competing for attention |
| Swipe right/left | Keyboard `→` approve / `←` skip (same binary speed, keyboard instead of touch) |
| Instant card transition | <100ms card swap animation, next card pre-loaded |
| Minimal chrome | During review: hide nav, hide sidebar. Just the card and progress bar. |
| Undo last action | `Ctrl+Z` to undo last skip/approve — no confirmation modal, just quiet undo |
| Stack depth indicator | Subtle card stack visual behind current card showing how many remain |

**Additional pattern — Superhuman-style keyboard hints:**
- Small, unobtrusive keyboard shortcut hints visible on the card (`→ Approve` `← Skip` `E Edit`)
- Hints fade after first few sessions once muscle memory forms

### Anti-Patterns to Avoid

1. **List/grid view for review** — showing all 50 items at once creates overwhelm and decision paralysis. One at a time only.
2. **Confirmation dialogs** — "Are you sure you want to approve?" kills the flow. Undo is always better than confirm.
3. **Heavy animations** — fancy card transitions look good in demos but add latency at scale. Keep transitions fast (150ms max) and functional.
4. **Feature-stuffed cards** — cramming analytics, engagement predictions, or scoring onto each card. The card shows: context + suggestion + actions. Nothing more.
5. **Forced sequential review** — user should be able to exit mid-batch and come back. Don't force completion.

### Design Inspiration Strategy

**Adopt:**
- Tinder's single-card focus and auto-advance flow — this IS our core interaction
- Keyboard shortcut hints that fade with familiarity
- Undo instead of confirm philosophy

**Adapt:**
- Tinder's binary (yes/no) → our ternary (approve/skip/edit) — third action needs to not break the binary rhythm
- Tinder has no text editing — our edit flow must feel like a quick annotation, not a mode switch

**Avoid:**
- Dashboard-heavy patterns from analytics tools — our review mode is NOT a dashboard
- Multi-panel layouts during review — save those for KOL management and system status screens

## Design System Foundation

### Design System Choice

**Tailwind CSS + shadcn/ui** — a copy-paste component library built on Radix UI primitives with Tailwind styling. Components are owned by the project (no npm dependency lock-in), fully customizable, and designed for keyboard accessibility.

### Rationale for Selection

1. **Solo developer speed** — shadcn/ui components are copied directly into the project. No fighting framework abstractions. Modify anything directly.
2. **Keyboard-first by default** — Radix UI primitives handle keyboard navigation, focus management, and accessibility out of the box. Critical for our keyboard-driven review flow.
3. **Dark mode native** — Tailwind's dark mode support is built-in. Crypto/dev tool aesthetic without extra work.
4. **Lightweight** — no heavy UI framework dependency. Bundle stays small, card interactions stay fast (<100ms target).
5. **SaaS-ready** — when the product evolves to SaaS, the design system scales with it. Tailwind theming supports white-labeling and brand customization.

### Implementation Approach

- Install Tailwind CSS and configure with dark mode as default
- Use shadcn/ui CLI to add components as needed (Card, Button, Badge, Input, Dialog, etc.)
- Customize the theme tokens (colors, spacing, typography) for the CT Bot brand
- Build custom card review component on top of shadcn/ui Card primitive
- Leverage Radix primitives for keyboard shortcut handling

### Customization Strategy

**Theme Tokens:**
- **Primary palette:** Dark background, high-contrast text, accent colors for actions
- **Content type colors:** Distinct colors for comment/QT/original badges
- **Action colors:** Green (approve), neutral (skip), blue (edit) — clear at a glance
- **Typography:** Monospace or system font — clean, developer-friendly

**Custom Components Needed:**
- **ReviewCard** — the Tinder-style suggestion card with context, suggestion text, and action hints
- **ProgressBar** — minimal "X/Y reviewed, Z approved" indicator
- **BatchSwitcher** — morning/afternoon toggle
- **ApprovedItemsList** — bulk copy view for approved content
- **KOLManager** — add/remove/list tracked accounts
- **SystemStatus** — scraper health and pipeline overview

## Defining Core Experience

### The One-Liner

**"Swipe through CT takes over coffee, post all day without trying."**

That's what Milord tells a friend. The defining experience is the 3-minute Tinder-style review session — the moment where 50 sharp CT engagements flow through your screen and you approve them with single keystrokes.

### User Mental Model

**How the user thinks about the task:** "I need to be visible on CT but I don't have time to scroll. I want someone to prepare my engagement for me and I just say yes or no."

**Mental model:** The tool is a **CT assistant that pre-writes your replies.** Like having a sharp friend who reads all of CT, drafts responses in your voice, and hands you a stack of cards to approve or toss. You're the editor, not the writer.

**Current workaround:** Sporadic manual scrolling when time allows. By the time you find something to comment on, the conversation has moved on. Result: inconsistent engagement, zero growth.

**What feels broken about the manual approach:** It's not just slow — it's *cognitively expensive*. Finding what to engage with is harder than writing the engagement. The tool eliminates the discovery problem entirely.

### Success Criteria for Core Experience

| Criteria | Indicator |
|----------|-----------|
| "This just works" | User completes first review session without instructions |
| "I feel smart" | Approved suggestions feel like things they'd actually say |
| "I'm done already?" | Session completion feels surprisingly fast |
| "This is sharp" | At least half the suggestions are worth posting |
| "I made it mine" | Edited suggestions feel better than the original, not just corrected |

### Novel vs. Established Patterns

**Verdict: Established patterns combined in a novel context.**

- **Tinder swipe** — proven, familiar, no learning curve → adopted for card review
- **Keyboard shortcuts** — power user standard → adopted for speed
- **Inline editing** — standard text interaction → adopted for edit flow
- **Card-based content** — widely understood → adopted for suggestion display

**The novelty is the context, not the interaction.** Nobody has applied the Tinder swipe pattern to CT engagement approval. The patterns are familiar; the *application* is new. This means zero user education needed.

### Experience Mechanics

**1. Initiation:**
- Open `localhost:3000` — dashboard shows batch summary: "Morning batch — 44 suggestions ready"
- Click "Start Review" or press Enter
- Screen transitions to full-focus review mode (no sidebar, no nav, just the card)

**2. The Card:**
- Top: Color badge (Comment / QT / Original) + KOL avatar + "@handle"
- Middle: One-line context — "Posted about Plasma chain hitting 500M TVL in 24h"
- Main: Suggested response text (2-3 lines max)
- Bottom: Keyboard hints — → Approve, ← Skip, E Edit
- Background: Subtle stack visual showing remaining cards

**3. The Decision (~3.6 seconds):**
- → or D — Approve. Card slides right with green flash. Next card instant.
- ← or A — Skip. Card fades left. Next card instant.
- E — Edit mode. Suggestion text becomes editable in-place.
- Ctrl+Z — Undo last action. Previous card returns quietly.

**4. Edit Flow:**
- Pressing E activates cursor in suggestion text — no modal, no popup
- User types changes directly
- Enter — confirms edit, auto-approves, next card
- Escape — cancels edit, returns to decision state

**5. Completion:**
- Last card processed. Screen shows: "Done! 28/44 approved"
- Single button: "View Approved Items"
- Approved items list: each item shows the suggestion with a "Copy" button
- One-at-a-time flow: copy first item, post to Twitter, come back, copy next
- "Close" button returns to dashboard

**6. Progress (always visible during review):**
- Top bar: "12/44 reviewed · 8 approved"
- Subtle progress bar fills left to right
- Counts update with each action

## Visual Design Foundation

### Color System

**Theme: Purple Glow — Dark Mode Default**

| Token | Value | Usage |
|-------|-------|-------|
| **Background** | `#0a0a0f` | App background — near-black with slight purple undertone |
| **Surface** | `#141420` | Card backgrounds, panels |
| **Surface Elevated** | `#1e1e30` | Hovered cards, active elements |
| **Border** | `#2a2a40` | Subtle borders, dividers |
| **Text Primary** | `#f0f0f5` | Main text — high contrast white |
| **Text Secondary** | `#8888a0` | Labels, hints, metadata |
| **Text Muted** | `#555570` | Disabled text, placeholders |
| **Accent Primary** | `#8b5cf6` | Primary actions, links — violet |
| **Accent Glow** | `#a78bfa` | Hover states, focus rings — lighter violet |
| **Success / Approve** | `#22c55e` | Approve action, success states — green |
| **Skip / Neutral** | `#64748b` | Skip action — muted slate |
| **Edit / Info** | `#3b82f6` | Edit action, informational — blue |
| **Error** | `#ef4444` | Error states, failures — red |
| **Warning** | `#f59e0b` | Warnings, scraper issues — amber |

**Content Type Badge Colors:**

| Type | Color | Token |
|------|-------|-------|
| Comment | `#22c55e` green | Engagement on KOL posts |
| QT | `#8b5cf6` purple | Quote tweets on trending |
| Original | `#f59e0b` amber | Your own takes |

**Accessibility:** All text-on-background combinations target WCAG AA contrast ratio (4.5:1 minimum). Primary text on background: ~15:1. Secondary text on background: ~4.8:1.

### Typography System

**Dual Font Strategy:**

| Role | Font | Weight | Usage |
|------|------|--------|-------|
| **UI** | Inter (sans-serif) | 400, 500, 600 | Navigation, labels, buttons, progress bar, badges |
| **Content** | JetBrains Mono (monospace) | 400, 500 | Suggestion text, context summaries, tweet content |

**Type Scale (based on 16px base):**

| Level | Size | Line Height | Usage |
|-------|------|-------------|-------|
| Display | 24px / 1.5rem | 1.3 | Batch summary ("44 suggestions ready") |
| Heading | 18px / 1.125rem | 1.4 | Section headers, completion screen |
| Body | 16px / 1rem | 1.5 | Suggestion text on cards |
| Small | 14px / 0.875rem | 1.4 | Context summary, metadata, keyboard hints |
| Micro | 12px / 0.75rem | 1.3 | Badges, timestamps |

**Rationale:**
- Inter for UI: clean, highly legible at small sizes, industry standard for modern tools
- JetBrains Mono for content: gives tweet text a distinctive "raw content" feel, differentiates from UI chrome, excellent readability for short text blocks

### Spacing & Layout Foundation

**Base Unit:** 4px

**Spacing Scale:**

| Token | Value | Usage |
|-------|-------|-------|
| `xs` | 4px | Tight internal spacing (badge padding) |
| `sm` | 8px | Between inline elements |
| `md` | 16px | Card internal padding, between related elements |
| `lg` | 24px | Between sections, card margins |
| `xl` | 32px | Major section separation |
| `2xl` | 48px | Page-level spacing |

**Layout Principles:**

1. **Centered focus** — review card is always centered, max-width 600px (tweet-width), vertically centered on screen
2. **Balanced breathing room** — cards have 24px internal padding, enough to read comfortably without feeling sparse
3. **Progressive disclosure** — dashboard shows summary; review mode strips to just the card; approved list shows detail
4. **No grid needed** — single-column layout for review flow. Dashboard and KOL management use simple flexbox layouts.

**Card Dimensions:**
- Max width: 600px (mirrors Twitter post width — familiar proportion)
- Min height: 200px (prevents jarring size changes between cards)
- Internal padding: 24px
- Border radius: 12px
- Subtle border: 1px `#2a2a40`
- Subtle glow on hover: `0 0 20px rgba(139, 92, 246, 0.1)` (purple glow effect)

### Accessibility Considerations

- **Contrast:** All interactive text meets WCAG AA (4.5:1). Large text meets AAA (7:1).
- **Keyboard navigation:** All actions reachable via keyboard. Focus rings use accent glow color (`#a78bfa`).
- **Motion:** Card transitions are fast (150ms) and respect `prefers-reduced-motion` — disable animations if user prefers.
- **Font sizing:** Base 16px, no text below 12px. Users can zoom without layout breaking.
- **Color independence:** Actions are not communicated by color alone — approve/skip/edit have text labels alongside color indicators.

## Design Direction Decision

### Design Directions Explored

Six distinct visual approaches were generated and presented via interactive HTML showcase (`ux-design-directions.html`):

1. **Focused Card** — Pure Tinder-style, single centered card with stack effect
2. **Compact Stream** — Active card with faded preview of upcoming cards
3. **Minimal Zen** — No chrome, just centered text on screen
4. **Split Context** — Original post and reply side by side
5. **Terminal** — CLI/hacker aesthetic in a terminal window
6. **Dashboard First** — Summary overview before entering review flow

Additionally, Approved Items view and KOL Manager interfaces were prototyped.

### Chosen Direction

**Hybrid: Direction 6 (Landing) → Direction 1 (Review) + Direction 2 (Preview)**

The chosen approach combines three directions into a cohesive two-phase flow:

**Phase 1 — Dashboard Landing (Direction 6):**
- Greeting + batch summary with metrics (comments, QTs, originals, total)
- Morning/afternoon batch toggle
- Preview list of top suggestions
- "Start Review" button to enter card flow

**Phase 2 — Card Review (Direction 1 + 2):**
- Centered focused card (Direction 1) — full attention on one suggestion
- Stack effect behind current card showing deck depth
- Faded preview of next card below (Direction 2) — upcoming context without distraction
- Keyboard hints on card (→ Approve, ← Skip, E Edit)
- Progress bar at top
- Auto-advance after each action

### Design Rationale

- **Dashboard landing** gives the user 3 seconds of orientation before diving in — "what's in today's batch?" — without slowing down the review
- **Focused Card** is the purest expression of the Tinder-style core experience — one decision at a time, full focus
- **Next card preview** adds anticipation and helps the brain pre-process the next decision, speeding up the flow without adding clutter
- **Stack effect** provides subtle visual feedback that there's more to go through, reinforcing momentum

### Implementation Approach

**Dashboard Page (/):**
- React component with batch metrics from API
- Morning/afternoon toggle updates displayed data
- "Start Review" navigates to review flow
- Built with shadcn/ui Card, Badge, and Button components

**Review Page (/review):**
- Full-viewport centered card component
- CSS transition for card slide (approve right, skip left) — 150ms
- Next card rendered below at 50% opacity, scaled slightly smaller
- Stack pseudo-elements behind current card
- Keyboard event listeners for →/←/E/Ctrl+Z
- Progress bar component at top

**Post-Review (/approved):**
- List of approved items with per-item Copy button
- One-at-a-time copy flow for manual Twitter posting

**KOL Management (/kols):**
- Add/remove pinned accounts
- View auto-discovered trending accounts with Pin option

## User Journey Flows

### Journey 1: Daily Review Session (Happy Path)

```mermaid
flowchart TD
    A[Open localhost:3000] --> B[Dashboard Landing]
    B --> C{Batch ready?}
    C -->|Yes| D[View metrics: Comments / QTs / Originals / Total]
    C -->|No| E[Show: Next batch generating... ETA]
    D --> F[Toggle Morning / Afternoon batch]
    F --> G[Preview top suggestions]
    G --> H[Click Start Review or press Enter]
    H --> I[Review Mode: Card 1 appears]
    I --> J{User decision}
    J -->|Approve| K[Card slides right, green flash]
    J -->|Skip| L[Card fades left]
    J -->|E Edit| M[Inline text editing]
    M --> N{Edit action}
    N -->|Enter| K
    N -->|Escape| I
    K --> O{More cards?}
    L --> O
    O -->|Yes| P[Next card + preview of card after]
    P --> J
    O -->|No| Q[Completion: 28/44 approved]
    Q --> R[View Approved Items]
    R --> S[Copy first item]
    S --> T[Post to Twitter manually]
    T --> U{More items?}
    U -->|Yes| V[Back to approved list, copy next]
    V --> T
    U -->|No| W[Close / Return to dashboard]
```

**Screen States:**

| Screen | Content | Actions |
|--------|---------|---------|
| **Dashboard** | Greeting, batch metrics, preview list, batch toggle | Start Review, toggle batch |
| **Review Card** | Badge, KOL handle, context summary, suggestion, keyboard hints, progress bar, next card preview | Approve, Skip, E Edit, Ctrl+Z Undo |
| **Edit Mode** | Same card, suggestion text editable with cursor | Enter (confirm + approve), Escape (cancel) |
| **Completion** | "Done! 28/44 approved", View Approved button | View Approved Items |
| **Approved List** | List of approved items with Copy button each | Copy, Close |

**Timing:**
- Dashboard to Review: 3 seconds of orientation
- Per card decision: ~3.6 seconds average
- Full review (44 cards): ~2.5 minutes
- Copy + post cycle: ~30 seconds per item (separate from review time)

### Journey 2: Scraper Failure (Edge Case)

```mermaid
flowchart TD
    A[Open localhost:3000] --> B[Dashboard Landing]
    B --> C{Scrape status?}
    C -->|Success| D[Normal flow]
    C -->|Partial failure| E[Dashboard shows warning banner]
    E --> F[Reduced batch from cache]
    F --> G[Warning badge on metrics]
    G --> H[Start Review with reduced batch]
    H --> I[Normal card flow with fewer cards]
    C -->|Total failure| J[Dashboard shows error state]
    J --> K[0 suggestions with error details]
    K --> L[Show System Status link]
    L --> M[System Status page]
    M --> N{Retry option}
    N -->|Retry| O[Manual re-scrape triggered]
    O --> P{Retry result}
    P -->|Success| D
    P -->|Fail| Q[Show troubleshooting hints]
```

**Error States:**

| State | Dashboard Display | User Action |
|-------|-------------------|-------------|
| **Partial failure** | Yellow warning banner, reduced metrics, "cached data" label | Review available items normally |
| **Total failure** | Red error banner, 0 suggestions, error timestamp | View system status, retry, or wait |
| **Retry success** | Banner clears, normal metrics appear | Start review |
| **Retry failure** | Persistent error, troubleshooting hints | Check config or wait for next scheduled scrape |

### Journey 3: KOL Management

```mermaid
flowchart TD
    A[Navigate to /kols] --> B[KOL Management Page]
    B --> C[View Pinned Accounts section]
    B --> D[View Auto-Discovered section]
    C --> E{Action?}
    E -->|Add new| F[Type handle in input]
    F --> G[Click Add or press Enter]
    G --> H[Account added to Pinned list]
    E -->|Remove| I[Click X on account]
    I --> J[Account removed from Pinned list]
    D --> K{Action?}
    K -->|Pin| L[Click Pin on auto-discovered account]
    L --> M[Account moves to Pinned section]
    K -->|Ignore| N[Leave in auto-discovered]
```

**Page Layout:**

| Section | Content | Actions |
|---------|---------|---------|
| **Add Account** | Text input with placeholder + Add button | Type handle, submit |
| **Pinned Accounts** | Grid of pinned KOL cards (avatar, name, handle, Pinned badge) | Remove |
| **Auto-Discovered** | Grid of trending accounts (avatar, name, handle, engagement stats, Auto badge) | Pin |

### Journey Patterns

**Navigation Pattern:**
- Top-level nav between Dashboard, Review, Approved, KOLs
- During review mode: nav is hidden (full focus), only progress bar visible
- Escape from review returns to dashboard

**Decision Pattern:**
- Binary + edit: every decision point offers approve/skip/edit
- Keyboard-first with visual fallback (clickable buttons)
- No confirmation dialogs — undo instead of confirm

**Feedback Pattern:**
- Immediate visual response to every action (<100ms)
- Color-coded feedback: green flash (approve), fade (skip), blue highlight (edit)
- Progress always visible: "X/Y reviewed, Z approved"
- Completion state is celebratory but brief

**Error Pattern:**
- Non-blocking warnings: yellow banners for partial issues
- Blocking errors only for total failure (0 suggestions)
- Always show: what happened, when, and what you can do about it
- Cached data as automatic fallback

### Flow Optimization Principles

1. **Zero-click orientation** — dashboard loads with all context visible, no expansion or drilling needed
2. **One-key decisions** — every action in review mode is a single keystroke
3. **Never break the rhythm** — auto-advance, no modals, no confirmations during review
4. **Graceful degradation** — partial data is better than no data; always show what's available
5. **Clear exit points** — user can leave review at any time, progress is saved, resume later

## Component Strategy

### Design System Components (shadcn/ui)

Components used directly or with light customization:

| Component | Customization | Usage |
|-----------|--------------|-------|
| **Card** | Dark theme tokens, purple glow border on hover | Base for all card variants |
| **Button** | Primary (purple accent), ghost (skip), outline (edit) variants | All action buttons |
| **Badge** | Three color variants: green (comment), purple (QT), amber (original) | Content type indicators |
| **Input** | Dark surface background, purple focus ring | KOL handle input, inline edit |
| **Progress** | Purple fill, dark track | Review progress bar |
| **Alert** | Yellow (warning), red (error) variants | Scraper status banners |
| **Tooltip** | Subtle dark surface background | Keyboard shortcut hints |

### Custom Components

#### ReviewCard

**Purpose:** The core Tinder-style suggestion card — the defining interaction of the entire product.

**Anatomy:**
- Header: Content type badge + KOL avatar + @handle
- Context: One-line summary of original post (dark inset block with left border)
- Suggestion: Generated response text (JetBrains Mono, 16px)
- Footer: Keyboard hint bar (Approve, Skip, Edit)

**States:**
- `default` — card visible, waiting for input
- `approving` — slides right with green flash (150ms)
- `skipping` — fades left (150ms)
- `editing` — suggestion text becomes editable, blue border highlight
- `undoing` — previous card slides back in from the direction it left

**Keyboard Bindings:**
- Right arrow or D — approve
- Left arrow or A — skip
- E — enter edit mode
- Enter (in edit mode) — confirm edit + approve
- Escape (in edit mode) — cancel edit
- Ctrl+Z — undo last action

**Accessibility:** role="article", aria-label="Suggestion [n] of [total]", focus managed automatically on card swap

#### CardStack

**Purpose:** Visual container that renders ReviewCard with stack depth effect and next card preview.

**Anatomy:**
- Current card (full opacity, centered)
- Stack shadows behind (2 pseudo-element layers, progressively offset and faded)
- Next card preview below (50% opacity, 95% scale)

**States:**
- `reviewing` — full stack visible with current card and preview
- `last-card` — no stack shadows, no preview below
- `empty` — transitions to completion screen

**Props:** cards[], currentIndex, onApprove, onSkip, onEdit

#### BatchSummary

**Purpose:** Dashboard landing component showing batch metrics and entry point to review.

**Anatomy:**
- Greeting text
- Batch toggle (Morning / Afternoon)
- Metrics grid: 4 cards (Comments, QTs, Originals, Total) with color-coded values
- Start Review button (purple accent, glow shadow)
- Preview list: top 4-5 suggestion previews (truncated, with type badges)

**States:**
- `ready` — batch available, metrics visible, Start Review enabled
- `generating` — batch in progress, show ETA, Start Review disabled
- `partial` — yellow warning, reduced metrics, cached data label
- `failed` — red error, 0 total, System Status link visible

#### ApprovedItemCard

**Purpose:** Post-review card for copying approved content to clipboard.

**Anatomy:**
- Meta line: content type badge + KOL handle
- Suggestion text (JetBrains Mono, 14px)
- Copy button (right-aligned)

**States:**
- `default` — copy button shows "Copy"
- `copied` — button briefly shows "Copied!" with green color (reverts after 2s)

#### KOLCard

**Purpose:** Account card in KOL management page.

**Anatomy:**
- Avatar (initials, accent-colored background)
- Name + @handle
- Source badge (Pinned in purple, Auto in green with engagement stats)
- Action button (Remove for pinned, Pin for auto-discovered)

**States:**
- `pinned` — purple Pinned badge, remove button
- `auto-discovered` — green Auto badge with engagement count, Pin button
- `removing` — fade out animation
- `pinning` — slides from auto-discovered to pinned section

#### SystemStatusPanel

**Purpose:** Scraper health and pipeline overview.

**Anatomy:**
- Last successful scrape timestamp
- Scrape history (last 7 days: success/fail indicators)
- Current error details (if any)
- Retry button
- Approval rate stats (weekly)

**States:**
- `healthy` — all green, last scrape recent
- `warning` — yellow indicators, stale data
- `error` — red indicators, error message, retry button prominent

### Component Implementation Strategy

**Composition approach:**
- Custom components built on top of shadcn/ui primitives
- Tailwind utility classes for all styling — no separate CSS files
- Dark theme tokens applied via Tailwind config
- All components are React functional components with TypeScript

**Keyboard handling:**
- Global keyboard listener in CardStack parent
- useEffect hook for keydown events
- Keyboard events disabled when in edit mode (except Enter/Escape)
- Ctrl+Z maintains an action history stack for undo

**State management:**
- React useState + useReducer for review session state
- No external state library needed for V1
- State shape: cards[], currentIndex, approved[], skipped[], editHistory[]

### Implementation Roadmap

**Phase 1 — Core Review Flow (build first):**
- ReviewCard — the defining component
- CardStack — visual container with transitions
- Progress bar (shadcn Progress, customized)
- Keyboard handler hook

**Phase 2 — Dashboard and Navigation:**
- BatchSummary — landing page component
- Navigation bar (simple, hides during review)
- Batch toggle

**Phase 3 — Post-Review and Management:**
- ApprovedItemCard — copy flow
- KOLCard — account management
- KOL input + add flow

**Phase 4 — Status and Error Handling:**
- SystemStatusPanel
- Alert banners for scraper status
- Retry flow
