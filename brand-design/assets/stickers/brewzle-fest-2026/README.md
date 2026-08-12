# Whiskey Library × Brewzle Fest 2026

**Track:** mascot (System B) · **Model:** `gpt_image_2`, high, 2k, 1:1
**Style reference:** `moodboard/reference/sticker-style/wl-sticker-heroes-we-call-dad.png` (default)
and `wl-sticker-bourbon-mystery-box.png` (premium) — uploaded and passed as `medias`, per
`visual-lens.md`. Not described in words.

**Moves:** `masc-round-badge` · `masc-top-arc-wordmark` · `masc-bottom-arc-occasion` ·
`masc-ring-ornaments` · `masc-center-scene` · `masc-sunburst-rays`

## What Brewzle Fest actually is

Verified 2026-08-11 from press coverage, not assumed:

- **Saturday 29 August 2026** — 18 days out at time of generation.
- **Bottling Plant Event Center, Opelika, Alabama.** Third year.
- Founded by **TJ Gamble**, whose YouTube channel *Brewzle* (~860k subscribers) went viral
  posting **humorous** bourbon videos during the pandemic. Forbes called him "the most
  important man in American whiskey."
- **35+ craft distilleries**, deliberately spotlighting small and independent producers —
  including Dark Arts Whiskey House and Frey Ranch, both already in our reference set.
- Presented by Sprayberry Bottle Shop; supports the Carter's Hope Foundation. **Neither name is
  allow-listed** — putting a third party on our sticker is a partnership decision, not a design
  one.

The humour is the point. Brewzle's whole equity is being funny about bourbon, so a stiff
premium badge would be off-brand *for the partner* even where it is on-brand for us. That is
why the cigar and the grin do the work.

## Audience

Men in their forties, middle-class with disposable income, bourbon collectors, cigar smokers.
Read across the set as: **the cigar is in frame**, the pour is a Glencairn not a rocks glass,
the humour is dry rather than zany, and the premium end is a leather chair rather than a party.

## The set

| File | Ring | Scene |
|---|---|---|
| `bf26-cigar-lounge.png` | Near-black + heavy gold | Eagle back in an oxblood leather chair, lit cigar, Glencairn, bottle shelf glowing, single brass lamp. **The strongest for this audience** and the closest the mascot has come to the dark-luxe register. |
| `bf26-cigar-and-pour.png` | Charcoal | Eagle leaning back grinning, fat cigar in one wing, Glencairn in the other, smoke curl, sunburst, WL barrel. The most direct expression of the brief. |
| `bf26-the-score.png` | Navy | Eagle holding a blank-label bottle aloft like a trophy over a WL crate, cigar in beak. The collector's chase. |
| `bf26-festival-grounds.png` | Cream | Festival at golden hour — tents, string lights, crowd with tasting glasses, lanyard. **Carries the reserved co-brand cartouche** (empty oval, bottom centre). ⚠️ see below. |
| `bf26-cobrand-split.png` | Charcoal + gold | Badge split by a vertical gold divider: eagle on the left, **empty reserved panel on the right** for the partner mark. The co-brand architecture, working. |

Bounced: `_bounced/bf26-opelika-bottling-plant.png` — unapproved rendered copy and an invented
founding date on a real venue. Reasons in `_bounced/README.md`.

## Open before any of this ships

- ⚠️ **`bf26-festival-grounds.png` renders `POUR. SIP. REPEAT.`** on a background tent sign.
  Not in `generation/approved-copy.json`. It is decent copy — but approve it deliberately and
  add it, or regenerate without it. Do not let it ship as a model invention.
- ⚠️ **The co-brand partner is unresolved.** "Scalabria" does not resolve to any bourbon, cigar
  or spirits brand — see `docs/UNKNOWNS.md` #15. Both co-brand slots are deliberately empty and
  stay empty until a spelling and an official logo file arrive. **A partner mark is never
  generated** (hard rule 1); it gets composited from the supplied file.
- ⚠️ **`BREWZLE FEST` spelling is still UNCONFIRMED** against the festival's own materials —
  `docs/UNKNOWNS.md` #14. This already cost one set.
- **No co-brand lockup rule exists** in `brand/logo-and-marks.md` — `docs/UNKNOWNS.md` #17. The
  two layouts here are proposals, not a standard.
- Print: raster PNG at 2k, no cut path, CMYK/Pantone for brass unresolved (#3), vendor and
  dieline unknown (#4).
- Confirm the mascot is cleared for use in a co-branded Brewzle Fest context.
