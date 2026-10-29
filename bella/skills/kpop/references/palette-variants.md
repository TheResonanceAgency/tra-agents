# kpop palette variants

Default is black-and-white editorial + jade (see SKILL.md). These two
alternates were built and compared side-by-side before locking the default —
keep them available for clients whose brand identity calls for something
other than TRA's house jade.

## Variant: photocard (saturated K-pop idol aesthetic)

Use when the client wants a bolder, more "album cover" feel than editorial
magazine cover — higher energy, younger audience, more Gen Z.

```
photo filter:     saturate(1.25) contrast(1.08) brightness(1.03)   [keep color, don't grayscale]
scrim:            linear-gradient(180deg, rgba(15,4,20,0.05) 0%, rgba(15,4,20,0.05) 30%,
                     rgba(30,4,30,0.55) 60%, rgba(15,2,18,0.92) 86%, rgba(10,0,14,0.97) 100%),
                   linear-gradient(200deg, rgba(255,45,149,0.30) 0%, transparent 45%),
                   linear-gradient(20deg, rgba(120,60,255,0.18) 0%, transparent 40%)
accent:           #FF2D95 (hot pink) — kicker, keywords, rings, signature ring
optional frame:   inset 24px border, inset 0 0 0 1px rgba(255,45,149,0.35),
                   0 0 80px rgba(255,45,149,0.15) — a thin holographic-feeling
                   frame around the whole slide, use sparingly (hook/CTA only)
```

## Variant: brand-color match

Use when the carousel is a direct client deliverable and the client's own
brand color should carry the accent instead of TRA jade — keeps the asset
feeling native to their feed rather than TRA-branded.

```
photo filter:     saturate(0.92) contrast(1.03)   [keep photo in color, slightly desaturated]
scrim:            linear-gradient(180deg, rgba(10,6,6,0.10) 0%, rgba(10,6,6,0.08) 30%,
                     rgba(20,6,6,0.55) 60%, rgba(12,4,4,0.93) 86%, rgba(8,2,2,0.98) 100%),
                   linear-gradient(200deg, rgba(ACCENT_RGB,0.20) 0%, transparent 45%)
accent:           pull from the client's actual brand color (e.g. Peach & Lily's
                   coral #FF6A5C) — kicker, keywords, signature ring
```

To swap variants, pass a different `photo_filter` / `overlay` / `accent color`
set into `photo_slide()` in `scripts/build_kpop.py` — the function signature
takes these as parameters precisely so palette can flex per client without
touching the base template.
