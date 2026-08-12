# Nature · People · Ritual — 2026-08-12

Nine 16:9 plates in three new directions, commissioned by the team on 2026-08-12. Run through
`/generate-asset`. Every plate carries its style reference and, where a product appears, the
real Shopify product image as a second reference.

**All nine BOUNCE `check-all.py`.** That is expected and it is the honest headline — read the
gate section below before using any of these.

## N — Nature `[move:scene-open-country]` ◐

Register of `moodboard/reference/bottle-in-scene/Bottle-Horse-Landscape.jpg`. 35mm grain, faded
colour, flat overcast light, copy zone in the empty sky.

| Plate | Product | Note |
|---|---|---|
| `N1-meadow-horse-whistlepig-16x9.png` | WhistlePig 10 | Chestnut horse grazing right, buttercup meadow. Landscape moved to Kentucky pasture rather than Orkney — deliberately, so we are not reproducing Highland Park's shot. |
| `N2-moorland-empty-peerless-16x9.png` | Peerless Small Batch | No animal. Severe, empty, the strongest sky for copy. |
| `N3-dusk-stone-darkarts-16x9.png` | Dark Arts Empyrean II | Blue hour on a mossy stone. Closest of the three to the North Star ground. |

## P — People `[move:scene-bar-table-social]` ◐

Register of the Balvenie `Scotchtober` and Louis XIII board entries. Unbranded bottle, blank
label throughout — these are the only **lint-clean** prompts in the set.

| Plate | Note |
|---|---|
| `P1-bar-table-three-16x9.png` | Four friends toasting. **Weakest.** The model letterboxed the top ~20% with a black bar, and the composition is centre-symmetrical, which `out-of-play.md` bans by name. |
| `P2-pour-hands-leather-16x9.png` | **Strongest of all nine.** Hands only, no faces, pour mid-motion, leather banquette, enormous clean right-half copy zone. |
| `P3-long-table-laugh-16x9.png` | Two people mid-laugh at the right, room falling to near-black left. |

## R — Mystery Box ritual `[move:scene-tasting-ritual-table]` ◐

Register of the Glenmorangie *A Tale of Spices* campaign shot. **The box is deliberately not the
hero** — it sits back, soft and unbranded, and the tasting card, the Glencairns and the pour
carry the frame. The real card asset (`assets/print/tasting-cards/1.png`) is passed as a
reference on all three.

| Plate | Note |
|---|---|
| `R1-card-glasses-table-16x9.png` | Card flat on oak, two Glencairns, brass jug, box soft behind. Card's display type — `Bourbon` / `MYSTERY BOX` / `BY WHISKEY LIBRARY` — reproduced correctly. |
| `R2-card-flatlay-overhead-16x9.png` | Overhead flat-lay, three glasses. |
| `R3-pour-card-propped-16x9.png` | Pour mid-motion, card propped upright behind the glass. |

## The gates — what actually failed

```
                                    palette   text-in-image   spec
N1 meadow-horse-whistlepig          BOUNCE    PASS            PASS
N2 moorland-empty-peerless          BOUNCE    BOUNCE          PASS
N3 dusk-stone-darkarts              BOUNCE    INCONCLUSIVE    PASS
P1 bar-table-three                  BOUNCE    PASS            PASS
P2 pour-hands-leather               BOUNCE    INCONCLUSIVE    PASS
P3 long-table-laugh                 BOUNCE    INCONCLUSIVE    PASS
R1 card-glasses-table               BOUNCE    INCONCLUSIVE    PASS
R2 card-flatlay-overhead            BOUNCE    BOUNCE          PASS
R3 pour-card-propped                BOUNCE    BOUNCE          PASS
```

**1. `palette-check` bounces on all nine.** None of these directions sit in the North Star
palette, and the nature set cannot — daylight green and overcast grey are not brand colours.
This is the price of the direction change, not a defect in the plates.

Worth a decision, though: the **ritual set is landing in oxblood.** `R1`'s dominant colour is
43.6% of the frame at ΔE 14.4 from **oxblood**, with a second oxblood-adjacent band at 4.8%.
`brand/color-palette.md` reserves oxblood for **Vault / trophy / allocated only**. The warm
raking-lamp look drifts there on its own. Either the Mystery Box is allowed to sit in the
reserve colour — which spends its scarcity — or the ritual set gets cooled toward brass.

**2. `text-in-image` bounces on N2, R2 and R3** — hard rule 3, real text baked into the frame.
On N2 it is the Peerless label fine print (`BOURBON`, `BATCH`, `WHISKEY` at conf 91–96). On R2
and R3 it is the tasting card's ribbon, which the model re-drew: the real card reads
`CURATED · SINGLE BARREL · SMALL BATCH` and the plates read `COPSIAD · SIRALE BEORIE · DREL
BOICH`. The card's **display** type survived; the ribbon did not.

The fix is the same composite pass still outstanding from 2026-08-11: generate the set, then lay
the real card and the real label back over it.

**3. `spec-check` passes on all nine for ratio**, but every file is **5–9 MB against a 500 KB
hero budget**. Compress before any of these go near the site.

## Vocabulary added

Three ◐ adjacent scenes and three ◐ adjacent light moves were added to
`vocabulary/photography.md` to make these assemblable rather than freehand. All are **on
probation** — each needs two plates that held up before promotion, and all three sit outside the
North Star ground.

## The standing conflict

`vocabulary/out-of-play.md` currently cuts the nature direction by name, twice, citing this exact
reference — *"Bluebell wood, bottle-and-pony, river sketching — all Cut"* and *"Bottle beside a
white pony — Cut, 'reads folksy, not allocated'"*. The team commissioned it anyway on
2026-08-12. **That file now contradicts commissioned work and needs rewriting**, or every future
audit re-flags this folder.
