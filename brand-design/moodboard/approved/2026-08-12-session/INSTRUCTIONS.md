# Whiskey Library imagery — the standing brief

**Read this before generating any Whiskey Library image.** It is the whole of what Pawan taught
the system on 2026-08-11/12, written so none of it has to be said again. The **16 approved plates**
in this folder are what "right" looks like — **look at them before you prompt.** The plates that
were cut sit in `moodboard/disapproved/`, filed under the reason; read those too, because the
reasons are the more useful half.

Where this conflicts with anything in `brand/` or `vocabulary/`, **this wins.** It is downstream
of the team speaking, and several files upstream have not caught up yet (see *Known stale rules*).

---

## The eight rules

### 1. Attach the reference. Never describe it.

A full set of plates was binned for being *"not on brand, they're not using the assets that I've
given you"* — assembled correctly from the vocabulary, lint-clean, and generic. The same brief
re-run with the **actual file attached** worked first time.

Pull the file from `moodboard/reference/`, upload it, pass the `media_id`. The prompt grammar makes
prompts *consistent*; only the reference makes them *ours*.

### 2. Every bottle is a real bottle. Never a blank label.

> *"Don't ever give me a file with just a blank label. If you need to understand the sort of
> bottles, you should let me know and I will give it to you."*

Attach the real product image from Shopify on **every** photographic call. **If you don't know
which bottle, ask — that is the sanctioned fallback, not a blank.** Hard rule 2 in `CLAUDE.md`
was rewritten for this; `prompt-lint.py` now hard-fails on `unbranded` / `blank label`.

### 3. Warm and saturated. "Muted" is a rejection.

Restraint means **few props, well lit** — never drained colour. Read as a colour instruction it
produces flat grey plates, and the anti-slop clauses (`matte`, `no sheen`, `deep falloff`)
compound it.

Keep the single source and the falloff. Push warmth, saturation and material richness **up**:
satin, raw silk, heavy knit, marble, brass, worn leather, dark chocolate, real skin.
Reference: `moodboard/reference/hero-mood/3200x1800-TBV_Scotchtober.avif` — named by Pawan as the
target for anything social.

### 4. Faces are binary — sharp, or absent.

Either a face is **fully resolved and in focus**, or the person is **entirely out of frame**.
Never in between. Asking for faces "cropped by the frame edge" is what produced a smeared,
featureless face and a plate rejected as *"heavily AI-generated"*.

Always carry in the negative:
`no blurred faces, no smeared faces, no distorted faces, no featureless faces, no faceless figures`

Other AI tells to suppress: symmetrical seating, centred composition, plastic or airbrushed skin,
identical smiles. Shoot off-angle. Favour hands — `V2` in this folder is hands-only and is the
strongest plate produced.

### 5. Tasting cards: postcard scale, and in every ritual plate.

Specify *"a five by seven inch card, no bigger than a postcard beside the glasses, modest in the
composition."* Left unspecified it comes back dominating the table. Every Mystery Box / ritual
plate carries one. Asset: `assets/print/tasting-cards/1.png`.

**The box is never the hero — in the tasting-experience register.** There it sits back, soft, out
of focus. The card, the Glencairns and the pour carry the frame. *Scoped 2026-08-12:* this does
**not** apply to Mystery Box product plates, where showcasing the box is the whole job. Both
registers are in `../../generated-plates/2026-08-12-bourbon-mystery-box/`.

**Use the real box.** Shopify's featured image is the wrong product — a plain corrugated carton.
The real Mystery Box is cream with an **oxblood band, gold clasp and debossed corn stalks**,
reading *"The Mystery Bourbon Box"*. It lives in `../../reference/product-bmb/`. Because that
packaging is oxblood, **oxblood in Mystery Box imagery is correct** and is not the reserved-colour
violation `palette-check.py` reports.

**For this product, the landing page is the source of truth, not Shopify.** All four BMB Shopify
products share one wrong image between them, so the catalogue cannot self-correct.

### 6. Small type always garbles. Composite it.

Across ~35 generations: **display type reproduces reliably, small type never.** Roughly one plate
in five comes back with both bottle and card clean.

Real examples shipped back wrong: `BY WITHSKEY LIBRARY` · `WHISTLBEPIG` · `BNALL GDITS` for
`SMALL BATCH` · `COPSIAD · SIRALE BEORIE · DREL BOICH` for `CURATED · SINGLE BARREL · SMALL BATCH`.

So: **read the small type on every candidate before filing**, and wherever a label or card is
legible at final size, composite the real PNG back over the generated one, masked to its
silhouette — keep the generated light, replace the drawn type. A flat card on a table is the
easiest composite there is and should never be generated for final.

### 7. Two ways a reference can poison a plate.

- **Trademark leak.** A reference of a *real named place* can come back reproduced almost frame
  for frame. A Glenmorangie warehouse reference returned legible `GLENMORANGIE DISTILLERY`
  stencils. `no logos` and `no signage` in the negative did **not** stop it. Constructed studio
  sets (the Macallan paper arch, the Bellvini plaster) reproduce cleanly; real locations leak.
  Attach references for **light, palette, staging and mood**, then change the architecture.
- **Product substitution.** When a style reference and a product reference disagree, the style
  reference can win the *product* slot. A Dark Arts bottle came back as an invented blue-label
  Scotch carrying Balvenie trade dress. Always verify the product in the output is the product
  you supplied.

### 8. File it in the repo, indexed. Never a temp folder.

`moodboard/` has exactly three buckets and nothing else:

| Bucket | What goes in it |
|---|---|
| `reference/` | **Third-party study material.** Not ours, never ships, never edited. The one exception is `reference/sticker-style/`, which is ours. |
| `approved/` | **Owned plates the team signed off.** Safe to use. |
| `disapproved/` | **Owned plates that were cut**, filed under the reason: `blank-label/` · `cut-directions/` · `muted/` · `superseded/` · `hard-rejects/`. |

Nothing is deleted — a cut plate with its reason is worth more than a missing one. Every batch
also gets a row in `generation/ledger/YYYY-MM.md`. Never leave outputs in a temp folder:
*"You haven't uploaded the images to the file, so none of them are actually worth it."*

**Blank-label plates go straight to `disapproved/blank-label/`** — including pretty ones. Two
empty-stage plates were briefly filed as approved and Pawan caught it: *"These were not
approved."* A plate that breaks rule 2 cannot be approved on looks.

---

## The approved looks

Four directions are in play. Everything else was cut.

| Look | Where | What it is |
|---|---|---|
| **A — Macallan arch** | `01-hero-product/A-*` | Sculptural arched plaster niche, warm-grey monochrome, sheer drapery, one soft source. Biggest, cleanest copy zones. The premium/hero register. |
| **C — Bellvini ledge** | `01-hero-product/C-*` | Warm clay plaster wall, dappled frond shadow, shallow ledge. Retail / merchandising / seasonal. |
| **N — Nature** | `02-nature/` | 35mm grain, faded colour, flat overcast, bottle low in wild grass. Copy zone is the **sky**, not falloff. Provenance and origin. |
| **V — Warm social & ritual** | `03-people-and-ritual/` | Dark club, single warm lamp, marble or worn leather, satin and knit and brass and chocolate. People and the Mystery Box experience. |

**Cut, do not revive without asking:** the still-house / copper-pot direction · the vintage
dunnage-warehouse direction · the Highland Park pastel-gradient direction (Pawan wanted Highland
Park's *nature* register, not its current pastel campaign) · anything muted or desaturated.

Every plate is 16:9 at 2752×1536. Mobile 4:5 crops **have not been made yet** and are owed —
`vocabulary/composition.md` says mobile takes priority when scale gives.

---

## Composition, every time

- **State the text-safe zone explicitly and by position.** It is the single rule most likely to
  be broken if unstated. On dark plates it comes from falloff; on the nature plates it comes from
  the empty sky, which means those need a scrim in layout.
- Subject off-centre. Centred symmetry has nowhere for copy to live.
- Overlay it must carry: eyebrow (Inter caps, tracked) · headline (Playfair Display) · subline ·
  a brass `›` chevron. **No boxed buttons.**
- Copy is **never** baked into the frame.

## Products used so far

WhistlePig 10 Year Rye · Kentucky Peerless Small Batch · Dark Arts Empyrean II · Bourbon Mystery
Box (`gid://shopify/Product/8155789361347`). **Peerless is the most reliable reference** — the big
diagonal wordmark survives nearly every time. Ask Pawan for the intended bottle list rather than
defaulting to these.

## Mechanics that will otherwise waste a round

- `media_upload` → PUT the bytes → `media_confirm` → `generate_image_batch` → `jobs_wait` (poll;
  15s timeout, several rounds) → save into the repo.
- Model `marketing_studio_image`, 16:9, `resolution: "2k"`. ~2 credits per 3 variants.
- Pass **two** medias: style reference first, product second. Three works (style + card + bottle).
- The `prompt-gate.py` hook **denies any prompt without a `[move:...]` tag** — keep the move tags
  in the string you send, not just in the job file.
- Higgsfield's filter returns `nsfw` false positives on engraved label art (Peerless, Dark Arts).
  Re-run with plainer scene wording; it clears. Not a content problem.

## Known stale rules — do not be derailed by them

These files still contradict approved work. They need rewriting; until then, this brief governs.

- `vocabulary/out-of-play.md` cuts **daylight landscapes** and **folksy** citing *"bottle-and-pony"*
  by name — the exact reference Pawan later commissioned the nature set from.
- `palette-check.py` bounces **every** approved plate here. All four looks sit outside the North
  Star brass-on-near-black palette by design now. Expect the bounce; it is not a defect.
- The ritual plates drift into **oxblood** (one measured at 43.6% of frame, ΔE 14.4).
  `brand/color-palette.md` reserves oxblood for Vault/allocated only. Unresolved — ask.

## Still owed

1. **Composite pass** on the strongest plates — real card and real labels over the generated
   light. This is the only thing between these and shippable.
2. **4:5 mobile crops.**
3. **Compression** — files are 5–9 MB against a 500 KB hero budget.
