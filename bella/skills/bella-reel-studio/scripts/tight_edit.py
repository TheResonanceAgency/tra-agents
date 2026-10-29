#!/usr/bin/env python
"""tight_edit.py - cut dead air, add jade-highlight captions, optional literal B-roll.

Takes a talking-head video (9:16, 1080x1920) plus a word-level transcript and writes an
edited MP4:
  * removes every silence >= --min-silence seconds (measured --rel-db under speaking level)
  * keeps joins to ~20 ms, snaps cuts to frames, J-cuts of 2 frames
  * alternates 1.0x / 1.15x framing on sentence-level cuts, optional 1.25x punch-in on a word
  * 2-3 word captions (never ending on a weak word), spoken word in jade
  * optional B-roll cutaway, darkened to 72 %, starting on a chosen word
  * loudnorm to -14 LUFS

Requires: ffmpeg + ffprobe on PATH, Python 3.9+. No other packages.

Example:
  python tight_edit.py --video reel.mp4 --words transcript.json --out reel_tight.mp4 \
      --fix "In=Instagram is" --punch-word growth \
      --broll clip.mp4 --broll-word Mosseri --broll-ss 9.0 --broll-crop 608:1080:750:0

--words is the JSON from `npx hyperframes transcribe` (a list of {text,start,end}, or an
object with a "words" list). Fix ASR misspellings of names with --fix "wrong=right"; a trailing
* matches any word starting that way, e.g. --fix "mos*=Mosseri" (ASR spells names differently
from run to run, so check the caption text after every render).
"""
import argparse, json, os, re, subprocess, sys, tempfile

WEAK = {'a', 'the', 'to', 'my', 'and', 'is', 'of', 'in', 'on', 'for', 'that', 'you', 'it',
        'as', 'can', 'so', 'its', "it's", 'be', 'are', 'at', 'an', 'or', 'by', 'with', 'your'}


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def duration(path):
    r = sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path])
    return float(r.stdout.strip())


def mean_volume(path):
    r = sh(['ffmpeg', '-i', path, '-af', 'volumedetect', '-vn', '-f', 'null', '-'])
    m = re.search(r'mean_volume: (-?[\d.]+) dB', r.stderr)
    return float(m.group(1)) if m else -20.0


def silences(path, noise_db, min_d):
    r = sh(['ffmpeg', '-i', path, '-af', f'silencedetect=noise={noise_db}dB:d={min_d}', '-vn', '-f', 'null', '-'])
    st = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', r.stderr)]
    du = [float(x) for x in re.findall(r'silence_duration: ([\d.]+)', r.stderr)]
    return list(zip(st, du))


def fmt(t):
    return '%d:%02d:%05.2f' % (t // 3600, t % 3600 // 60, t % 60)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--video', required=True)
    ap.add_argument('--words', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--fps', type=int, default=24)
    ap.add_argument('--min-silence', type=float, default=0.1)
    ap.add_argument('--rel-db', type=float, default=11.0, help='silence = this many dB under mean level')
    ap.add_argument('--pad', type=float, default=0.01, help='seconds of silence kept each side of a cut')
    ap.add_argument('--fix', action='append', default=[], help='"wrong=right" caption fix, repeatable')
    ap.add_argument('--font', default='Arial Black')
    ap.add_argument('--size', type=int, default=84)
    ap.add_argument('--margin-v', type=int, default=560, help='caption distance from bottom (y~1360)')
    ap.add_argument('--highlight', default='8FE000', help='jade #00E08F as BGR hex for ASS')
    ap.add_argument('--max-chars', type=int, default=15)
    ap.add_argument('--punch-word', help='1.25x punch-in on the shot containing this word')
    ap.add_argument('--broll', help='B-roll video file')
    ap.add_argument('--broll-word', help='word the B-roll starts on')
    ap.add_argument('--broll-ss', type=float, default=0.0, help='start second inside the B-roll file')
    ap.add_argument('--broll-len', type=float, default=2.0)
    ap.add_argument('--broll-crop', default='', help='w:h:x:y crop of the B-roll before scaling to 1080x1920')
    ap.add_argument('--no-loudnorm', action='store_true')
    a = ap.parse_args()

    src = os.path.abspath(a.video)
    out = os.path.abspath(a.out)
    work = tempfile.mkdtemp(prefix='tight_edit_')
    Q = 1.0 / a.fps
    J = 2 * Q

    D = duration(src)
    noise = round(mean_volume(src) - a.rel_db)
    sil = silences(src, noise, a.min_silence)

    keep, t = [], 0.0
    for s, d in sil:
        if s - t > 0.05:
            keep.append([t, s])
        t = s + d
    if D - t > 0.05:
        keep.append([t, D])
    snap = lambda x: round(x / Q) * Q
    keep = [[snap(max(0, s - a.pad)), snap(min(D, e + a.pad))] for s, e in keep]
    merged = [keep[0]]
    for k in keep[1:]:
        if k[0] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], k[1])
        else:
            merged.append(k)
    keep = [k for k in merged if k[1] - k[0] >= Q]
    n = len(keep)
    starts, o = [], 0.0
    for s, e in keep:
        starts.append(o)
        o += e - s
    total = o

    # words
    w = json.load(open(a.words, encoding='utf-8'))
    w = w['words'] if isinstance(w, dict) else w
    fixes = dict(x.split('=', 1) for x in a.fix)
    for x in w:
        key = x['text'].strip('.,?!:;')
        for bad, good in fixes.items():
            hit = key.lower().startswith(bad[:-1].lower()) if bad.endswith('*') else key.lower() == bad.lower()
            if hit:
                x['text'] = x['text'].replace(key, good)

    def tl(sec):
        for (s, e), a0 in zip(keep, starts):
            if s - 0.02 <= sec < e + 0.02:
                return a0 + max(0.0, sec - s)
        for (s, e), a0 in zip(keep, starts):
            if sec < s:
                return a0
        return total

    # framing: switch 1.0 / 1.15 only on sentence-level cuts (gap >= 0.2 s)
    zoom = [1.0]
    for i in range(n - 1):
        gap = keep[i + 1][0] - keep[i][1]
        zoom.append(zoom[-1] if gap < 0.2 else (1.15 if zoom[-1] == 1.0 else 1.0))

    def find(word):
        for x in w:
            if x['text'].lower().strip('.,?!:;') == word.lower():
                return x
        return None

    punch_t = None
    if a.punch_word and find(a.punch_word):
        punch_t = tl(find(a.punch_word)['start'])

    f = []
    for i, (s, e) in enumerate(keep):
        vs = s + (J if i > 0 else 0)
        ve = e + (J if i < n - 1 else 0)
        z = zoom[i]
        if punch_t is not None and starts[i] <= punch_t < starts[i] + (e - s):
            z = 1.25
        cw, ch = int(round(1080 / z / 2) * 2), int(round(1920 / z / 2) * 2)
        f.append(f"[0:v]trim={vs:.4f}:{ve:.4f},setpts=PTS-STARTPTS,crop={cw}:{ch}:(iw-{cw})/2:(ih-{ch})*0.2,"
                 f"scale=1080:1920:flags=lanczos,setsar=1,fps={a.fps}[v{i}]")
        f.append(f"[0:a]atrim={s:.4f}:{e:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,"
                 f"afade=t=out:st={e - s - 0.01:.4f}:d=0.01[a{i}]")
    f.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[bv][ba0]')
    f.append('[ba0]anull[ba]' if a.no_loudnorm else '[ba0]loudnorm=I=-14:TP=-1.5:LRA=7[ba]')
    last = 'bv'
    inputs = ['-i', src]
    if a.broll and a.broll_word and find(a.broll_word):
        bt = tl(find(a.broll_word)['start'])
        crop = f'crop={a.broll_crop},' if a.broll_crop else ''
        f.append(f"[1:v]trim={a.broll_ss}:{a.broll_ss + a.broll_len},setpts=PTS-STARTPTS+{bt:.3f}/TB,{crop}"
                 f"scale=1080:1920,lutrgb=r=val*0.72:g=val*0.72:b=val*0.72,fps={a.fps}[b0]")
        f.append(f"[bv][b0]overlay=enable='between(t,{bt:.3f},{bt + a.broll_len:.3f})':eof_action=pass[ov]")
        last = 'ov'
        inputs += ['-i', os.path.abspath(a.broll)]
    f.append(f'[{last}]ass=cap.ass[fv]')

    # captions: 2-3 words, <= max-chars, never end on a weak word
    norm = lambda x: x['text'].upper().strip('.,?!:;')
    chunks, i = [], 0
    while i < len(w):
        cur = [w[i]]
        i += 1
        while (i < len(w) and len(cur) < 3
               and len(' '.join(norm(x) for x in cur + [w[i]])) <= a.max_chars
               and cur[-1]['text'].rstrip()[-1] not in '.?!'):
            cur.append(w[i])
            i += 1
        while len(cur) > 1 and cur[-1]['text'].lower().strip('.,?!:;') in WEAK:
            i -= 1
            cur.pop()
        chunks.append(cur)
    hdr = (
        '[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n'
        '[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,'
        'Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,'
        'MarginL,MarginR,MarginV,Encoding\n'
        f'Style: Cap,{a.font},{a.size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,7,2,2,60,60,{a.margin_v},1\n\n'
        '[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n')
    rows = []
    for c in chunks:
        for j, x in enumerate(c):
            s = tl(x['start'])
            e = tl(c[j + 1]['start']) if j + 1 < len(c) else tl(x['end']) + 0.12
            e = max(e, s + 0.12)
            txt = ' '.join(('{\\c&H%s&}%s{\\c&HFFFFFF&}' % (a.highlight, norm(y)) if k == j else norm(y))
                           for k, y in enumerate(c))
            rows.append([s, e, txt])
    rows.sort(key=lambda r: r[0])
    for k in range(len(rows) - 1):          # never stack two caption lines
        if rows[k][1] > rows[k + 1][0]:
            rows[k][1] = max(rows[k + 1][0], rows[k][0] + 0.05)
    with open(os.path.join(work, 'cap.ass'), 'w', encoding='utf-8') as fh:
        fh.write(hdr + '\n'.join(f'Dialogue: 0,{fmt(s)},{fmt(e)},Cap,,0,0,0,,{t}' for s, e, t in rows) + '\n')
    with open(os.path.join(work, 'fc.txt'), 'w') as fh:
        fh.write(';\n'.join(f))

    cmd = (['ffmpeg', '-v', 'error', '-y'] + inputs +
           ['-filter_complex_script', 'fc.txt', '-map', '[fv]', '-map', '[ba]', '-shortest',
            '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out])
    r = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    print(f'ok: {out}')
    print(f'segments {n}, {D:.1f}s -> {total:.1f}s, silence threshold {noise} dB')
    print('framing', zoom)
    print(f'work files: {work}')


if __name__ == '__main__':
    main()
