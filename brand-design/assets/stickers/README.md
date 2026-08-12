# Stickers

Owned sticker and badge artwork, generated through the **Higgsfield MCP** and filed as the
model returned it. Nothing here was hand-authored — see rule zero in
[`../../specs/image-generation-spec.md`](../../specs/image-generation-spec.md).

These follow **System B — Mascot Badge** in
[`../../brand/illustration-and-badges.md`](../../brand/illustration-and-badges.md). The defining
reference set is [`../../moodboard/reference/sticker-style/`](../../moodboard/reference/sticker-style/).

## How to generate one

**Model:** `gpt_image_2` · `quality: "high"` · `resolution: "2k"` · `aspect_ratio: "1:1"`

**Always pass an existing sticker as a style reference** via `medias` (role `image`). Upload it
with `media_upload` → `PUT` the bytes → `media_confirm`, then pass the returned `media_id`.
This is the single thing that keeps the set coherent — describing the style in words does not
work, and the first attempt at this set proved it by coming out as flat monoline engraving.

| Style reference to use | When |
|---|---|
| `wl-sticker-heroes-we-call-dad.png` | Default. Cream or coloured ring, classic badge. |
| `wl-sticker-bourbon-mystery-box.png` | Premium, dark, gold-keyline treatments. |

**Prompt skeleton** — keep every element, swap only the centre scene, ring colour and bottom arc:

> A round die-cut sticker badge in exactly the same illustration style as the reference image:
> full-colour cel-shaded cartoon vector illustration, bold clean outlines, rich warm shading,
> vintage Americana badge layout, thin gold keyline, clean white die-cut sticker border. Same
> mascot as the reference — a bald eagle in aviator sunglasses. A solid **[RING COLOUR]** outer
> ring carries arched lettering: across the TOP, in bold condensed serif capitals, `WHISKEY
> LIBRARY`; across the BOTTOM, arched, `[OCCASION]`. Small **[ORNAMENT]** icons separate the
> top and bottom lettering. Centre scene: **[SCENE]**. Spell the lettering exactly: `WHISKEY
> LIBRARY` and `[OCCASION]`.

## `brewzle-fest/`

Six round stickers for **Brewzle Fest**, branded Whiskey Library.

| File | Ring | Scene |
|---|---|---|
| `brewzle-fest-mystery-crate.png` | Near-black + heavy gold | Eagle opening a `WHISKEY LIBRARY` crate bursting with golden light, gold ribbon banner. **The most premium of the set** and the closest to the dark-luxe direction. |
| `brewzle-fest-bottle-library.png` | Forest green + gold | Eagle in front of a library bookshelf filled with bourbon bottles instead of books. **The most on-concept for the brand name.** |
| `brewzle-fest-festival-bar.png` | Cream | Eagle behind a festival bar pouring into a nosing glass, WL crate, striped tent at sunset. |
| `brewzle-fest-cheers-clink.png` | Navy | Two eagles clinking glasses, festival lanyard, stacked barrels. |
| `brewzle-fest-toast-bunting.png` | Charcoal | Eagle raising a glass behind a barrel, bunting and sunburst rays. |
| `brewzle-fest-barrel-rodeo.png` | Burnt orange | Eagle riding a rolling barrel rodeo-style at sunset. The loosest and funniest. |

## `brewzle-fest-diecut/`

Six **die-cut** stickers for Brewzle Fest — shaped silhouettes with a white contour border,
not round badges. This is a third look, distinct from both the mascot badge and the engraved
system: the visual language of bourbon-brand merch stickers. Light grounds, brass and sepia,
type-led.

| File | Shape | Style |
|---|---|---|
| `brewzle-fest-wordmark.png` | Contour-cut lettering | Arched heavy vintage bourbon serif, brass with a dark inline. The bourbon-logo-sheet look — reads instantly as a bottle brand. |
| `brewzle-fest-script.png` | Contour-cut lettering | Dimensional gold script with swashes and a ribbon. **The most eye-catching of the set.** |
| `brewzle-fest-rickhouse.png` | Scalloped plaque | Sepia pencil sketch of a rickhouse in a brass keyline frame. The distillery-souvenir look. |
| `brewzle-fest-barrel-head.png` | Rounded square | Brass woodcut of an oak barrel head, growth rings, type beneath. |
| `brewzle-fest-shield-sunset.png` | Notched shield | Flat outdoor-brand scene — stacked barrels, sunset, pines. |
| `brewzle-fest-bottle.png` | Bottle silhouette | Minimal flat bourbon bottle with a clean label. The quietest of the six. |

**Note:** none of these carry the Whiskey Library emblem — the brand is present as a wordmark
only. That is a deliberate open choice, not an oversight; adding the book-and-bottle emblem is
a one-line prompt change if you want it.

## Before these go to print

- [ ] `BREWZLE FEST` and `WHISKEY LIBRARY` are spelled correctly in all six — **verify once more
      at full size** before committing to a print run.
- [ ] `brewzle-fest-bottle-library.png` has illegible gibberish on the background bottle labels.
      Invisible at sticker size; fix or crop if it ever runs large.
- [ ] These are raster PNG at 2k. **For die-cutting, the printer needs a cut path** — either
      supply a separate vector contour or let the printer trace the circle.
- [ ] Confirm the mascot is cleared for use with the Brewzle Fest partnership.
- [ ] Add bleed per the printer's template.
