---
name: "ark"
description: "Build Instagram carousels in the \"Cipher\" design system for The Resonance Agency — full-bleed editorial film-still backgrounds with type sitting directly on the image, no cards/panels/icons. Two-voice typography (Instrument Serif for ideas, Archivo 800 uppercase for verdicts), arrow/check glyph lists, hand-drawn jade marker underline, page-counter pill, real sourced photography or video-frame grabs instead of illustration. MANDATORY TRIGGERS: \"ark\", \"/ark\", \"cipher\", \"cipher carousel\", \"editorial film-still carousel\", \"the anastasia style\", \"the status symbol style\". Also triggers when the user asks for a carousel and references a photo-heavy, magazine-still, or full-bleed aesthetic distinct from 8-pillar's dual-canvas parchment/dark system. NOT the default — plain \"make a carousel\" still goes to 8-pillar unless the user has been using ark/Cipher earlier in the conversation."
---

# ark — Cipher Carousel Generator

## Why this exists

Built from a reference the user shared (anastasia_shtompel's "Gen Z's New
Status Symbol" IG carousel, 2,074 likes / 987 shares): full-bleed film
stills with white type sitting directly on the image under a scrim, no
containers of any kind. Every other TRA carousel skill (8-pillar, tengen,
lux, elegant) builds from typography, illustrated icons, or geometric
panels. Cipher is the one system in the house where the photograph does
the work and the type gets out of its way.

**This system is roughly 60% photography.** A weak still cannot be
rescued by strong copy — see `references/photo-sourcing.md` before
drafting anything. Budget the image search before the words.

## When to use this vs. the other carousel skills

| Ask for | Use |
|---|---|
| Real photo/film-still bleeds full frame, editorial magazine feel, minimal chrome | **ark (Cipher)** |
| Dark/parchment dual-canvas, mystical rings, TRA's default house look | 8-pillar |
| A real founder/subject's face as the hook, Forbes-cover feel | kpop |
| Dark forest-green + gold, licensed Canva photography | lux |
| Warm cream/off-white, Instrument Serif on paper | elegant |
| Dark jade + kanji sidebars, heritage-futurist | tengen |

If the user's ask doesn't specify and they haven't used ark earlier in
this conversation, default to 8-pillar — it's the house standard.

## The pipeline (non-negotiable order)

1. **Bella maps the arc + hook options.** Invoke the `bella` skill's
   Strategy & Ideation Mode with the topic before drafting copy. Confirm
   the arc and lead hook before moving on — same gate every other TRA
   carousel skill runs.
2. **Source the photography.** Read and follow
   `references/photo-sourcing.md` in full. Don't skip to copy or build
   with gradient-bed placeholders as the final deliverable — those exist
   only for layout previews.
3. **weave drafts the copy**, against the arc, sized for Cipher's
   one-idea-per-slide format (see Slide Roles below) — short on
   photo-heavy slides, slightly longer on text-only diagnostic/step slides.
4. **Bella reviews it** (Review Mode) before anything gets built.
5. **Build and export** — Phase 3/4 below.

If the user wants a fast draft and explicitly says to skip a gate, that's
their call — say so plainly rather than silently skipping it.

## Design system

### Canvas

True 1080×1350 (4:5), built and screenshotted at native size — no
420px-viewport-plus-scale-factor trick the way 8-pillar/kpop do. Simpler
pipeline, no font-scaling artifacts.

### Palette (locked default)

```
Scrim:      linear-gradient(180deg, rgba(0,0,0,.62) 0%, rgba(0,0,0,.30) 32%,
            rgba(0,0,0,.34) 62%, rgba(0,0,0,.72) 100%)  — vertical, over every photo
Grain:      fractalNoise baseFrequency .85, 16% opacity, overlay blend — every slide
Jade:       #00E08F — MAX 4 appearances per deck: logo mark, check glyphs,
            one marker underline, CTA dot. More than that reads as branded
            content instead of editorial, which defeats the aesthetic.
Hairline:   rgba(255,255,255,.28) — numbered step stacks only
Text shadow: 0 2px 22px rgba(0,0,0,.55) on every type element — this
            replaces every box/pill/card. Never add a background box to
            type in this system.
```

### Type system — two voices only

```
Serif idea:     Instrument Serif, 86-118px, -.015em — questions, the line
                meant to get screenshotted. Max 2 slides per deck.
Slab verdict:   Archivo 800, uppercase, 60-82px — conclusions, the payoff
                line. This is the quotable one.
Body:           Inter 400, 38px/1.48 — explanation. Bold (600) the one
                phrase that matters, nothing else.
Kicker:         Inter 600, 30px, 88% white — one setup line above a list
                or hero, never more than one per slide.
```

### Signature element

The hand-drawn marker underline (`.mkr` class in `build_cipher.py`) is the
only thing in the system that looks made by a person — which is the
argument the content is usually making (see the reference deck's "less
manufactured feels more meaningful" slide). Use it once, maybe twice per
deck, always under the payoff phrase, never under a whole sentence.

### Logo

Every slide carries the brand mark top-left via `logo_mark()` in
`build_cipher.py`. **Primary source: whatever real TRA logo file the user
has uploaded in this conversation** — pass its base64 (via
`b64_image(path)`) as `logo_b64` to every slide function. If no real logo
file exists in this session's uploads, fall back to the placeholder jade
ring-and-arc mark built into `logo_mark()` — the same placeholder used
across 8-pillar, kpop, lux, and tengen until the real mark is provided.
Say plainly when you're using the placeholder; don't let it pass as final
branding without flagging it.

### Slide archetypes

`build_cipher.py` ships six slide-type functions. Mix archetypes across a
deck — don't run the same one back-to-back more than twice.

| Function | Archetype | Use for |
|---|---|---|
| `hook_slide()` | Cold open, serif question/claim | Slide 1, always |
| `list_slide()` | Arrow (→) or check (✓) glyph list + optional slab verdict | Naming a pattern, then delivering the takeaway |
| `stack_slide()` | Uppercase manifesto stack, no bullets | A short list that should read as a declaration, not an outline |
| `metric_slide()` | Tag + slab headline + body + stat line | One-number-per-slide breakdowns (benchmarks, pricing, stats decks) |
| `step_slide()` | Hairline-divided numbered stack | Diagnostic/decision-tree moments — the highest-save-rate slide type |
| `close_slide()` | Declarative close + DM keyword CTA + mark returns | Always the last slide |

### Slide count

8-10 slides. The reference ran 14 and, per public engagement data on that
post, loses a meaningful share of readers by slide 6 — don't build to that
length until the account has that reference's following.

## Phase 3: Build

```python
import sys
sys.path.insert(0, "/mnt/skills/user/ark/scripts")
from build_cipher import (
    hook_slide, list_slide, stack_slide, metric_slide, step_slide,
    close_slide, b64_image, assemble
)

logo = b64_image("/mnt/user-data/uploads/<real-logo-file>") if <logo exists> else None
photo1 = b64_image("/home/claude/sourcing/slide1.jpg")
# ...source every slide's photo per references/photo-sourcing.md first

slides = [
    hook_slide(1, N, kicker="...", serif_html="...", body_html="...",
               photo_b64=photo1, logo_b64=logo, marker_word="..."),
    list_slide(2, N, kicker="...", items=[...], verdict_html="...",
               glyph="arrow", photo_b64=photo2, logo_b64=logo),
    # ...
    close_slide(N, N, lead_html="...", slab_html="...", cta_word="SYSTEM",
                photo_b64=photoN, logo_b64=logo),
]
html = assemble(slides)
open("/home/claude/ark_build/deck.html", "w").write(html)
```

Generate with Python only — never shell heredocs with interpolation, same
rule every other TRA build script follows.

## Phase 4: Quality checklist

Render and visually inspect every slide before presenting. Every item
must pass:

- [ ] Every photo is a real sourced image, not a gradient-bed placeholder
      (unless explicitly previewing layout only, and said so)
- [ ] Scrim present on every photo slide — check no light background
      leaves body text unreadable
- [ ] Jade used 4 times or fewer across the whole deck
- [ ] No slide has more than one idea (kicker + list + body + verdict all
      on one slide means it's two slides)
- [ ] Type sits in the bottom two-thirds — top of frame stays open for
      Instagram's own UI chrome and lets the still breathe
- [ ] Logo mark present top-left on every slide, real logo or clearly-
      flagged placeholder
- [ ] Marker underline (`.mkr`) used no more than twice in the deck
- [ ] Last slide has the DM keyword CTA and the mark returns inline
- [ ] Copy passed the `/clairerevise` standard (same as every other TRA
      carousel skill — AI-pattern strip, Harry Dry specificity pass,
      Joanna Wiebe voice-of-customer pass)

## Phase 5: Export

```bash
python3 /mnt/skills/user/ark/scripts/export_cipher.py \
    /home/claude/ark_build/deck.html \
    /home/claude/ark_build/out \
    <descriptive-prefix>
```

Then copy to outputs and present:

```bash
mkdir -p /mnt/user-data/outputs/<descriptive-folder>
cp /home/claude/ark_build/out/*.png /mnt/user-data/outputs/<descriptive-folder>/
cp /home/claude/ark_build/deck.html /mnt/user-data/outputs/<descriptive-folder>/cipher-deck-source.html
```

Present files individually via `present_files` — never zip unless asked.
Include the source HTML alongside the PNGs so real photography can be
swapped in later without a full rebuild.

## Caption guidelines (on request)

Same standard as every other TRA carousel skill:

- Format: `/clairerevise` — all three passes, all prohibitions (no
  em-dashes, no "it's not X it's Y," no AI vocabulary, standard
  capitalization)
- Voice: Ben Settle infotainment — first-person scene opening
- CTA: single DM keyword, matching whatever `close_slide()`'s `cta_word`
  was set to
- Emoji: one max
- Hashtags: first comment only, never the caption body

## Reference files

- `scripts/build_cipher.py` — all six slide-type builder functions,
  shared CSS, `assemble()`. Start here for any new Cipher carousel.
- `scripts/export_cipher.py` — Playwright export, true-size screenshot
  per `.slide` element.
- `references/photo-sourcing.md` — mandatory read before drafting any
  slide copy. Mirrors kpop's sourcing method, adapted for Cipher's
  film-still texture and license requirements.
