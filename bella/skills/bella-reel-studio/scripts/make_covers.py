#!/usr/bin/env python
"""make_covers.py - build Reel cover images (1080x1920) with a hook over a dark scrim.

Needs Pillow:  pip install pillow

hooks.json is a list like:
  [{"id": "A", "frame": "frame_a.png", "text": "INSTAGRAM IS BUILDING FOR YOUR TV", "highlight": ["YOUR", "TV"]},
   {"id": "B", "frame": "frame_b.png", "text": "HE SAID NO TO LONG VIDEO. NOW: 90 MINUTES.", "highlight": ["90", "MINUTES."]}]

Pull clean frames (no burned captions) with:
  ffmpeg -ss 12.0 -i video_without_captions.mp4 -frames:v 1 frame_a.png

Keep text inside the middle 4:5 band (y 285 to 1635) so the profile-grid crop does not cut it.
"""
import argparse, json, os, sys
from PIL import Image, ImageDraw, ImageFont

FONTS = ['C:/Windows/Fonts/ariblk.ttf', '/System/Library/Fonts/Supplemental/Arial Black.ttf',
         '/Library/Fonts/Arial Black.ttf', '/usr/share/fonts/truetype/msttcorefonts/Arial_Black.ttf',
         'C:/Windows/Fonts/impact.ttf']


def load_font(path, size):
    for p in ([path] if path else []) + FONTS:
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    sys.exit('No bold font found. Pass --font /path/to/font.ttf')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hooks', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--font')
    ap.add_argument('--size', type=int, default=92)
    ap.add_argument('--jade', default='00E08F')
    ap.add_argument('--text-bottom', type=int, default=1560, help='y where the text block ends')
    a = ap.parse_args()
    W, H = 1080, 1920
    jade = tuple(int(a.jade[i:i + 2], 16) for i in (0, 2, 4))
    F = load_font(a.font, a.size)
    os.makedirs(a.out, exist_ok=True)
    base = os.path.dirname(os.path.abspath(a.hooks))
    for h in json.load(open(a.hooks, encoding='utf-8')):
        frame = h['frame'] if os.path.isabs(h['frame']) else os.path.join(base, h['frame'])
        im = Image.open(frame).convert('RGB').resize((W, H))
        sc = Image.new('L', (1, H), 0)
        px = sc.load()
        for y in range(H):
            px[0, y] = int(255 * (0 if y < 820 else min(0.80, (y - 820) / 740 * 0.80)))
        im = Image.composite(Image.new('RGB', (W, H), (6, 10, 8)), im, sc.resize((W, H)))
        d = ImageDraw.Draw(im)
        lines, cur = [], []
        for word in h['text'].split():
            if cur and d.textlength(' '.join(cur + [word]), font=F) > 900:
                lines.append(cur)
                cur = [word]
            else:
                cur.append(word)
        lines.append(cur)
        lh = int(a.size * 1.22)
        y = a.text_bottom - lh * len(lines)
        hl = set(h.get('highlight', []))
        for ln in lines:
            wt = sum(d.textlength(x + ' ', font=F) for x in ln) - d.textlength(' ', font=F)
            x0 = (W - wt) / 2
            for word in ln:
                d.text((x0, y), word, font=F, fill=jade if word in hl else (255, 255, 255),
                       stroke_width=6, stroke_fill=(0, 0, 0))
                x0 += d.textlength(word + ' ', font=F)
            y += lh
        path = os.path.join(a.out, f"cover_{h.get('id', 'X')}.png")
        im.save(path)
        print(path, f'({len(lines)} lines)')


if __name__ == '__main__':
    main()
