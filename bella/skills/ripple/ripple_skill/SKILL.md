---
name: "ripple"
description: "Build Instagram carousels in the \"Ripple\" design system for The Resonance Agency — full-bleed editorial film-still backgrounds with type sitting directly on the image, no cards/panels/icons. Two-voice typography (Instrument Serif for ideas, Archivo Black uppercase for verdicts), arrow/check glyph lists, hand-drawn jade marker underline, page-counter pill, real sourced photography or video-frame grabs instead of illustration, TRA's confirmed ripple logo (black circle, concentric jade rings, jade \"R\") on every slide. MANDATORY TRIGGERS: \"ripple\", \"/ripple\", \"ripple carousel\", \"editorial film-still carousel\", \"the anastasia style\", \"the status symbol style\". Formerly shipped as \"ark\" / \"Cipher\" — also triggers on \"ark\", \"/ark\", \"cipher\", \"cipher carousel\" as legacy aliases for continuity with older briefs. Also triggers when the user asks for a carousel and references a photo-heavy, magazine-still, or full-bleed aesthetic distinct from 8-pillar's dual-canvas parchment/dark system. NOT the default — plain \"make a carousel\" still goes to 8-pillar unless the user has been using ripple/ark/Cipher earlier in the conversation."
---

# Ripple — Carousel Generator

## Why this exists

Built from a reference the user shared (anastasia_shtompel's "Gen Z's New
Status Symbol" IG carousel, 2,074 likes / 987 shares): full-bleed film
stills with white type sitting directly on the image under a scrim, no
containers of any kind. Every other TRA carousel skill (8-pillar, tengen,
lux, elegant) builds from typography, illustrated icons, or geometric
panels. Ripple is the one system in the house where the photograph does
the work and the type gets out of its way.

This system shipped first as an internal build script named "ark" using a
"Cipher" design-system label. Once TRA's real brand mark was confirmed
(the ripple logo — black circle, concentric jade rings, jade "R"), the
system was renamed to match it: the visual identity and the build system
now share one name, so a brief just says "build it in Ripple" and the
logo, the build script, and the aesthetic all point at the same word. The
mechanics below are unchanged from ark/Cipher — this is a rename plus two
defaults that used to be manual patches (see "What changed from ark," below).

**This system is roughly 60% photography.** A weak still cannot be
rescued by strong copy — see `references/photo-sourcing.md` before
drafting anything. Budget the image search before the words.

## What changed from ark / Cipher

Nothing structural. Three things that used to require a manual step or a
monkey-patch are now baked in as defaults:

1. **Logo** — `build_ripple.py` ships a `DEFAULT_LOGO_PATH` pointing at
   the confirmed ripple mark (`assets/ripple-logo.png` in this skill
   folder). Call `default_logo_b64()` instead of manually sourcing a logo
   file each session. Still override with `b64_image(path)` if the user
   supplies an updated mark.
2. **Contrast** — the stronger scrim gradient (`.70/.46/.50/.82`) that
   used to be a manual CSS string-replace is now the default in
   `build_ripple.py`'s `CSS` constant. The mandatory photo-darkening pass
   (`Brightness(0.72)` / `Contrast(1.04)`) is still a manual step per
   photo — see `references/photo-sourcing.md` step 6.
3. **Font names** — Archivo Black and Poppins (TRA's house cuts) are the
   defaults now, not Archivo:wght@800 and Inter. No build-time patch
   needed; this used to require the typography-override snippet at the
   top of every session, that snippet is retired.

## When to use this vs. the other carousel skills

| Ask for | Use |
|---|---|
| Real photo/film-still bleeds full frame, editorial magazine feel, minimal chrome | **Ripple** |
| Dark/parchment dual-canvas, mystical rings, TRA's default house look | 8-pillar |
| A real founder/subject's face as the hook, Forbes-cover feel | kpop |
| Dark forest-green + gold, licensed Canva photography | lux |
| Warm cream/off-white, Instrument Serif on paper | elegant |
| Dark jade + kanji sidebars, heritage-futurist | tengen |

If the user's ask doesn't specify and they haven't used Ripple earlier in
this conversation, default to 8-pillar — it's the house standard.

## The pipeline (non-negotiable order)

1. **Bella maps the arc + hook options.** Invoke the `bella` skill's
   Strategy & Ideation Mode with the topic before drafting copy. Confirm
   the arc and lead hook before moving on — same gate every other TRA
   carousel skill runs.
2. **Source the photography.** Read and follow
   `references/photo-sourcing.md` in full, including the mandatory
   contrast pass (step 6). Don't skip to copy or build with gradient-bed
   placeholders as the final deliverable — those exist only for layout
   previews.
3. **weave drafts the copy**, against the arc, sized for Ripple's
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
Scrim:      linear-gradient(180deg, rgba(0,0,0,.70) 0%, rgba(0,0,0,.46) 32%,
            rgba(0,0,0,.50) 62%, rgba(0,0,0,.82) 100%)  — vertical, over every photo
            (strengthened default — the contrast fix confirmed after the
            SEO/AEO/GEO carousel review, no longer a manual patch)
Grain:      fractalNoise baseFrequency .85, 16% opacity, overlay blend — every slide
Jade:       #00E08F — MAX 4 appearances per deck: logo mark, check glyphs,
            one marker underline, CTA dot. More than that reads as branded
            content instead of editorial, which defeats the aesthetic.
Hairline:   rgba(255,255,255,.28) — numbered step stacks only
Text shadow: 0 2px 22px rgba(0,0,0,.55) on every type element — this
            replaces every box/pill/card. Never add a background box to
            type in this system.
```

### Type system — two voices only (house font system)

TRA's house font system — shared across 8-pillar, kpop, lux, tengen,
elegant, and Ripple — is: **Archivo Black** for headlines/verdicts,
**Instrument Serif** (upright + italic) for eyebrow/kicker/idea text,
**Poppins** for body copy. These are baked into `build_ripple.py`'s CSS
by default — no build-time override needed.

```
Serif idea:     Instrument Serif, 86-118px, -.015em — questions, the line
                meant to get screenshotted. Max 2 slides per deck.
Slab verdict:   Archivo Black, uppercase, 60-82px — conclusions, the
                payoff line. This is the quotable one.
Body:           Poppins 400, 38px/1.48 — explanation. Medium (500) the
                one phrase that matters, nothing else.
Kicker:         Instrument Serif italic, 30px, 88% white — one setup line
                above a list or hero, never more than one per slide.
```

This reads as **two voices** on the page: Instrument Serif (upright for
hero ideas, italic for kickers) vs. Archivo Black (uppercase verdicts).
Poppins stays invisible as body prose. Nothing about glyph lists, the
marker underline, the counter pill, or slide archetypes changes.

### Signature element

The hand-drawn marker underline (`.mkr` class in `build_ripple.py`) is the
only thing in the system that looks made by a person — which is the
argument the content is usually making (see the reference deck's "less
manufactured feels more meaningful" slide). Use it once, maybe twice per
deck, always under the payoff phrase, never under a whole sentence.

Do not pass `marker_word` on `hook_slide()` if the same phrase already
appears in `serif_html` — it appends a second copy of the text rather than
underlining the existing one. Either drop the phrase from `serif_html` and
let `marker_word` supply it, or skip `marker_word` and hand-wrap the
phrase in `<span class="mkr">...</span>` inside `serif_html` directly.

### Logo

Every slide carries the ripple brand mark top-left via `logo_mark()` in
`build_ripple.py`. **Default source: `assets/ripple-logo.png` bundled with
this skill** — call `default_logo_b64()` to load it, or `b64_image(path)`
on a specific file if the user supplies an updated mark in-session. Only
fall back to the placeholder jade ring-and-arc mark built into
`logo_mark()` if neither is available, and say plainly when that fallback
is in use — don't let it pass as final branding.

### Slide archetypes

`build_ripple.py` ships six slide-type functions. Mix archetypes across a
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
sys.path.insert(0, "/mnt/skills/user/ripple/scripts")
from build_ripple import (
    hook_slide, list_slide, stack_slide, metric_slide, step_slide,
    close_slide, b64_image, default_logo_b64, assemble
)

logo = default_logo_b64()  # confirmed ripple mark, bundled with this skill
photo1 = b64_image("/home/claude/sourcing/slide1_processed.jpg")
# ...source + darken every slide's photo per references/photo-sourcing.md first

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
open("/home/claude/ripple_build/deck.html", "w").write(html)
```

Generate with Python only — never shell heredocs with interpolation, same
rule every other TRA build script follows.

## Phase 4: Quality checklist

Render and visually inspect every slide before presenting. Every item
must pass:

- [ ] Every photo is a real sourced image, not a gradient-bed placeholder
      (unless explicitly previewing layout only, and said so)
- [ ] Every photo passed the mandatory contrast pass (Brightness 0.72 /
      Contrast 1.04) before embedding
- [ ] Scrim present on every photo slide — check no light background
      leaves body text unreadable
- [ ] Jade used 4 times or fewer across the whole deck
- [ ] No slide has more than one idea (kicker + list + body + verdict all
      on one slide means it's two slides)
- [ ] Type sits in the bottom two-thirds — top of frame stays open for
      Instagram's own UI chrome and lets the still breathe
- [ ] Ripple logo mark present top-left on every slide, real mark or
      clearly-flagged placeholder
- [ ] Marker underline (`.mkr`) used no more than twice in the deck, and
      never duplicated against `marker_word` on the same phrase
- [ ] Last slide has the DM keyword CTA and the mark returns inline
- [ ] Copy passed the `/clairerevise` standard (same as every other TRA
      carousel skill — AI-pattern strip, Harry Dry specificity pass,
      Joanna Wiebe voice-of-customer pass)

## Phase 5: Export

```bash
python3 /mnt/skills/user/ripple/scripts/export_ripple.py \
    /home/claude/ripple_build/deck.html \
    /home/claude/ripple_build/out \
    <descriptive-prefix>
```

Then copy to outputs and present:

```bash
mkdir -p /mnt/user-data/outputs/<descriptive-folder>
cp /home/claude/ripple_build/out/*.png /mnt/user-data/outputs/<descriptive-folder>/
cp /home/claude/ripple_build/deck.html /mnt/user-data/outputs/<descriptive-folder>/ripple-deck-source.html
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

- `scripts/build_ripple.py` — all six slide-type builder functions,
  shared CSS, `assemble()`, `default_logo_b64()`. Start here for any new
  Ripple carousel.
- `scripts/export_ripple.py` — Playwright export, true-size screenshot
  per `.slide` element.
- `references/photo-sourcing.md` — mandatory read before drafting any
  slide copy, including the mandatory contrast pass.
- `assets/ripple-logo.png` — TRA's confirmed brand mark (black circle,
  concentric jade rings, jade "R"). Bundled so every deck built with this
  skill carries the real logo by default, no per-session upload needed.
