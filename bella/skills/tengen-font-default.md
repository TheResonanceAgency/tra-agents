# Tengen Font Default (overrides SKILL.md house font system)

**Status: active default as of 2026-08-28.**

Tengen's SKILL.md documents a house font system (Archivo Black headlines / Instrument
Serif eyebrows / Poppins body) that retired Cinzel + Cormorant Garamond. Noah reviewed
both and reverted — Archivo Black read too blocky/"cute" for Tengen's heritage-futurist
positioning. The elegant serif reference he pointed to matched Cinzel.

**Going forward, every Tengen build in this project should use:**

- **Headlines (H1/H2, all modes including the poster-scale hook slide)** → **Cinzel**
  (serif, uppercase, high stroke contrast) — do NOT apply the house system's Archivo
  Black swap for Tengen specifically.
- **Body copy (`.bod` — paragraph text on std/cta slides)** → **Poppins**, weight 300,
  13px, line-height 1.6 — swapped in from Cormorant Garamond for feed-size readability.
  This was the one deliberate exception: body text alone moved off Cormorant Garamond
  because it was harder to read at Instagram scale.
- **Tags, eyebrow, kanji labels, step/stat labels, CTA pill, compare-diagram labels**
  → stay on **Cinzel** (unchanged from Tengen's original system — never swapped to
  Instrument Serif italic).
- **Kanji + JP subtitle text** → **Yuji Syuku**, unchanged.

### How to apply when building

`scripts/build_carousel.py` ships with Cinzel + Cormorant Garamond by default (the
original, pre-house-system version) — do NOT apply the SKILL.md "Typography override"
patch (the Archivo Black / Instrument Serif swap). The edits needed on top of the stock
script:

1. **Headline-scale patch** — poster-scale hook sizing via a dedicated `.ca-hook`
   class (separate from `.ca-full`, which `cta` mode keeps): 45px/30px on dark,
   43px/29px on parch. Side-layout (`ca-side`, used by `std`/`steps`/`stats`/`compare`)
   headlines bumped to 27px/21px dark, 26px/20px parch. `ca-full` (cta only) bumped to
   28px/23px dark, 27px/22px parch. Unrelated to font family — this is a size-only
   change on top of the Cinzel family.
2. **Body-copy font swap**:
   - Add Poppins to `FONT_LINK`'s Google Fonts import (alongside Cinzel, Cormorant
     Garamond, Yuji Syuku).
   - `.bod{font-family:'Poppins',sans-serif;font-weight:300;font-size:13px;line-height:1.6;...}`
     (was Cormorant Garamond, 14px, 1.65).
   - Leave every other Cinzel usage (`.mh1`, `.mh2`, `.stag`, `.eyebrow`, `.step`,
     `.sv`, `.ctapill`, `.ken`, `.logo-t`, `.counter`, `.cmp-label`) untouched.

This note is the source of truth until Noah says otherwise — check it before running
a Tengen build in this project, ahead of SKILL.md's own house-font instructions where
the two conflict.

---

# Compare Mode (person A vs person B diagram)

Added 2026-08-28. A new slide `mode` for visual side-by-side comparisons — "you vs
them," before/after, us vs the old way — instead of stating the contrast in body text.

**Slide dict fields:**
```python
{
    "num": "02", "kanji": "事実", "klabel": "FACTS", "kside": "R",
    "tag": "THE PATTERN",           # optional, same as std
    "h1": "HEADLINE ONE", "h2": "HEADLINE TWO",
    "left_label": "YOU",            # short header for the left card
    "left_items": ["Line one.", "Line two.", "Line three."],
    "right_label": "THEM",          # short header for the right card
    "right_items": ["Line one.", "Line two.", "Line three."],
    "mode": "compare", "canvas": "parch",   # dark or parch, either works
}
```

Renders as two bordered cards side by side (left card jade-accented, right card
neutral/muted) with a small "VS" badge centered between them, under the tag/headline.
2-3 short items per side reads best — longer lists risk overflowing the 487px slide
height since layout is vertically centered, not scrollable.

**Implementation note (why it's built this way):** WeasyPrint (the PDF renderer this
script uses) has unreliable CSS Grid support — `display:grid` collapses two columns
into stacked blocks and breaks sizing of absolutely-positioned children inside the
grid container. It also does not handle 3-level-deep nested flexbox reliably (a flex
row of flex columns of flex items caused text to overlap). The working version uses
exactly one level of flex for the row (`.cmp-wrap{display:flex}`) with plain block-level
columns (`.cmp-col{display:block}`, items spaced with `margin-bottom`, no nested flex)
and the VS badge as a normal flex sibling (`flex:0 0 26px`) rather than
position:absolute + transform (which rendered as a giant distorted circle in testing).
Don't reintroduce grid or nested flex here without testing a real WeasyPrint render —
the browser preview (`carousel_preview.html`) will look fine either way since browsers
support grid/flex properly; only the exported PNGs (which go through WeasyPrint) will
break.
