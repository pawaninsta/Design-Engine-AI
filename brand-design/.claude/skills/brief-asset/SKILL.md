---
name: brief-asset
description: Write a brief for a visual asset that a human will make — a designer, an agency, a printer, or a packaging vendor. Use when the work is being commissioned rather than generated. Produces a brief that states which system it is in, what is fixed, what is open, and how the work will be accepted.
---

# Brief an asset

A brief that doesn't say **which system** the work is in is a brief that will come back wrong.
That is the single most common failure here, because the North Star and the live Figma tokens
are still two different systems.

---

## 1. Decide, and state, the system

| Work | System | Why |
|---|---|---|
| Imagery, packaging, print, stickers, badges | **North Star** — near-black, brass, parchment | Imagery is where the direction is least contested |
| UI, web build, components | **Live Figma tokens** — light, black-and-orange | It is what actually ships today |

**Never leave this implied.** See `brand/system-reconciliation.md` for the open conflicts, and
say plainly that the values are starting values until the Brand Style Guide locks them.

## 2. Send the standing pack

Per `specs/briefing-checklist.md`, every brief carries these five:

1. `brand/visual-north-star.md` — the one sentence
2. `brand/do-and-dont.md` — the fastest way to be wrong
3. `brand/composition-and-overlays.md` — the overlay system
4. `references/figma-extract/design-system-tokens.md` — the actual numbers
5. `brand/system-reconciliation.md` — **and say which system this piece is in**

Plus, by job type:

| Job | Also send |
|---|---|
| Anything carrying the identity | `brand/logo-and-marks.md` + the manifest entry and master file |
| Badges, seals, stickers, packaging | `brand/illustration-and-badges.md`, `asset-types/sticker.md` |
| Print of any kind | `brand/materials.md`, the relevant `asset-types/*.md` |
| Photography | `brand/photography-and-imagery.md`, `specs/scene-library.md` |

## 3. State the constraints that are actually fixed

- Mobile first; desktop follows.
- No animations.
- The new PDP is the reference to match.
- Journey, funnel, quiz logic, subscription flow, SEO and age gate are **off-limits**.
- Brass carries every CTA, price and chevron — nothing else does.
- Oxblood is Vault / trophy / allocated, or absent.
- No boxed buttons on the homepage — text plus a brass chevron.
- Text is live, never baked into an image.

## 4. Be honest about what is NOT decided

This is what separates a brief from a wish. Pull from `docs/UNKNOWNS.md` and state it plainly:

- **Body typeface is unresolved three ways** (Inter / Satoshi / Inter). Do not let a vendor pick
  one silently, and do not hand over a Satoshi file — its licence is unchecked.
- **No CMYK or Pantone build exists for brass or oxblood.** Anything printed from hex is a
  guess. Ask the printer to build and proof them.
- **No dieline, bleed spec, substrate list or minimum order is on file.** Print numbers in
  `asset-types/` are **stated, not confirmed** — ask, don't assert.
- **Minimum line weight that survives the die is untested** — critical for the engraved system,
  which is hairline by nature.

A vendor who knows what's open will ask the right question. One who doesn't will guess, and you
will find out at the proof.

## 5. Never ask a vendor to do these

- **Recreate, redraw or re-typeset the mark.** Send the master from `assets/manifest.json`.
- **Recolour or knock out a partner's trademark.** Request those from the supplier who owns
  them (`decisions/0004`).
- **Set a third party's wordmark from our generated artwork.** Generated lettering is a
  placeholder; it is not a licensed typeface.

## 6. State how the work will be accepted

Give the acceptance criteria **in the brief**, not after. From `specs/briefing-checklist.md`:

- Uses tokens, not hardcoded values
- Brass carries every CTA, price and chevron — nothing else
- Oxblood only on Vault / trophy / allocated, or not at all
- No boxed buttons on the homepage
- Text is live, never baked in
- Playfair headlines have room to breathe
- Passes `brand/do-and-dont.md` line by line

For print, add the numbers from `asset-types/` and say they will be checked with
`scripts/spec-check.py`.

## 7. Ask the printer the five questions

If the job touches print, this list closes most of `docs/UNKNOWNS.md` in one conversation —
see `brand/materials.md`:

1. Dieline templates and **their** bleed spec.
2. Minimum line weight that survives their die at final size.
3. Litho vs digital threshold, minimum order, and how far digital shifts warm.
4. CMYK build and nearest Pantone for brass `#B08D57` and oxblood `#5E1914`, on the real stock.
5. A printed proof on the real substrate before any run.

**Write the answers into `visual-lens.md` and close the UNKNOWNS rows.** That is the whole
point of asking.
