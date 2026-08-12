# Prompt Grammar

**Never freehand a prompt.** Free prose regresses to the model's defaults — you get twelve
images that don't look like siblings, and each one is individually defensible. A structured
grammar whose slots are filled from named vocabulary does not drift.

Two rules make it work:

1. **Every slot value is drawn from a named move** in `vocabulary/`, cited as `[move:<id>]`. A
   prompt with no `[move:]` tag was built freehand and `scripts/prompt-lint.py` will say so.
2. **The FINISH slot is mandatory.** It is the anti-slop lever — image models default to glossy,
   and an explicit material read is the single most effective correction available. It has to be
   in every prompt or it won't happen.

Three tracks, three grammars. Pick the track first; it decides the model, the slots and whether
lettering is allowed at all.

| Track | Model | Lettering |
|---|---|---|
| **photographic** | `marketing_studio_image` | **Never** |
| **engraved** | `recraft_v4_1`, `model_type: "vector"` | Allow-listed |
| **mascot** | `gpt_image_2` + style reference | Allow-listed, and required |

---

## Track P — photographic

```
[move:scene-*] [move:light-*] [move:surface-*] [move:cam-*] [move:comp-text-safe-*]

MEDIUM     photorealistic editorial spirits photography
SUBJECT    an unbranded bottle with a blank label — ALWAYS, no exceptions
SCENE      the scene fragment, from vocabulary/photography.md
LIGHT      exactly one source fragment + `deep falloff, background near-black at the edges`
SURFACE    one or two material fragments
CAMERA     the camera fragment
PALETTE    brand colour NAMES only — never hex
FINISH     matte surfaces, no sheen, no wet reflections, no rim light, one light source only
RESERVE    the text-safe zone, with its position stated explicitly
NEGATIVE   generation/negatives.md → standing + photographic
```

### Assembled example

```
[move:scene-candlelit-cellar] [move:light-candle-low-close] [move:surface-cellar-stone]
[move:cam-bottle-hero-three-quarter] [move:comp-text-safe-lower-third]

Photorealistic editorial spirits photography. An unbranded bottle with a blank label on a
stone ledge in a low vaulted cellar, darkness receding beyond. Single warm candle low and
close, steep falloff into shadow, background reading near-black at the edges. Cool cellar
stone, worn and slightly damp-dark. Three-quarter view at label height, medium distance.
Warm brass and amber tones against near-black. Matte surfaces, no sheen, no wet reflections,
no rim light, one light source only. Composition reserves a clear, uncluttered text-safe zone
in the lower third.

Negative: no text, no lettering, no words, no labels, no logos, no watermark, no signature,
no rim light, no lens flare, no bokeh balls, no wet reflective floor, no second light source,
no glossy 3D render, no centred symmetry.
```

Everything after the scene clause is **fixed**. That fixed remainder is what produces
consistency across plates — swap only the bracketed moves.

---

## Track E — engraved vector

```
[move:eng-*] (several — the composition is built from stacked moves)

MEDIUM     vintage engraved line art, fine-line banknote etching
STRUCTURE  the eng-* fragments in order: frame → crest → name → subtitle → attribution
           → icon row → ribbon banner
LINE       monoline, consistent weight, no fills, no gradients, no shadows, no faux emboss
COLOUR     passed as the `colors` API field, NOT described in prose
GROUND     background_color — dark-chrome, or parchment for the inverse
LETTERING  only strings present in generation/approved-copy.json
NEGATIVE   generation/negatives.md → standing + engraved
```

**Colour goes in the API field, not the prompt:**

```
colors:           ["#B08D57", "#F3ECE0", "#1A1614", "#C6772F", "#5E1914"]
background_color: "#1A1614"          # or "#F3ECE0" for the parchment inverse
model_type:       "vector"
resolution:       "2k"
```

Hex is correct **there** and a lint failure in prose. Passing the palette explicitly is what
keeps a set matching; describing it in words is not.

---

## Track M — mascot badge

```
[move:masc-*] (several) + a STYLE REFERENCE image

STYLE_REF  an existing sticker — THE most important input. Not optional.
BADGE      round badge, clean white die-cut sticker border
RING       solid ring colour + thin gold keyline
TOP_ARC    WHISKEY LIBRARY — always, in bold condensed serif caps
BOTTOM_ARC the occasion or short tagline
ORNAMENTS  two small ornaments left and right of the ring
SCENE      the eagle mascot doing something specific to the occasion
BACKDROP   warm sunburst rays / barrels / a WHISKEY LIBRARY crate / bunting
FINISH     rich warm cel shading, bold clean outlines, never flat
LETTERING  every string must be in generation/approved-copy.json — spelling is a hard gate
NEGATIVE   generation/negatives.md → standing + mascot
```

**The style reference is the whole trick.** Describing the style reproduces the style but not
the *character*, and a drifting mascot reads as a knock-off of our own set.

| Purpose | File |
|---|---|
| Default anchor | `moodboard/reference/sticker-style/wl-sticker-heroes-we-call-dad.png` |
| Premium end | `moodboard/reference/sticker-style/wl-sticker-bourbon-mystery-box.png` |

Never reference `wl-sticker-engraved-portrait.png` or `wl-sticker-logo-on-black.png` — they are
System A and an identity sticker, and they pull the generation off-system.

### Before generating a mascot badge

- [ ] The **occasion** is named. No occasion means the brief is incomplete — ask.
- [ ] Every string to be rendered is in `approved-copy.json`, spelled as it will appear.
- [ ] The bottom arc is short enough to arc cleanly. Two lines is the ceiling.
- [ ] A style reference is attached.

---

## The pipeline

`/generate-asset` runs this end to end. The short version:

1. **Intake** — asset, placement, occasion. Pull the placement spec from `asset-types/`.
2. **Check `generation/recipes/`** — has a proven recipe already solved this? Use it.
3. **Load** — `vocabulary/INDEX.md`, the palette, the relevant board. **Look at the reference
   images**, don't just read about them.
4. **Compose** from the grammar above. Named slots only.
5. **`prompt-lint`** — the pre-spend gate. Fix and re-lint until clean.
6. **Generate a small batch** — variants, not one shot.
7. **Mechanical checks** — `palette-check`, `text-in-image`, `spec-check`.
8. **`visual-review` agent** — views survivors against the in-play board.
9. **Post-process** — `remove_background` / `upscale_image` / `reframe` per the placement spec.
10. **Register** in `generation/ledger/YYYY-MM.md`.
11. **If it shipped and worked → `/promote-recipe`.**

Step 11 is the compounding loop and it is what makes this a brain rather than a wrapper. After
thirty generations you are mostly running proven recipes with one slot swapped — cheaper, and
far more consistent.

## Writing a slot value that isn't in the vocabulary

Don't, on a normal job. If the work genuinely needs a move that doesn't exist:

1. Name it and mark it **◐ adjacent** — provably producible, unproven.
2. Add it to the relevant `vocabulary/` file with its fragment.
3. Say so in the receipt. An adjacent move is a claim, not a fact.
4. If it ships and holds up, promote it to ✅ **verified** with the file as evidence.

That is how the vocabulary grows without drifting.
