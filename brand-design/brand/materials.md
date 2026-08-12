# Materials & Substrates

What the brand is made of — in a photograph, and in the hand. Two halves: **depicted** materials
(what appears in generated imagery) and **physical** substrates and finishes (what a printer
actually runs).

> ⚠️ **The physical half is almost entirely unconfirmed.** No printer, dieline, substrate list
> or minimum order is on file. Everything below marked **stated** is direction, not a
> specification — do not hand it to a vendor as ours. See `docs/UNKNOWNS.md` #4 and #5.

Marks: **✅ verified** · **◐ adjacent** · **○ inferred** · **stated** (asserted here, not
confirmed with the source of truth).

---

## Depicted materials — what goes in frame

The brand's material palette. One or two per plate; three is clutter.

| Material | Reads as | The wear cue that makes it ours |
|---|---|---|
| **Aged oak** ✅ | Provenance, the cask, time | Visible grain, char, wear at the edges |
| **Brushed brass** ✅ | The accent made physical | Warm and *softly* reflective — never mirrored |
| **Worn leather** ✅ | The club, the library, the kept thing | Patina and creasing, raked by the light |
| **Cellar stone** ✅ | Below ground, cool, old | Worn, slightly damp-dark, uneven |
| **Amber glass** ✅ | The liquid, the warmth | Catching a single source, not lit from within |
| **Parchment / uncoated paper** ✅ | The engraved system, the card in the box | Visible fibre, matte, no sheen |

**The governing rule: anything that reads freshly manufactured works against the brand.** Wear
is not damage here — it is the evidence that the thing was kept rather than bought.

**Smoke or steam** is allowed and should look incidental. A deliberate smoke plume reads as a
product shot; a wisp reads as a room.

### The anti-gloss instruction

Image models default to glossy. This is the counterweight and it belongs in **every** prompt:

> `matte surfaces, no sheen, no wet reflections`

For brass specifically, `brushed, softly reflective, not mirrored` — brass is the one material
where the model will reach for a chrome finish and destroy the warmth.

## Physical substrates — what a printer runs

### Stickers **stated**

| Property | Direction | Status |
|---|---|---|
| Stock | Matte vinyl for durability; uncoated paper if the engraved system is the subject | **stated** — no vendor ruling |
| Finish | Matte. Gloss laminate fights the whole palette | **stated** |
| Cut | Round or contour die-cut, single closed path, own layer or spot colour | **stated** — printer's spec unknown |
| Border | White die-cut border is part of the mascot badge form | ✅ verified from the existing set |
| Bleed | Per the printer's template | **UNKNOWN** — no template on file |

**The live risk:** the engraved system is hairline by nature. Hairlines that hold at 2k *"will
thin out badly if scaled down hard"* — flagged in `assets/stickers/README.md` and never tested
against a real die. Minimum surviving line weight is `docs/UNKNOWNS.md` #5.

### Tasting cards ✅ / **stated**

Gold engraved line art on parchment ✅ — verified, the cards exist and define System A. Stock
weight, coating, dimensions and bleed are all **UNKNOWN**; the existing files are the only
record and no spec sheet accompanies them.

Uncoated is the direction — coated stock puts a sheen on parchment, which is precisely the look
the engraved system is built against.

### Packaging ◐

**No packaging exists yet.** Everything here is adjacent — provably producible, unproven, and it
should be treated as a proposal rather than a rule until something ships.

- ◐ **Uncoated natural kraft, not bleached.** The dark-luxe direction wants warmth. Note that
  every AI render of "kraft" comes back orange and over-saturated — check any concept render
  against a real swatch before believing it.
- ◐ **Interior flood colour** on an otherwise quiet exterior — the reveal happens at opening.
  Fits *"the bottle is the hero, we're the footnote."*
- ◐ **Soft-touch, emboss, foil, spot UV** — all unruled. Foil in particular needs a decision:
  it scuffs in transit and the failure is invisible until the customer opens the box.

**Do not present any of these to a vendor as a spec.** They are directions to price, not
choices we've made.

## Finish vocabulary

Words that mean something specific here, so a brief and a printer agree:

| Term | Means |
|---|---|
| **Uncoated** | No surface coating. Visible fibre. Ink sinks. The default intent. |
| **Matte laminate** | Protective film, no shine. Durable, still quiet. |
| **Gloss laminate** | Out of play for brand pieces — fights the palette and the material story. |
| **Soft-touch** | Velvet-feel laminate. Premium in the hand, ◐ unruled and not cheap. |
| **Foil stamp** | Metallic foil under heat. The obvious brass move, and the obvious scuff risk. |
| **Emboss / deboss** | Raised or recessed, no ink. Works with the engraved system; costs a die. |
| **Spot UV** | Gloss varnish in selected areas only. ◐ Unruled. |
| **Flood colour** | Solid ink across a whole surface — typically a box interior. ◐ |

## What to ask the printer

The list that closes most of `docs/UNKNOWNS.md` in one conversation:

1. Dieline templates for our sticker shapes and any box, with **their** bleed spec.
2. Minimum line weight that survives their die at final sticker size.
3. Litho vs digital threshold, minimum order, and **how far digital shifts warm** against litho.
4. CMYK build and nearest Pantone for **brass `#B08D57`** and **oxblood `#5E1914`** — on the
   actual stock, not a generic profile.
5. A printed proof on the real substrate before any run. Screen and press drift apart, and
   `brand/color-palette.md` values have never been proofed.
