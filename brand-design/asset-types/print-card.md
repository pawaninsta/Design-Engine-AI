# Asset Type — Print Card (tasting cards)

The Mystery Box tasting cards. Track: **engraved** (System A). Model: `recraft_v4_1`,
`model_type: "vector"`.

These are the most important assets in the repo that nobody thinks of as important: **they
define the engraved illustration system.** Every badge, seal, ornament and Vault marker is
derived from them. Reference files: `assets/print/tasting-cards/` (`1.png`, `3.png`).

> ⚠️ No spec sheet accompanies the existing cards. Stock weight, coating, dimensions and bleed
> are all **UNKNOWN** — the files are the only record. Everything below marked `stated` is
> direction, not specification.

---

## The composition — a template, not a one-off

1. **Ornamental frame** enclosing the whole card
2. **Crest** at the top — supporters flanking a central ornament, radiant star above
3. **Script name** — large connected script for the product (`Bourbon`)
4. **Slab subtitle** — spurred slab caps beneath (`MYSTERY BOX`)
5. **Attribution line** — small tracked caps (`BY WHISKEY LIBRARY`)
6. **Icon row** — small engraved objects: glass, cask, acorn
7. **Ribbon banner** at the foot carrying the claim
   (`CURATED · SINGLE BARREL · SMALL BATCH`)

**Swap the name, the icon row and the banner text. Keep the frame and the crest.** That is what
makes a series a series.

## Style rules

- **Gold on parchment**, or parchment line art on near-black. **Never a third colour.**
- **Line art only** — no fills, no gradients, no drop shadows, no faux embossing.
- **Consistent line weight across a set.** Mixed weights are what make engraved pastiche look
  fake, and it is the most common way this system goes wrong.
- **Earn the ornament.** A crest on a limited release means something; a crest on everything
  means nothing.

## Generating

Pass the palette as the API field, never as prose:

```
colors:           ["#B08D57", "#F3ECE0", "#1A1614", "#C6772F", "#5E1914"]
background_color: "#F3ECE0"        # parchment; "#1A1614" for the inverse
model_type:       "vector"
resolution:       "2k"
```

Lettering is allow-listed — engraved cards carry tracked caps and ribbon banners as part of the
form. Every string must be in `generation/approved-copy.json`.

**OCR is weak on fine engraved tracked caps.** `text-in-image.py` will often return `3`. Treat a
no-read as inconclusive and check by eye; treat a *confident wrong read* as a bounce.

## Print spec — **stated**

| Property | Value | Status |
|---|---|---|
| Resolution | 300 dpi at final size | stated, standard |
| Stock | **Uncoated.** Coated stock puts a sheen on parchment — the exact look this system is built against | stated |
| Colour mode | CMYK for press | stated — **no CMYK build for brass exists** |
| Dimensions | **UNKNOWN** — not recorded for the existing cards | gap |
| Bleed | **UNKNOWN** — per printer template | gap |

```bash
python3 scripts/spec-check.py <file> --physical 3.5x5in --print
```

## The line-weight problem

The engraved style is hairline by nature, and this is where it bites hardest. Fine lines that
look correct on screen at 2k can disappear or fill in on an uncoated stock, which absorbs ink
and spreads it.

**Minimum surviving line weight is unconfirmed** (`docs/UNKNOWNS.md` #5). Ask the printer, on
the real stock, before a run — not after.

## What was removed, and why

`2.png` (The Dragonslayer) was dropped in commit `231eda5` — not up to standard. Two cards
remain rather than three.

That is the discipline this repo runs on: **we delete our own work rather than ship it thin.**
The cards define a system, so a weak card lowers the bar for every badge derived from it.

## Before print

- [ ] Every string confirmed against a real source
- [ ] Line weights consistent across the whole set, checked at final size on the real stock
- [ ] Gold on parchment, or the inverse — no third colour
- [ ] No fills, gradients or shadows anywhere
- [ ] Frame and crest match the existing cards — it is a series
- [ ] The ornament is earned
- [ ] Dimensions and bleed confirmed with the printer, then **recorded here**
- [ ] Registered in `generation/ledger/`
