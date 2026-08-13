# Unknowns — the named blanks

**A named blank beats a confident guess.** This is the live register of what the brand has not
decided or not confirmed. Check it before inventing a ruling. When you hit a gap that isn't
here, add it in the same pass — that is part of the job, not overhead.

Status key: **OPEN** (undecided) · **UNCONFIRMED** (decided but not verified with the source of
truth — a vendor, a licence, a file) · **CLOSED** (resolved; keep the row with the answer).

---

## Blocking — these change what gets made

| # | Blank | Status | Who closes it | Consequence while open |
|---|---|---|---|---|
| 1 | **Dark-luxe vs. the live light system.** North Star is near-black + brass; Figma is light + black-and-orange. | **OPEN** | Homepage design decides it — see `brand/system-reconciliation.md` | Every asset inherits whichever we don't resolve. Interim rule: **imagery follows the North Star, UI follows Figma tokens, and every brief says which.** |
| 2 | **Body typeface — three-way conflict.** `brand/typography.md` says Inter; the Figma branding board says Satoshi; the Figma type-scale tokens are built on Inter. | **OPEN** | Brand Style Guide | Can't licence, can't commit a font file, can't hand an agency a spec. Satoshi is commercially licensed and its terms are unchecked. |
| 3 | **CMYK / Pantone for brass and oxblood.** Only hex exists. | **OPEN** | Print vendor + Style Guide | Anything printed is a guess. Screen and press drift — this bites on the first box or sticker run. |
| 4 | **Who prints, and their specs.** No dieline, no substrate list, no bleed spec, no minimum order, no litho/digital threshold on file. | **OPEN** | The team — vendor conversation | `asset-types/*.md` print numbers are **stated, not confirmed**. Do not present them to a printer as ours. |
| 18 | **Is the banner die-cut a sanctioned mascot variant?** `asset-types/sticker.md` defines the mascot form as **round**, with the ring carrying `WHISKEY LIBRARY` on the top arc. Concept B replaces the ring with a scrolled banner and contour-cuts the silhouette. | **OPEN** | The team | Same mascot, same style, same palette, same occasion discipline — only the container changes. Narrower than the rejected die-cut merch look (#16). If sanctioned it needs its own moves (`masc-banner-wordmark`, `masc-contour-cut`) and a rewritten form section, because "WHISKEY LIBRARY arcs the top" stops being literally true. Six concepts sit in `assets/stickers/_concepts/diecut-banner/`. |
| 19 | **Is there a second mascot — "Whiskey" the raccoon?** `vocabulary/INDEX.md` states the mascot is "a bald eagle in aviator sunglasses — a specific character, not a style." | **OPEN** | The team | A second character changes a documented constant, so it is a brand decision, not a design one. The argument for: a raccoon raids, hoards and works at night, which is what the customer actually does; the bandit mask reads as sunglasses; the ringed tail gives a die-cut silhouette the eagle's symmetrical bust cannot. The argument against: nine stickers of existing eagle equity. A duo concept exists. Until ruled, the raccoon is a **concept, not an asset** — nothing in `_concepts/` may be treated as approved. |
| 20 | **`scripts/text-in-image.py` is unreliable in BOTH directions on the mascot track.** | **OPEN** | Whoever owns the script | Three false passes/inconclusives hid real invented copy (`KENTUCKY RICKHOUSE No. 7` — PASSED; `OPELIKA BOTTLING WORKS · EST. 1906` — INCONCLUSIVE). Two false bounces on correct art (bare `FEST` fuzzy-matched retired `BRUZO FEST`; `WISKEY` misread at conf 91 where the H is plainly present). Running tally at 2026-08-11: **3 false passes/inconclusives that hid real invented copy, and 8 false bounces on correct artwork** (`FEST`~`BRUZO FEST`, `WISKEY`, `BREW7LE`, `Wik`, and a 'string genuinely absent' on a banner that plainly reads it). **Net: the script cannot clear or condemn a mascot asset.** Only the eye can. Treat every result as a prompt to zoom in. Two cheap fixes: require a minimum matched length before hitting the `retired` list, and stop asserting 'genuinely absent' on a track the tool's own note says defeats OCR. |
| 15 | **`Scalabria` — who is this?** Requested as a co-brand partner for Brewzle Fest. No bourbon, cigar or spirits brand by that name resolves in search; nearest is an unrelated "Scalabrino Spirits L.L.C." | **OPEN** | The team — confirm spelling and supply the logo file | **Blocks the co-brand outright.** A partner mark is never generated (hard rule 1), so nothing can be produced until the correct name and an official file exist. Badges are being built with a reserved empty cartouche in the meantime. |
| 16 | **Is there a fourth track for die-cut merch stickers?** Six shaped die-cut stickers were generated on 2026-08-11 in a bourbon-merch visual language that is neither engraved (System A) nor mascot badge (System B). | **OPEN** | The team | The system defines exactly three tracks. These six sit outside all of them, so no vocabulary move, checker track, or approved-copy policy applies to them. They were rejected on aesthetic grounds the same day. Either the look becomes a sanctioned track with its own moves, or it does not exist. |
| 17 | **Does Whiskey Library co-brand as a dual mark or a single mark with a guest cartouche?** No co-branded lockup rule exists in `brand/logo-and-marks.md`. | **OPEN** | The team + `brand/logo-and-marks.md` | Every co-brand asset is currently an improvised layout. Brewzle Fest is 29 Aug 2026 — 18 days out — so this gets answered by the first sticker whether or not anyone decides it deliberately. |
| 5 | **Minimum line weight that survives the sticker die.** The engraved style is hairline by nature. | **OPEN** | Print vendor | Named as a risk in `assets/stickers/README.md` — hairlines fine at 2k "will thin out badly if scaled down hard." Untested. |
| 21 | **Fabric / textile placements have no spec.** The 42×17in table banner (`assets/print/table-banner/`, 2026-08-13) was made with no `asset-types/*.md` for cloth: no bleed, seam allowance, substrate, dye process, minimum line weight or dpi floor on file, and `spec-check.py` has no fabric placement. | **OPEN** | The team — fabric vendor conversation | Banner constraints were **stated, not confirmed**: 150dpi proof, RGB, hairlines ≈0.03in at print size. Do not send to a vendor as settled numbers. If cloth becomes a recurring surface it needs `asset-types/fabric.md` and a spec-check placement. |
| 23 | **Is there a "banner-weight" cut of System A?** The 42×17 table-banner artwork draws leaves, wheat and the goblet as solid parchment silhouettes with cut-out detail — heavier than the tasting cards' fine banknote line. Visual review (2026-08-13) called it "arguably right at 42in viewing distance, but that is a team call, not a default." Related to #10 (fills in the engraved system). | **OPEN** | The team | Until ruled, large-format engraved work has no sanctioned line weight: the banner ships as a one-off judged against the card hand, and any second large-format piece risks inventing a third hand. If sanctioned, it needs a named move and a line in `vocabulary/illustration.md`; if not, the banner frame gets re-spent finer. |
| 22 | **`scripts/palette-check.py` false-bounces fine monoline engraved work.** It thumbnails to 200px (line 69); at that scale hairline-on-dark averages into mid-greys, which cluster as NEAR-MISS/OFF-PALETTE "cellar-stone" and bounce the asset. Observed 2026-08-13 on the table-banner artwork: gate reported ~8%+5% grey; full-res census showed <0.5% blends and the SVG carried exactly two brand fills. | **OPEN** | Whoever owns the script | Same class as #20: on fine monoline work the gate cannot condemn an asset alone — verify against the vector's actual fill values or a full-res census. Cheap fix: skip the thumbnail (or sample at ≥1000px) when the input is monoline vector output. |

## Brand decisions

| # | Blank | Status | Notes |
|---|---|---|---|
| 6 | **Oxblood has no Figma token.** No equivalent exists in the live system. | **OPEN** | If Vault / allocated is going to have its own colour, the token has to be added. |
| 7 | **Parchment vs cream — pick one.** North Star `#F3ECE0` vs Figma tertiary-100 `#F8F3E8`. | **OPEN** | Effectively identical. Pick one and **delete the other** rather than leaving both to be picked up by accident. |
| 8 | **The two outlier stickers.** Engraved portrait and logo-on-black are not mascot badges. | **OPEN** | Keep as a distinct smaller premium line, or drop from the sticker programme. Decide deliberately rather than drifting. |
| 9 | **Boxed buttons and corner radius.** North Star says no boxed buttons, chevron is the CTA; Figma ships full-pill buttons and rounded corners throughout. | **OPEN** | Homepage decision. Hard corners read editorial; rounded reads friendlier. |
| 10 | **Does the amber solid fill stay?** The withdrawn `round-medallion-amber` sticker used a solid amber centre, departing from the monoline no-fills rule. | **OPEN** | "Keep it or drop it deliberately, not by accident." The file is gone; the question isn't. |

## Unconfirmed facts

| # | Blank | Status | Notes |
|---|---|---|---|
| 11 | **`Whiskey r4.ai` — unidentified.** `.ai` only, no preview, never opened. | **UNCONFIRMED** | Marked `DO NOT USE` in `assets/manifest.json`. Open it, identify the lockup, then give it a real entry or delete it. |
| 12 | **No `.pdf` print master for the emblem (`8`).** Every other lockup has one. | **UNCONFIRMED** | Export from `8.ai` before any print job uses the emblem alone. |
| 13 | **Knocked-out partner marks don't exist.** All sixteen are dark-on-white. | **OPEN** | Must be **requested from each supplier** — not made by us. See `decisions/0004`. |
| 14 | **`BREWZLE FEST` spelling.** Corrected from `BRUZO FEST` on 2026-08-11. | **UNCONFIRMED** | Confirm against the festival's own materials before the next sticker run. This already cost one set. |
| 15 | **Does Brewzle Fest have an official wordmark?** | **OPEN** | If yes, generated lettering is a placeholder and must be re-set in licensed type before print. |

## Deliberately empty

Not blanks — choices. Recorded so nobody "fixes" them.

| Thing | Why it's empty |
|---|---|
| `guidelines/` | The Brand Style Guide is a separate effort. It is where the starting values in `brand/` finally get locked. |
| `moodboard/approved/` | The earlier set was removed for not being up to standard. An empty board is an honest board. |
| `moodboard/approved/` | Our assets only. Nothing has been approved into it yet. Third-party reference stays in `reference/` permanently. |
| `assets/fonts/` | Licences unconfirmed — see #2. |
| `generation/recipes/` | A recipe is earned by shipping, via `/promote-recipe`. Seeding it would defeat the point. |

---

## Closing a row

Change the status, write the answer into the row, and put the ruling where it belongs —
`brand/` for direction, `visual-lens.md` for tribal knowledge, `decisions/` for anything with a
rationale worth keeping. Keep the row. A closed unknown is a record that the question was asked.
