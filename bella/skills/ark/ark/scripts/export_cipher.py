"""
newgen / Cipher — export script.

Renders deck.html (built with build_cipher.assemble()) to individual
1080x1350 PNGs, one per .slide element, in a single Chromium pass.

Usage:
    python3 export_cipher.py deck.html out/ my-carousel-name

Produces: out/my-carousel-name-01.png, -02.png, ...

Unlike the 8-pillar/kpop 420px-viewport + device_scale_factor pattern,
Cipher slides are already true-size (1080x1350) in the HTML, so this
screenshots each element directly at scale 1 — simpler and avoids the
font-scaling artifacts that can creep in at high device_scale_factor.
"""

import sys
import pathlib
from playwright.sync_api import sync_playwright


def export(html_path: str, out_dir: str, prefix: str):
    html_path = pathlib.Path(html_path).resolve()
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    url = "file://" + str(html_path)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(2500)  # let webfonts settle
        page.evaluate("document.fonts.ready")

        slides = page.query_selector_all(".slide")
        if not slides:
            raise RuntimeError("No .slide elements found — check the HTML was built with build_cipher.assemble()")

        for i, el in enumerate(slides, start=1):
            out_path = out_dir / f"{prefix}-{i:02d}.png"
            el.screenshot(path=str(out_path))
            print(f"shot {i}/{len(slides)} -> {out_path}")

        browser.close()

    return sorted(out_dir.glob(f"{prefix}-*.png"))


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python3 export_cipher.py <deck.html> <out_dir> <prefix>")
        sys.exit(1)
    export(sys.argv[1], sys.argv[2], sys.argv[3])
