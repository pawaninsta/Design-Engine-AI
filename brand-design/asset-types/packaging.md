# Asset Type — Packaging

> ⚠️ **No packaging exists yet.** Everything here is **◐ adjacent** — provably producible,
> unproven — or **stated**. There is no dieline, no substrate list, no vendor and no minimum
> order on file. This document is a place to brief and price from, **not a spec**. Nothing here
> has been made, so nothing here has been learned the hard way yet.

The Mystery Box is the live case. Direction: `brand/materials.md`, `brand/visual-north-star.md`.

---

## The governing principle

**The bottle is the hero; the package is the footnote.** Editorial restraint applies here more
than anywhere — the package performs once, at opening, and then gets out of the way.

Where there is a choice between adding an element and removing one, remove.

## Direction ◐

- ◐ **Uncoated natural kraft, not bleached.** Warmth, visible fibre, matte.
  **Every AI render of "kraft" comes back orange and over-saturated** — check any concept render
  against a real swatch before believing it.
- ◐ **Interior flood colour** on an otherwise quiet exterior. The reveal happens at opening;
  the outside stays restrained. This is the single most on-brand packaging move available and it
  costs one extra flood pass.
- ◐ **Engraved system for any ornament** — gold on kraft, line art only, the same rules as the
  tasting cards. Earn the ornament.
- ◐ **Foil, emboss, soft-touch, spot UV** — all **unruled**. Each needs a deliberate decision,
  not a drift.

**Foil in particular needs deciding before anything is quoted:** it is the obvious brass move,
and it scuffs in transit. The failure is invisible until the customer opens the box, which makes
it the worst kind — you find out from a photograph on the internet.

## The mark on packaging

- Lockup: **`emblem-wordmark-stacked` (`3`)** — the boldest form, per
  `brand/logo-and-marks.md`. Resolve through `assets/manifest.json`.
- Placed from the master. **Never generated, never redrawn, never re-typeset.**
- Clear space: at minimum the height of the book emblem, all four sides.
- Print master is `3.pdf`. Note the emblem-only lockup (`8`) has **no `.pdf`** — export one
  before using it alone (`docs/UNKNOWNS.md` #12).

## Concept renders

A generated render of a box is **concept work**. It is labelled concept, kept internal, and
**never shipped to a customer-facing surface as though it were a real product** (hard rule 2).

The moment a render of a box that does not exist appears on the site, we are depicting a product
we cannot ship.

## Print spec — every row is a question, not an answer

| Property | Needs |
|---|---|
| Dieline | The vendor's template. We have none. |
| Substrate | Uncoated natural kraft ◐ — weight and grade unspecified |
| Bleed | Per vendor template — **UNKNOWN** |
| Colour | CMYK build + nearest Pantone for **brass** and **oxblood** — **neither exists** |
| Print process | Litho vs digital threshold **unknown**; digital shifts warm by an unknown amount |
| Minimum order | **Unknown** |
| Finishes | Foil / emboss / soft-touch / spot UV — all unruled, none priced |

## If someone asks for packaging today

The honest answer is: we can **brief and concept** it, and we cannot **spec** it.

1. Concept the structure and the reveal, labelled clearly as concept.
2. Take `brand/materials.md`'s five questions to a printer.
3. Write the answers into `visual-lens.md` and close the `docs/UNKNOWNS.md` rows.
4. **Then** write the real spec into this file, replacing the ◐ marks with verified numbers.

Do not let a concept render become the spec by default. That is how a brand ends up with a box
that was designed by whatever the image model felt like doing that afternoon.

## Legal note

If packaging carries the product rather than accompanying it, mandated elements — ABV, net
contents, government warning, importer info — are **hard requirements with fixed minimum sizes,
and no design decision overrides them.** Get the exact list from a compliance source and put it
here verbatim. **Do not reconstruct it from memory.** It is not currently recorded anywhere in
this repo.
