"""
Ripple — carousel HTML builder.

Full-bleed editorial system: real photo (or grabbed video frame) fills the
canvas, type sits directly on it under a vertical scrim, no cards/panels/icons.
Two type voices (Instrument Serif for ideas, Archivo Black uppercase for
verdicts), arrow/check glyph lists, hand-drawn marker underline, page-counter
pill, ripple logo mark top-left.

Formerly shipped as "ark" / Cipher — renamed to Ripple to match TRA's
confirmed brand mark (black circle, concentric jade rings, jade "R").
Design system mechanics are unchanged; the contrast fix that used to be a
manual monkey-patch (stronger scrim) is now the built-in default, and the
default logo points at the confirmed ripple mark instead of a placeholder.

Usage pattern (see SKILL.md Phase 3):
    from build_ripple import *
    slides = [
        hook_slide(...),
        list_slide(...),
        ...
    ]
    html = assemble(slides)
    Path("deck.html").write_text(html)

Every *_slide() function returns a single <div class="slide" id="sN"> block.
assemble() wraps them in the shared <head> (fonts + CSS) once.
"""

import base64
import mimetypes
from pathlib import Path

JADE = "#00E08F"

# Default location for TRA's confirmed ripple logo (black circle, concentric
# jade rings, jade "R"). Pass a different path to b64_image() if the user
# supplies an updated mark.
DEFAULT_LOGO_PATH = "/mnt/skills/user/ripple/assets/ripple-logo.png"

# ---------------------------------------------------------------- assets ---

def b64_image(path: str) -> str:
    """Embed a local image file as a base64 data URI. Always use this for
    photos and the logo — never reference a file:// path in the HTML, it
    won't survive the Playwright screenshot step reliably."""
    p = Path(path)
    mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
    data = base64.b64encode(p.read_bytes()).decode()
    return f"data:{mime};base64,{data}"


def default_logo_b64() -> str | None:
    """Convenience loader for the confirmed TRA ripple logo. Returns None
    (falling back to the placeholder ring mark) if the asset isn't present
    at DEFAULT_LOGO_PATH — swap in the real file path if it lives elsewhere
    in a given session."""
    p = Path(DEFAULT_LOGO_PATH)
    return b64_image(str(p)) if p.exists() else None


def logo_mark(logo_b64: str | None, wordmark: str = "Resonance") -> str:
    """Top-left brand mark. Pass the real TRA ripple logo's base64 data URI
    — call default_logo_b64() or b64_image() on the confirmed mark. Falls
    back to a plain jade ring placeholder only if no logo is available;
    flag plainly to the user when that fallback is in use."""
    if logo_b64:
        img = f'<img src="{logo_b64}" style="width:40px;height:40px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 1.5px rgba(0,224,143,.55)"/>'
    else:
        img = ('<svg viewBox="0 0 40 40" fill="none">'
               '<circle cx="20" cy="20" r="18" stroke="rgba(255,255,255,.55)" stroke-width="1.6"/>'
               '<path d="M20 8a12 12 0 1 0 8.5 20.5M20 32a12 12 0 1 0-8.5-20.5" '
               'stroke="#00E08F" stroke-width="2.2" stroke-linecap="round"/></svg>')
    return f'<div class="mark"><span class="markimg">{img}</span><span>{wordmark}</span></div>'


# ------------------------------------------------------------- fallback ---
# Radial-gradient "beds" used only when no real photo is supplied for a
# slide. These exist so a deck is previewable before sourcing finishes —
# NEVER ship a final carousel with a gradient bed standing in for a real
# still. See references/photo-sourcing.md.
GRADIENT_BEDS = {
    "a": "radial-gradient(125% 95% at 22% 18%,#4A4034 0%,#221D18 55%,#0B0A09 100%)",
    "b": "radial-gradient(105% 82% at 78% 26%,#273834 0%,#131E1C 60%,#060A09 100%)",
    "c": "radial-gradient(115% 88% at 34% 72%,#4C4658 0%,#221D2A 58%,#09080C 100%)",
    "d": "radial-gradient(120% 92% at 62% 38%,#3A464A 0%,#182022 60%,#070A0B 100%)",
    "e": "radial-gradient(112% 84% at 26% 82%,#564636 0%,#281F17 58%,#0B0907 100%)",
    "f": "radial-gradient(130% 100% at 50% 8%,#2E2A35 0%,#171520 58%,#07060A 100%)",
}


def _bed(photo_b64: str | None, variant: str) -> str:
    if photo_b64:
        return f'<div class="bed" style="background-image:url({photo_b64})"></div>'
    grad = GRADIENT_BEDS.get(variant, GRADIENT_BEDS["a"])
    return f'<div class="bed" style="background:{grad}"></div>'


def _chrome(idx: int, total: int, logo_b64, wordmark, show_mark=True) -> str:
    mark = logo_mark(logo_b64, wordmark) if show_mark else ""
    return f'{mark}<div class="counter">{idx}/{total}</div>'


# ---------------------------------------------------------- slide types ---

def hook_slide(idx, total, kicker, serif_html, body_html="", photo_b64=None,
               variant="a", logo_b64=None, wordmark="Resonance", marker_word=None):
    """Slide 1 archetype — serif idea, optional marker underline on the
    payoff phrase, one supporting body line."""
    marker = f'<span class="mkr">{marker_word}</span>' if marker_word else ""
    return f'''<div class="slide" id="s{idx}">
  {_bed(photo_b64, variant)}<div class="scrim"></div><div class="grain"></div>
  <div class="stage">
    {_chrome(idx, total, logo_b64, wordmark)}
    <div class="push"></div>
    <div class="kicker" style="margin-bottom:30px">{kicker}</div>
    <div class="serif-hero">{serif_html}{marker}</div>
    {f'<div class="body" style="margin-top:56px">{body_html}</div>' if body_html else ""}
  </div>
</div>'''


def list_slide(idx, total, kicker, items, verdict_html="", glyph="arrow",
               photo_b64=None, variant="e", logo_b64=None, wordmark="Resonance"):
    """Arrow (→) or check (✓) glyph list, top-loaded kicker, optional
    slab verdict at the bottom. glyph='arrow' or 'check'."""
    is_check = glyph == "check"
    li_class = "tick" if is_check else ""
    mark_char = "&check;" if is_check else "&rarr;"
    lis = "".join(
        f'<li class="{li_class}"><span class="glyph">{mark_char}</span><span>{it}</span></li>'
        for it in items
    )
    verdict = f'<div class="slab-mid">{verdict_html}</div>' if verdict_html else ""
    return f'''<div class="slide" id="s{idx}">
  {_bed(photo_b64, variant)}<div class="scrim"></div><div class="grain"></div>
  <div class="stage">
    {_chrome(idx, total, logo_b64, wordmark)}
    <div class="push"></div>
    <div class="kicker" style="margin-bottom:44px">{kicker}</div>
    <ul>{lis}</ul>
    <div class="push"></div>
    {verdict}
  </div>
</div>'''


def stack_slide(idx, total, kicker, lines, photo_b64=None, variant="c",
                 logo_b64=None, wordmark="Resonance"):
    """Uppercase manifesto stack — no bullets, no punctuation. `lines` is
    a list of short phrases joined with <br>."""
    stack = "<br>".join(lines)
    return f'''<div class="slide" id="s{idx}">
  {_bed(photo_b64, variant)}<div class="scrim"></div><div class="grain"></div>
  <div class="stage">
    {_chrome(idx, total, logo_b64, wordmark)}
    <div class="push"></div>
    <div class="kicker" style="margin-bottom:44px">{kicker}</div>
    <div class="slab-list">{stack}</div>
    <div class="push"></div>
  </div>
</div>'''


def metric_slide(idx, total, tag, headline, body_html, stat_html="",
                  photo_b64=None, variant="d", logo_b64=None, wordmark="Resonance"):
    """One-number-per-slide archetype — used for stats/benchmark decks
    (e.g. the Meta ads metrics carousel). tag = 'Metric 01' style label."""
    stat = f'<div class="push"></div><div class="stat">{stat_html}</div>' if stat_html else '<div class="push"></div>'
    return f'''<div class="slide" id="s{idx}">
  {_bed(photo_b64, variant)}<div class="scrim"></div><div class="grain"></div>
  <div class="stage">
    {_chrome(idx, total, logo_b64, wordmark)}
    <div class="push"></div>
    <div class="metric-tag">{tag}</div>
    <div class="slab-hero" style="margin-bottom:44px">{headline}</div>
    <div class="body">{body_html}</div>
    {stat}
  </div>
</div>'''


def step_slide(idx, total, heading, steps, tail_html="", photo_b64=None,
               variant="f", logo_b64=None, wordmark="Resonance"):
    """Hairline-divided numbered stack. `steps` is a list of (title, body) tuples."""
    step_html = "".join(
        f'<div class="step"><h3>{t}</h3><p>{b}</p></div>' for t, b in steps
    )
    tail = f'<div class="body" style="margin-top:44px">{tail_html}</div>' if tail_html else ""
    return f'''<div class="slide" id="s{idx}">
  {_bed(photo_b64, variant)}<div class="scrim"></div><div class="grain"></div>
  <div class="stage">
    {_chrome(idx, total, logo_b64, wordmark)}
    <div class="push"></div>
    <div class="slab-mid" style="margin:0 0 44px">{heading}</div>
    {step_html}
    {tail}
  </div>
</div>'''


def close_slide(idx, total, lead_html, slab_html, cta_word, photo_b64=None,
                 variant="c", logo_b64=None, wordmark="Resonance"):
    """Final slide — declarative close + single DM keyword CTA + mark returns
    inline at the bottom (in addition to the topbar)."""
    return f'''<div class="slide" id="s{idx}">
  {_bed(photo_b64, variant)}<div class="scrim"></div><div class="grain"></div>
  <div class="stage">
    {_chrome(idx, total, logo_b64, wordmark, show_mark=False)}
    <div class="push"></div>
    <div class="body" style="margin-bottom:48px">{lead_html}</div>
    <div class="slab-hero">{slab_html}</div>
    <div class="cta"><span class="dot"></span><span>DM &ldquo;{cta_word}&rdquo;</span></div>
    <div class="push"></div>
    <div class="mark inline" style="margin-top:60px">
      {'<img src="'+logo_b64+'" style="width:46px;height:46px;border-radius:50%;object-fit:cover"/>' if logo_b64 else '<svg viewBox="0 0 40 40" fill="none"><circle cx="20" cy="20" r="18" stroke="rgba(255,255,255,.55)" stroke-width="1.6"/><path d="M20 8a12 12 0 1 0 8.5 20.5M20 32a12 12 0 1 0-8.5-20.5" stroke="#00E08F" stroke-width="2.2" stroke-linecap="round"/></svg>'}
      <span>The Resonance Agency</span>
    </div>
  </div>
</div>'''


# ------------------------------------------------------------- assembly ---
# Type system is TRA's house standard (shared with 8-pillar, kpop, lux,
# tengen, elegant): Archivo Black for slab/verdict text, Instrument Serif
# (upright + italic) for idea/kicker text, Poppins for body copy. The scrim
# below is the STRENGTHENED contrast fix confirmed after the SEO/AEO/GEO
# carousel review — this is now the default, not a manual patch.

CSS = """
:root{--jade:#00E08F;--slab:"Archivo Black",sans-serif;--serif:"Instrument Serif",serif;--body:"Poppins",sans-serif;}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#111;font-family:var(--body)}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;background:#050706;
  display:flex;flex-direction:column;padding:96px 84px;margin:0 0 20px 0}
.bed{position:absolute;inset:0;z-index:0;background-size:cover;background-position:center}
.scrim{position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,
  rgba(0,0,0,.70) 0%,rgba(0,0,0,.46) 32%,rgba(0,0,0,.50) 62%,rgba(0,0,0,.82) 100%)}
.grain{position:absolute;inset:0;z-index:2;opacity:.16;mix-blend-mode:overlay;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/></filter><rect width='180' height='180' filter='url(%23n)'/></svg>")}
.stage{position:relative;z-index:3;display:flex;flex-direction:column;height:100%;width:100%}
.push{margin-top:auto}
.counter{position:absolute;top:0;right:0;z-index:4;font:700 30px/1 var(--slab);letter-spacing:.06em;
  color:#fff;background:rgba(0,0,0,.42);padding:16px 26px;border-radius:100px}
.mark{position:absolute;top:0;left:0;z-index:4;display:flex;align-items:center;gap:14px}
.mark.inline{position:static}
.mark svg,.mark img,.markimg svg,.markimg img{width:46px;height:46px}
.mark span:last-child{font:700 20px/1.15 var(--slab);letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.85)}
.serif-hero{font-family:var(--serif);font-size:112px;line-height:.95;color:#fff;letter-spacing:-.015em}
.serif-mid{font-family:var(--serif);font-size:86px;line-height:1.0;color:#fff;letter-spacing:-.01em}
.slab-hero{font:800 80px/1.03 var(--slab);text-transform:uppercase;letter-spacing:.005em;color:#fff}
.slab-mid{font:700 60px/1.1 var(--slab);text-transform:uppercase;letter-spacing:.01em;color:#fff}
.slab-list{font:700 62px/1.42 var(--slab);text-transform:uppercase;letter-spacing:.015em;color:#fff}
.kicker{font:italic 500 30px/1.5 var(--serif);color:rgba(255,255,255,.88)}
.body{font:400 38px/1.48 var(--body);color:rgba(255,255,255,.94)}
.body b{font-weight:600;color:#fff}
.stat{font:600 27px/1.45 var(--body);color:rgba(255,255,255,.66)}
.metric-tag{font:700 26px/1 var(--slab);letter-spacing:.22em;text-transform:uppercase;color:var(--jade);margin-bottom:30px}
.stage .serif-hero,.stage .serif-mid,.stage .slab-hero,.stage .slab-mid,.stage .slab-list,
.stage .kicker,.stage .body,.stage .stat,.stage li,.stage h3,.stage p{
  text-shadow:0 2px 22px rgba(0,0,0,.55),0 1px 3px rgba(0,0,0,.45)}
ul{list-style:none}
li{display:flex;gap:34px;align-items:flex-start;margin-bottom:30px;font:400 38px/1.35 var(--body);color:#fff}
li .glyph{flex:0 0 54px;font-weight:600;opacity:.9}
li.tick .glyph{color:var(--jade)}
li.tick{font:700 46px/1.3 var(--slab);text-transform:uppercase;letter-spacing:.015em}
.step{padding:28px 0;border-top:1px solid rgba(255,255,255,.28)}
.step:last-of-type{border-bottom:1px solid rgba(255,255,255,.28)}
.step h3{font:600 38px/1.2 var(--body);color:#fff;margin-bottom:10px}
.step p{font:400 32px/1.4 var(--body);color:rgba(255,255,255,.86)}
.mkr{position:relative;white-space:nowrap}
.mkr::after{content:"";position:absolute;left:-2px;right:-2px;bottom:-10px;height:12px;background:var(--jade);
  -webkit-mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 12' preserveAspectRatio='none'><path d='M2 8 C 40 3, 70 10, 108 5 S 170 9, 198 4' stroke='black' stroke-width='4.5' fill='none' stroke-linecap='round'/></svg>") no-repeat center/100% 100%;
  mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 12' preserveAspectRatio='none'><path d='M2 8 C 40 3, 70 10, 108 5 S 170 9, 198 4' stroke='black' stroke-width='4.5' fill='none' stroke-linecap='round'/></svg>") no-repeat center/100% 100%}
.mkr.white::after{background:#fff}
.cta{display:inline-flex;align-items:center;gap:20px;margin-top:44px}
.cta .dot{width:18px;height:18px;border-radius:50%;background:var(--jade)}
.cta span{font:700 34px/1 var(--slab);letter-spacing:.14em;text-transform:uppercase;color:#fff}
"""

HEAD = '''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Instrument+Serif:ital@0;1&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>''' + CSS + '''</style></head><body>'''

TAIL = '</body></html>'


def assemble(slides: list[str]) -> str:
    return HEAD + "\n".join(slides) + TAIL
