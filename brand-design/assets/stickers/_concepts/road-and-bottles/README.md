# Concepts — Road, Branded Bottles, Vault

**Concepts, not assets.** Blocked on `docs/UNKNOWNS.md` #18 (banner die-cut variant) and #19
(second mascot). Nothing here is approved.

**Model:** `gpt_image_2`, high, 2k · style-referenced off the existing stickers.

## Two constraints applied

**No Harley-Davidson.** The wordmark, the bar-and-shield and their tank badges are protected
marks, and festival merch is exactly the commercial-adjacent use they police. Every bike here
is a generic unbranded American V-twin cruiser — same read, no exposure. **Do not add a real
manufacturer's badge later.**

**Branded bottles, minimally.** Hard rule 2 says bottles are unbranded because generated labels
are always wrong. Relaxed here for cartoon illustration, but tightly: every label reads
`WHISKEY LIBRARY` **and nothing else**. The prompt explicitly forbade age statements, proof,
volume and founding dates — the failure that produced `EST. 1906`. **It held: no invented label
copy in any of the twelve.**

⚠️ If a real Whiskey Library bottle and label design exists, these are **placeholders**. The
real label gets composited, never generated.

## The set

| # | File | Read |
|---|---|---|
| 1 | `01-bourbon-run-eagle-bike.png` | Eagle low on a cruiser, bottle in the saddlebag. |
| 2 | `02-sidecar-heist-duo.png` | Eagle riding, raccoon in the sidecar with two bottles. **The duo doing what the duo is for.** |
| 3 | `03-tank-badge.png` | Gold-on-black tank-badge lozenge. **Reads as a real product, not a cartoon** — the most grown-up thing in the set and a genuinely different silhouette. |
| 4 | `04-loaded-up-no-character.png` | Rear view, WL crate bungeed to the sissy bar. No character. |
| 5 | `05-raccoon-on-the-tank.png` | Raccoon riding hands-off. The funniest. |
| 6 | `06-bottle-hero.png` | The WL bottle alone, eagle-head seal at the base. **The most commercial asset here.** |
| 7 | `07-crossed-bottle-cigar.png` | Bottle and cigar crossed with a glass. ⚠️ sits on a **flat green shield** — `brand/do-and-dont.md` says no flat green panels. Illustration, not UI, so arguably out of scope, but do not let green creep in by accident. |
| 8 | `08-the-collection.png` | Three WL bottles in a row. |
| 9 | `09-raccoon-bottle-branded.png` | The raccoon-and-bottle you liked, label now branded. |
| 10 | `10-the-vault-oxblood.png` | Eagle guarding an oxblood vault door, banner reads `VAULT`. **Fills the documented frontier gap** — `vocabulary/INDEX.md` lists "oxblood reserve moment" with zero references. |
| 11 | `11-garage-night.png` | Toolbox, work lamp, bottle, two glasses, cigar. No character. **Where this audience actually drinks.** |
| 12 | `12-chasing-unicorns.png` | Raccoon chasing a winged bottle. The allocated chase. |

## Verification

`check-all.py --track mascot --placement sticker --physical 3x3in`

- **palette-check: PASS ×12**
- **spec-check: PASS ×11.** `06-bottle-hero.png` failed *aspect* only — it is 3:4 because it is
  a tall bottle, checked against a 1:1 physical size. **Operator error in the check, not a fault
  in the file.** Re-check it at its real intended size. It is 1744×2336 = 581 dpi at 3 in.
- **text-in-image: 3 BOUNCE, 7 INCONCLUSIVE, 2 PASS — and all three bounces were false.**
  `BREW7LE` (Z read as 7), `Wik` (a fragment), and "`WHISKEY LIBRARY` genuinely absent" on a file
  whose banner plainly says it. All twelve banners were zoomed and read by eye: every one is
  correct. See `docs/UNKNOWNS.md` #20.

## Before any of this is real

- [ ] Rule on #18 and #19
- [ ] Confirm `BREWZLE FEST` spelling against the festival's own materials (#14, still open)
- [ ] If a real WL bottle label exists, composite it — these are placeholders
- [ ] Bikes stay generic. No manufacturer badge, ever.
- [ ] Decide on the green shield in #7
- [ ] Raccoon needs a character sheet before he appears on a second printed sticker
- [ ] RGB, no embedded DPI, no CMYK build for brass or oxblood (#3) — print-blocked
