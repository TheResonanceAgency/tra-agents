---
name: 8-pillar
description: "Generate Instagram carousels in the Midnight Sanctuary design system for The Resonance Agency. Builds a fully interactive HTML preview with IG frame, then exports slides as 1080×1350 PNG files ready for Instagram upload. MANDATORY TRIGGERS: \"8 pillar\", \"8-pillar\", \"midnight sanctuary carousel\", \"build a carousel\", \"make a carousel\", \"create a carousel\", \"new carousel\". Also triggers when the user provides carousel copy, slide content, or topic and expects a TRA-branded carousel output. If a carousel request does NOT specify a different design system, default to this skill. Every carousel produced by TRA uses this system unless explicitly told otherwise."
---

# 8-Pillar Carousel Generator — Midnight Sanctuary Design System
# VERSION 4 — June 2026 (Jade glow on all dark headlines + keyword highlighting)

>**Subheadings/Quotes: Yuji Syuku (400 weight) — Japanese brush calligraphy aesthetic
  Google Fonts import: Yuji+Syuku
  Use on: h2.slide-h2 and .quote-text
  Replace: Playfair Display Italic / Cormorant Garamond

> **STALENESS GUARD:** If this file does not say VERSION 4 at the top, the
> skill mount has reset to an older copy. STOP and alert the user before
> building anything. The canonical v3 master lives in the user's downloads
> as `8-pillar-SKILL-v3.md` for reinstall.

This skill generates Instagram carousels in The Resonance Agency's canonical
"Midnight Sanctuary v3" aesthetic: a dual-canvas system that alternates dark
jade and warm parchment slides. Every carousel follows the 8 Pillars framework
and exports as Instagram-ready 1080×1350 PNG slides.

**v3 changes (supersede everything older):**
1. Dual Canvas — slides alternate dark and parchment (D T D T D T D D)
2. Grain overlay REMOVED — replaced by mystical concentric rings
3. White-first text on dark slides, ink text on parchment, zero gray text
4. SHADOW framework REMOVED — all copy is written to the /clairerevise standard
5. Hashtags live in the first comment, never the caption

---

## PHASE 1: CONTENT INTAKE

Before building, determine what goes on the slides. Two paths:

**Path A — User provides copy:** The user drops slide-by-slide text, a topic
outline, or raw notes. Structure them into 6–8 slides following the content
arc below. Confirm the slide breakdown before building.

**Path B — User provides a topic only:** Draft slide copy using the Content
Arc as structure. PAS (Problem → Agitate → Solve) and StoryBrand SB7 remain
available as structural skeletons. SHADOW is retired — do not use it.

**MANDATORY COPY FORMAT — /clairerevise:** Regardless of path, ALL slide copy,
captions, and CTAs must pass the ClaireRevise standard
(`/mnt/skills/user/clairerevise/SKILL.md`) before the build phase. Apply all
three passes:

1. **AI pattern strip** — remove AI-writing tells per the Wikipedia signs guide
2. **Harry Dry specificity pass** — no vague outcomes, no weak CTAs, no
   adjective claims without proof; concrete nouns, numbers, and scenes
3. **Joanna Wiebe voice-of-customer pass** — the reader's words, the reader's
   before-state, the reader's unstated objection

**Hard prohibitions (enforced on every line of carousel copy):**
- No em-dashes
- No "It's not X, it's Y" pivot constructions — lead with the replacement
  sentence directly
- No AI vocabulary: "pivotal," "underscore," "showcase," "vibrant," "here's
  what that actually means," "here's what this changes for you"
- No rule-of-three parallelism
- No vague outcome language, no soft CTAs, no preachy closers
- Standard sentence capitalization always — never all-lowercase
- Short declarative sentences, period-based cadence
- One emoji max per caption; hashtags in FIRST COMMENT only

Present the copy for approval (Bella gate if invoked), then build.

### Content Arc (default 8-slide structure)

| Slide | Role | Canvas | Notes |
|-------|------|--------|-------|
| 1 | **Hook / Cover** | DARK | Bold claim or pattern interrupt. Always dark. |
| 2 | **Problem** | PARCHMENT | Name the pain. Use the audience's language. |
| 3 | **Agitate / Shift** | DARK | Deepen the problem or reframe. |
| 4 | **Mechanism / System** | PARCHMENT | Introduce the solution concept. Charts/exhibits live here in a white card. |
| 5 | **Proof / Steps** | DARK | Evidence, numbered process, or specifics. |
| 6 | **Depth / Detail** | PARCHMENT | Second proof layer or expansion. |
| 7 | **Result / Transformation** | DARK | Paint the after-state. |
| 8 | **CTA** | DARK + jade burst | DM trigger word "SYSTEM". No swipe arrow. |

Flex to 6–8 slides depending on content density — never bloat past 8. Exit
rates spike at slide 1 (~24%) and stabilize around slide 4. Front-load value.

---

## PHASE 2: DESIGN SYSTEM — THE 8 PILLARS (v3)

Every element below is non-negotiable.

### Pillar I — The Dual Canvas
Slides alternate between a dark jade canvas and a warm parchment canvas.
This alternation is mandatory — every consecutive pair contrasts hard so the
swipe feels like turning pages instead of scrolling one long image.

```
DARK SLIDES (odd slides + CTA):
  background:
    radial-gradient(ellipse at 18% 14%, rgba(0,224,143,0.13) 0%, transparent 55%),
    radial-gradient(ellipse at 88% 86%, rgba(0,140,110,0.10) 0%, transparent 55%),
    linear-gradient(168deg, #0D1417 0%, #0B0F11 45%, #060A0B 100%);

PARCHMENT SLIDES (even slides):
  background:
    radial-gradient(ellipse at 50% 28%, rgba(255,252,244,0.85) 0%, transparent 62%),
    radial-gradient(ellipse at 85% 90%, rgba(190,168,128,0.30) 0%, transparent 55%),
    linear-gradient(165deg, #EFE6D3 0%, #E7DCC5 55%, #DDD0B4 100%);

CTA SLIDE (slide 8): dark canvas + jade radial burst layered on top:
    radial-gradient(circle at 50% 46%, rgba(0,224,143,0.20) 0%, transparent 58%)

Alternation pattern (8 slides): D T D T D T D D
  Slide 1 (hook) is always dark. CTA is always dark.
  6-slide build: D T D T D D. 7-slide: D T D T D T D.
```

### Pillar II — The Guiding Glow
```
Neon Jade:     #00E08F  (dark-slide accent)
Deep Jade:     #0E7C5A  (parchment-slide accent)
Muted Emerald: #005533
Glow effect:   text-shadow: 0 0 40px rgba(0,224,143,0.30)
               Applied to ALL dark slide h1 and h2 headlines.
               Hook + CTA slides: headline color #00E08F + glow.
               All other dark slides: headline color #FFFFFF + glow.
               Never apply glow on parchment slides.
```

### Pillar III — The Whispered Wisdom (white-first / ink-first)
```
DARK SLIDES:
  Body text:    #FFFFFF (Pure White) — ALL body and supporting text
  Secondary:    rgba(255,255,255,0.75) — labels, metadata, counters
  Headlines:    Hook + CTA: #00E08F + glow. All other dark slides: #FFFFFF + glow.
               Every dark slide h1/h2 carries: text-shadow: 0 0 40px rgba(0,224,143,0.30).

PARCHMENT SLIDES:
  Body text:    #171109 (Ink) — ALL body and supporting text
  Secondary:    rgba(0,0,0,0.40) — counters, progress labels
  Headlines:    #171109 Cinzel
  Accents:      #0E7C5A (Deep Jade) — tags, stats, accent bars, quote borders
```
**BANNED:** Gray text (#C5C7CA, #6B7280, #9CA3AF, #374151, or any
white-alpha below 0.75) is PROHIBITED as readable text on dark slides.
Every text element must pass WCAG AA against its canvas.


### Pillar III-B — Keyword Highlighting (.kw spans)

Wrap 1–3 key phrases per slide in `<span class="kw">` to surface focal points
without bolding whole sentences. This is how a slide earns its punch line.

```css
.kw                { font-weight: 600; }
.slide.dark  .kw   { color: #00E08F; }       /* jade on dark slides */
.slide.parch .kw   { color: #8A5E10; }       /* warm amber-gold on parch slides */
```

Rules:
- 1–3 spans per slide maximum — overuse kills the effect
- Highlight the insight, not the subject: "consultation is a formality" ✓, "Gen Z" ✗
- Short phrases only (2–5 words) — never .kw an entire headline
- Amber-gold (#8A5E10) on parchment contrasts without clashing with the
  deep jade (#0E7C5A) used for tags and accent bars

### Pillar IV — Sacred Geometry
```
Accent bars:   Left edge, 3px. Dark slides: #00E08F gradient.
               Parchment slides: #0E7C5A gradient.
Top accent:    Hook + CTA slides only, jade gradient.
Slide counter: Top-right, format "01", Cinzel, letter-spaced.
               Dark: rgba(255,255,255,0.75) / Parchment: rgba(0,0,0,0.40)
Negative space: 30–40% of canvas should breathe.
```

### Pillar V — Elegant Typography (accessibility floor)
```
Headlines:     Cinzel (600–700 weight, 22–28px at 420px layout width)
Subheads:      Playfair Display Italic (16–20px)
Body:          Cormorant Garamond (15px FLOOR — never below)
```
For general/broad audiences: body 16–17px, line-height 1.6–1.7. Short
sentences per line. Never stack more than 3 lines of body without a break.
Google Fonts import:
```
Cinzel:wght@400;600;700
Playfair+Display:ital,wght@0,400;1,400
Cormorant+Garamond:wght@300;400;500;600
```

### Pillar VI — Atmospheric Depth (NO GRAIN)
```
Grain overlay: REMOVED in v3. Do not add it.

Mystical rings — three thin concentric circles drifting off-canvas,
on EVERY slide (.ring class: position:absolute; border:1px solid;
border-radius:50%; z-index:1; pointer-events:none):

  Ring A: 380×380px, top:-140px, right:-120px
  Ring B: 240×240px, top:-70px,  right:-50px
  Ring C: 300×300px, bottom:-160px, left:-130px

  Ring border colors:
    Dark slides:      rgba(0,224,143,0.14) / 0.09 / 0.10
    Parchment slides: rgba(14,124,90,0.18) / 0.12 / 0.13

Glows are baked into the Pillar I background gradients — no extra
::before/::after overlay layers needed.
```

### Pillar VII — Signature Elements
```
Logo:          Bottom-left every slide, embedded as base64
               Primary source: /mnt/user-data/uploads/preview.png
               Fallback source: /mnt/project/*.jpg (TRA triskelion photo —
               render as 24px circle, border-radius:50%, object-fit:cover)
               Detect MIME with `file --mime-type -b` before encoding.
               Spec on dark: position:absolute; bottom:50px; left:16px;
               z-index:10; height:24px; width:24px; opacity:0.85
               On PARCHMENT slides: ALWAYS wrap in the dark pill —
               rgba(11,15,17,0.85), border-radius 8px, padding 4px 8px,
               logo image 20px inside the pill

Swipe arrow:   Dark: stroke rgba(255,255,255,0.35), bg fade rgba(255,255,255,0.06)
               Parchment: stroke rgba(0,0,0,0.30), bg fade rgba(0,0,0,0.05)

Progress bar:  Dark: track rgba(255,255,255,0.12), fill #00E08F,
               label rgba(255,255,255,0.75)
               Parchment: track rgba(0,0,0,0.10), fill #0E7C5A,
               label rgba(0,0,0,0.40)
```

### Pillar VIII — The Carousel Standard
```
Dimensions:    420×525px in HTML (4:5 ratio)
Export:        1080×1350px PNG via Playwright device_scale_factor (≈2.5714)
Progress bar:  Bottom of every slide, 3px track, variant-colored fill
Swipe arrow:   Right edge every slide EXCEPT last
Content pad:   36px sides, 88px bottom (clears logo + progress zones)
```

---

## PHASE 3: BUILD THE HTML

The reference file `references/html-template.md` provides the base IG-frame
structure and swipe interaction. **Where it conflicts with Pillars I–VIII
above (gray text, grain, single dark canvas), THIS FILE WINS.**

### Mandatory HTML Structure

1. **Google Fonts import** — Cinzel, Playfair Display, Cormorant Garamond
2. **Instagram frame wrapper** (.ig-frame, exactly 420px wide)
   - Header: avatar circle + handle (@resonanceagency) + subtitle
   - Viewport: 420×525px with overflow hidden
   - Carousel track: flex row, each slide 420×525px
   - Dot indicators, action icons, caption area
3. **Each slide** must contain:
   - Variant class: `.slide.dark` or `.slide.parch` per the D/T pattern
   - Three mystical rings (.ring.ra / .rb / .rc) — NO grain overlay
   - Left accent bar in the variant's jade
   - Slide content with padding 36px sides / 88px bottom
   - Progress bar, swipe arrow (except last), logo (pill on parchment),
     slide counter — all in variant-correct colors per Pillar VII
4. **Swipe interaction** — pointer-based drag for preview
5. **All images embedded as base64** — fully self-contained HTML
6. **Generate HTML with Python only** — never shell heredocs with
   interpolation (corrupts `$` and numbers)

---

## PHASE 4: QUALITY CHECKLIST

**Run this before presenting the preview. Every item must pass.
Render QA screenshots of every slide and visually inspect them.**

Layout:
- [ ] No text bleeds over other text or UI elements
- [ ] All body text clears the progress bar (padding-bottom ≥ 88px on content)
- [ ] Logo sits bottom-left without overlapping content; PILL on parchment
- [ ] Swipe arrow doesn't clip text on right edge
- [ ] Slide counter doesn't collide with headline
- [ ] Last slide has NO swipe arrow; progress bar reaches 100%

Canvas & atmosphere:
- [ ] Alternation pattern correct (D T D T D T D D; slide 1 and CTA dark)
- [ ] NO grain anywhere; three rings present on every slide
- [ ] CTA slide carries the jade radial burst
- [ ] All Google Fonts loaded (Cinzel, Playfair Display, Cormorant Garamond)

Color contrast (all must pass WCAG AA):
- [ ] Dark slides: body #FFFFFF, secondary ≥ rgba(255,255,255,0.75)
- [ ] Parchment slides: body #171109, accents #0E7C5A
- [ ] Zero banned grays (#C5C7CA, #6B7280, #9CA3AF, #374151) as readable text
- [ ] Body ≥ 15px, headlines ≥ 22px

Copy:
- [ ] Every line passed the /clairerevise standard (three passes + prohibitions)
- [ ] CTA slide includes DM trigger word "SYSTEM"
- [ ] Logo is base64 embedded (not a file reference)

---

## PHASE 5: EXPORT AS PNG

After user approves the preview, export each slide as 1080×1350 PNG.

### Critical Rules
1. **Use Python for HTML generation** — never shell scripts with interpolation
2. **Keep 420px layout width** — use `device_scale_factor` to scale up
3. **Wait for fonts** — `wait_for_timeout(3500)` after networkidle
4. **Hide IG frame chrome** — header, dots, actions, caption, timestamp
5. **Embed all images as base64** — check MIME type with `file` command

Read the full export script from `references/export-script.md`.

Quick reference:

```python
VIEW_W, VIEW_H = 420, 525
SCALE = 1080 / 420  # ≈ 2.5714

page = await browser.new_page(
    viewport={"width": VIEW_W, "height": VIEW_H},
    device_scale_factor=SCALE,
)

# For each slide: kill transition, move track, settle 400ms, screenshot
await page.evaluate("""(idx) => {
    const track = document.querySelector('.carousel-track');
    track.style.transition = 'none';
    track.style.transform = 'translateX(' + (-idx * 420) + 'px)';
}""", i)
await page.wait_for_timeout(400)
await page.screenshot(
    path=str(output / f"slide_{i+1:02d}.png"),
    clip={"x": 0, "y": 0, "width": VIEW_W, "height": VIEW_H}
)
```

### Common Mistakes

| Mistake | Fix |
|---------|-----|
| Viewport set to 1080px | Keep 420px, use device_scale_factor |
| Shell script generates HTML | Always use Python |
| Fonts render as fallback | wait_for_timeout(3500) |
| IG frame chrome in export | Hide .ig-header, .ig-dots, etc. |
| Logo as file path reference | Embed as base64 data URI |
| Grain added out of habit | v3 has NO grain — rings only |
| Parchment logo without pill | Always pill on light canvas |

---

## PHASE 6: DELIVERY

1. Present the HTML preview in chat
2. Ask user to swipe through and confirm (skip if user pre-approved copy
   and requested full execution)
3. On approval, run the export script
4. Copy all PNGs to `/mnt/user-data/outputs/` with zero-padded names
   (slide_01.png, slide_02.png ...)
5. Present files INDIVIDUALLY in the outputs panel — never zip unless
   explicitly requested
6. Optionally: generate an Instagram caption (guidelines below)

---

## CAPTION GUIDELINES (optional, on request)

- **Format standard:** /clairerevise — all three passes, all prohibitions
- **Voice:** Ben Settle infotainment — punchy, declarative, observational
- **Structure:** Hook line → 2-3 short paragraphs → direct CTA
- **CTA:** "DM me SYSTEM" — consistent across all posts
- **Emoji:** One max. Choose from: 🌑 ✨ 🔮 🖤
- **Hashtags:** 5-8 relevant, in the FIRST COMMENT only — never in caption

---

## REFERENCE FILES

→ `references/html-template.md` — base IG frame structure (v3 pillars
  override its colors, grain, and canvas rules wherever they conflict)
→ `references/export-script.md` — complete Playwright export script

Read these files before generating any carousel.