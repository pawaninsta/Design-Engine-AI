# 0003 — Two illustration systems, never mixed

**Status:** accepted
**Date:** 2026-08-11
**Applies to:** every badge, sticker, seal, ornament, card and packaging flourish

## Context

The repo originally described **one** illustration style — vintage engraved line art, gold on
parchment, read off the Mystery Box tasting cards.

But nine Whiskey Library stickers already existed in a completely different language:
full-colour cel-shaded cartoon badges built around a mascot — a bald eagle in aviator sunglasses
holding a glass of bourbon.

Both are real, both are ours, and both work. Writing down only one would have made the other
permanently off-system — and it is the one customers actually keep.

## Decision

**We own two illustration systems. Each has a job. They are never mixed in one composition.**

| | System A — Engraved | System B — Mascot Badge |
|---|---|---|
| Looks like | Fine-line banknote etching, gold on parchment | Full-colour cel-shaded cartoon |
| Feels | Rare, allocated, quiet, premium | Warm, funny, collectable, human |
| Job | Product, packaging, provenance | Merch, community, seasonal, events |
| Model | `recraft_v4_1`, `model_type: "vector"` | `gpt_image_2` + style reference |
| Anchor | `assets/print/tasting-cards/` | `moodboard/reference/sticker-style/` |

This is **hard rule 6** in `CLAUDE.md`, and it is enforced from both sides in
`generation/negatives.md`: the engraved track suppresses `cartoon` and `mascot`; the mascot track
suppresses `engraved`, `crest` and `heraldry`.

## Consequences

**Buys:** the merch line can be warm and funny without diluting the allocated, quiet register
the product side depends on. One system cannot do both jobs — an engraved Father's Day sticker
would be joyless, and a cartoon Vault marker would be absurd.

**Costs:** two systems is two sets of rules, two models, two style anchors, and a permanent risk
of contamination. It also means "what does a Whiskey Library illustration look like?" has no
single answer, which is harder to brief.

**Also:** a third thing exists and is neither — the **UI icon set**, which must stay legible at
16–24px. Neither system can do that job. It takes the engraved style's *warmth and weight*
without its ornament, and nothing of the mascot.

## What this rules out

- An engraved crest inside a cartoon badge, or cartoon shading on an engraved card. It reads as
  a mistake in both directions.
- Using the engraved style for UI iconography.
- Averaging the two style anchors. `wl-sticker-engraved-portrait.png` is System A and must not
  be used as a mascot style reference.
- Inventing a **third** asset language without a decision. Assets belonging to no defined track
  have no vocabulary move, no checker track and no approved-copy policy — either a look becomes
  sanctioned with its own moves and gates, or it does not exist.
