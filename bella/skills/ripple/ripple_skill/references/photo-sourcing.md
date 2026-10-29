# Photo sourcing for Ripple

Ripple's whole premise is a real image bleeding under the type — the same
premise kpop runs on. This file mirrors kpop's sourcing method
(`/mnt/skills/user/kpop/SKILL.md`, "Photo sourcing" section) with the
adjustments Ripple needs: kpop wants a face; Ripple usually wants a scene,
mood, or texture, and reads better with a frame that looks caught rather
than posed.

Do this before writing any slide copy. A weak still cannot be rescued by
the type — budget the search before the words.

## 1. Search first

Use `web_search` / `image_search` for real photography or video-frame
stills relevant to the topic:

- Real subject (founder, client, named business) → search press coverage,
  their own site, LinkedIn, feature articles. Prefer environmental/editorial
  shots (natural lighting, real setting, subject not staring at camera)
  over flat corporate headshots — they upscale and duotone better.
- Conceptual/marketing topic with no natural subject → search stock video
  or photo sources for a scene that matches the emotional register of the
  slide, not just the literal keyword. "Missed calls" reads better as an
  empty phone on a dark counter than as a stock photo of someone frowning
  at a phone.
- Grab the highest-resolution version available — strip `?width=` query
  params, look for `_grande` / `2x` / `1600x` variants on CDN URLs rather
  than settling for a thumbnail.

## 2. Prefer frame-grab texture over posed photography

The reference this system is built from (see SKILL.md background) reads as
authentic specifically because its images have motion blur, awkward crops,
and slight compression softness — the tells of a video frame, not a
photograph. When a source offers both a still photo and a video of the
same scene, grab a frame from the video instead:

1. Download the clip.
2. Scrub to a frame with motion or an off-center subject in it.
3. Screenshot at full resolution, crop to roughly 4:5.
4. Avoid frames with a clear, forward-facing, in-focus face — Ripple's
   scrim and type need the upper third of the frame open, and an anonymous
   or turned-away subject doesn't compete with the copy.

This is optional polish, not a blocker — a strong still photo is fine when
no video source exists.

## 3. License check before download

| Source | License | Notes |
|---|---|---|
| Pexels (photo + video) | Free, no attribution required, commercial use OK | Don't imply endorsement by any depicted brand/person; don't resell the raw asset |
| Unsplash | Free, no attribution required, commercial use OK | Same brand/endorsement caveat |
| Canva (if user has a paid plan) | Covered under their subscription | Use `Canva:search-designs` / asset library via the MCP connector |
| Press photos / brand sites | Usually NOT cleared for reuse | Editorial use only, or ask the user before using in paid content |
| Screenshots from Instagram/TikTok of other creators | Do not use | Different license posture than a Poconos agency promoting a paid service — see house note below |

**House note:** don't pull directly from another creator's Instagram or
TikTok grid, even a public one, for a client-facing or promotional
carousel. A verified creator posting editorial content has different
exposure than an agency using the same image to sell a service. Pexels,
Unsplash, Canva's licensed library, or the client's own supplied photos
are the sanctioned sources.

## 4. Check resolution before committing

Ripple's canvas is 1080×1350 full-bleed — the image needs real pixels, not
just a passable thumbnail. Look for at least 1080px on the shorter side
before committing a still to a slide. Download and actually view the
candidate (don't assume from the filename or search thumbnail) before
wiring it into the HTML.

## 5. Map one image to one slide's specific beat

Don't reuse the same 1-2 stills across an entire deck. If the deck has 8-9
slides, source enough distinct images that each slide's mood matches its
copy — the CPA slide wants something colder/starker than the hook slide.
Save unused candidates; they're often useful for the next carousel on the
same topic.

## 6. Contrast pass (mandatory, not optional)

Before embedding any sourced photo, darken it slightly to guarantee text
legibility under the scrim — this is standing house policy after the
SEO/AEO/GEO carousel review:

```python
from PIL import Image, ImageEnhance
im = Image.open(src_path)
im = ImageEnhance.Brightness(im).enhance(0.72)
im = ImageEnhance.Contrast(im).enhance(1.04)
im.save(processed_path)
```

Do this for every slide's photo, every deck, no exceptions — combined with
the strengthened default scrim already baked into `build_ripple.py`'s CSS.

## 7. Embedding into the HTML

Always embed as base64 via `build_ripple.b64_image(path)` — never leave a
`file://` or local path reference in the HTML, it won't survive the
Playwright export step. Download the chosen image to a local scratch path
first (`web_fetch` or `bash_tool curl`), darken it per step 6, then embed:

```python
from build_ripple import b64_image
photo = b64_image("/home/claude/sourcing/slide3_processed.jpg")
hook_slide(..., photo_b64=photo, ...)
```

If sourcing hasn't finished and the user wants to see the copy/layout
first, it's fine to preview with the gradient-bed fallback
(`GRADIENT_BEDS` in `build_ripple.py`) — just say plainly that the beds
are placeholders and the deck isn't final until real stills are in.
