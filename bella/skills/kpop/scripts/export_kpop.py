"""
Export a kpop carousel HTML file (built by build_kpop.py) into
Instagram-ready 1080x1350 PNGs, one per slide.

Usage:
    python export_kpop.py <input.html> <output_dir> <total_slides>

Sandbox note: if Chromium fails to launch with a libXdamage.so.1 error and
apt-get isn't available (no root), check for pre-staged libs at
/tmp/debs/extracted/usr/lib/x86_64-linux-gnu and export LD_LIBRARY_PATH to
point at it before rerunning — see SKILL.md Phase 5.
"""
import asyncio
import sys
from pathlib import Path
from playwright.async_api import async_playwright

VIEW_W, VIEW_H = 420, 525
SCALE = 1080 / VIEW_W


async def export_slides(input_html, output_dir, total_slides):
    input_html = Path(input_html)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(
            viewport={"width": VIEW_W, "height": VIEW_H},
            device_scale_factor=SCALE,
        )
        html_content = input_html.read_text(encoding="utf-8")
        await page.set_content(html_content, wait_until="networkidle")
        await page.wait_for_timeout(3000)

        await page.evaluate("""() => {
            document.querySelectorAll('.ig-header,.ig-dots,.ig-actions,.ig-caption')
                .forEach(el => el.style.display='none');
            const frame = document.querySelector('.ig-frame');
            frame.style.cssText = 'width:420px;height:525px;max-width:none;border-radius:0;box-shadow:none;overflow:hidden;margin:0;';
            const viewport = document.querySelector('.carousel-viewport');
            viewport.style.cssText = 'width:420px;height:525px;overflow:hidden;position:relative;';
            document.body.style.cssText = 'padding:0;margin:0;display:block;overflow:hidden;';
        }""")
        await page.wait_for_timeout(500)

        for i in range(total_slides):
            await page.evaluate("""(idx) => {
                const track = document.getElementById('ct');
                track.style.transition = 'none';
                track.style.transform = 'translateX(' + (-idx * 420) + 'px)';
            }""", i)
            await page.wait_for_timeout(400)
            out_path = output_dir / f"slide_{i+1:02d}.png"
            await page.screenshot(
                path=str(out_path),
                clip={"x": 0, "y": 0, "width": VIEW_W, "height": VIEW_H}
            )
            print(f"exported {out_path}")
        await browser.close()


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python export_kpop.py <input.html> <output_dir> <total_slides>")
        sys.exit(1)
    asyncio.run(export_slides(sys.argv[1], sys.argv[2], int(sys.argv[3])))
