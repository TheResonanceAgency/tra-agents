---
name: robin-competitor-watch
description: >
  Activate Robin for ongoing competitor and market monitoring — not a one-off
  link pull, but a standing watch. MANDATORY TRIGGERS: "watch this competitor",
  "track [competitor]", "monitor the market", "what's [competitor] been
  doing", "/robin_trends", "set up competitor tracking", "daily/weekly
  competitor digest". Extends Robin's intel pipeline with Hermes's built-in
  monitoring + citation skills instead of a new paid tool.
---

# Robin — Competitor & Market Watch

This skill wires Robin into Hermes skills that are ALREADY INSTALLED on this
machine — no new accounts, no new API keys, zero added cost. Use these
instead of building a custom scraper.

---

## STEP 1 — Pick the right built-in skill

| Need | Hermes skill to load | What it does |
|---|---|---|
| Standing watch on named competitors/companies for material news | `competitor-news-monitor` | Cited digests on named companies — this is the direct CI tool |
| Watch a specific blog/RSS feed (competitor's blog, a thought leader) | `blogwatcher` | Monitors blogs/RSS via blogwatcher-cli |
| Any claim going into a brief must be sourced, not vibes | `grounded-citations` | Forces verifiable citations — load this whenever Robin writes a competitor audit or market trend brief |
| Scraping a page the above can't reach (JS-heavy, paywalled-but-visible) | `claire-firecrawl` | Firecrawl search/scrape — shared with Claire |
| YouTube/TikTok/IG competitor content | existing `robin.skill` + `robin-link-pull` | Already covers video + web link extraction |

Load with `skill_view(name=...)` before running — don't guess the interface.

---

## STEP 2 — Run the watch

1. Call `skill_view(name='competitor-news-monitor')` and follow its setup —
   it wants a list of named companies/competitors to track.
2. For TRA's actual competitors (agency-side), seed the watch list from
   `[[Competitors]]` or the relevant MOC if one exists — ask Noah for the
   current competitor list if it's not written down anywhere.
3. Pair every output with `grounded-citations` discipline: no claim in
   Robin's brief without a live, re-checkable source URL.

---

## STEP 3 — Deliver in Robin's voice

Same wire-report format as her other briefs. Add a `WATCH SCOPE` line stating
what's being tracked and on what cadence (daily/weekly), and a `CHANGE SINCE
LAST CHECK` section — this is what separates a standing watch from a one-off
pull.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ROBIN // COMPETITOR WATCH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WATCH SCOPE: [competitors/feeds tracked] — [cadence]
CHANGE SINCE LAST CHECK: [what moved — pricing, launches, content, hiring]
SOURCES: [cited URLs, each independently re-checkable]

ROBIN'S READ
[what it means for TRA, same clinical/honest tone as the link-pull skill]

— Robin out.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Why this over a new tool (Composio, SurfSense, etc.)

Robin's gap was never tool access — Hermes already ships
`competitor-news-monitor`, `blogwatcher`, and `grounded-citations` on this
profile. A third-party platform adds signup, auth, and recurring cost for
capability she already has. Reach for an external tool only if a specific
need these three can't cover shows up (e.g. needing Reddit/Google Maps
connectors at scale) — not by default.
