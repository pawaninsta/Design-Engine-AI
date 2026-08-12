# Concept B — Die-cut + Banner

**Concepts, not assets.** Blocked on `docs/UNKNOWNS.md` #18 and #19.

**Model:** `gpt_image_2`, high, 2k, 1:1 · **Style reference:** `wl-sticker-heroes-we-call-dad.png`
and `wl-sticker-bourbon-mystery-box.png`, uploaded and passed as `medias`
**Output:** neutral flat grey ground for easy background removal, white die-cut contour intact

## The problem this solves

A round badge is a **container**: the ring is free real estate, and it is where `WHISKEY LIBRARY`
lives on all nine existing stickers. Contour-cut to the character and the ring disappears — the
wordmark loses its home.

The banner is the ring, unrolled. It carries the wordmark, gives the silhouette a chunky base,
and stays systematic: same character, swap the banner text per occasion, exactly as the bottom
arc worked.

## The set

| File | Mascot | Read |
|---|---|---|
| `raccoon-banner-cigar.png` | Raccoon | **Strongest single sticker here.** Aviators up on the forehead, cigar, Glencairn, ringed tail curling behind. Specific, funny, chunky silhouette. |
| `duo-banner-eagle-raccoon.png` | Both | The double act — eagle stern and arms folded, raccoon sneaking a blank-label bottle. Reads instantly. The franchise play. |
| `raccoon-banner-bottle.png` | Raccoon | Hugging a stolen blank-label bottle. Charming, simplest silhouette of the raccoons. |
| `eagle-banner-cigar.png` | Eagle | Cigar and raised glass. Most life of the eagles, but the composition sits off-balance and the banner crowds the edges. |
| `eagle-banner-plain.png` | Eagle | Clean and correct, and static. |
| `eagle-banner-premium.png` | Eagle | Flatter shading, boldest silhouette — but a **different rendering register** from the nine existing stickers. Reads generic-sports-mascot. |

## The design finding

**The raccoon beats the eagle in this format for a structural reason, not a taste one.**

Cut away the ring and the eagle's bust is a symmetrical blob — a rounded lump with no hook. The
raccoon's ringed tail gives the silhouette an asymmetric counterweight, which is the entire
currency of a die-cut. You should be able to recognise a die-cut sticker from its outline alone,
and only the raccoon variants pass that test.

The eagle is stronger inside a circle. The raccoon is stronger outside one. That is worth
knowing regardless of which mascot wins.

## Verification

`check-all.py --track mascot --placement sticker --physical 3x3in`: `palette-check` PASS on all
six (off-palette advisories are ring/fur colour, not drift); `spec-check` PASS.

`text-in-image` was **wrong on two of six, in the direction of false alarm** — it bounced
`duo-banner-eagle-raccoon.png` on a `WISKEY` misread at confidence 91 and
`raccoon-banner-bottle.png` on a fragment. **Both were zoomed and read by eye: every banner in
all six files reads `WHISKEY LIBRARY` and `BREWZLE FEST 2026` correctly.** See
`docs/UNKNOWNS.md` #20.

## Before any of this becomes real

- [ ] Rule on #18 (banner variant) and #19 (second mascot) — both are brand decisions
- [ ] If the raccoon proceeds, he needs a **character sheet** before a second sticker exists, or
      he will drift; the eagle only stays consistent because a style reference is passed every time
- [ ] Backgrounds are flat neutral grey for keying — the production file needs a real cut path,
      not a painted white contour
- [ ] `eagle-banner-premium.png` renders in a different style register; do not mix it into a set
- [ ] Scalabria co-brand slot is still unresolved (#15) — none of these reserve one
