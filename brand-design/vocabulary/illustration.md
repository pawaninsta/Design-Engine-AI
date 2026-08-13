# Illustration Vocabulary — two systems

We own **two** illustration systems. They look nothing alike, they both work, and the mistake is
mixing them — not having both. Direction lives in `brand/illustration-and-badges.md`; this file
is the machine-facing half, with the prompt fragment each move contributes.

**Hard rule 6: never mix them in one composition.** An engraved crest inside a cartoon badge
reads as a mistake, in both directions.

| | System A — Engraved | System B — Mascot Badge |
|---|---|---|
| Looks like | Fine-line banknote etching, gold on parchment | Full-colour cel-shaded cartoon, bold outlines |
| Feels | Rare, allocated, quiet, premium | Warm, funny, collectable, human |
| Job | Product, packaging, provenance | Merch, community, seasonal, events |
| Model | `recraft_v4_1`, `model_type: "vector"` | `gpt_image_2`, high quality, **with a style reference** |
| Output | True vector `.svg` — die-cuttable | Raster `.png` |
| Reference | `assets/print/tasting-cards/` | `moodboard/reference/sticker-style/` |

---

# System A — Engraved `[move:eng-*]`

**Vintage engraved line art, gold on parchment.** Banknote or old label plate: heraldic lions
rampant, wheat and oak sprigs, acorns, a nosing glass, a cask, a radiant star, scrolled corner
frames, a ribbon banner in small tracked caps.

Monoline and drawn. **Never filled, never shaded.** One warm gold on a warm cream ground — the
same brass-and-parchment pair as the palette, which is why it sits naturally beside the identity.

## The moves — read off the tasting cards

| Move | Fragment | Mark |
|---|---|---|
| `eng-ornamental-frame` | `a scrolled ornamental engraved frame enclosing the whole composition` | ✅ |
| `eng-crest` | `a heraldic crest at the top, supporters flanking a central ornament, radiant star above` | ✅ |
| `eng-script-name` | `a large connected engraved script name at the centre` | ✅ |
| `eng-slab-subtitle` | `spurred slab capitals beneath the script name` | ✅ |
| `eng-attribution-line` | `a small tracked-caps attribution line` | ✅ |
| `eng-icon-row` | `a row of small engraved objects — nosing glass, cask, acorn` | ✅ |
| `eng-ribbon-banner` | `an engraved ribbon banner at the foot carrying small tracked caps` | ✅ |

**The template:** swap the name, the icon row and the banner text. Keep the frame and the crest.
That is how a series stays a series.

## Rules

- Gold on parchment, **or** parchment line art on near-black. Never a third colour.
- Line art only — no fills, gradients, drop shadows or faux embossing.
- **Consistent line weight across a set.** Mixed weights are what make engraved pastiche look
  fake.
- **Earn the ornament.** A crest on a limited release means something; a crest on everything
  means nothing — the same discipline oxblood gets.

## Generating

Pass the palette explicitly as `colors` rather than describing it in words:

```
colors:           ["#B08D57", "#F3ECE0", "#1A1614", "#C6772F", "#5E1914"]
background_color: "#1A1614"    (or "#F3ECE0" for the parchment inverse)
```

Hex belongs **here**, in a structured API field — not in prose. A hex in the prompt text is
still a lint failure.

## Frontier ◐

- ◐ **`eng-inverse-on-near-black`** — parchment line art on near-black. Stated in the rules,
  never shipped. The obvious next step and it costs one generation to prove. *First candidate
  produced 2026-08-13 (the 42×17 table banner, `assets/print/table-banner/`) — still ◐ until it
  ships and holds up; see ledger 2026-08.*

---

# System B — Mascot Badge `[move:masc-*]`

**A bald eagle in aviator sunglasses, holding a glass of bourbon.** He is the mascot, he is
consistent, and he is the reason the stickers get kept rather than binned.

Full-colour cel-shaded cartoon with bold clean outlines and rich warm shading — Americana badge
art, not engraving.

## The moves — read off the nine existing stickers

| Move | Fragment | Mark |
|---|---|---|
| `masc-round-badge` | `a round badge with a clean white die-cut sticker border` | ✅ |
| `masc-solid-ring` | `a solid outer ring with a thin gold keyline` | ✅ |
| `masc-top-arc-wordmark` | `WHISKEY LIBRARY arced across the top of the ring in bold condensed serif caps` | ✅ |
| `masc-bottom-arc-occasion` | `the occasion arced across the bottom of the ring` | ✅ |
| `masc-ring-ornaments` | `two small ornaments at left and right of the ring separating the lettering` | ✅ |
| `masc-center-scene` | `the eagle mascot at the centre, doing something specific to the occasion` | ✅ |
| `masc-sunburst-rays` | `warm sunburst rays radiating behind the centre scene` | ✅ |

## Rules

- **`WHISKEY LIBRARY` always arcs the top.** Never the bottom, never the centre. This is the
  constant that makes the set a set.
- The bottom arc is **the variable** — occasion, event, or short tagline.
- **The mascot stays recognisably the same character** across the whole set.
- Ring colour is a variable: cream, charcoal, navy, forest green, burnt orange. Thin gold
  keyline, white die-cut border.
- Warm palette, rich shading, **never flat**.
- **Occasion-led.** Every sticker has a reason to exist. A brief with no occasion is incomplete.
- Short taglines arc best. Two-line bottom arcs are the ceiling, not the target.

## Generating — the one thing that matters

**Pass an existing sticker as a style reference rather than describing the style in words.** It
is the single thing that keeps the set coherent. Describing the style reproduces the style but
not the *character*, and a drifting mascot reads as a knock-off of our own set.

| Purpose | File |
|---|---|
| Default anchor | `moodboard/reference/sticker-style/wl-sticker-heroes-we-call-dad.png` |
| Premium / dark-luxe end | `moodboard/reference/sticker-style/wl-sticker-bourbon-mystery-box.png` |

**Do not** use `wl-sticker-engraved-portrait.png` or `wl-sticker-logo-on-black.png` as style
references — they are System A and an identity sticker respectively, and they will pull the
generation off-system.

## Lettering is a hard gate

The wordmark and the occasion are **rendered by the model**, which makes spelling a live risk —
six stickers shipped reading `BRUZO FEST` before anyone confirmed the festival is **Brewzle
Fest**. Every string goes in `generation/approved-copy.json` before generation, and
`scripts/text-in-image.py` OCRs the result against it.

Where a third party has an official wordmark, generated type is a **placeholder only** — re-set
it in licensed type before print.

## Frontier ◐

- ◐ **`masc-dark-luxe-register`** — the mascot badge pushed toward the dark-luxe palette.
  `wl-sticker-bourbon-mystery-box.png` (deep green, heavy gold keyline) is the closest existing
  step and the natural place to start.
