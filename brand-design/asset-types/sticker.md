# Asset Type — Sticker

> ⚠️ **Print numbers here are `stated`, not confirmed with a vendor.** No printer, dieline
> template, substrate list or minimum order is on file (`docs/UNKNOWNS.md` #4, #5). Use these to
> brief and to sanity-check; do **not** present them to a printer as our spec. Ask the five
> questions in `brand/materials.md` and replace this block with real numbers.

Two sticker systems, and they are not interchangeable.

| | **Mascot badge** (System B) | **Engraved** (System A) |
|---|---|---|
| Looks like | Full-colour cel-shaded cartoon | Fine-line gold-on-parchment etching |
| Job | Merch, community, seasonal, events | Product, provenance, Vault markers |
| Model | `gpt_image_2` + **style reference** | `recraft_v4_1`, `model_type: "vector"` |
| Output | Raster `.png` | True vector `.svg` — die-cuttable |
| Track | `mascot` | `engraved` |

**Never mix them in one sticker** (hard rule 6).

---

## Mascot badge — the form

Read off the nine existing stickers in `moodboard/reference/sticker-style/`.

1. **Round badge**, clean white die-cut border.
2. **Solid outer ring** — cream, charcoal, navy, forest green or burnt orange — with a thin gold
   keyline. Ring colour is a **variable**.
3. **`WHISKEY LIBRARY` arcs the top.** Always. Never the bottom, never the centre.
4. **The occasion arcs the bottom** — the variable. Short taglines arc best; two lines is the
   ceiling, not the target.
5. **Two small ornaments** at left and right of the ring, separating top from bottom lettering.
6. **Centre scene** — the eagle mascot doing something specific to the occasion.

**Every sticker is occasion-led.** No occasion means the brief is incomplete — ask.

## Lettering — the expensive rule

The wordmark and the occasion are **rendered by the model**, so spelling is a live risk. Six
stickers shipped reading `BRUZO FEST` before anyone confirmed the festival is **Brewzle Fest**.

- Every string goes in `generation/approved-copy.json` **before** generation, spelled as it will
  appear, verified against a real source.
- `scripts/text-in-image.py` OCRs the result — but **arced ring lettering defeats OCR**. It
  returns `3` (inconclusive) on most badges. That is not a pass: a human or the visual-review
  agent must read the lettering off the image, character by character.
- Where a third party has an official wordmark, generated type is a **placeholder only**.
  Re-set it in licensed type before print — a generated glyph set is not a licensed typeface.

## Co-branding

A partner's mark is **never generated** — same rule as our own (hard rule 1). Reserve a
cartouche in the composition and composite the supplied file.

If the partner hasn't supplied a file, the co-branded sticker does not exist yet. Do not
approximate it. Whether we co-brand as a dual mark or a single mark with a guest cartouche is
an open question (`docs/UNKNOWNS.md`) — and it will be answered by the first sticker whether or
not anyone decides it deliberately.

## Print spec — **stated**

| Property | Value | Status |
|---|---|---|
| Shape | Round, or contour die-cut | ✅ verified from the existing set |
| Border | White die-cut border | ✅ part of the mascot form |
| Resolution | **300 dpi at final size** — the real gate | stated, standard |
| Typical size | 3 in → 900 px minimum; 4 in → 1200 px | stated |
| Colour mode | RGB for digital proof; CMYK for press | stated — **no CMYK build exists for brass or oxblood** |
| Stock | Matte vinyl for durability; uncoated paper for the engraved look | stated |
| Finish | **Matte.** Gloss laminate fights the whole palette | stated |
| Cut path | Single closed path, own layer or spot colour, to the printer's spec | stated |
| Bleed | Per the printer's template | **UNKNOWN — no template on file** |

The current stickers are **1080 × 1080 px** = 360 dpi at 3 in (fine) but only 270 dpi at 4 in
(**too soft**). Check the intended physical size, not just the pixel count:

```bash
python3 scripts/spec-check.py <file> --placement sticker --physical 3x3in --print
```

## The live risk on the engraved track

The engraved style is hairline by nature. Hairlines that hold at 2k **"will thin out badly if
scaled down hard"** — flagged in `assets/stickers/README.md` and never tested against a real
die. Minimum surviving line weight is `docs/UNKNOWNS.md` #5 and it is a genuine blocker for
engraved stickers, not a detail.

## Before anything goes to print

- [ ] Every rendered string confirmed against a real source — **read it letter by letter**
- [ ] Third-party names: official wordmark obtained, or generated type flagged as placeholder
- [ ] Partner marks composited from supplied files, never generated
- [ ] `check-all.py` run; every `3` resolved by eye, not assumed
- [ ] 300 dpi at the **actual** final size
- [ ] Cut contour is a single closed path on its own layer
- [ ] Bleed added per the printer's template
- [ ] Line weights checked at final size, not at 2k
- [ ] Occasion is real — the sticker has a reason to exist
- [ ] The two systems are not mixed
- [ ] Registered in `generation/ledger/`

## Out of system

Assets that are neither mascot badge nor engraved belong to **no defined track** — no vocabulary
move, no checker track, no approved-copy policy applies. Do not invent a track to accommodate
them. Either the look becomes sanctioned with its own moves and gates, or it does not exist.
Log it in `docs/UNKNOWNS.md` and decide deliberately.
