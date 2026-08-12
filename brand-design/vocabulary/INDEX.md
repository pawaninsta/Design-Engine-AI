# Vocabulary Index — the in-play move list

The compact catalogue. Injected every turn by `.claude/hooks/ds-context.py`. Every prompt slot
is filled from a **named move below**, referenced as `[move:<id>]`. A prompt with no `[move:]`
tag was built freehand and `scripts/prompt-lint.py` will flag it.

Marks: **✅ verified** (shipped, file on record) · **◐ adjacent** (producible, unproven — the
frontier) · **○ inferred** (a guess from category norms; treat as thin).

---

## Tracks

| Track | Model | Text rendered? | Detail |
|---|---|---|---|
| **photographic** | `marketing_studio_image` | **Never** | `vocabulary/photography.md` |
| **engraved** (System A) | `recraft_v4_1`, `model_type: "vector"` | Allow-listed | `vocabulary/illustration.md` |
| **mascot** (System B) | `gpt_image_2` + style reference | Allow-listed, required | `vocabulary/illustration.md` |

Never mix engraved and mascot in one composition.

## Scenes — photographic `[move:scene-*]`

| Move | Setting | Text-safe zone | Mark |
|---|---|---|---|
| `scene-candlelit-cellar` | Stone ledge in a low vaulted cellar, darkness beyond | Lower third | ✅ |
| `scene-brass-tray-leather` | Bottle + glass on a brushed brass tray on worn leather | Right third | ✅ |
| `scene-barrel-head-macro` | Tight on an oak barrel head, bottle on or beside it | Upper or lower third | ✅ |
| `scene-library-wall` | Shelf against a wall of bottles and books receding into dark | Left or lower third | ✅ |

Scenes are deliberately few. Four used consistently look like a brand; twelve used once each
look like stock. A new scene earns its place after two plates that held up.

## Light `[move:light-*]`

| Move | What it is | Mark |
|---|---|---|
| `light-candle-low-close` | Single candle, warm, low and close. Steepest falloff we use. | ✅ |
| `light-lamp-raking-left` | Warm lamp from the left, raking across grain and texture. | ✅ |
| `light-window-spill` | One high window throwing a warm shaft into a dark room. | ✅ |

**One source. Always.** A second fill flattens the image and kills the cellar — the single most
common way a plate goes wrong.

## Surface & material `[move:surface-*]`

`surface-aged-oak` ✅ · `surface-cellar-stone` ✅ · `surface-worn-leather` ✅ ·
`surface-brushed-brass` ✅ · `surface-amber-glass` ✅

Tactile, worn, patinated. Anything that reads freshly manufactured works against the brand.
Detail and the anti-gloss instruction: `brand/materials.md`.

## Composition `[move:comp-*]`

| Move | What it is | Mark |
|---|---|---|
| `comp-millesima-stack` | Eyebrow → Playfair headline → subline → brass chevron. Nothing else. | ✅ |
| `comp-text-safe-lower-third` | Lower third held clear for live copy. | ✅ |
| `comp-text-safe-right-third` | Right third held clear. | ✅ |
| `comp-text-safe-left-third` | Left third held clear. | ✅ |
| `comp-gradient-scrim` | Dark-to-transparent gradient under the text stack. Never a solid panel. | ✅ |
| `comp-card-label-bottom-left` | Card labels bottom-left with a brass chevron, every card. | ✅ |
| `comp-brass-underline-one-word` | Brass underline on **one** key word in a headline. | ✅ |
| `comp-negative-space-majority` | Most of the frame is quiet. Where there's a choice, remove. | ✅ |

**No boxed buttons.** The chevron is the call to action.

## Engraved — System A `[move:eng-*]`

`eng-ornamental-frame` ✅ · `eng-crest` ✅ · `eng-script-name` ✅ · `eng-slab-subtitle` ✅ ·
`eng-attribution-line` ✅ · `eng-icon-row` ✅ · `eng-ribbon-banner` ✅

Gold on parchment, or parchment on near-black. Never a third colour. Line art only — no fills,
gradients, shadows or faux embossing. Consistent line weight across a set.

## Mascot badge — System B `[move:masc-*]`

| Move | What it is | Mark |
|---|---|---|
| `masc-round-badge` | Round badge, white die-cut border, solid ring + thin gold keyline. | ✅ |
| `masc-top-arc-wordmark` | `WHISKEY LIBRARY` arced across the **top**. The constant. | ✅ |
| `masc-bottom-arc-occasion` | The occasion or short tagline arced across the bottom. The variable. | ✅ |
| `masc-ring-ornaments` | Two small ornaments left and right, separating top from bottom lettering. | ✅ |
| `masc-center-scene` | The eagle doing something specific to the occasion. | ✅ |
| `masc-sunburst-rays` | Warm radiating rays behind the centre scene. | ✅ |

The mascot is **a bald eagle in aviator sunglasses holding a glass of bourbon** — a specific
character, not a style. Pass an existing sticker as a style reference; don't describe it.

## Palette — by name, never hex

North Star (imagery): `dark-chrome` · `brass` · `oxblood` *(Vault/trophy/allocated only)* ·
`parchment` · `cellar-stone` · `amber` *(photographic, never a UI fill)*.
Figma (UI only): see `references/figma-extract/design-system-tokens.md`.

## The frontier ◐

Producible, not yet done. Propose from here when asked for something new.

- ◐ **Brass-on-black palette in the wild** — no usable reference exists, found or generated.
- ◐ **Oxblood reserve moment** — same. These two are the biggest holes in the system.
- ◐ **Parchment-on-near-black engraved inverse** — stated in the rules, never shipped.
- ◐ **Mascot badge in the dark-luxe register** — `wl-sticker-bourbon-mystery-box.png` is the
  closest existing step toward it.

## Out of play

Named with the reason for each in `vocabulary/out-of-play.md`. Read it before generating.
Headlines: glossy 3D render · fake bokeh · wet reflective floor · centre-framed symmetry ·
second light source · **flat colour panels** · **pastel gradients** · **daylight landscapes** ·
**cool grey sets** · baked-in text on photographic plates · boxed buttons · garish discount
badges.
