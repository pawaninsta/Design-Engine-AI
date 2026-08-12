# Illustration, Badges & Stickers

We own **two** illustration systems. They look nothing alike, they both work, and the mistake
is mixing them — not having both. Each has a job.

> **Artwork is generated, never hand-authored.** Every badge, sticker, seal and ornament comes
> out of the Higgsfield MCP. Nobody hand-writes SVG for a brand asset. See rule zero in
> [`../specs/image-generation-spec.md`](../specs/image-generation-spec.md).

| | System A — Engraved | System B — Mascot Badge |
|---|---|---|
| **Looks like** | Fine-line banknote etching, gold on parchment | Full-colour cel-shaded cartoon, bold outlines |
| **Feels** | Rare, allocated, quiet, premium | Warm, funny, collectable, human |
| **Job** | Product, packaging, provenance | Merch, community, seasonal, events |
| **Lives on** | Tasting cards, Vault markers, packaging | Round stickers, festivals, holidays, drops |
| **Reference** | [`../assets/print/tasting-cards/`](../assets/print/tasting-cards/) | [`../assets/stickers/`](../assets/stickers/) |
| **Model** | `recraft_v4_1`, `model_type: "vector"` | `gpt_image_2`, high quality, with a style reference |

**Never mix them in one composition.** An engraved crest inside a cartoon badge reads as a
mistake, in both directions.

---

## System A — Engraved (gold on parchment)

**Vintage engraved line art.** Fine-line etching in the manner of a banknote or an old label
plate: heraldic lions rampant, wheat and oak sprigs, acorns, a nosing glass, a cask, a radiant
star, scrolled corner frames, and a ribbon banner carrying small tracked caps.

Monoline and drawn, never filled and never shaded. A single warm gold on a warm cream ground —
the same brass-and-parchment pair as the palette, which is why it sits naturally beside the
identity.

**The repeatable composition**, read off the tasting cards:

1. **Ornamental frame** enclosing the whole card.
2. **Crest** at the top — supporters flanking a central ornament, star above.
3. **Script name** — a large connected script for the product name (`Bourbon`).
4. **Slab subtitle** — spurred slab caps beneath it (`MYSTERY BOX`).
5. **Attribution line** — small tracked caps (`BY WHISKEY LIBRARY`).
6. **Icon row** — small engraved objects: glass, cask, acorn.
7. **Ribbon banner** at the foot carrying the claim
   (`CURATED · SINGLE BARREL · SMALL BATCH`).

Swap the name, the icon row and the banner text; keep the frame and the crest.

**Rules** — gold on parchment or parchment on near-black, never a third colour · line art only,
no fills, gradients, shadows or faux embossing · consistent line weight across a set · earn the
ornament, the same discipline oxblood gets in [color-palette.md](color-palette.md).

---

## System B — Mascot Badge (full colour, round)

**A bald eagle in aviator sunglasses, holding a glass of bourbon.** He is the mascot, he is
consistent, and he is the reason the stickers get kept rather than binned. Full-colour
cel-shaded cartoon illustration with bold clean outlines and rich warm shading — Americana
badge art, not engraving.

**The repeatable composition:**

1. **Round badge** with a clean white die-cut sticker border.
2. **Outer ring**, solid — charcoal, navy, forest green, burnt orange or cream — with a thin
   gold keyline.
3. **`WHISKEY LIBRARY`** arched across the **top** of the ring in bold condensed serif caps.
   Always. This is the constant.
4. **The occasion** arched across the **bottom** — the event name, or a short tagline
   (`DUCKS & DRAMS`, `HOLIDAY POUR · 2025`, `RAISE A GLASS TO THE LEGENDS WE CALL DAD`).
5. **Two small ornaments** at the left and right of the ring separating top from bottom
   lettering — glasses, barrels, stars, oak leaves, wheat.
6. **Center scene** — the eagle mascot doing something specific to the occasion, with warm
   sunburst rays, barrels, a `WHISKEY LIBRARY` crate, or bunting behind him.

**Rules** — `WHISKEY LIBRARY` always arcs the top · the mascot stays recognisably the same
character across the whole set · warm palette, rich shading, never flat · the tagline is short
enough to arc cleanly · occasion-led, so each sticker has a reason to exist.

**Generating one** — pass an existing sticker as a style reference rather than describing the
style in words. It is the single thing that keeps the set coherent.

---

## Relationship to the icon set

The redesign scope calls for a **more premium icon set** as its one planned change throughout.
That is UI iconography — navigation, cart, account, filters — and it must stay simple, legible
and functional at 16–24 px. **Neither system above can do that job.**

Keep all three separate and let them rhyme: UI icons take the *warmth and weight* of the
engraved style — a slightly heavier stroke, softened terminals, brass on dark — without taking
its ornament, and nothing of the mascot at all. Engraved is for product moments, the mascot is
for merch, and the icon set is for the interface.
