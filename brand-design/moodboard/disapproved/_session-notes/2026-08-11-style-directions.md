# Style Directions — 2026-08-11

Four reference-led style directions for the homepage hero, generated through the Higgsfield MCP
with `marketing_studio_image` at 2k, 16:9. **Every plate was generated with the actual reference
file attached as an image reference** (`medias`, role `image`) rather than described in prose —
that is the difference between these and the text-only set that preceded them and was binned.

All bottles are **unbranded with blank labels** (hard rule 2). Real labels composite afterward.

## The directions

| Plate | Direction | Reference | Text-safe | Verdict |
|---|---|---|---|---|
| `A1-macallan-arch-niche-16x9.png` | Macallan — premium, clean, simple | `MAC-2025-Harmony5-GTR-BottleGlassFinal` | Left ~55% | **Strongest.** Huge clean copy zone, warm-grey monochrome, one soft source. |
| `A2-macallan-plinth-16x9.png` | Macallan, sepia/monochrome variant | same | Left half | Moodier, nearly duotone. Bottle reads empty — liquid didn't render. |
| `B1-stillhouse-symmetry-16x9.png` | Still house, symmetrical | `Still_House_18YO` | Lower third only | Centre-framed by design (the reference is). Copy has to sit low. |
| `B2-stillhouse-bench-16x9.png` | Still house, off-centre bench | same | Right third | More usable than B1 — off-centre, real text zone, warm copper depth. |
| `C1-bellvini-niche-trio-16x9.png` | Bellvini — retailer merchandising | `1650_image` | Right third | Three bottles in a plaster niche, dappled frond shadow. |
| `C2-bellvini-ledge-solo-16x9.png` | Bellvini, solo + two glasses | same | Right ~40% | Cleanest of the two. Closest to a drop-in banner. |
| `D2-vintage-caskhead-16x9.png` | Vintage — aged cask head | `DISTILLERY_CASKS_1` | Left third | Dusty, aged, deep falloff. Bottle is deliberately grubby/old. |

## Real-product plates (second pass, 2026-08-11)

Directions A and C only — B and D were cut by the team. Generated with **two** references on
every call: the style reference *and* the real Shopify product image.

| Plate | Product | Verdict |
|---|---|---|
| `A-macallan-x-whistlepig-16x9.png` | WhistlePig 10 Year Rye | **Usable.** Bottle shape, WP emboss, foil, pig cut, `WHISTLEPIG` / `RYE WHISKEY` / `Aged 10 Years` / `100 PROOF` all correct. Fine print garbled. |
| `C-bellvini-x-whistlepig-16x9.png` | WhistlePig 10 Year Rye | **Usable.** Same — large type correct, fine print garbled. Best copy zone of the four. |
| `A-macallan-x-mysterybox-16x9.png` | Bourbon Mystery Box | **Fixable.** Box reads `WHISKEY LIBRARY / BOURBON MYSTERY BOX` correctly. But the partner bottle labels are garbled (Doc Holliday → "The Holerway", Weller sub-copy invented) and there is a phantom ghost bottle on the back wall. |

## Third pass — more of A and C, plus Highland Park (E)

Team picked A (Macallan arch) and C (Bellvini ledge) and cut B and D. Nine more plates, all with
style reference + real product reference.

| Plate | Product | Copy zone | Note |
|---|---|---|---|
| `A-macallan-x-peerless-16x9.png` | Peerless Small Batch | Left ~50% | Ribbed decanter and gold/red diagonal survived cleanly. |
| `A-macallan-x-darkarts-16x9.png` | Dark Arts Empyrean II | Left third | Blue label reads cool against warm plaster. |
| `A-macallan-x-whistlepig-mirrored-16x9.png` | WhistlePig 10 | **Right half** | Mirrored — alcove left, copy right. Darkest, most Vault-like of the A set. |
| `C-bellvini-x-peerless-16x9.png` | Peerless Small Batch | Right third | |
| `C-bellvini-x-darkarts-16x9.png` | Dark Arts Empyrean II | Right ~55% | Strongest colour contrast in the whole set. |
| `C-bellvini-x-whistlepig-mirrored-16x9.png` | WhistlePig 10 | **Left half** | Mirrored — bottle right, copy left. |
| `E-highlandpark-x-whistlepig-16x9.png` | WhistlePig 10 | Left third | Blue→violet→cream gradient. |
| `E-highlandpark-x-peerless-16x9.png` | Peerless Small Batch | Right ~55% | Amber→rose→green. Cleanest of the E set. |
| `E-highlandpark-x-darkarts-16x9.png` | Dark Arts Empyrean II | Left third | Indigo→teal→gold. |

**Direction E — Highland Park.** Built from `Core-Range-Web.jpg`, the only Highland Park asset in
`moodboard/reference/`: the iridescent pastel gradient with a clean product row and one long soft
coloured shadow. Note the team described Highland Park as "that vintage aesthetic" — the asset on
file is the current pastel core-range campaign, not a heritage/Norse look. These follow the
asset. If the vintage read was meant, that reference does not exist in the repo yet and needs
adding before it can be generated properly.

E is further from the North Star than anything else here — saturated colour, no falloff, no
near-black. It is a merchandising / social register, not a Vault register.

**Provider note:** five of the nine first came back flagged `nsfw` by Higgsfield's filter — a
false positive, most likely on the engraved human figures in the Peerless and Dark Arts label
art. Re-running with plainer scene wording cleared all five. Not a content problem; just retry.

### The finding — this is hard rule 2, demonstrated

Passing the real product as a reference **relights beautifully and reproduces large type
reliably**, and **cannot be trusted with small type**. The break point is roughly display size:
anything set large survived on every plate; anything set small became confident nonsense on
every plate.

That is exactly the failure `visual-lens.md` records for generated lettering, and exactly why
`brand/photography-and-imagery.md` says real labels are **composited**, not generated.

**The working method, therefore:**

1. Generate the **set** with the product in it — for the light, the shadow, the scale, the
   contact shadows and the reflections. This is what the model is genuinely good at.
2. **Composite the real Shopify PNG back over the generated bottle** in layout, masked to the
   generated bottle's silhouette so the relight is kept and the label is real.

Step 2 has not been done yet. Until it is, these are hero-scale only — do not crop in on a
label, and do not use them anywhere a partner brand's label is legible at size.

## Rejected

`_rejected/C-bellvini-x-mysterybox-16x9.REJECTED-misspelled.png` — **do not use.** The box front
came back reading `BOURIBON MYSITERY BOX` — Whiskey Library's own product name, misspelled on
the largest type in the frame. A fourth bottle was also substituted for a High West bottle that
is not in the source product image at all.

`_rejected/D1-vintage-dunnage-16x9.REJECTED-trademark.png` — **do not use.** The model followed
the reference so closely that it reproduced the Glenmorangie warehouse photograph almost frame
for frame, including legible `GLENMORANGIE DISTILLERY` and cask number stencils on the barrel
heads. That is a third-party trademark on an asset that would ship as ours. See the entry in
`../../visual-lens.md`.

## Where these depart from the written brand

C1 and C2 are warm daylight on plaster — `vocabulary/out-of-play.md` currently cuts "hard sun
against a bright wall" and "daylight landscapes". This was an explicit direction call by the
team on 2026-08-11, recorded in `../../visual-lens.md`. The out-of-play entries need updating or
scoping before the next audit, or the repo will keep flagging its own approved work.

A1/A2 are warm-grey, not near-black — they follow the Macallan reference rather than the North
Star ground. Same note applies.

## Not yet done

- No 4:5 mobile crops. `vocabulary/composition.md` says mobile takes priority when scale gives.
- No real product composited yet (Bourbon Mystery Box, `gid://shopify/Product/8155789361347`).
- None of these has been through `palette-check.py` — they are deliberately off the North Star
  palette, so the check needs a per-direction expected palette first.
