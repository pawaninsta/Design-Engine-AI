# Asset Type — Web Imagery

Photographic plates for the site. Track: **photographic**. Model: `marketing_studio_image`.

The governing constraint is not aesthetic: **every image reserves a text-safe zone for the live
overlay.** Copy is never baked into the frame. That is what makes one scene reusable across
campaigns, locales and price points — and it is the single rule most likely to be broken by a
generated image if it isn't stated explicitly in the prompt.

---

## Placements

| Placement | Ratio | Min width | Weight budget | Text-safe zone |
|---|---|---|---|---|
| Hero / full-bleed banner | 16:9 | 2400 px | ~500 KB | Lower third |
| Mobile hero | 4:5 | 1400 px | ~300 KB | Lower third |
| Card / tile | 4:5 or 1:1 | 1200 px | ~250 KB | Bottom-left label area |
| Texture / material plate | 1:1 | 1600 px | ~400 KB | Not required |

```bash
python3 scripts/spec-check.py <file> --placement hero
```

**Mobile takes priority over desktop when the scale has to give.** Weight budgets are stated,
not measured against a real performance target — confirm against the site's actual budget before
treating them as binding.

## The overlay it has to carry

Per `brand/composition-and-overlays.md`, the frame must accommodate, in layout:

1. **Eyebrow** — Inter, all-caps, tracked out, small
2. **Headline** — Playfair Display, large, short
3. **Subline** — Inter, one line where possible
4. **Chevron** — a brass `›`

**No boxed buttons.** The chevron is the call to action.

A **dark-to-transparent gradient scrim** sits under the stack — a gradient, never a solid panel.
If you can see where it ends, it is too strong.

Card labels sit **bottom-left with a brass chevron**, on every card. Consistent placement is
what makes a grid read as a system rather than a collection.

## What the text-safe zone actually requires

Not "mostly clear". **Genuinely clear** — no bottle shoulder, no bright highlight, no busy
texture intruding.

The zone comes from the lighting, not from cropping: steep falloff to near-black at the frame
edges *creates* the place the copy lives. A plate that loses its falloff hasn't just lost
atmosphere, it has lost the overlay. Lighting and legibility are the same requirement here.

State the position explicitly in every prompt — `[move:comp-text-safe-lower-third]` and the
matching clause.

## Non-negotiables

- **Real bottle, attached as reference media.** Never a blank label (hard rule 2, amended
  2026-08-12). Composite the real PNG back wherever the label is legible at final size.
- **No text of any kind in the frame** (hard rule 3). Not a headline, not a price, not a badge.
- **Near-black background** — not grey, not brown.
- **One warm light source.** A second fill flattens the image and kills the cellar.
- Scene chosen from `specs/scene-library.md`, not invented fresh.

## The logo, when it appears

Over the darkest, quietest part of the frame or over the scrim — **never over the bottle or the
label**. Clear space of at least the emblem's height. Below ~120 px wide, emblem only. Placed
from `assets/manifest.json`, never generated.

## Partner marks on brand pages

Fixed height, generous clear space, one placement — so a page of them reads as a curated shelf
rather than logo soup. **Never restyled or recoloured by us.** All sixteen we hold are
dark-on-white; a dark-luxe page needs knocked-out versions that must be **requested from each
supplier** (`decisions/0004`).

## Which system

Imagery follows the **North Star** — near-black, brass, parchment — until
`brand/system-reconciliation.md` is closed. UI around the image follows the **live Figma
tokens**. Say which one you are in, every time.

## Accepting a plate

- [ ] Text-safe zone genuinely clear, in the stated position
- [ ] No invented text, labels or watermarks anywhere in the frame
- [ ] Background actually reads near-black at the edges
- [ ] Single light source — no second fill sneaking in
- [ ] Would sit beside the plates in `moodboard/approved/` without looking foreign
- [ ] `check-all.py` clean; `text-in-image.py` returns `0`, not `3`
- [ ] Ratio and weight match the placement
- [ ] Filed with a kebab-case name and a ledger row
