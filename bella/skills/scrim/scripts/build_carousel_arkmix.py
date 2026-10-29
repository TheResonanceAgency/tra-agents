#!/usr/bin/env python3
"""Scrim (tengen + photo) carousel builder for The Resonance Agency.

Extends the tengen patched system with:
 - `photo` field on dark slides: full-bleed image under a dark scrim
 - `diagram` mode: raw SVG injected full-width
No weasyprint/poppler dependency here — export via headless Chrome
screenshot per slide (see scrim SKILL.md Running the Build section).
"""

from pathlib import Path

TENGEN_CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
body{background:#030608;font-family:'Poppins',sans-serif}

.slide{width:420px;height:525px;position:relative;overflow:hidden;flex-shrink:0}

.slide-dark .gbg{
  position:absolute;inset:0;z-index:0;
  background:
    radial-gradient(ellipse at 50% 92%,rgba(0,130,70,.45) 0%,transparent 48%),
    radial-gradient(ellipse at 22% 78%,rgba(0,100,55,.38) 0%,transparent 40%),
    radial-gradient(ellipse at 78% 72%,rgba(0,80,42,.30) 0%,transparent 38%),
    radial-gradient(ellipse at 12% 10%,rgba(0,0,0,.80) 0%,transparent 42%),
    radial-gradient(ellipse at 88% 10%,rgba(0,0,0,.75) 0%,transparent 42%),
    linear-gradient(180deg,#030607 0%,#040D09 28%,#07140C 52%,#050F08 76%,#030708 100%)}
.slide-dark .gbg::after{content:'';position:absolute;bottom:0;left:50%;transform:translateX(-50%);width:75%;height:28%;background:radial-gradient(ellipse at 50% 100%,rgba(0,200,110,.22) 0%,transparent 68%)}
.slide-parch .gbg{
  position:absolute;inset:0;z-index:0;
  background:
    radial-gradient(ellipse at 50% 85%,rgba(0,80,40,.18) 0%,transparent 45%),
    linear-gradient(165deg,#EFE6D3 0%,#E8DEC6 55%,#DDD0B4 100%)}

/* PHOTO + SCRIM (dark slides only) */
.pbg{position:absolute;inset:0;z-index:0;background-size:cover;background-position:center}
.pscrim{position:absolute;inset:0;z-index:0;background:
  linear-gradient(180deg,rgba(3,6,7,.88) 0%,rgba(3,6,7,.42) 22%,rgba(3,6,7,.30) 55%,rgba(3,6,7,.55) 78%,rgba(3,6,7,.92) 100%)}

.bam{position:absolute;top:0;z-index:1;width:46px;height:100%;pointer-events:none}
.bl{left:0}.br{right:0;transform:scaleX(-1)}
.slide-dark .bam::before{content:'';position:absolute;top:0;left:11px;width:5px;height:100%;background:linear-gradient(180deg,rgba(0,55,28,0) 0%,rgba(0,85,42,.50) 8%,rgba(0,110,55,.55) 35%,rgba(0,80,40,.42) 65%,rgba(0,45,22,.25) 100%);border-radius:2px}
.slide-dark .bam::after{content:'';position:absolute;top:5%;left:24px;width:3px;height:86%;background:linear-gradient(180deg,rgba(0,45,22,0) 0%,rgba(0,75,38,.35) 12%,rgba(0,95,48,.40) 50%,rgba(0,55,28,.22) 100%);border-radius:2px}
.slide-parch .bam::before{content:'';position:absolute;top:0;left:11px;width:4px;height:100%;background:linear-gradient(180deg,rgba(0,60,30,0) 0%,rgba(0,80,40,.20) 10%,rgba(0,100,50,.25) 40%,rgba(0,70,35,.15) 70%,rgba(0,40,20,.08) 100%);border-radius:2px}

.slide-dark .ff{position:absolute;inset:0;z-index:2;pointer-events:none}
.slide-dark .ff::before{content:'';position:absolute;width:2px;height:2px;border-radius:50%;top:0;left:0;box-shadow:22px 78px 0 1px rgba(0,224,143,.75),190px 118px 0 .5px rgba(0,224,143,.55),285px 65px 0 1px rgba(0,224,143,.62),348px 198px 0 .5px rgba(0,224,143,.45),55px 392px 0 1px rgba(0,224,143,.55),308px 418px 0 .5px rgba(0,224,143,.58),108px 295px 0 .5px rgba(0,224,143,.32),388px 345px 0 1px rgba(0,224,143,.48),148px 50px 0 .5px rgba(0,224,143,.40),248px 478px 0 1px rgba(0,224,143,.50)}

.ring{position:absolute;border-radius:50%;border:1px solid;z-index:2;pointer-events:none}
.ra{width:380px;height:380px;top:-140px;right:-120px}
.rb{width:240px;height:240px;top:-70px;right:-50px}
.rc{width:300px;height:300px;bottom:-160px;left:-130px}
.slide-dark .ra{border-color:rgba(0,224,143,.10)}.slide-dark .rb{border-color:rgba(0,224,143,.07)}.slide-dark .rc{border-color:rgba(0,224,143,.08)}
.slide-parch .ra{border-color:rgba(14,124,90,.14)}.slide-parch .rb{border-color:rgba(14,124,90,.10)}.slide-parch .rc{border-color:rgba(14,124,90,.12)}

.ks{position:absolute;top:0;bottom:0;z-index:5;width:34px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;padding:24px 0}
.kl{left:46px}.kr{right:46px}
.kc{font-family:'Yuji Syuku',serif;font-size:20px;line-height:1;writing-mode:vertical-rl}
.kbar{width:1px;height:28px}
.ken{font-family:'Archivo Black',sans-serif;font-size:6px;letter-spacing:1.5px;text-transform:uppercase;writing-mode:vertical-rl;opacity:.65}
.kd .kc{color:rgba(0,224,143,.55);text-shadow:0 0 18px rgba(0,224,143,.28)}.kd .kbar{background:rgba(0,224,143,.22)}.kd .ken{color:rgba(0,224,143,.48)}
.kp .kc{color:rgba(14,124,90,.42)}.kp .kbar{background:rgba(14,124,90,.22)}.kp .ken{color:rgba(14,124,90,.42)}

.logo-b{position:absolute;top:12px;left:12px;z-index:20;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.slide-dark .logo-b{background:rgba(0,224,143,.12);border:1px solid rgba(0,224,143,.40);box-shadow:0 0 10px rgba(0,224,143,.18)}
.slide-parch .logo-b{background:rgba(14,124,90,.10);border:1px solid rgba(14,124,90,.35)}
.logo-t{font-family:'Archivo Black',sans-serif;font-size:7px;letter-spacing:1px}
.slide-dark .logo-t{color:#00E08F}.slide-parch .logo-t{color:#0E7C5A}

.counter{position:absolute;top:14px;right:12px;z-index:20;font-family:'Archivo Black',sans-serif;font-size:9px;letter-spacing:2px}
.slide-dark .counter{color:rgba(0,224,143,.70)}.slide-parch .counter{color:rgba(0,0,0,.32)}

.ca-full{position:absolute;z-index:10;left:16px;width:388px;top:0;height:487px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:10px}
.ca-hook{position:absolute;z-index:10;left:36px;width:348px;top:0;height:487px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:14px}
.ca-side{position:absolute;z-index:10;left:82px;width:250px;top:0;height:487px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;text-align:left;gap:8px}

.hblock{width:100%}
.mh1{font-family:'Archivo Black',sans-serif;font-weight:700;line-height:1.18;letter-spacing:-.2px;word-break:break-word;width:100%}
.mh2{font-family:'Archivo Black',sans-serif;font-weight:600;line-height:1.20;letter-spacing:-.1px;word-break:break-word;width:100%;margin-top:3px}

.ca-hook .mh1{line-height:1.06;letter-spacing:-.5px}
.ca-hook .mh2{line-height:1.07;letter-spacing:-.3px;margin-top:9px}
.slide-dark .ca-hook .mh1{font-size:45px;color:#FFFFFF;text-shadow:0 0 38px rgba(0,224,143,.28)}
.slide-dark .ca-hook .mh2{font-size:30px;color:#00E08F;text-shadow:0 0 28px rgba(0,224,143,.35)}
.slide-parch .ca-hook .mh1{font-size:43px;color:#171109}
.slide-parch .ca-hook .mh2{font-size:29px;color:#0E7C5A}

.slide-dark .ca-full .mh1{font-size:30px;color:#FFFFFF;text-shadow:0 0 38px rgba(0,224,143,.28)}
.slide-dark .ca-full .mh2{font-size:23px;color:#00E08F;text-shadow:0 0 28px rgba(0,224,143,.35)}
.slide-dark .ca-side .mh1{font-size:22px;color:#FFFFFF;text-shadow:0 0 35px rgba(0,224,143,.28)}
.slide-dark .ca-side .mh2{font-size:17px;color:#00E08F;text-shadow:0 0 25px rgba(0,224,143,.32)}
.slide-parch .ca-full .mh1{font-size:29px;color:#171109}
.slide-parch .ca-full .mh2{font-size:22px;color:#0E7C5A}
.slide-parch .ca-side .mh1{font-size:21px;color:#171109}
.slide-parch .ca-side .mh2{font-size:16px;color:#0E7C5A}

.stag{font-family:'Archivo Black',sans-serif;font-size:8px;letter-spacing:3px;text-transform:uppercase;padding-bottom:6px;border-bottom:1px solid;width:100%}
.slide-dark .stag{color:#00E08F;border-color:rgba(0,224,143,.28)}
.slide-parch .stag{color:#0E7C5A;border-color:rgba(14,124,90,.28)}

.jp{font-family:'Yuji Syuku',serif;font-size:10.5px;line-height:1.4;width:100%}
.slide-dark .jp{color:rgba(255,255,255,.42)}.slide-parch .jp{color:rgba(0,0,0,.38)}

.bod{font-family:'Poppins',sans-serif;font-weight:300;font-size:13px;line-height:1.6;width:100%;word-break:break-word}
.slide-dark .bod{color:#FFFFFF}.slide-parch .bod{color:#2A1F10}
.slide-dark .bod b{color:#00E08F;font-family:'Archivo Black',sans-serif;letter-spacing:1px}

.steps{display:flex;flex-direction:column;gap:6px;width:100%}
.step{display:flex;align-items:center;gap:7px;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.8px}
.sdot{width:5px;height:5px;border-radius:50%;flex-shrink:0}
.slide-dark .sdot{background:#00E08F;box-shadow:0 0 7px rgba(0,224,143,.5)}.slide-dark .step{color:#fff}
.slide-parch .sdot{background:#0E7C5A}.slide-parch .step{color:#171109}

.sgrid{display:grid;grid-template-columns:1fr 1fr;gap:7px;width:100%;max-width:230px}
.scircle{width:105px;height:105px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8px;text-align:center}
.slide-dark .scircle{background:rgba(0,0,0,.28);border:1px solid rgba(0,224,143,.40);box-shadow:0 0 16px rgba(0,224,143,.10)}
.sv{font-family:'Archivo Black',sans-serif;font-weight:700;font-size:16px}
.sl{font-family:'Poppins',sans-serif;font-size:10px;line-height:1.25;margin-top:2px}
.slide-dark .sv{color:#00E08F;text-shadow:0 0 18px rgba(0,224,143,.50)}.slide-dark .sl{color:rgba(255,255,255,.80)}

.hdiv{display:flex;align-items:center;gap:8px;width:70%}
.hdiv span:not(.hdot){flex:1;height:1px}
.slide-dark .hdiv span:not(.hdot){background:rgba(0,224,143,.28)}
.hdot{width:4px;height:4px;border-radius:50%;background:#00E08F;flex-shrink:0}
.eyebrow{font-family:'Instrument Serif',serif;font-style:italic;font-size:8px;letter-spacing:2px;width:100%;text-align:center}
.slide-dark .eyebrow{color:rgba(0,224,143,.55)}

.ctapill{background:#0E7C5A;color:#fff;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:3px;padding:8px 22px;border-radius:40px;margin-top:4px;box-shadow:0 0 22px rgba(0,224,143,.30)}

.bq{position:absolute;bottom:6px;left:50%;transform:translateX(-50%);z-index:15;width:calc(100% - 32px);padding:5px 12px;text-align:center;border:1px solid;border-radius:1px}
.slide-dark .bq{border-color:rgba(0,224,143,.35);background:rgba(0,0,0,.22)}
.slide-dark .bq span{font-family:'Yuji Syuku',serif;font-size:11px;color:#00E08F;letter-spacing:.3px}
.slide-parch .bq{border-color:rgba(14,124,90,.32);background:rgba(255,255,255,.45)}
.slide-parch .bq span{font-family:'Yuji Syuku',serif;font-size:11px;color:#0E7C5A}

.prog{position:absolute;bottom:0;left:0;right:0;height:3px;background:rgba(0,0,0,.28);z-index:30}
.pf{height:100%;background:linear-gradient(90deg,#00E08F,#0E7C5A);border-radius:0 2px 2px 0}

.rmap{display:flex;flex-direction:column;gap:0;width:100%;position:relative;margin-top:4px}
.rmap-node{display:flex;gap:14px;position:relative;padding-bottom:22px}
.rmap-node:last-child{padding-bottom:0}
.rmap-line{position:absolute;left:13px;top:28px;bottom:-6px;width:1px}
.rmap-node:last-child .rmap-line{display:none}
.slide-dark .rmap-line{background:rgba(0,224,143,.35)}
.slide-parch .rmap-line{background:rgba(14,124,90,.30)}
.rmap-num{width:27px;height:27px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black',sans-serif;font-size:12px;z-index:2}
.slide-dark .rmap-num{background:rgba(0,224,143,.15);border:1px solid rgba(0,224,143,.55);color:#00E08F}
.slide-parch .rmap-num{background:rgba(14,124,90,.10);border:1px solid rgba(14,124,90,.45);color:#0E7C5A}
.rmap-body{padding-top:2px}
.rmap-label{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.3px;display:block;margin-bottom:2px}
.slide-dark .rmap-label{color:#fff}
.slide-parch .rmap-label{color:#171109}
.rmap-desc{font-family:'Poppins',sans-serif;font-size:11.5px;line-height:1.4;display:block}
.slide-dark .rmap-desc{color:rgba(255,255,255,.65)}
.slide-parch .rmap-desc{color:#5A4F3D}

/* DIAGRAM MODE */
.dwrap{width:100%;display:flex;align-items:center;justify-content:center;margin-top:8px}
.dwrap svg{max-width:400px;max-height:330px}
"""

FONT_LINK = '<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Instrument+Serif:ital@1&family=Poppins:wght@300;400;500;600;700&family=Yuji+Syuku&display=swap" rel="stylesheet">'


def _kanji_html(s):
    k_cls = "kl" if s.get("kside", "L") == "L" else "kr"
    k_theme = "kd" if s["canvas"] == "dark" else "kp"
    return f'<div class="ks {k_cls} {k_theme}"><div class="kc">{s["kanji"]}</div><div class="kbar"></div><div class="ken">{s["klabel"]}</div></div>'


def _content(s, total):
    h1 = s.get("h1", "")
    h2 = s.get("h2", "")
    tag = s.get("tag", "")
    jp = s.get("jp", "")
    body = s.get("body", "")
    quote = s.get("quote", "")
    mode = s["mode"]

    tag_html = f'<div class="stag">{tag}</div>' if tag else ""
    jp_html = f'<div class="jp">{jp}</div>' if jp else ""
    bq = f'<div class="bq"><span>{quote}</span></div>' if quote else ""

    if mode == "hook":
        return f'''<div class="ca ca-full ca-hook">
            {jp_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <div class="hdiv"><span></span><span class="hdot"></span><span></span></div>
            <div class="eyebrow">The Resonance Agency · @resonanceagency</div>
        </div>'''

    elif mode == "cta":
        pill_text = s.get("pill", "DM US")
        return f'''<div class="ca ca-full">
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            {jp_html}
            <p class="bod">{body}</p>
            <div class="ctapill">{pill_text}</div>
        </div>{bq}'''

    elif mode == "steps":
        steps = s.get("steps", [])
        step_html = "".join(f'<div class="step"><span class="sdot"></span><span>{st}</span></div>' for st in steps)
        return f'''<div class="ca ca-side">
            {tag_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <p class="bod">{body}</p>
            <div class="steps">{step_html}</div>
        </div>'''

    elif mode == "roadmap":
        stages = s.get("roadmap", [])
        nodes_html = "".join(
            f'<div class="rmap-node"><div class="rmap-line"></div><div class="rmap-num">{i+1}</div>'
            f'<div class="rmap-body"><span class="rmap-label">{label}</span><span class="rmap-desc">{desc}</span></div></div>'
            for i, (label, desc) in enumerate(stages)
        )
        return f'''<div class="ca ca-side">
            {tag_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <div class="rmap">{nodes_html}</div>
        </div>'''

    elif mode == "diagram":
        diagram_svg = s.get("diagram", "")
        return f'''<div class="ca ca-full">
            {tag_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <div class="dwrap">{diagram_svg}</div>
        </div>'''

    elif mode == "stats":
        stats = s.get("stats", [])
        sg = "".join(f'<div class="scircle"><div class="sv">{v}</div><div class="sl">{l}</div></div>' for v, l in stats)
        return f'''<div class="ca ca-side">
            {tag_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            {jp_html}
            <div class="sgrid">{sg}</div>
        </div>'''

    else:  # std
        return f'''<div class="ca ca-side">
            {tag_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <p class="bod">{body}</p>
        </div>{bq}'''


def _slide_html(s, idx, total):
    dark = s["canvas"] == "dark"
    progress_pct = round((idx + 1) / total * 100)
    sc = "slide-dark" if dark else "slide-parch"
    photo = s.get("photo")
    if dark and photo:
        bg_layer = f'<div class="pbg" style="background-image:url({photo})"></div><div class="pscrim"></div>'
    else:
        bg_layer = '<div class="gbg"></div>'
    return f'''<div class="slide {sc}" data-idx="{idx}">
  {bg_layer}
  <div class="bam bl"></div><div class="bam br"></div>
  {"<div class='ff'></div>" if dark else ""}
  <div class="ring ra"></div><div class="ring rb"></div><div class="ring rc"></div>
  {_kanji_html(s)}
  <div class="logo-b"><span class="logo-t">TRA</span></div>
  <div class="counter">{s["num"]}</div>
  {_content(s, total)}
  <div class="prog"><div class="pf" style="width:{progress_pct}%"></div></div>
</div>'''


def slide_page(s, idx, total):
    """Single slide as a standalone 420x525 HTML page for screenshotting."""
    return f'''<!DOCTYPE html><html><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINK}
<style>
@page {{size:420px 525px;margin:0}}
html,body{{width:420px;height:525px;overflow:hidden}}
{TENGEN_CSS}
</style></head><body>{_slide_html(s, idx, total)}</body></html>'''


def build_full_html(slides_data):
    total = len(slides_data)
    slides_html = "\n".join(_slide_html(s, i, total) for i, s in enumerate(slides_data))
    return f'''<!DOCTYPE html><html><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINK}
<style>
body{{background:#0a0a0a;display:flex;flex-wrap:wrap;gap:16px;padding:16px}}
{TENGEN_CSS}
</style></head><body>{slides_html}</body></html>'''
