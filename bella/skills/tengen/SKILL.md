---
name: tengen
description: >
  Build Instagram carousels in the Tengen (天元) design system for The Resonance Agency.
  Tengen is TRA's heritage-futurist aesthetic: dark jade (#00E08F) on deep black,
  parchment alternating slides, Japanese kanji sidebars, Cinzel headlines, mystical rings,
  bamboo accents, and firefly dots. Outputs 8 PNG slides at 1080×1350px + HTML preview.

  MANDATORY TRIGGERS: "tengen", "build a carousel", "make a carousel", "create slides",
  "new carousel", "tengen carousel", "make slides". If the user provides topic + angle
  and expects Instagram carousel output, this skill applies by default unless they
  specify a different design system. Always use when producing TRA carousels.
---

# Tengen — 天元 Carousel System

**天元** = "Heaven's Origin." In Go, Tengen is the center point of the board — the most
strategically powerful position. This design lives at the intersection of ancient Japanese
aesthetics and modern brand authority.

---

## Quick Workflow

1. Clarify topic + angle with the user (if not provided)
2. Write 8 slides of content (see Slide Types below)
3. Run `scripts/build_carousel.py` with your slides data
4. Output: 8 PNGs at 1080×1350 + `carousel_preview.html`
5. Save to the user's TRA Content folder

---

## Design Tokens

### Colors
| Token | Hex | Use |
|-------|-----|-----|
| Jade | `#00E08F` | H2 headlines, accents, kanji glow, progress bar |
| Jade dim | `rgba(0,224,143,0.35–0.55)` | Borders, kanji text, subtle elements |
| Dark BG | `#030607 → #040D09 → #07140C` | Dark slide gradient |
| Parchment | `#EFE6D3 → #DDD0B4` | Light slide background |
| White | `#FFFFFF` | Dark slide H1, body text |
| Dark ink | `#171109` | Parchment slide H1 |
| Jade-parch | `#0E7C5A` | Parchment slide H2, accents |

### Typography (Google Fonts — always load all three)
- **Cinzel** 400/600/700 → all headlines, tags, labels, badges
- **Cormorant Garamond** 300–600 → body text, captions
- **Yuji Syuku** → kanji characters, Japanese subtitle text

### Slide Dimensions
- Canvas (internal): **420 × 525px**
- Export (final): **1080 × 1350px** (via 247 DPI + PIL resize)

---

## Slide Canvas Pattern

```
Slide:  01   02   03   04   05   06   07   08
Canvas: DARK PARCH DARK PARCH DARK PARCH DARK DARK
```

- Slide 01 **always** Dark — hook/provocation
- Slide 08 **always** Dark — CTA
- Middle slides alternate Parch/Dark (02 parch, 03 dark, 04 parch, 05 dark, 06 parch, 07 dark)

---

## Slide Types

| Mode | Canvas | Layout | Elements |
|------|--------|--------|----------|
| `hook` | dark | full-width centered | JP subtitle, big H1/H2, divider + eyebrow |
| `std` | any | side content | tag, H1, H2, body text, optional quote bar |
| `steps` | any | side content | tag, H1, H2, body text, bullet step list |
| `stats` | dark | side content | tag, H1, H2, JP credit, 2×2 stat circles |
| `cta` | dark | full-width centered | H1, H2, JP subtitle, body, pill button, quote bar |

**Standard 8-slide arc:**
```
01 hook → 02 problem/std → 03 reality/std → 04 system/steps →
05 data/stats → 06 edge/std → 07 proof/std → 08 cta
```

---

## Kanji Selection Guide

Each slide gets one kanji character + short English label. Choose based on emotional resonance:

| Concept | Kanji | Romaji | Use when |
|---------|-------|--------|----------|
| Ownership | 所有 | Shoyū | Audience/asset ownership hooks |
| Revenue | 収益 | Shūeki | ROI / money hooks |
| Collapse | 崩壊 | Hōkai | Platform failure, danger scenarios |
| Banned | 禁止 | Kinshi | Account bans, restrictions |
| Danger | 危険 | Kiken | Risk, threat framing |
| Facts | 事実 | Jijitsu | Data, truth reveals |
| Freedom | 自由 | Jiyū | Independence, escape from constraints |
| Power | 力 | Chikara | Strength, results |
| The Way | 道 | Dō | Systems, method, path |
| Change | 変 | Hen | Transformation, results |
| Victory | 勝 | Shō | CTA, success, win |
| Numbers | 数 | Kazu | Stats, metrics |
| Edge | 先 | Saki | Competitive advantage |
| Problem | 問題 | Mondai | The conflict/problem frame |
| Proof | 証明 | Shōmei | Case studies, results |
| Ancient | 古 | Ko | Heritage, legacy |
| Future | 未来 | Mirai | Innovation, forward |

**Kanji placement:** alternates Left/Right across slides (L on odd slides, R on even — or choose for visual balance).

---

## Slide Data Format

Each slide is a Python dict. Pass a list of 8 to the build script:

```python
{
    "num": "01",           # Zero-padded slide number
    "kanji": "所有",        # Kanji character(s)
    "klabel": "OWNERSHIP", # English label for kanji sidebar
    "kside": "L",          # "L" or "R"
    "tag": "THE PROBLEM",  # Small all-caps label (omit for hook/cta)
    "h1": "HEADLINE ONE",  # Primary headline (Cinzel 700)
    "h2": "HEADLINE TWO",  # Secondary headline / jade accent
    "jp": "Japanese text", # Optional JP subtitle (Yuji Syuku)
    "body": "Body copy.",   # Body paragraph (omit for hook)
    "quote": "Quote text.", # Optional bottom quote bar
    "steps": ["Step 1", "Step 2", "Step 3"],  # For mode=steps only
    "stats": [("$36", "per $1 email ROI"), ("98%", "SMS open rate")],  # For mode=stats only
    "mode": "hook",        # hook | std | steps | stats | cta
    "canvas": "dark",      # dark | parch
}
```

**Required fields for every slide:** `num`, `kanji`, `klabel`, `kside`, `h1`, `h2`, `mode`, `canvas`

---

## Running the Build Script

```bash
# From anywhere with Python 3 + dependencies installed
python <skill-path>/scripts/build_carousel.py \
  --slides my_slides.py \
  --output ./my_carousel/ \
  --name "carousel_v1"
```

Or import directly in Python:

```python
from build_carousel import build_tengen_carousel

slides_data = [ ... ]  # your list of 8 slide dicts
build_tengen_carousel(
    slides_data,
    output_dir="./output",
    name="carousel_v1"
)
```

**Dependencies:**
```
pip install weasyprint pillow --break-system-packages
# Also needs poppler: pdftoppm must be available in PATH
```

---

## Output

The script saves to the specified output directory:
- `slide_01.png` through `slide_08.png` — 1080×1350px, Instagram-ready
- `carousel_preview.html` — interactive swipeable IG-frame preview

---

## Caption Template

```
[H1 from slide 1 in lowercase]. [H2 from slide 1].

[2-sentence expansion of the core argument.]

[Specific example or stat from slide 5/7.]

Save this. 🌑

#[topic] #emailmarketing #smallbusiness #businesstips #resonanceagency
```

---

## Save Location

After generating, copy to:
`<your TRA content directory>/TRA Content (Cowork)/`

Create a subfolder per version: `[Topic] Carousel v1 — [Angle]`

