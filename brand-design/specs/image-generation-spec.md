# Image Generation Spec

How we generate owned imagery so that every plate looks like it came from the same brand.

---

## Rule zero — visual assets are generated, never hand-authored

**No one hand-writes an asset. Not SVG markup, not CSS shapes, not a drawn approximation, not
"a quick placeholder."** Every logo, sticker, badge, seal, icon, illustration and photographic
plate in this repo is produced through the **Higgsfield MCP** and filed as the model returned
it.

This applies to people and to AI assistants working in this repo. If you are an assistant and
you find yourself about to emit `<svg>` for a brand asset, stop — that is the failure mode this
rule exists to prevent. Hand-authored vector art does not match the engraved style, does not
match the palette, and quietly becomes a fake brand asset the moment someone reuses it.

**The only correct path is a Higgsfield generation call.** Written direction, prompts, indexes
and briefs are ours to write. Artwork is not.

---

## Models

| Job | Model | Notes |
|---|---|---|
| Photographic plates, bottle-in-scene, hero imagery | `marketing_studio_image` | Product/marketing photography. Accepts reference media. |
| Stickers, badges, seals, engraved illustration, icons | `recraft_v4_1`, `model_type: "vector"` | Generates vector-style artwork directly. Accepts a `colors` palette and `background_color` — pass the brand hexes. |

For vector work, always pass the palette explicitly rather than describing it in words:

```
colors:           ["#B08D57", "#F3ECE0", "#1A1614", "#C6772F", "#5E1914"]
background_color: "#1A1614"   (or "#F3ECE0" for the parchment inverse)
```

## Photography — the prompt formula

Every prompt is assembled from the same six parts, in this order:

1. **Medium** — `photorealistic editorial spirits photography`
2. **Subject** — the **real product**, attached as reference media from Shopify. Never a blank
   label (hard rule 2, amended 2026-08-12). If you don't know which bottle, ask.
3. **Background** — `dark near-black background`
4. **Light** — `single warm directional light source`
5. **Materials** — some of `oak, brass, leather, amber glass, cellar stone`
6. **Reserve** — `reserve a text-safe zone in the lower third` (or `on the right`, etc.)

Then always append the negative constraints:

> `no text, no logos, no watermark, no lettering, no labels`

## Base prompt

```
Photorealistic editorial spirits photography. An unbranded bottle with a blank label
standing on aged oak, against a dark near-black background. Single warm directional light
from the left, deep falloff into shadow. Brushed brass and worn leather in frame, amber
glass catching the light. Composition reserves a clear, uncluttered text-safe zone in the
lower third. No text, no logos, no watermark, no lettering.
```

Swap the scene clause for any entry in [scene-library.md](scene-library.md) and the rest of
the prompt stays fixed. That fixed remainder is what produces consistency across plates.

## Non-negotiables

- **Real bottles, always.** Attach the Shopify product image. A blank label is a failed plate.
  Display type reproduces; small type does not — composite the real PNG back where it's legible.
- **Never generate text.** Not headlines, not prices, not badges. All copy is live overlay.
- **Text-safe zone is stated explicitly** in every prompt, or the model will fill the frame.
- **Near-black background**, not grey and not brown.
- **One light source.** Multiple sources flatten the image and kill the cellar feel.

## Aspect ratios

| Use | Ratio |
|---|---|
| Hero / full-bleed banner | 16:9 |
| Card / tile | 4:5 or 1:1 |
| Mobile hero | 4:5 |
| Texture / material plate | 1:1 |

## After generation

Owned plates land in [`../moodboard/approved/`](../moodboard/approved/) and get
an index entry there. Anything that becomes a locked, reusable brand asset moves to
`../assets/`.
