# Visual Lens — the team speaking

Tribal knowledge. The things that exist nowhere else: what failed, what a vendor actually said,
why a direction was rejected, which rule has an exception. **Where this file conflicts with
generic design practice, this file wins** — because it is this brand speaking about itself.

**How this file grows.** When the team corrects an output, rejects a direction, states a
preference or teaches something durable, it gets written here — sourced and dated — in the same
pass. A rejection that isn't recorded is a rejection we will earn again.

Every entry carries a mark: **verified** (we did it, there's a file or a commit) · **adjacent**
(provably producible, not yet done) · **inferred** (a read from category norms — treat as a
guess). Never promote a mark in the retelling.

---

## Describing a reference instead of attaching it produces generic work

**verified — 2026-08-11, Pawan, on the first hero attempt**

A set of hero plates was generated from prose prompts assembled correctly from the vocabulary —
lint-clean, every slot filled from a named move — and rejected outright: *"not on brand, they're
not using the assets that I've given you."* The same brief, re-run with the actual reference
files attached to the generation call, produced usable plates on the first pass.

**Why it matters:** the grammar in `generation/prompt-grammar.md` guarantees a prompt is
*consistent*, not that it is *ours*. A named move is a compressed description, and a description
reproduces a category, not a specific look. `marketing_studio_image` accepts reference media and
the spec says "use it" — but nothing in the pipeline made it mandatory, so it got skipped.

**How to apply:** on the photographic track, **attach the reference file** (`medias`, role
`image`) — the same way the mascot track has always required a style reference. Prose is the
fallback when no reference exists, not the default. `moodboard/reference/` is the library to pull
from; the files are there to be *passed*, not just read.

---

## A reference passed at high fidelity will hand you someone else's trademark

**verified — 2026-08-11, `moodboard/disapproved/hard-rejects/`**

`DISTILLERY_CASKS_1_Medium_Res.webp` was attached as the reference for a vintage warehouse
plate. The model returned the Glenmorangie photograph almost frame for frame — same window, same
cask stack — with `GLENMORANGIE DISTILLERY` and the cask numbers still legible, stencilled on
the barrel heads. Rejected and quarantined the same hour.

**Why it matters:** this is the exact risk that makes attaching references powerful. The strong
version of the technique and the infringing version differ only by degree, and the infringing
one looks *better* — closer to the reference is what we asked for. `no logos` and `no signage`
were both in the negative and did not save it.

**How to apply:** attach references for **light, palette, staging and mood**, and change the
architecture — a different room, a different window, a different cask arrangement. Then look at
every generated surface that could carry stencilling, embossing or a maker's mark before filing
it. A reference of a *place* is far more dangerous than a reference of a *set*: the Macallan
paper-arch and Bellvini plaster references are constructed studio sets and reproduced cleanly;
the two real distillery locations are the ones that leaked a trademark.

---

## Never deliver a blank label — hard rule 2 amended

**verified — 2026-08-12, Pawan, standing instruction**

> "Please always don't have blank bottles. You should use real bottles… Don't ever give me a file
> with just a blank label. If you need to understand the sort of bottles, you should let me know
> and I will give it to you."

Hard rule 2 in `CLAUDE.md` was rewritten the same hour, and `scripts/prompt-lint.py` was inverted
to match: it now **requires** a reference-image clause and **hard-fails on `unbranded` /
`blank label`**. `specs/image-generation-spec.md`, `asset-types/web-imagery.md`,
`vocabulary/photography.md` and `vocabulary/out-of-play.md` were updated in the same pass.

**Why it matters:** a blank-label plate is not a neutral placeholder to the person receiving it —
it is an unfinished asset that cannot be judged, because the label is the thing that decides
whether the composition works. The old rule optimised for *never shipping a wrong label* and paid
for it by never shipping a usable plate.

**How to apply:** attach the real Shopify product on every photographic call. **If you don't know
which bottle, ask — that is now the sanctioned fallback, not a blank.** The old rule's reason
survives as the composite step: display type reproduces, small type garbles, so lay the real PNG
back over the generated bottle wherever the label is legible at final size.

---

## Muted is not the same as restrained

**verified — 2026-08-12, Pawan, on the people and ritual plates**

The first people and Mystery Box plates were rejected as **"too muted"**, with the Balvenie
`Scotchtober` shot named as the target instead. That image is *warm and saturated* — satin and
silk catching light, marble, brass bowls, dark chocolate, real skin tones — and it still has one
source and deep shadow.

**Why it matters:** "editorial restraint" in `brand/` is about **prop count and composition**, not
about desaturating the frame. Reading it as a colour instruction produces flat, grey, lifeless
plates and then the anti-slop clauses (`matte`, `no sheen`, `deep falloff`) compound it. Restraint
is *few things, well lit* — not *warm things, drained*.

**How to apply:** keep the single source and the falloff; push warmth, saturation and material
richness back up. Rich fabric, stone and metal in frame. Same note explains the other rejection
in that round — the generated people read **"heavily AI-generated"** next to the real reference:
symmetrical seating, centred composition, too-clean skin, identical smiles. Shoot them off-angle,
crop faces at the frame edge, favour hands, and let real texture do the work.

---

## A real product reference fixes the big type and not the small type

**verified — 2026-08-11, `moodboard/approved/2026-08-12-session/` and `moodboard/disapproved/`**

Four plates were generated with the real Shopify product image attached alongside the style
reference. Everything set **large** came back correct on every plate — `WHISTLEPIG`, `RYE
WHISKEY`, `Aged 10 Years`, `100 PROOF`, the WP glass emboss, the foil, `WHISKEY LIBRARY /
BOURBON MYSTERY BOX` on the box front. Everything set **small** came back as confident nonsense
on every plate — "BORG AGSILED LEDN ENGDVEDLE PGEM" where the WhistlePig label reads "HAND
BOTTLED ON THE WHISTLEPIG FARM". One plate misspelled our own product name at display size
(`BOURIBON MYSITERY BOX`) and substituted a High West bottle that was not in the source image.

**Why it matters:** attaching the product is what finally made the plates look like ours, so the
temptation is to treat it as the whole answer. It isn't. It relights, scales and shadows the
product beautifully and it still *redraws* the label — which means partner trademarks get
misrepresented and our own product name can ship misspelled.

**How to apply:** generate the set **with** the product in it — that is how you get correct
contact shadows, scale and relight — then **composite the real Shopify PNG back over the
generated bottle**, masked to its silhouette. Keep the generated light, replace the generated
label. Never crop in on a generated label, and always read the small type before filing. This is
`brand/photography-and-imagery.md`'s "real labels are composited" rule, arrived at the hard way.

---

## Daylight on warm plaster is in play as of 2026-08-11

**verified — 2026-08-11, Pawan, direction call**

The team asked for style directions built from Macallan (premium, clean, simple), the
Glenmorangie **still house**, Bellvini's retailer banner, and a vintage register. Two of those —
the Bellvini plaster wall with dappled frond shadow, and the warm-grey Macallan set — are things
`vocabulary/out-of-play.md` currently cuts as "hard sun against a bright wall", "daylight
landscapes" and "cool grey sets".

**Why it matters:** those out-of-play entries were written from a triage of *found references*,
where every daylight candidate happened to also be folksy or green. They were generalised into a
ban on daylight itself. The team's actual position is narrower than the rule that got written.

**How to apply:** treat near-black-with-falloff as the **Vault / allocated / hero** register, not
as the only register. Warm daylight on plaster is available for retail, merchandising and
seasonal moments. `out-of-play.md` needs its daylight and cool-set entries scoped down to what
was actually rejected (folksy, green, flat panels, no falloff) rather than left as blanket bans —
until that edit lands, the repo will flag its own approved work.

---

## Generated lettering is a liability until someone spells it

**verified — 2026-08-11, commit `231eda5` and its reversal**

Six Brewzle Fest stickers were generated and committed with `BRUZO FEST` set as lettering in
all six files, before anyone confirmed the festival's spelling. The set was withdrawn the same
day. (`assets/stickers/` was empty when this was written; it has since been repopulated — see
`assets/manifest.json` for the current state.)

**Why it matters:** an image model renders letterforms confidently and wrongly, and generated
lettering looks finished, which is exactly what stops people proofreading it. The cost is a
whole set, not a typo.

**How to apply:** every rendered string goes in `generation/approved-copy.json` *before*
generation, and `scripts/text-in-image.py` OCRs the result against it. Where a third party has
an official wordmark, generated type is a placeholder — re-set it in licensed type before print.

---

## We delete our own work rather than ship it thin

**verified — commit `231eda5`**

Six generated photographic plates and the Dragonslayer tasting card back were removed for not
being up to standard, leaving the owned-plate board deliberately empty rather than
padded.

**Why it matters:** the plates folder is the in-play board — it is what a reviewer looks at to
decide whether a new plate belongs. One weak plate in it lowers the bar for everything judged
afterward.

**How to apply:** an empty board is an honest board. Never seed `approved/` or
`moodboard/approved/` to make them look populated. `approved/` is **our assets only** —
third-party reference stays in `reference/` forever and never ships.

---

## Green is the named enemy, and it keeps arriving

**verified — `moodboard/reference/README.md` triage**

Every single candidate in the *palette in the wild* bucket was cut, and all of them for the
same reason: green sets. `do-and-dont.md` says "no flat green accent panels" and the found
references kept supplying exactly that.

**Why it matters:** the two buckets that matter most — brass-on-black in the wild, and oxblood
reserve moments — have **no usable reference at all**, found or generated. That gap is the
single biggest hole in the visual system.

**How to apply:** stop trying to fill those two buckets with found references. They get filled
with generated plates. This is the highest-value generation job in the repo.

---

## The identity already voted for dark-luxe

**verified — `brand/logo-and-marks.md`**

The primary lockup is cream and gold on black. Not orange, not on white.

**Why it matters:** the open dark-vs-light question in `system-reconciliation.md` is usually
argued as a taste call, but the identity we already own settles part of it. Dark-luxe means the
logo sits in its native environment on every page; the light route means the primary lockup is
off-palette on our own site and the black-on-white variants become the default — inverting the
hierarchy the identity was designed around.

**How to apply:** weight this when the homepage decision is made. Don't re-argue it from scratch.

---

## The mascot is a specific character, not a style

**verified — `moodboard/reference/sticker-style/`, nine files**

A bald eagle in aviator sunglasses holding a glass of bourbon. He is the constant across seven
of the nine existing stickers.

**Why it matters:** the stickers get kept rather than binned because of him. Describing the
style in words reproduces the style but not the character, and a drifting mascot reads as a
knock-off of our own set.

**How to apply:** pass an existing sticker as a **style reference** rather than describing the
style. Default `wl-sticker-heroes-we-call-dad.png`; for the premium end
`wl-sticker-bourbon-mystery-box.png`. `WHISKEY LIBRARY` always arcs the top — never the bottom,
never the centre. The bottom arc is the variable.

---

## Every sticker needs a reason to exist

**verified — `moodboard/reference/sticker-style/README.md`**

All nine are occasion-led: a holiday, a season, a product. None is decorative.

**Why it matters:** the same discipline oxblood and the engraved crest get. A sticker with no
occasion is merch nobody asked for, and it dilutes the ones with a reason.

**How to apply:** if a sticker brief has no occasion, the brief is incomplete — ask for one
before generating.

---

## Two of the nine stickers are not the system

**verified, unresolved — `moodboard/reference/sticker-style/README.md`**

`wl-sticker-engraved-portrait.png` is System A. `wl-sticker-logo-on-black.png` is an identity
sticker. Neither is a mascot badge.

**How to apply:** don't average them into the mascot style reference — they will pull it
off-system. Whether they become a distinct smaller premium line or get dropped is an open
decision, tracked in `docs/UNKNOWNS.md`.

---

## Partner trademarks are not ours to touch

**verified — `assets/README.md`**

All sixteen partner marks are black or single-colour on white. A dark-luxe brand page needs
knocked-out versions.

**How to apply:** **request them from each supplier.** Do not recolour, knock out, redraw or
regenerate a partner's mark to suit our page. Give them a fixed height, generous clear space
and one placement so a page of marks reads as a curated shelf rather than logo soup.

---

## One light source, or it stops being a cellar

**verified — `brand/photography-and-imagery.md`, and the reference library triage**

The single most common way a generated plate goes wrong is a second fill light sneaking in.
Deep falloff to near-black at the frame edges is the point, not a defect — and it is also what
creates the text-safe zone the overlay system needs.

**How to apply:** lighting and legibility are the same requirement here. A plate that loses its
falloff hasn't just lost mood, it has lost the place the copy lives.

---

## Open — needs the team

These are the blanks a tool cannot fill. They belong here once someone says them out loud.

- **Print and vendor reality.** Who prints the stickers and the tasting cards. Minimum order.
  Litho vs digital threshold and how digital shifts colour. What has scuffed, cracked, shifted
  or come back wrong. Real dielines on file.
- **Substrate rulings.** Uncoated vs coated stock for the tasting cards. Vinyl vs paper for
  stickers. Whether foil, emboss or spot UV are in or out — and what they cost.
- **Rejected directions and why.** Every direction killed before this repo existed. This is the
  highest-value thing to write down and the only one nobody else can supply.
- **Brand colour in print.** Brass `#B08D57` and oxblood `#5E1914` have no CMYK or Pantone
  values on file. Screen and press will drift apart on the first box.

Add them here as they land, with a date and a mark. See `docs/UNKNOWNS.md` for the full
register of named blanks.
