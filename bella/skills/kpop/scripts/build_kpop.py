"""
kpop carousel builder — photo_slide() + text_slide() component library.

Usage pattern (see SKILL.md Phase 3):

    from build_kpop import b64, photo_slide, text_slide, assemble_carousel

    LOGO = b64("/path/to/tra-logo.jpg")
    YOON = b64("/path/to/subject-photo.jpg")

    slides = []
    slides.append(photo_slide(YOON, "K-BEAUTY CASE STUDY",
        "One serum built an entire <span class='kw'>category</span>.",
        "Everything else exists to point you back to it.",
        idx=0, total=8, logo_b64=LOGO))
    slides.append(text_slide("THE PROBLEM",
        "Two hundred Korean serums. No way to know which one works.",
        "American shoppers couldn't tell a good formula from a good photo.",
        variant="parch", idx=1, total=8, logo_b64=LOGO))
    ...
    html = assemble_carousel(slides, LOGO, "resonanceagency", "Brand Case Study", "Caption text here")
    Path("carousel.html").write_text(html, encoding="utf-8")

Then export with export_kpop.py.
"""
import base64
from pathlib import Path

# ---------- default kpop palette (black & white editorial + jade) ----------
ACCENT = "#00E08F"
ACCENT_RGB = "0,224,143"
PHOTO_FILTER = "grayscale(1) contrast(1.05)"
PHOTO_OVERLAY = f'''
  linear-gradient(180deg, rgba(6,10,11,0.15) 0%, rgba(6,10,11,0.10) 32%,
    rgba(6,10,11,0.55) 62%, rgba(6,10,11,0.94) 88%, rgba(6,10,11,0.99) 100%),
  linear-gradient(200deg, rgba({ACCENT_RGB},0.16) 0%, transparent 45%)
'''

PALETTES = {
    # default: black-and-white editorial + jade (TRA house style)
    "jade": {
        "accent": "#00E08F",
        "accent_rgb": "0,224,143",
        "photo_filter": "grayscale(1) contrast(1.05)",
        "scrim_accent_line": "linear-gradient(200deg, rgba(0,224,143,0.16) 0%, transparent 45%)",
        "base_scrim": "linear-gradient(180deg, rgba(6,10,11,0.15) 0%, rgba(6,10,11,0.10) 32%, rgba(6,10,11,0.55) 62%, rgba(6,10,11,0.94) 88%, rgba(6,10,11,0.99) 100%)",
    },
    # photocard: saturated K-pop idol / album-cover energy, hot pink accent
    "photocard": {
        "accent": "#FF2D95",
        "accent_rgb": "255,45,149",
        "photo_filter": "saturate(1.25) contrast(1.08) brightness(1.03)",
        "scrim_accent_line": "linear-gradient(200deg, rgba(255,45,149,0.30) 0%, transparent 45%), linear-gradient(20deg, rgba(120,60,255,0.18) 0%, transparent 40%)",
        "base_scrim": "linear-gradient(180deg, rgba(15,4,20,0.05) 0%, rgba(15,4,20,0.05) 30%, rgba(30,4,30,0.55) 60%, rgba(15,2,18,0.92) 86%, rgba(10,0,14,0.97) 100%)",
    },
    # brandcolor: keep photo in color, accent pulled from the client's own brand
    # color. Pass accent="#HEX" and accent_rgb="R,G,B" alongside palette="brandcolor"
    # to override the placeholder values below.
    "brandcolor": {
        "accent": "#FF6A5C",
        "accent_rgb": "255,106,92",
        "photo_filter": "saturate(0.92) contrast(1.03)",
        "scrim_accent_line": "linear-gradient(200deg, rgba(255,106,92,0.20) 0%, transparent 45%)",
        "base_scrim": "linear-gradient(180deg, rgba(10,6,6,0.10) 0%, rgba(10,6,6,0.08) 30%, rgba(20,6,6,0.55) 60%, rgba(12,4,4,0.93) 86%, rgba(8,2,2,0.98) 100%)",
    },
}


def _resolve_palette(palette, accent, accent_rgb, photo_filter, overlay):
    """Look up a named palette preset and let any explicit accent/accent_rgb/
    photo_filter/overlay args override individual fields on top of it. Lets a
    future carousel add color with one `palette="photocard"` argument instead
    of hand-assembling filter/scrim strings per client."""
    preset = PALETTES.get(palette, PALETTES["jade"])
    resolved_accent = accent if accent != ACCENT else preset["accent"]
    resolved_accent_rgb = accent_rgb if accent_rgb != ACCENT_RGB else preset["accent_rgb"]
    resolved_filter = photo_filter if photo_filter != PHOTO_FILTER else preset["photo_filter"]
    resolved_overlay = overlay or f'{preset["base_scrim"]},\n  {preset["scrim_accent_line"]}'
    return resolved_accent, resolved_accent_rgb, resolved_filter, resolved_overlay


def b64(path, mime="image/jpeg"):
    data = Path(path).read_bytes()
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"


def _ring(accent_rgb):
    return f'''
    <div class="ring ra" style="border-color:rgba({accent_rgb},0.14)"></div>
    <div class="ring rb" style="border-color:rgba({accent_rgb},0.09)"></div>
    <div class="ring rc" style="border-color:rgba({accent_rgb},0.10)"></div>'''


def _progress(idx, total, parch=False):
    pct = round(((idx + 1) / total) * 100)
    cls = "parch" if parch else "dark"
    return f'''<div class="progress {cls}">
      <div class="ptrack"><div class="pfill" style="width:{pct}%"></div></div>
      <span class="plabel">{idx+1}/{total}</span>
    </div>'''


def _arrow(parch=False):
    cls = "parch" if parch else "dark"
    return f'''<div class="swipe-arrow {cls}">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
        <path d="M9 6l6 6-6 6" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </div>'''


def photo_slide(photo_b64, kicker, headline_html, subhead_html, idx, total, logo_b64,
                 accent=ACCENT, accent_rgb=ACCENT_RGB, photo_filter=PHOTO_FILTER,
                 overlay=None, last=False, headline_size="40px", byline="THE RESONANCE AGENCY",
                 palette="jade"):
    """A full-bleed photo slide: hook / subject / product / CTA roles. Carries
    the full 'cover' chrome (topbar logo+wordmark, rule+byline) so every photo
    slide in the carousel reads like the approved cover treatment, not just
    slide one.

    Pass palette="photocard" or palette="brandcolor" to reskin the whole slide
    (accent color, photo filter, scrim) in one argument — see PALETTES above.
    Any of accent/accent_rgb/photo_filter/overlay passed explicitly still wins
    over the palette preset, so a client brand color can override brandcolor's
    placeholder without defining a whole new named palette."""
    accent, accent_rgb, photo_filter, overlay = _resolve_palette(
        palette, accent, accent_rgb, photo_filter, overlay)
    return f'''
    <div class="slide photo">
      <div class="photo-bg" style="background-image:url('{photo_b64}'); filter:{photo_filter};"></div>
      <div class="duotone" style="background:{overlay}"></div>
      {_ring(accent_rgb)}
      <div class="topbar">
        <div class="topbar-brand"><img src="{logo_b64}"/><span>Resonance Agency</span></div>
      </div>
      <div class="counter">{idx+1:02d}</div>
      <div class="photo-textblock">
        <span class="kicker" style="color:{accent}">{kicker}</span>
        <h2 class="p-headline" style="font-size:{headline_size}; text-shadow:0 0 40px rgba({accent_rgb},0.3)">{headline_html}</h2>
        <p class="p-subhead">{subhead_html}</p>
        <div class="byline-rule"></div>
        <span class="byline">{byline}</span>
      </div>
      {_progress(idx, total, parch=False)}
      {"" if last else _arrow(False)}
    </div>'''


def product_slide(photo_b64, kicker, headline_html, body_html, idx, total, logo_b64,
                   accent=ACCENT, variant="dark", last=False, palette="jade"):
    """Product-hero card slide: dark/parch canvas (like text_slide) with an
    inset product photo card at top, instead of full-bleed. Use for studio
    product shots (light background, centered bottle) where full-bleed would
    collide with the text block. Full-bleed stays reserved for portraits and
    environmental photos that have room to breathe at the bottom.

    Pass palette="photocard" or palette="brandcolor" to swap the dark-variant
    accent color in one argument, matching whatever palette photo_slide() is
    using elsewhere in the same carousel. Parch variant keeps its own
    brown/jade convention regardless of palette (unchanged from before)."""
    parch = (variant == "parch")
    if accent == ACCENT and not parch:
        accent = PALETTES.get(palette, PALETTES["jade"])["accent"]
    logo_html = (f'<div class="logo-pill"><img src="{logo_b64}"/></div>' if parch
                 else f'<img src="{logo_b64}" class="logo-solo"/>')
    hclass = "t-headline parch" if parch else "t-headline dark"
    accent_rgb = "14,124,90" if parch else PALETTES.get(palette, PALETTES["jade"])["accent_rgb"]
    topbar_cls = "topbar-parch" if parch else ""
    return f"""
    <div class="slide text {variant}">
      {_ring(accent_rgb)}
      <div class="accentbar" style="background:linear-gradient(180deg, {accent}, transparent)"></div>
      <div class="topbar {topbar_cls}">
        <div class="topbar-brand"><img src="{logo_b64}"/><span>Resonance Agency</span></div>
      </div>
      <div class="counter">{idx+1:02d}</div>
      <div class="text-content product-content">
        <span class="kicker" style="color:{'#8A5E10' if parch else accent}">{kicker}</span>
        <div class="product-card"><img src="{photo_b64}"/></div>
        <h2 class="{hclass} small">{headline_html}</h2>
        <p class="t-body {'parch' if parch else ''} small">{body_html}</p>
      </div>
      {_progress(idx, total, parch)}
      {"" if last else _arrow(parch)}
    </div>"""


def text_slide(kicker, headline_html, body_html, variant, idx, total, logo_b64,
                accent=ACCENT, last=False, palette="jade"):
    """A text-only slide reusing 8-pillar's dual-canvas system (dark/parch).

    Pass palette="photocard" or palette="brandcolor" to swap the dark-variant
    accent color in one argument, matching photo_slide()/product_slide() in
    the same carousel. Parch keeps its brown/jade convention regardless."""
    parch = (variant == "parch")
    if accent == ACCENT and not parch:
        accent = PALETTES.get(palette, PALETTES["jade"])["accent"]
    logo_html = (f'<div class="logo-pill"><img src="{logo_b64}"/></div>' if parch
                 else f'<img src="{logo_b64}" class="logo-solo"/>')
    hclass = "t-headline parch" if parch else "t-headline dark"
    topbar_cls = "topbar-parch" if parch else ""
    accent_rgb = "14,124,90" if parch else PALETTES.get(palette, PALETTES["jade"])["accent_rgb"]
    return f'''
    <div class="slide text {variant}">
      {_ring(accent_rgb)}
      <div class="accentbar" style="background:linear-gradient(180deg, {accent}, transparent)"></div>
      <div class="topbar {topbar_cls}">
        <div class="topbar-brand"><img src="{logo_b64}"/><span>Resonance Agency</span></div>
      </div>
      <div class="counter">{idx+1:02d}</div>
      <div class="text-content">
        <span class="kicker" style="color:{'#8A5E10' if parch else accent}">{kicker}</span>
        <h2 class="{hclass}">{headline_html}</h2>
        <p class="t-body {'parch' if parch else ''}">{body_html}</p>
      </div>
      {_progress(idx, total, parch)}
      {"" if last else _arrow(parch)}
    </div>'''


SHARED_CSS = '''
  * { box-sizing:border-box; margin:0; padding:0; }
  body { background:#1a1a1a; display:flex; align-items:center; justify-content:center; min-height:100vh; font-family:'Cormorant Garamond', serif; }
  .ig-frame { width:420px; background:#fff; border-radius:16px; overflow:hidden; box-shadow:0 20px 60px rgba(0,0,0,0.4); }
  .ig-header { display:flex; align-items:center; gap:10px; padding:12px 14px; border-bottom:1px solid #eee; }
  .ig-avatar { width:34px; height:34px; border-radius:50%; overflow:hidden; }
  .ig-avatar img { width:100%; height:100%; object-fit:cover; }
  .ig-handle { font-weight:600; font-size:14px; color:#111; }
  .ig-sub { font-size:11px; color:#888; }
  .carousel-viewport { width:420px; height:525px; overflow:hidden; position:relative; }
  .carousel-track { display:flex; flex-direction:row; height:525px; transition:transform .35s ease; }
  .slide { position:relative; width:420px; height:525px; overflow:hidden; flex-shrink:0; background-size:cover; background-position:30% 22%; }
  .photo-bg { position:absolute; inset:0; z-index:0; background-size:cover; background-position:30% 22%; }
  .slide.text.dark { background: radial-gradient(ellipse at 18% 14%, rgba(0,224,143,0.13) 0%, transparent 55%), radial-gradient(ellipse at 88% 86%, rgba(0,140,110,0.10) 0%, transparent 55%), linear-gradient(168deg, #0D1417 0%, #0B0F11 45%, #060A0B 100%); }
  .slide.text.parch { background: radial-gradient(ellipse at 50% 28%, rgba(255,252,244,0.85) 0%, transparent 62%), radial-gradient(ellipse at 85% 90%, rgba(190,168,128,0.30) 0%, transparent 55%), linear-gradient(165deg, #EFE6D3 0%, #E7DCC5 55%, #DDD0B4 100%); }
  .duotone { position:absolute; inset:0; z-index:1; }
  .ring { position:absolute; border-radius:50%; z-index:2; pointer-events:none; border:1px solid; }
  .ring.ra { width:220px; height:220px; top:-80px; right:-70px; }
  .ring.rb { width:140px; height:140px; top:-40px; right:-30px; }
  .ring.rc { width:170px; height:170px; bottom:-90px; left:-75px; }
  .accentbar { position:absolute; left:0; top:0; bottom:0; width:3px; z-index:3; }
  .counter { position:absolute; top:18px; right:20px; z-index:6; font-family:'Cinzel',serif; font-size:12px; letter-spacing:2px; color:rgba(255,255,255,0.75); }
  .slide.text.parch .counter { color:rgba(0,0,0,0.40); }
  .kicker { display:block; font-size:11px; font-weight:600; letter-spacing:2.5px; margin-bottom:14px; text-transform:uppercase; }
  .photo-textblock { position:absolute; left:28px; right:32px; bottom:70px; z-index:5; }
  .p-headline { font-family:'Cinzel',serif; font-weight:700; line-height:1.15; color:#fff; margin-bottom:12px; }
  .p-subhead { font-family:'Cormorant Garamond',serif; font-style:italic; font-size:15px; color:rgba(255,255,255,0.85); line-height:1.4; }
  .topbar { position:absolute; top:22px; left:20px; right:20px; z-index:6; display:flex; align-items:center; }
  .topbar-brand { display:flex; align-items:center; gap:8px; }
  .topbar-brand img { width:22px; height:22px; border-radius:50%; object-fit:cover; box-shadow:0 0 0 1.5px rgba(0,224,143,0.5); }
  .topbar-brand span { font-family:'Cinzel',serif; font-size:10px; letter-spacing:1.8px; color:#fff; text-transform:uppercase; }
  .topbar-parch .topbar-brand { background:rgba(11,15,17,0.85); padding:4px 10px; border-radius:20px; }
  .topbar-parch .topbar-brand span { color:#fff; }
  .byline-rule { width:60px; height:1px; background:rgba(255,255,255,0.25); margin:16px 0 10px; }
  .byline { font-family:'Cormorant Garamond',serif; font-size:10px; letter-spacing:2px; color:rgba(255,255,255,0.55); text-transform:uppercase; }
  .text-content { position:relative; z-index:3; padding:64px 32px 88px; height:100%; display:flex; flex-direction:column; justify-content:flex-end; }
  .t-headline { font-family:'Cinzel',serif; font-weight:600; font-size:23px; line-height:1.22; margin-bottom:12px; }
  .t-headline.small { font-size:20px; }
  .product-content { justify-content:flex-end; }
  .product-card { width:100%; max-width:170px; margin: 0 auto 18px; border-radius:8px; overflow:hidden; background:#fff; box-shadow:0 8px 24px rgba(0,0,0,0.25); }
  .product-card img { width:100%; display:block; }
  .t-body.small { font-size:13px; }
  .t-headline.dark { color:#fff; text-shadow:0 0 40px rgba(0,224,143,0.30); }
  .t-headline.parch { color:#171109; }
  .t-body { font-size:15px; line-height:1.6; color:#fff; }
  .t-body.parch { color:#171109; }
  .kw { font-weight:600; }
  .slide.text.dark .kw, .slide.photo .kw { color:#00E08F; }
  .slide.text.parch .kw { color:#8A5E10; }
  .logo-solo { position:absolute; bottom:50px; left:16px; z-index:6; height:22px; width:22px; opacity:0.85; border-radius:50%; object-fit:cover; }
  .logo-pill { position:absolute; bottom:50px; left:16px; z-index:6; background:rgba(11,15,17,0.85); border-radius:8px; padding:4px 8px; }
  .logo-pill img { height:18px; width:18px; border-radius:50%; object-fit:cover; }
  .progress { position:absolute; bottom:0; left:0; right:0; padding:16px 26px 20px; z-index:6; display:flex; align-items:center; gap:10px; }
  .ptrack { flex:1; height:3px; border-radius:2px; overflow:hidden; background:rgba(255,255,255,0.12); }
  .progress.parch .ptrack { background:rgba(0,0,0,0.10); }
  .pfill { height:100%; border-radius:2px; background:#00E08F; }
  .progress.parch .pfill { background:#0E7C5A; }
  .plabel { font-size:11px; font-weight:500; color:rgba(255,255,255,0.75); }
  .progress.parch .plabel { color:rgba(0,0,0,0.40); }
  .swipe-arrow { position:absolute; right:0; top:0; bottom:0; width:44px; z-index:6; display:flex; align-items:center; justify-content:center; }
  .swipe-arrow.dark { background:linear-gradient(to right, transparent, rgba(255,255,255,0.06)); }
  .swipe-arrow.dark path { stroke:rgba(255,255,255,0.35); }
  .swipe-arrow.parch { background:linear-gradient(to right, transparent, rgba(0,0,0,0.05)); }
  .swipe-arrow.parch path { stroke:rgba(0,0,0,0.30); }
  .ig-dots { display:flex; justify-content:center; gap:6px; padding:10px 0; }
  .dot { width:6px; height:6px; border-radius:50%; background:#ddd; }
  .dot.active { background:#0E7C5A; }
  .ig-actions { display:flex; gap:14px; padding:8px 14px; color:#333; }
  .ig-caption { padding:0 14px 14px; font-size:12px; color:#333; }
'''


def assemble_carousel(slides_html, logo_b64, handle, subtitle, caption_text):
    total = len(slides_html)
    track_width = 420 * total
    slides_joined = "\n".join(slides_html)
    dots = "".join(f'<span class="dot{" active" if i==0 else ""}"></span>' for i in range(total))
    return f'''<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<style>{SHARED_CSS}
  .carousel-track {{ width:{track_width}px; }}
</style></head>
<body>
  <div class="ig-frame">
    <div class="ig-header">
      <div class="ig-avatar"><img src="{logo_b64}"/></div>
      <div><div class="ig-handle">{handle}</div><div class="ig-sub">{subtitle}</div></div>
    </div>
    <div class="carousel-viewport"><div class="carousel-track" id="ct">{slides_joined}</div></div>
    <div class="ig-dots">{dots}</div>
    <div class="ig-actions">&#9825; &#128172; &#10148; &#128278;</div>
    <div class="ig-caption"><b>{handle}</b> {caption_text}</div>
  </div>
<script>
  const track = document.getElementById('ct');
  const dots = document.querySelectorAll('.dot');
  let idx = 0, startX = 0, dragging = false;
  function go(i) {{
    idx = Math.max(0, Math.min({total - 1}, i));
    track.style.transform = 'translateX(-' + (idx * 420) + 'px)';
    dots.forEach((d, n) => d.classList.toggle('active', n === idx));
  }}
  track.parentElement.addEventListener('pointerdown', e => {{ dragging = true; startX = e.clientX; }});
  window.addEventListener('pointerup', e => {{
    if (!dragging) return; dragging = false;
    const dx = e.clientX - startX;
    if (dx < -40) go(idx + 1); else if (dx > 40) go(idx - 1);
  }});
</script>
</body></html>'''
