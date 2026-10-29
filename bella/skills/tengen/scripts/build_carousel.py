#!/usr/bin/env python3
"""
Tengen (天元) Carousel Builder — The Resonance Agency
Builds 8 Instagram carousel slides (1080×1350px PNG) from slide data dicts.

Usage:
    python build_carousel.py  (reads SLIDES variable from this file, or import build_tengen_carousel)

Dependencies:
    pip install weasyprint pillow
    poppler (pdftoppm) must be in PATH
"""

import re
import subprocess
import tempfile
from pathlib import Path

try:
    import weasyprint
    from PIL import Image
except ImportError:
    print("Missing deps: pip install weasyprint pillow --break-system-packages")
    raise


# ─── CSS ─────────────────────────────────────────────────────────────────────

TENGEN_CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
body{background:#030608;display:flex;flex-direction:column;align-items:center;font-family:'Cormorant Garamond',serif}

/* IG FRAME */
.igf{width:420px;background:#0D1417;border-radius:12px;overflow:hidden;box-shadow:0 20px 80px rgba(0,0,0,.8);margin:20px auto}
.igh{display:flex;align-items:center;gap:10px;padding:11px 14px 9px;border-bottom:1px solid rgba(255,255,255,.06)}
.iga{width:32px;height:32px;border-radius:50%;background:linear-gradient(135deg,#00E08F,#005533);display:flex;align-items:center;justify-content:center;font-family:'Cinzel',serif;font-size:10px;color:#0D1417;font-weight:700}
.ign{color:#fff;font-size:12px;font-weight:600}.igs{color:rgba(255,255,255,.45);font-size:10px}
.igd{margin-left:auto;display:flex;gap:4px}.igd span{width:4px;height:4px;border-radius:50%;background:rgba(255,255,255,.4)}
.igv{width:420px;height:525px;overflow:hidden;position:relative}
.ct{display:flex;height:525px;transition:transform .35s cubic-bezier(.25,.46,.45,.94)}

/* SLIDE */
.slide{width:420px;height:525px;position:relative;overflow:hidden;flex-shrink:0}

/* BACKGROUNDS */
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

/* BAMBOO */
.bam{position:absolute;top:0;z-index:1;width:46px;height:100%;pointer-events:none}
.bl{left:0}.br{right:0;transform:scaleX(-1)}
.slide-dark .bam::before{content:'';position:absolute;top:0;left:11px;width:5px;height:100%;background:linear-gradient(180deg,rgba(0,55,28,0) 0%,rgba(0,85,42,.50) 8%,rgba(0,110,55,.55) 35%,rgba(0,80,40,.42) 65%,rgba(0,45,22,.25) 100%);border-radius:2px}
.slide-dark .bam::after{content:'';position:absolute;top:5%;left:24px;width:3px;height:86%;background:linear-gradient(180deg,rgba(0,45,22,0) 0%,rgba(0,75,38,.35) 12%,rgba(0,95,48,.40) 50%,rgba(0,55,28,.22) 100%);border-radius:2px}
.slide-parch .bam::before{content:'';position:absolute;top:0;left:11px;width:4px;height:100%;background:linear-gradient(180deg,rgba(0,60,30,0) 0%,rgba(0,80,40,.20) 10%,rgba(0,100,50,.25) 40%,rgba(0,70,35,.15) 70%,rgba(0,40,20,.08) 100%);border-radius:2px}

/* FIREFLIES */
.slide-dark .ff{position:absolute;inset:0;z-index:2;pointer-events:none}
.slide-dark .ff::before{content:'';position:absolute;width:2px;height:2px;border-radius:50%;top:0;left:0;box-shadow:22px 78px 0 1px rgba(0,224,143,.75),190px 118px 0 .5px rgba(0,224,143,.55),285px 65px 0 1px rgba(0,224,143,.62),348px 198px 0 .5px rgba(0,224,143,.45),55px 392px 0 1px rgba(0,224,143,.55),308px 418px 0 .5px rgba(0,224,143,.58),108px 295px 0 .5px rgba(0,224,143,.32),388px 345px 0 1px rgba(0,224,143,.48),148px 50px 0 .5px rgba(0,224,143,.40),248px 478px 0 1px rgba(0,224,143,.50)}

/* RINGS */
.ring{position:absolute;border-radius:50%;border:1px solid;z-index:2;pointer-events:none}
.ra{width:380px;height:380px;top:-140px;right:-120px}
.rb{width:240px;height:240px;top:-70px;right:-50px}
.rc{width:300px;height:300px;bottom:-160px;left:-130px}
.slide-dark .ra{border-color:rgba(0,224,143,.10)}.slide-dark .rb{border-color:rgba(0,224,143,.07)}.slide-dark .rc{border-color:rgba(0,224,143,.08)}
.slide-parch .ra{border-color:rgba(14,124,90,.14)}.slide-parch .rb{border-color:rgba(14,124,90,.10)}.slide-parch .rc{border-color:rgba(14,124,90,.12)}

/* KANJI SIDEBAR */
.ks{position:absolute;top:0;bottom:0;z-index:5;width:34px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;padding:24px 0}
.kl{left:46px}.kr{right:46px}
.kc{font-family:'Yuji Syuku',serif;font-size:20px;line-height:1;writing-mode:vertical-rl}
.kbar{width:1px;height:28px}
.ken{font-family:'Cinzel',serif;font-size:6px;letter-spacing:1.5px;text-transform:uppercase;writing-mode:vertical-rl;opacity:.65}
.kd .kc{color:rgba(0,224,143,.55);text-shadow:0 0 18px rgba(0,224,143,.28)}.kd .kbar{background:rgba(0,224,143,.22)}.kd .ken{color:rgba(0,224,143,.48)}
.kp .kc{color:rgba(14,124,90,.42)}.kp .kbar{background:rgba(14,124,90,.22)}.kp .ken{color:rgba(14,124,90,.42)}

/* LOGO BADGE */
.logo-b{position:absolute;top:12px;left:12px;z-index:20;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.slide-dark .logo-b{background:rgba(0,224,143,.12);border:1px solid rgba(0,224,143,.40);box-shadow:0 0 10px rgba(0,224,143,.18)}
.slide-parch .logo-b{background:rgba(14,124,90,.10);border:1px solid rgba(14,124,90,.35)}
.logo-t{font-family:'Cinzel',serif;font-size:7px;letter-spacing:1px}
.slide-dark .logo-t{color:#00E08F}.slide-parch .logo-t{color:#0E7C5A}

/* COUNTER */
.counter{position:absolute;top:14px;right:12px;z-index:20;font-family:'Cinzel',serif;font-size:9px;letter-spacing:2px}
.slide-dark .counter{color:rgba(0,224,143,.70)}.slide-parch .counter{color:rgba(0,0,0,.32)}

/* CONTENT AREAS */
.ca-full{position:absolute;z-index:10;left:16px;width:388px;top:0;height:487px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:10px}
.ca-hook{position:absolute;z-index:10;left:16px;width:388px;top:0;height:487px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:12px}
.ca-side{position:absolute;z-index:10;left:82px;width:250px;top:0;height:487px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;text-align:left;gap:8px}

/* HEADLINE BLOCK */
.hblock{width:100%}
.mh1{font-family:'Cinzel',serif;font-weight:700;line-height:1.18;letter-spacing:-.2px;word-break:break-word;width:100%}
.mh2{font-family:'Cinzel',serif;font-weight:600;line-height:1.20;letter-spacing:-.1px;word-break:break-word;width:100%;margin-top:3px}

/* poster-scale hook headline (Tengen Font Default override, 2026-08-28) */
.slide-dark .ca-hook .mh1{font-size:45px;color:#FFFFFF;text-shadow:0 0 38px rgba(0,224,143,.28)}
.slide-dark .ca-hook .mh2{font-size:30px;color:#00E08F;text-shadow:0 0 28px rgba(0,224,143,.35)}
.slide-parch .ca-hook .mh1{font-size:43px;color:#171109}
.slide-parch .ca-hook .mh2{font-size:29px;color:#0E7C5A}

.slide-dark .ca-full .mh1{font-size:28px;color:#FFFFFF;text-shadow:0 0 38px rgba(0,224,143,.28)}
.slide-dark .ca-full .mh2{font-size:23px;color:#00E08F;text-shadow:0 0 28px rgba(0,224,143,.35)}
.slide-dark .ca-side .mh1{font-size:27px;color:#FFFFFF;text-shadow:0 0 35px rgba(0,224,143,.28)}
.slide-dark .ca-side .mh2{font-size:21px;color:#00E08F;text-shadow:0 0 25px rgba(0,224,143,.32)}
.slide-parch .ca-full .mh1{font-size:27px;color:#171109}
.slide-parch .ca-full .mh2{font-size:22px;color:#0E7C5A}
.slide-parch .ca-side .mh1{font-size:26px;color:#171109}
.slide-parch .ca-side .mh2{font-size:20px;color:#0E7C5A}

/* COMPARE / VS DIAGRAM (person A vs person B) — single-level row flex only. WeasyPrint's
   CSS Grid support is unreliable (columns collapse to stacked blocks) and absolute-
   positioned children inside it don't size correctly, so this stays flex, and each
   column is plain block content (no nested flex) so items can't overlap. */
.cmp-wrap{display:flex;align-items:center;gap:10px;width:100%;margin-top:4px}
.cmp-col{flex:1;display:block;padding:14px 13px;border-radius:6px;border:1px solid}
.cmp-label{font-family:'Cinzel',serif;font-size:10px;letter-spacing:2px;text-transform:uppercase;padding-bottom:6px;margin-bottom:8px;border-bottom:1px solid;display:block}
.cmp-item{font-family:'Poppins',sans-serif;font-weight:300;font-size:11.5px;line-height:1.45;margin-bottom:7px;display:block}
.cmp-item:last-child{margin-bottom:0}
.cmp-vs{flex:0 0 26px;width:26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:'Cinzel',serif;font-size:9px;letter-spacing:.5px}
.slide-dark .cmp-col{background:rgba(0,0,0,.32)}
.slide-dark .cmp-col.a{border-color:rgba(0,224,143,.45)}
.slide-dark .cmp-col.a .cmp-label{color:#00E08F;border-color:rgba(0,224,143,.30)}
.slide-dark .cmp-col.b{border-color:rgba(255,255,255,.22)}
.slide-dark .cmp-col.b .cmp-label{color:rgba(255,255,255,.65);border-color:rgba(255,255,255,.20)}
.slide-dark .cmp-item{color:rgba(255,255,255,.88)}
.slide-dark .cmp-vs{background:#0E7C5A;color:#fff;box-shadow:0 0 14px rgba(0,224,143,.40)}
.slide-parch .cmp-col{background:rgba(255,255,255,.45)}
.slide-parch .cmp-col.a{border-color:rgba(14,124,90,.45)}
.slide-parch .cmp-col.a .cmp-label{color:#0E7C5A;border-color:rgba(14,124,90,.30)}
.slide-parch .cmp-col.b{border-color:rgba(23,17,9,.20)}
.slide-parch .cmp-col.b .cmp-label{color:rgba(23,17,9,.55);border-color:rgba(23,17,9,.18)}
.slide-parch .cmp-item{color:#2A1F10}
.slide-parch .cmp-vs{background:#0E7C5A;color:#fff;box-shadow:0 0 10px rgba(14,124,90,.30)}

/* TAG */
.stag{font-family:'Cinzel',serif;font-size:8px;letter-spacing:3px;text-transform:uppercase;padding-bottom:6px;border-bottom:1px solid;width:100%}
.slide-dark .stag{color:#00E08F;border-color:rgba(0,224,143,.28)}
.slide-parch .stag{color:#0E7C5A;border-color:rgba(14,124,90,.28)}

/* JAPANESE SUBTITLE */
.jp{font-family:'Yuji Syuku',serif;font-size:10.5px;line-height:1.4;width:100%}
.slide-dark .jp{color:rgba(255,255,255,.42)}.slide-parch .jp{color:rgba(0,0,0,.38)}

/* BODY (Tengen Font Default override, 2026-08-28: Poppins, not Cormorant Garamond) */
.bod{font-family:'Poppins',sans-serif;font-weight:300;font-size:13px;line-height:1.6;width:100%;word-break:break-word}
.slide-dark .bod{color:#FFFFFF}.slide-parch .bod{color:#2A1F10}
.slide-dark .bod b{color:#00E08F;font-family:'Cinzel',serif;letter-spacing:1px}

/* STEPS */
.steps{display:flex;flex-direction:column;gap:6px;width:100%}
.step{display:flex;align-items:center;gap:7px;font-family:'Cinzel',serif;font-size:11px;letter-spacing:.8px}
.sdot{width:5px;height:5px;border-radius:50%;flex-shrink:0}
.slide-dark .sdot{background:#00E08F;box-shadow:0 0 7px rgba(0,224,143,.5)}.slide-dark .step{color:#fff}
.slide-parch .sdot{background:#0E7C5A}.slide-parch .step{color:#171109}

/* STAT CIRCLES */
.sgrid{display:grid;grid-template-columns:1fr 1fr;gap:7px;width:100%;max-width:230px}
.scircle{width:105px;height:105px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8px;text-align:center}
.slide-dark .scircle{background:rgba(0,0,0,.28);border:1px solid rgba(0,224,143,.40);box-shadow:0 0 16px rgba(0,224,143,.10)}
.sv{font-family:'Cinzel',serif;font-weight:700;font-size:16px}
.sl{font-family:'Cormorant Garamond',serif;font-size:10px;line-height:1.25;margin-top:2px}
.slide-dark .sv{color:#00E08F;text-shadow:0 0 18px rgba(0,224,143,.50)}.slide-dark .sl{color:rgba(255,255,255,.80)}

/* HOOK ELEMENTS */
.hdiv{display:flex;align-items:center;gap:8px;width:70%}
.hdiv span:not(.hdot){flex:1;height:1px}
.slide-dark .hdiv span:not(.hdot){background:rgba(0,224,143,.28)}
.hdot{width:4px;height:4px;border-radius:50%;background:#00E08F;flex-shrink:0}
.eyebrow{font-family:'Cinzel',serif;font-size:8px;letter-spacing:2px;width:100%;text-align:center}
.slide-dark .eyebrow{color:rgba(0,224,143,.55)}

/* CTA PILL */
.ctapill{background:#0E7C5A;color:#fff;font-family:'Cinzel',serif;font-size:10px;letter-spacing:3px;padding:8px 22px;border-radius:40px;margin-top:4px;box-shadow:0 0 22px rgba(0,224,143,.30)}

/* BOTTOM QUOTE BAR */
.bq{position:absolute;bottom:6px;left:50%;transform:translateX(-50%);z-index:15;width:calc(100% - 32px);padding:5px 12px;text-align:center;border:1px solid;border-radius:1px}
.slide-dark .bq{border-color:rgba(0,224,143,.35);background:rgba(0,0,0,.22)}
.slide-dark .bq span{font-family:'Yuji Syuku',serif;font-size:11px;color:#00E08F;letter-spacing:.3px}
.slide-parch .bq{border-color:rgba(14,124,90,.32);background:rgba(255,255,255,.45)}
.slide-parch .bq span{font-family:'Yuji Syuku',serif;font-size:11px;color:#0E7C5A}

/* PROGRESS + SWIPE */
.prog{position:absolute;bottom:0;left:0;right:0;height:3px;background:rgba(0,0,0,.28);z-index:30}
.pf{height:100%;background:linear-gradient(90deg,#00E08F,#0E7C5A);border-radius:0 2px 2px 0}
.swipe-arr{position:absolute;right:4px;top:50%;transform:translateY(-50%);z-index:20;background:rgba(0,0,0,.18);border-radius:50%;width:26px;height:26px;display:flex;align-items:center;justify-content:center}

/* IG FOOTER */
.ig-act{display:flex;gap:14px;padding:10px 14px 6px;background:#0D1417}
.ig-dr{display:flex;justify-content:center;gap:5px;padding:4px 0;background:#0D1417}
.dot{width:5px;height:5px;border-radius:50%;background:rgba(255,255,255,.22);transition:background .2s}
.dot.on{background:#00E08F}
.ig-cap{padding:8px 14px 14px;background:#0D1417}
.ig-ch{color:#fff;font-size:12px;font-weight:600}
.ig-ct{color:rgba(255,255,255,.55);font-size:12px}
.ig-ts{color:rgba(255,255,255,.25);font-size:10px;margin-top:4px}
"""


# ─── HTML BUILDERS ────────────────────────────────────────────────────────────

FONT_LINK = '<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Cormorant+Garamond:wght@300;400;500;600&family=Poppins:wght@300;400;500;600&family=Yuji+Syuku&display=swap" rel="stylesheet">'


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
        return f'''<div class="ca ca-hook">
            {jp_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <div class="hdiv"><span></span><span class="hdot"></span><span></span></div>
            <div class="eyebrow">The Resonance Agency · @resonanceagency</div>
        </div>'''

    elif mode == "compare":
        left_label = s.get("left_label", "A")
        right_label = s.get("right_label", "B")
        left_items = s.get("left_items", [])
        right_items = s.get("right_items", [])
        left_html = "".join(f'<div class="cmp-item">{it}</div>' for it in left_items)
        right_html = "".join(f'<div class="cmp-item">{it}</div>' for it in right_items)
        return f'''<div class="ca ca-full">
            {tag_html}
            <div class="hblock"><h1 class="mh1">{h1}</h1><h2 class="mh2">{h2}</h2></div>
            <div class="cmp-wrap">
                <div class="cmp-col a"><div class="cmp-label">{left_label}</div>{left_html}</div>
                <div class="cmp-vs">VS</div>
                <div class="cmp-col b"><div class="cmp-label">{right_label}</div>{right_html}</div>
            </div>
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
    is_last = idx == total - 1
    swipe = "" if is_last else '<div class="swipe-arr"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="rgba(255,255,255,0.45)" stroke-width="2.5"><polyline points="9 18 15 12 9 6"/></svg></div>'
    sc = "slide-dark" if dark else "slide-parch"
    return f'''<div class="slide {sc}" data-idx="{idx}">
  <div class="gbg"></div>
  <div class="bam bl"></div><div class="bam br"></div>
  {"<div class='ff'></div>" if dark else ""}
  <div class="ring ra"></div><div class="ring rb"></div><div class="ring rc"></div>
  {_kanji_html(s)}
  <div class="logo-b"><span class="logo-t">TRA</span></div>
  <div class="counter">{s["num"]}</div>
  {_content(s, total)}
  {swipe}
  <div class="prog"><div class="pf" style="width:{progress_pct}%"></div></div>
</div>'''


def build_full_html(slides_data, caption=""):
    total = len(slides_data)
    slides_html = "\n".join(_slide_html(s, i, total) for i, s in enumerate(slides_data))
    dots_html = "".join(f'<div class="dot{"  on" if i == 0 else ""}" data-dot="{i}"></div>' for i in range(total))

    js = f"""
const ct=document.getElementById('ct');
const dots=document.querySelectorAll('.dot');
let cur=0,sx=0,drag=false;
const T={total};
function go(i){{if(i<0||i>=T)return;cur=i;ct.style.transform='translateX('+(-cur*420)+'px)';dots.forEach((d,j)=>d.classList.toggle('on',j===cur));}}
const vp=document.getElementById('vp');
vp.addEventListener('pointerdown',e=>{{sx=e.clientX;drag=true}});
vp.addEventListener('pointerup',e=>{{if(!drag)return;drag=false;const dx=e.clientX-sx;if(dx<-40)go(cur+1);else if(dx>40)go(cur-1)}});
vp.addEventListener('pointerleave',()=>{{drag=false}});
"""

    cap_html = caption or f'{slides_data[0].get("h1","")} {slides_data[0].get("h2","")}'

    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8">
<title>Tengen Carousel</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINK}
<style>{TENGEN_CSS}</style>
</head>
<body>
<div class="igf">
  <div class="igh">
    <div class="iga">TRA</div>
    <div><div class="ign">@resonanceagency</div><div class="igs">The Resonance Agency</div></div>
    <div class="igd"><span></span><span></span><span></span></div>
  </div>
  <div class="igv" id="vp">
    <div class="ct" id="ct" style="width:{total*420}px">{slides_html}</div>
  </div>
  <div class="ig-act">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.5"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.5"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.5"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>
    <svg style="margin-left:auto" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.5"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
  </div>
  <div class="ig-dr" id="dr">{dots_html}</div>
  <div class="ig-cap">
    <span class="ig-ch">resonanceagency </span>
    <span class="ig-ct">{cap_html}</span>
    <div class="ig-ts">Just now</div>
  </div>
</div>
<script>{js}</script>
</body></html>"""


# ─── EXPORT PIPELINE ──────────────────────────────────────────────────────────

def _extract_slide_block(html, idx):
    """Extract one slide's HTML block by data-idx attribute."""
    marker = f'data-idx="{idx}"'
    start = html.find(marker)
    if start == -1:
        return None
    div_start = html.rfind('<div', 0, start)
    pos, depth = div_start, 0
    while pos < len(html):
        if html[pos:pos+4] == '<div':
            depth += 1; pos += 4
        elif html[pos:pos+6] == '</div>':
            depth -= 1
            if depth == 0:
                return html[div_start:pos+6]
            pos += 6
        else:
            pos += 1
    return None


def export_slides(html, output_dir, name="carousel"):
    """Export all slides to PNG files at 1080x1350px."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    style_css = re.search(r'<style>(.*?)</style>', html, re.DOTALL).group(1)
    total = html.count('data-idx="')

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for i in range(total):
            block = _extract_slide_block(html, i)
            if not block:
                print(f"  WARNING: could not extract slide {i}")
                continue

            page = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINK}
<style>
@page {{size:420px 525px;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:420px;height:525px;overflow:hidden}}
{style_css}
</style>
</head><body>{block}</body></html>"""

            th = tmp / f"s{i}.html"
            tp = tmp / f"s{i}.pdf"
            th.write_text(page, encoding="utf-8")

            pdf_bytes = weasyprint.HTML(filename=str(th)).write_pdf()
            tp.write_bytes(pdf_bytes)

            out_base = str(tmp / f"o{i}")
            r = subprocess.run(
                ["pdftoppm", "-r", "247", "-png", "-singlefile", str(tp), out_base],
                capture_output=True
            )
            if r.returncode != 0:
                print(f"  ERROR slide {i+1}: {r.stderr[:120]}")
                continue

            pngs = list(tmp.glob(f"o{i}*.png"))
            if pngs:
                img = Image.open(pngs[0]).convert("RGB").resize((1080, 1350), Image.LANCZOS)
                out_path = output_dir / f"slide_{i+1:02d}.png"
                img.save(str(out_path), "PNG")
                print(f"  slide_{i+1:02d}.png ✓")
            else:
                print(f"  slide {i+1}: no PNG produced")

    # Save HTML preview
    preview_path = output_dir / "carousel_preview.html"
    preview_path.write_text(html, encoding="utf-8")
    print(f"  carousel_preview.html ✓")
    print(f"\nAll done → {output_dir}")


# ─── MAIN ENTRY POINT ─────────────────────────────────────────────────────────

def build_tengen_carousel(slides_data, output_dir="./output", name="carousel", caption=""):
    """
    Build and export a Tengen carousel.

    Args:
        slides_data: list of slide dicts (see SKILL.md for format)
        output_dir: where to save PNGs + HTML
        name: base name for files
        caption: IG caption text (optional)
    """
    print(f"Building Tengen carousel — {len(slides_data)} slides...")
    html = build_full_html(slides_data, caption=caption)
    export_slides(html, output_dir, name=name)
    return html


if __name__ == "__main__":
    # Example usage — replace with your own slides_data
    example_slides = [
        {"num":"01","kanji":"天元","klabel":"TENGEN","kside":"L",
         "h1":"YOUR HEADLINE HERE","h2":"YOUR SUBHEADLINE","jp":"日本語サブタイトル",
         "body":"","mode":"hook","canvas":"dark"},
    ]
    print("Tengen build script ready.")
    print("Import build_tengen_carousel() or call build_tengen_carousel(slides_data, output_dir='./output')")
