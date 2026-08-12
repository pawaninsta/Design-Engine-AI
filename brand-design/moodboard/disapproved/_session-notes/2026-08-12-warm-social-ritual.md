# Warm social & ritual — 2026-08-12 (second pass)

Rebuilt after the first people/ritual set was rejected as **"too muted"** and **"heavily
AI-generated"**. Three changes, all from `visual-lens.md`:

1. **Real bottles on every plate** — hard rule 2 was amended this session; blank labels are now a
   hard lint failure. WhistlePig 10, Peerless Small Batch, Dark Arts Empyrean II, all attached
   from Shopify.
2. **Warmth and saturation pushed back up.** Restraint is *few props, well lit* — not *drained*.
   Single source and deep falloff kept; amber, gold and bronze allowed to be rich.
3. **Anti-AI staging**: off-angle seats, faces cropped at the frame edge, hands favoured, real
   fabric (satin, mustard knit, raw silk), marble and brass and dark chocolate.

Reference on every call: `moodboard/reference/hero-mood/3200x1800-TBV_Scotchtober.avif` (Balvenie),
named by the team as the target. Tasting cards are **on the table** as asked, from
`assets/print/tasting-cards/1.png`.

| Plate | Product | Copy zone | Verdict |
|---|---|---|---|
| `W5-card-social-tasting-peerless-16x9.png` | Peerless | Left ~40% | **Best of the set.** Real laughter, satin and knit, card and glasses on the table, bottle real. |
| `W2-over-shoulder-satin-peerless-16x9.png` | Peerless | Right ~30% | **Strongest anti-AI staging.** Over-shoulder, no full faces, real hands and skin. |
| `W4-card-on-table-whistlepig-16x9.png` | WhistlePig 10 | Right ~35% | Best *composition* of the ritual set — but see the misspelling below. |
| `W1-marble-table-four-whistlepig-16x9.png` | WhistlePig 10 | Upper third | Warm and rich, but still reads a little posed. |

## Rejected

`_rejected/W3-hands-passing-glass-darkarts.REJECTED-substituted-product.png` — **do not use.**
The Dark Arts bottle was not reproduced; the model substituted an invented blue-label Scotch
reading `…CLE MALY SCOTCH WHISKY / Dreatero / …ENNIE`, which is Balvenie trade dress bleeding in
from the style reference. A substituted product is worse than a wrong label — it is a different
brand on our plate.

## The one that needs fixing before use

**`W4` renders our own name wrong.** The tasting card reads **`BY WITHSKEY LIBRARY`** — an
inserted `T` — at display size, plus a garbled ribbon (`CORATED · CINGLE BANDEL · SMAL RATAN`
against the real `CURATED · SINGLE BARREL · SMALL BATCH`). `W5`'s card is garbled in the ribbon
too (`SAAKOH · RUNLY SUNEE, INTS ROCK`).

This is the `BRUZO FEST` failure repeating in a new place. **The card must be composited, not
generated** — it is a flat rectangle on a table, which is the easiest possible composite.

## Gates

All five BOUNCE `palette-check` (warm-saturated is off the North Star palette by design now) and
four of five BOUNCE `text-in-image` for baked label and card text. `spec-check` passes on ratio;
files are 5–9 MB against a 500 KB hero budget — compress before ship.

---

## Third pass — the three faults fixed (V-series, 2026-08-12)

Team feedback on the W-series named three faults: **a blurred-out face**, **the tasting card too
big**, and **a plate with no tasting card at all**. All three fixed:

1. **Faces are now binary** — either fully resolved and sharp in clear profile, or entirely
   absent from frame. Never partially rendered. Enforced positively in the prompt *and* in the
   negative (`no blurred faces, no smeared faces, no featureless faces, no faceless figures`).
   The W-series smearing came from asking for faces "cropped by the frame edge" — that invites
   the model to half-render a face. Crop the whole person out, or show the face properly.
2. **Card scaled down** — specified as "a five by seven inch card, no bigger than a postcard
   beside the glasses, modest in the composition".
3. **Every plate carries a card.**

| Plate | People | Card | Copy zone | Verdict |
|---|---|---|---|---|
| `V2-hands-only-leather-peerless-16x9.png` | none — hands only | small, correct display type | Right ~40% | **Best plate produced so far.** Peerless label reads correctly *and* the card reads `Bourbon / MYSTERY BOX / BY WHISKEY LIBRARY` correctly. |
| `V3-three-laugh-leather-peerless-16x9.png` | 3, all sharp | small | Left ~35% | Faces fully resolved, real laughter. Peerless label garbled. |
| `V4-over-shoulder-box-whistlepig-16x9.png` | 1, face not visible | small | Right ~40% | Clean over-shoulder, box soft behind. |
| `V5-pair-profile-marble-whistlepig-16x9.png` | 2, both sharp | small | Upper-left | Warmest of the set. Stray disembodied hand at the far-left edge — retouch or crop. |
| `V1-two-profile-marble-whistlepig-16x9.png` | 2, sharp | small | Left third | |

**Gates:** 5/5 still BOUNCE `palette-check` (warm-saturated is off the North Star palette by
design). 4/5 BOUNCE `text-in-image`. `spec-check` PASS on ratio.

**Label spelling is now the only blocking defect.** `V2` came back clean on both the bottle and
the card; every other plate garbles one or the other — `WHISTLBEPIG`, `BNALL GDITS` for
`SMALL BATCH`. It is not fixable by prompting: it needs the composite pass. `V2` is proof the
model *can* get it right, not proof that it reliably will.
