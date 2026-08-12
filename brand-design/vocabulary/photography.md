# Photographic Vocabulary

The named moves for the **photographic** track (`marketing_studio_image`). Each move carries the
exact **prompt fragment** it contributes, so a prompt is assembled rather than written. That is
the whole point: prose prompts drift to the model's defaults on the fifth generation of the
afternoon; named fragments do not.

Marks: **✅ verified** · **◐ adjacent** · **○ inferred**.

Full scene detail lives in `specs/scene-library.md`; this file is the machine-facing half.

---

## Scenes `[move:scene-*]`

A scene is a whole setting. Pick exactly one per plate.

### `scene-candlelit-cellar` ✅
> a bottle on a stone ledge in a low vaulted cellar, darkness receding beyond

Text-safe: lower third. Best for hero banners, Vault and allocated moments. The deepest falloff
we use — the reference point for what "candlelit cellar" means in the North Star sentence.

### `scene-brass-tray-leather` ✅
> a bottle and a nosing glass on a brushed brass tray set on worn leather

Text-safe: right third. Best for club / membership, the Cellar, gifting. The leather grain is
what the raking light is for — flatten the light and this scene has nothing left.

### `scene-barrel-head-macro` ✅
> tight on an aged oak barrel head, char and iron hoop visible, a bottle standing beside it

Text-safe: upper or lower third. Best for texture plates and provenance storytelling. The one
scene where the bottle may leave the frame entirely.

### `scene-library-wall` ✅
> a bottle on a shelf against a wall of bottles and leather-spined books receding into darkness

Text-safe: left or lower third. Best for the collector's-library hero and category pages. This
is the scene that most literally renders the North Star sentence — use it when the brand itself
is the subject rather than a product.

### `scene-open-country` ◐

> a bottle standing low in wild meadow grass and wildflowers, open country receding behind

Text-safe: upper third (the sky). Best for provenance, origin and seasonal storytelling.
**Adjacent — commissioned 2026-08-12, not yet proven.** Directly contradicts the *daylight
landscapes* and *folksy* entries in `out-of-play.md`; see `visual-lens.md` for the direction call
that opened it. The discipline that keeps this from reading farm-shop is **restraint of props**:
grass, weather and the bottle. No baskets, no gingham, no barn.

### `scene-bar-table-social` ◐

> hands and figures around a low table with filled nosing glasses, a warm bar interior beyond

Text-safe: upper third or one side. Best for membership, gifting and social occasions.
**Adjacent — commissioned 2026-08-12.** Faces stay partial, candid and out of the hero position;
the glasses and hands carry the shot. Descends from the Balvenie and Louis XIII board entries.

### `scene-tasting-ritual-table` ◐

> a tasting card, two nosing glasses and a pour arranged on a table, the shipper box soft and
> secondary behind

Text-safe: right third or upper third. Best for the Mystery Box experience, onboarding and
subscription storytelling. **Adjacent — commissioned 2026-08-12.** The whole point is that the
**box is not the hero** — it sits back, out of focus. The card and the glasses are the subject.
Descends from the Glenmorangie *Tale of Spices* board entry: a complex, warm, prop-rich still
life held together by one raking source.

**Scenes are deliberately few.** A new one earns its place after two plates that held up. Add
it to `specs/scene-library.md` and here, with all five fields.

The three ◐ scenes above are **on probation.** Each needs two plates that held up before it is
promoted, and each currently sits outside the North Star ground.

## Light `[move:light-*]`

Exactly one. Never two.

| Move | Fragment | Mark |
|---|---|---|
| `light-candle-low-close` | `single warm candle low and close, steep falloff into shadow` | ✅ |
| `light-lamp-raking-left` | `single warm lamp from the left, raking across the surface grain` | ✅ |
| `light-window-spill` | `a single high window throwing one warm shaft into a dark room` | ✅ |
| `light-overcast-soft-daylight` | `flat overcast daylight, soft and directionless, cool northern sky` | ◐ |
| `light-warm-bar-lamp` | `a single low warm bar lamp just out of frame, pooling on the table` | ◐ |
| `light-slatted-warm-rake` | `one warm source raked through a slatted screen, banding the back wall` | ◐ |

**Falloff is a requirement, not a mood.** The background must reach near-black at the frame
edges — that darkness *is* the text-safe zone. A plate that loses its falloff hasn't just lost
atmosphere, it has lost the place the copy lives.

Always append the falloff clause: `deep falloff, background reading near-black at the edges`.

## Surface & material `[move:surface-*]`

One or two. Three is clutter.

| Move | Fragment | Mark |
|---|---|---|
| `surface-aged-oak` | `aged oak with visible grain and wear` | ✅ |
| `surface-cellar-stone` | `cool cellar stone, worn and slightly damp-dark` | ✅ |
| `surface-worn-leather` | `worn leather with patina and creasing` | ✅ |
| `surface-brushed-brass` | `brushed brass, warm and softly reflective, not mirrored` | ✅ |
| `surface-amber-glass` | `amber glass catching the light` | ✅ |

Every fragment carries a wear cue on purpose. **Anything that reads freshly manufactured works
against the brand** — and "brushed, not mirrored" is doing real work against the wet-reflective
default.

## Camera `[move:cam-*]`

| Move | Fragment | Mark |
|---|---|---|
| `cam-bottle-hero-three-quarter` | `three-quarter view at label height, medium distance` | ✅ |
| `cam-tight-macro-texture` | `macro, tight on the material, shallow plane of focus` | ✅ |
| `cam-wide-establishing` | `wide establishing view, the bottle small in a large dark room` | ◐ |

`cam-wide-establishing` is **adjacent** — it follows from `scene-library-wall` and the editorial
restraint principle, but no plate has proven it. Mark it as adjacent if you use it.

## Subject

Always, without exception — *amended 2026-08-12 by Pawan:*

> **the real product, attached as reference media** (`medias`, role `image`), sourced from Shopify
> and referred to in the prompt as `from the reference image … exactly as supplied, unaltered`

**A blank or unbranded label is a failed plate.** Never deliver one. If you do not know which
bottle a plate should carry, **ask** — do not fall back to a blank.

The old rule's reason still holds and survives as a method: the model reproduces **display type**
reliably and **small type** never. So read the fine print on every candidate, and wherever the
label is legible at final size, **composite the real Shopify PNG back over the generated bottle**,
masked to its silhouette — keep the generated light, replace the drawn label.

`scripts/prompt-lint.py` now enforces this in both directions: it requires a reference-image
clause and **hard-fails on `unbranded` / `blank label`**.

## The frontier ◐

The two biggest holes in the whole visual system. Neither has a usable reference, found or
generated, and filling them is the highest-value generation work available.

- ◐ **`palette-in-the-wild-brass-on-black`** — a plate where brass on near-black is the subject
  rather than a by-product. Every found candidate was a green set and was cut.
- ◐ **`oxblood-reserve-moment`** — oxblood doing its Vault / allocated job in a photograph.
  Currently the colour exists only as a hex in a table.

## Anti-slop clauses — always appended

These are not optional garnish; they are the counterweight to the model's defaults.

> `matte surfaces, no sheen, no wet reflections, no rim light, one light source only`

Plus the standing negative from `generation/negatives.md`. See `vocabulary/out-of-play.md` for
why each of these exists.
