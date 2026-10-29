---
name: kpop
description: >
  Build Instagram carousels in the "kpop" design system for The Resonance Agency —
  black-and-white editorial photography (Forbes-cover / photocard style) with a jade
  accent, built around a real photo of the subject instead of illustrated icons.
  Pipeline: weave drafts and sharpens copy, bella reviews for conversion, then kpop's
  build + export scripts render the slides. Outputs a mix of full-bleed photo slides
  and text slides (6-9 total) as 1080x1350 PNGs plus an HTML preview.
  MANDATORY TRIGGERS: "kpop", "kpop carousel", "make it kpop", "editorial photo
  carousel", "Forbes-style carousel", "photocard carousel". Also triggers for any
  carousel built around a real founder/subject photo with a magazine-cover feel
  rather than illustrated icons. NOT the default — plain "make a carousel" requests
  go to 8-pillar. kpop is the specialist choice when a real photo should anchor
  the story.
---

# kpop — Editorial Photo Carousel

## Why this exists

Most TRA carousels (8-pillar, tengen, lux) are built from typography, icons, and
illustrated components. kpop is different: it exists for stories that have a real
person or product at the center — a founder, a client, a hero product — and wants
that face on the page the way a magazine cover or a K-pop photocard puts a face on
the page. The photo isn't decoration. It IS the hook.

This system was born from a client asking for a cover "like Anastasia Shtompel's
Instagram grid" — Forbes-style editorial tiles, one bold headline over a real photo,
a small byline, a signature mark in the corner. kpop generalizes that into a
repeatable carousel system.

## The pipeline (non-negotiable order)

kpop always runs three stages in this order. Skipping a stage produces weaker
carousels — weave and bella exist because copy written cold, on the first pass,
by whoever is building the slides tends to be either too safe or too try-hard.
Getting a second and third pass before anything is locked into an image is cheap;
re-exporting eight PNGs because the copy was flat is not.

1. **weave drafts the copy.** Before touching HTML, invoke the `weave` skill to
   draft or sharpen every slide's copy — hook, body text, kickers, CTA. Give weave
   the subject, the angle, and the slide count you're targeting. weave applies
   behavioral influence and luxury persuasion frameworks and strips AI-writing
   patterns as part of its own process.
2. **bella reviews it.** Invoke the `bella` skill and hand her the full slide-by-slide
   copy from step 1. She stress-tests for conversion and gives a direct verdict.
   Revise with weave again if she flags something — don't build on copy she's
   rejected. If the user wants to skip this gate for a quick draft, that's their
   call, but say so explicitly rather than silently skipping it.
3. **Build and export.** Only once copy is approved, generate the HTML (Phase 3
   below) and export PNGs (Phase 5 below).

## Photo sourcing (do this before writing any slide copy)

kpop's whole premise depends on a real photo. Before drafting anything:

1. **Search first.** If the carousel is about a real founder, client, or public
   figure, search the web for a usable photo — press coverage, the person's own
   site, LinkedIn, a feature article. Prefer a photo with some editorial quality
   (natural lighting, real setting) over a flat corporate headshot; it upscales
   and duotones better. Grab the highest resolution version available — check
   article CDNs for larger crops (e.g. strip `?width=` query params or look for
   `_grande`, `2x`, `1600x` variants) rather than settling for a thumbnail.
2. **If nothing usable turns up, ask.** Tell the user you couldn't find a solid
   photo and ask them to upload one. Don't fall back to an illustrated portrait,
   a generic stock photo, or an icon — that defeats the point of the system. A
   strong product hero shot is an acceptable fallback ONLY for slides that are
   about the product rather than a person (see Slide Roles below).
3. **Check resolution before committing.** A source image needs enough native
   pixels to crop a portrait region without heavy upscaling. As a rule of thumb,
   look for at least 600px on the shorter side of whatever crop you plan to use.
   Landscape headshots on a plain background (common for corporate press photos)
   are usually the weakest option — prefer environmental/editorial shots where
   the subject fills more of the frame.

## Design system

### Palette (locked default)

kpop's default palette is **black-and-white editorial photography + a single
jade accent** (`#00E08F`, matching TRA's existing brand jade from 8-pillar/tengen).
This was chosen over two alternatives after a side-by-side comparison:
a saturated "photocard" palette (hot pink/holographic) and a "match the subject's
brand color" palette (e.g. coral for Peach & Lily). Both remain available as
named variants (see `references/palette-variants.md`) if a client's brand
identity calls for it, but **default to black-and-white + jade unless the user
asks for something else.**

```
PHOTO_TREATMENT:  grayscale(1) contrast(1.05) on all photo slides
ACCENT_JADE:      #00E08F   (kicker text, keyword highlights, rings, signature ring)
INK_DARK:         #060A0B   (scrim base, dark text-slide background)
INK_LIGHT:        rgba(255,255,255,0.85)  (body text on photo/dark slides)
PARCHMENT:        #EFE6D3 → #DDD0B4 gradient (text-only slides, borrowed from
                   8-pillar's Midnight Sanctuary parchment canvas)
PARCHMENT_INK:     #171109
```

### Slide roles — mixed photo + text (not full-bleed every slide)

Every slide does NOT carry a full photo. Full-bleed photo slides are reserved
for moments that need a face or hero product to land; pure-argument or
data-driven moments read better on a clean text canvas. This mix keeps the
carousel from feeling like a photo dump and keeps text slides legible.

| Slide role | Treatment | When to use it |
|---|---|---|
| Hook / cover | **Photo, full-bleed** | Always. This is the magazine-cover moment — see Phase 2. |
| Problem / setup | Text-only, dark or parchment | Pure argument, no photo needed. |
| Process / mechanism | Text-only, opposite canvas from previous slide | Keep the dual-canvas alternation rhythm from 8-pillar alive on text slides. |
| Subject / founder | **Photo, full-bleed or photo-card** | Whenever a real person carries the credibility. |
| Star product | **Photo, full-bleed or hero card** | Product-focused slides — the product IS the photo. |
| Lesson / insight | Text-only | The "so what" — clean canvas keeps focus on the line, not the image. |
| Result / proof | Text-only or small photo accent | Use judgment — a small supporting photo is fine if it's not competing with the point. |
| CTA | **Photo or product hero + dark canvas** | Close on the same visual register as the hook. |

As a starting ratio for an 8-slide carousel: 3-4 photo slides (hook, subject,
product, CTA) and 4-5 text slides. Adjust based on how much real photography
the client can supply — never pad with product photos just to hit a ratio.

### Photo-slide anatomy (full-bleed cover style)

This is the pattern approved for the kpop hook/subject/product slides:

```
Background:      photo, background-size:cover, filter: grayscale(1) contrast(1.05)
Duotone scrim:    linear-gradient(180deg,
                     rgba(6,10,11,0.15) 0%, rgba(6,10,11,0.10) 32%,
                     rgba(6,10,11,0.55) 62%, rgba(6,10,11,0.94) 88%,
                     rgba(6,10,11,0.99) 100%),
                   linear-gradient(200deg, rgba(0,224,143,0.16) 0%, transparent 45%)
Rings:            two faint concentric circles (border: 1px solid rgba(0,224,143,0.16
                   / 0.10)), same positions as 8-pillar's ring system, top-right and
                   bottom-left
Topbar:           TRA logo (24-34px circle) + wordmark, top-left
Text block:       bottom-anchored, left:52px, right:64px, bottom:76-88px
  Kicker:         14-18px, letter-spacing 3-4px, uppercase, jade (#00E08F)
  Headline:       Cinzel 700, 60-80px on a full cover / 30-40px on a carousel slide
                  (carousel slides are smaller than a standalone cover image because
                  they carry a progress bar and swipe arrow too — see Phase 3)
  Subhead:        Cormorant Garamond italic, 22-30px, rgba(255,255,255,0.85)
  Keyword spans:  wrap 1-3 key phrases per slide in a .kw span, colored jade
                  (#00E08F) on photo/dark slides, amber (#8A5E10) on parchment —
                  same convention as 8-pillar. 2-5 words per span, never a whole
                  sentence.
Topbar:           logo (22px circle) + "RESONANCE AGENCY" wordmark, Cinzel,
                  top-left on EVERY slide (photo, product, and text alike) —
                  this is what makes the carousel read as one continuous cover
                  story instead of a hook slide with plain slides after it.
                  On parchment/light canvases, wrap it in a dark pill
                  (rgba(11,15,17,0.85)) so it stays legible. This is the ONLY
                  logo mark on the slide — earlier versions also rendered a
                  second circular "signature" logo bottom-right, which read as
                  a duplicate brand mark once the topbar was added. That
                  signature element has been removed; do not reintroduce a
                  second logo placement on any new slide variant.
Rule + byline:    a thin 60px horizontal rule under the subhead, then a small
                  tracked-out "THE RESONANCE AGENCY" byline line — carried over
                  directly from the approved standalone cover design. Present on
                  photo slides; optional on text slides where space is tighter.
```

**Critical implementation detail:** never apply the grayscale/duotone `filter`
CSS property to the slide's outer container. `filter` creates a new stacking
context that rasterizes and desaturates EVERYTHING inside it, including jade
keyword spans, the logo, and any other colored UI on top of the photo — not
just the background image. Put the photo in its own absolutely-positioned
`.photo-bg` layer (`inset:0; z-index:0`) with the filter applied only to that
layer, and stack the text/logo/UI as siblings on top of it, not children of a
filtered element. This bit early in development — a slide's `.kw` highlights
rendered white instead of jade because the filter was on the parent. Check any
new photo slide variant for this before shipping it.

### Text-slide anatomy (non-photo slides)

Reuse 8-pillar's Midnight Sanctuary dual-canvas system wholesale for these —
don't invent a new text-slide language. Dark canvas: `#0D1417 → #0B0F11 → #060A0B`
gradient with jade radial glows. Parchment canvas: `#EFE6D3 → #DDD0B4` gradient.
Same rings, same accent bar, same progress bar and swipe arrow conventions. The
only difference from 8-pillar is the kicker/keyword accent stays jade throughout
(don't switch to a different accent color between photo and text slides — that's
what keeps the carousel feeling like one system).

### Universal carousel elements (every slide, photo or text)

- **Progress bar** — bottom of every slide, 3px track, jade fill, "N/total" label.
  Same spec as 8-pillar Pillar VII.
- **Swipe arrow** — right edge, every slide except the last.
- **Logo** — top-left topbar on every slide (photo, product, text alike).
  One logo mark per slide, always the topbar — never add a second logo
  placement (e.g. a bottom-right signature circle) alongside it.
- **Counter** — top-right, "01" format, Cinzel.
- **Last slide** — no swipe arrow, progress bar at 100%, CTA with the DM trigger
  word "SYSTEM" (same convention as 8-pillar/lux).

## Phase 1: Content intake

Same as 8-pillar: either the user hands you slide copy/topic outline (Path A) or
just a topic (Path B). Either way, once you know the story, decide the slide
role sequence from the table above BEFORE calling weave — weave needs to know
which slides are photo-anchored (shorter, punchier copy; the image is doing
work) versus text-only (can carry a slightly longer thought).

## Phase 2: Weave → Bella

Run the pipeline described above. Bring back to the user: the full slide-by-slide
copy, which slides are photo vs text, and bella's verdict. Get a green light
(or explicit "skip the gate, just build it") before Phase 3.

## Phase 3: Build the HTML

Two component types to assemble, per the anatomies above:
1. `photo_slide()` — full-bleed photo + duotone scrim + text block (see
   `scripts/build_kpop.py::photo_slide`)
2. `text_slide()` — 8-pillar-style dark/parchment canvas (see
   `scripts/build_kpop.py::text_slide`)

Use `scripts/build_kpop.py` as the starting point — it has both slide builders
already wired up, base64 image embedding, the IG frame wrapper, and the shared
CSS. Generate HTML with Python only (never shell heredocs for the HTML itself —
`$` and numbers get corrupted). Fill in your slide list and run it.

## Phase 4: Quality checklist

Same bar as 8-pillar's Phase 4, plus kpop-specific checks:
- [ ] Every photo slide uses a REAL photo (no illustrated fallback)
- [ ] Photo is grayscale + jade duotone, not left in raw color (unless the user
      explicitly asked for the brand-color or photocard variant)
- [ ] Photo/text slide ratio feels intentional, not random — hook, subject,
      product, and CTA are photo; argument/lesson slides are text
- [ ] Jade accent is consistent across every slide, photo or text
- [ ] Keyword highlights (1-3 per slide) present on both slide types
- [ ] No slide's source photo looks visibly soft/upscaled — recrop from a
      higher-res source if it does
- [ ] Progress bar, swipe arrow, counter, logo all present per Phase 3 spec
- [ ] Copy carries bella's sign-off (or the user explicitly waived the gate)

## Phase 5: Export

Identical mechanics to 8-pillar/lux: 420x525 HTML layout, Playwright
`device_scale_factor` ≈2.5714 to reach 1080x1350, screenshot each slide after
killing the track transition. Use `scripts/export_kpop.py` as-is — it's the
same export pattern as every other TRA carousel skill.

**Sandbox note:** if Playwright's Chromium fails to launch with a
`libXdamage.so.1` / shared-library error, the sandbox is missing system libs
and can't `apt-get install` without root. Check for a pre-staged
`/tmp/debs/extracted/usr/lib/x86_64-linux-gnu` directory and export
`LD_LIBRARY_PATH` to point at it before rerunning — this has resolved the same
error in prior sessions without needing root.

## Phase 6: Delivery

Same as 8-pillar Phase 6 — present the HTML preview, get sign-off, export PNGs,
copy to the client's output folder with zero-padded names, present files
individually (never zip unless asked).

## Reference files

- `scripts/build_kpop.py` — photo_slide() + text_slide() builders, IG frame,
  shared CSS. Start here for any new kpop carousel.
- `scripts/export_kpop.py` — Playwright export script, identical pattern to
  8-pillar/lux.
- `references/palette-variants.md` — the photocard and brand-color palette
  alternates, for when a client's identity calls for something other than the
  default black-and-white + jade.

## Palette toggle (add color without hand-editing CSS)

All three builders (`photo_slide()`, `product_slide()`, `text_slide()`) accept
a `palette=` argument: `"jade"` (default), `"photocard"`, or `"brandcolor"`.
Passing `palette="photocard"` swaps accent color, photo filter, and scrim in
one call — no need to hand-assemble `photo_filter`/`overlay`/`accent_rgb`
strings per slide anymore. Use the same `palette=` value across every slide
builder call in a carousel so the whole deck stays one coherent system.

`brandcolor` ships with a placeholder coral (`#FF6A5C`, Peach & Lily's color)
— for a new client, still pass explicit `accent="#HEX"` and
`accent_rgb="R,G,B"` alongside `palette="brandcolor"` to override it with
their actual brand color; explicit args always win over the preset. Add a new
named entry to the `PALETTES` dict in `build_kpop.py` if a palette gets reused
across multiple carousels rather than overriding brandcolor each time.

## Photo sourcing: finding a product/lifestyle gallery, not just the hero shot

Most product pages only surface one full-res image via a naive
`https://...jpg` grep — the rest of the gallery is often referenced with
protocol-relative URLs (`//cdn.site.com/...jpg`) that a `https://`-anchored
pattern misses entirely. When a carousel needs more than one distinct photo
from the same product/subject page (e.g. one photo per slide instead of
reusing two shots eight times):

1. Fetch the page HTML.
2. Grep for the obvious pattern first: `https://[^"]*\.(jpg|png|webp)`.
3. If that only returns one image, grep again for the protocol-relative
   pattern scoped to the CDN's path, e.g.
   `//cdn.site.com/path/Image_0[2-9][^"?]*\.(jpg|png|webp)` — gallery images
   are frequently numbered (`Image_01`, `Image_02`, ...) even when only
   `Image_01` shows up in the naive grep.
4. Download every candidate, strip any `?width=` query params or request the
   largest available size, then actually view each one (don't assume from the
   filename) to sort them into usable categories: hero/product shot,
   lifestyle/application shot, before-after or proof shot, group/lineup shot.
5. Map one photo to one slide's specific message rather than reusing the same
   one or two images across the whole deck — a "the filter" slide about
   curation reads better with a full product-lineup photo than with the same
   founder headshot used on the hook slide. Save the unused candidates too;
   they're often useful for a future carousel on the same subject.
