# Board — Sticker / Mascot (System B)

**This board is different from every other one here: these images are ours.**

`moodboard/reference/sticker-style/` holds nine existing Whiskey Library stickers. They are not
third-party study material — they are the defining reference for **System B — Mascot Badge**,
and the style anchor to pass into any new sticker generation.

Because they are ours, the classification is mostly **in-play ✅**. That is what an in-play board
looks like when the work has actually shipped.

---

## The character, before the moves

**A bald eagle in aviator sunglasses, holding a glass of bourbon.** Constant across seven of the
nine.

**The move:** the mascot is **a specific character, not a style.** Describing the style in words
reproduces the style but not the character, and a drifting mascot reads as a knock-off of our
own set.
**How to apply:** pass an existing sticker as a **style reference**. This is the single thing
that keeps the set coherent.

## The style anchors

| Purpose | File | Why |
|---|---|---|
| **Default** | `wl-sticker-heroes-we-call-dad.png` | Cream ring, dark type — the cleanest example of the system |
| **Premium / dark-luxe** | `wl-sticker-bourbon-mystery-box.png` | Deep green + heavy gold keyline, light bursting from a WL crate |

**Never** anchor on `wl-sticker-engraved-portrait.png` (System A) or
`wl-sticker-logo-on-black.png` (identity sticker) — they will pull a generation off-system.

## The moves this set establishes

### REF-020 — The ring is a variable, the wordmark is not ✅
`wl-sticker-heroes-we-call-dad.png` + `wl-sticker-legends-we-call-dad.png`

**The move:** the same centre scene with an **inverted ring** — cream/dark type, then
charcoal/cream type. Ring colour, ring type colour and tagline all move; `WHISKEY LIBRARY`
arcing the top does not.
**Why it's ours:** it is the constant that makes a set read as a set rather than a collection.
**Classification:** in-play ✅

### REF-021 — The occasion drives the sticker ✅
All nine.

**The move:** every sticker is **occasion-led** — a holiday, a season, a product. None is
decorative.
**Why it's ours:** the same scarcity discipline oxblood and the engraved crest get. A sticker
with no occasion is merch nobody asked for, and it dilutes the ones with a reason.
**How to apply:** a brief with no occasion is incomplete. Ask.
**Classification:** in-play ✅

### REF-022 — The year stamp ✅
`wl-sticker-holiday-pour-2025.png`

**The move:** `HOLIDAY POUR · 2025` — a **year stamp on the bottom arc**, which turns a seasonal
sticker into a dated collectable and gives next year's a reason to exist.
**Classification:** in-play ✅

### REF-023 — How far the mascot stretches ✅
`wl-sticker-give-thanks-sip-slowly.png` — the eagle as a turkey.

**The move:** the character can take an **occasion costume** and stay recognisable.
**Do NOT take:** this is the ceiling, not the target. Push the costume further and the character
stops being the constant.
**Classification:** in-play ✅

### REF-024 — The lettering ceiling ✅
`wl-sticker-freedom-tastes-better-aged.png`

**The move:** a **two-line bottom arc**. It works, and per the set's own README it is "the
busiest lettering in the set."
**Do NOT take:** as a default. Short taglines arc cleanly; two lines is the ceiling.
**Classification:** in-play ✅ — but treat as the limit case.

### REF-025 — The dark-luxe frontier ◐
`wl-sticker-bourbon-mystery-box.png`

**The move:** **deep green ring + heavy gold keyline**, with light bursting from a `WHISKEY
LIBRARY` crate — the most premium of the set and the closest to the North Star.
**Why it matters:** it is the bridge between the merch system and the dark-luxe direction, and
it proves the mascot badge can carry the premium register.
**Classification:** adjacent ◐ for the register itself — one sticker is a data point, not a
system.

---

## The two outliers

`wl-sticker-engraved-portrait.png` is System A. `wl-sticker-logo-on-black.png` is an identity
sticker. **Neither is a mascot badge.**

Do not average them into the style reference. Whether they become a distinct smaller premium
line or get dropped from the sticker programme is **an open decision**
(`docs/UNKNOWNS.md`) — and it should be made deliberately rather than by drift.

## The lesson this board exists to prevent

Generated lettering shipped as `BRUZO FEST` across six stickers before anyone confirmed the
festival is **Brewzle Fest**. The set was withdrawn.

**Every rendered string goes in `generation/approved-copy.json` before generation**, and it gets
read off the finished image by eye — arced ring lettering defeats OCR, so
`scripts/text-in-image.py` returns inconclusive on most badges rather than passing them.

A confident, well-formed misspelling is unreadable as an error precisely because it looks
finished.
