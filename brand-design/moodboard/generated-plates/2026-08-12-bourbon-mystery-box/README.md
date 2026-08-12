# Bourbon Mystery Box — 2026-08-12

Six 16:9 plates showcasing the Bourbon Mystery Box, each built to carry one value proposition
from the BMB landing page.

## Source correction — the box we were using was the wrong box

Every earlier BMB plate used the Shopify featured image
(`BourbonMysteryBox.png`): a plain cream corrugated carton reading `WHISKEY LIBRARY / BOURBON
MYSTERY BOX`. **That is not the product.** All four BMB Shopify products carry only that one
image between them.

The real box is on the landing page —
`whiskeylibrary.com/cdn/shop/t/164/assets/mystery-bourbon-box.webp`: a cream presentation box
with a **deep oxblood top band and side**, a **gold clasp and seal**, a debossed **corn-stalk
illustration**, reading **"The Mystery Bourbon Box"** in a dark serif. Saved to
`../../reference/product-bmb/`.

**This matters beyond accuracy.** Cream + oxblood + gold on near-black *is* the North Star
palette. It also settles the open question from the ritual set: those plates were flagged for
drifting into oxblood, which `brand/color-palette.md` reserves for Vault / allocated only. They
weren't drifting — **the product is oxblood.** Oxblood in Mystery Box imagery is correct by
construction, and the palette rule needs an explicit carve-out for BMB packaging.

## The plates

| Plate | Look | Value proposition | Copy zone |
|---|---|---|---|
| `BMB1-arch-box-allocated-16x9.png` | Macallan arch | *"Rare bourbon you can't find at your local liquor store"* — the allocated/premium register | Left ~45% |
| `BMB2-ledge-box-delivered-16x9.png` | Bellvini ledge | *"Delivered free to your door, monthly"* — newly arrived, set down in the light | Right ~35% |
| `BMB3-ritual-open-box-card-16x9.png` | Warm social | *"A monthly ritual you genuinely look forward to"* — open box, tasting card, glasses | Left third |
| `BMB4-unboxing-hands-lid-16x9.png` | Warm social | *"The thrill of unboxing rare bourbons"* — hands lifting the lid, bottles in tissue. **Strongest of the six.** | Right ~40% |
| `BMB5-arch-lineup-value-16x9.png` | Macallan arch | *"Every box is worth more than you pay"* — five bottles as a collection on stepped plinths | Upper third |
| `BMB6-ledge-lineup-curation-16x9.png` | Bellvini ledge | *"Only the top 6% of what we taste is selected"* — the curated line-up | Left ~40% |

Bottle line-up sourced from the landing page's own hero cutout (`bourbon-collectors-mobile.jpg`):
Four Roses · Doc Holliday · Angel's Envy · Moonlight Mayhem · Found North Goldfinch.

## What reproduced and what did not

**The box came back right on every plate** — `The Mystery Bourbon Box` legible and correctly
spelled, corn stalks intact, oxblood band and gold clasp correct. That is the display-type rule
holding: the box name is set large, so it survived.

**Two things did not:**

1. **Partner bottle labels garble**, as always — `15 STARS` → `PERF GRED SRIRIER`,
   Frey Ranch → `SRAACLT PLIGONAS`, `SINGLE BARREL` → `SINGLE BABBEL`. These are **third-party
   trademarks being misrepresented**, which makes the composite step mandatory here rather than
   optional. Do not publish any of these at a size where a partner label is readable.
2. **The gold clasp seal reads mirrored** on BMB1, BMB2 and BMB4 — `WHISKEY LIBRARY` reversed.
   Small, but it is our own mark.

## Gates

6/6 BOUNCE `palette-check` (expected — these are cream/oxblood/clay, not brass-on-near-black).
5/6 BOUNCE `text-in-image`, all from label and box text. `spec-check` PASS on ratio for all six.

## Note for `approved-copy.json`

The box renders **"The Mystery Bourbon Box"**. `generation/approved-copy.json` lists
`MYSTERY BOX`, `BOURBON` and `BY WHISKEY LIBRARY`, but not that exact string in that order. It is
real printed packaging rather than generated lettering, so it isn't a rule-3 violation — but the
approved-copy file should carry it so the checker stops flagging the real product.
