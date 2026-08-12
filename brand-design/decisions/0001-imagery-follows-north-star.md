# 0001 — Imagery follows the North Star until reconciliation closes

**Status:** accepted
**Date:** 2026-08-11
**Applies to:** every generated plate, sticker, badge, card and packaging concept

## Context

The written creative direction in `brand/` and the executable token set in Figma **are not the
same system**. Near-black + brass + parchment versus a light, black-and-orange set. Neither is
wrong; they have not been reconciled.

Every asset we make inherits whichever one we don't resolve. Resolving it per-asset means
resolving it inconsistently, which is worse than either answer.

The reconciliation itself is a homepage decision (`brand/system-reconciliation.md`) and it is
not ours to force from the imagery side.

## Decision

**Imagery follows the North Star. UI follows the live Figma tokens. Every brief says which one
it is in.**

`brand/palette.json` encodes this: `default_system` is `north-star`, and `scripts/palette-check.py`
judges generated imagery against it unless told otherwise.

## Consequences

**Buys:** generation can proceed today instead of waiting on a decision with no owner and no
date. Imagery is where the direction is least contested, so this is the cheapest place to commit.

**Costs:** if the homepage lands on the light system, every plate generated under this decision
is off-palette and gets regenerated. That is a real and accepted risk — the alternative was
generating nothing for an unbounded period.

**Also:** it splits the repo's colour truth in two, which is a permanent tax on anyone reading
it until reconciliation closes. `brand/palette.json` carries both systems for exactly this
reason.

## What this rules out

- Generating imagery in the Figma orange/gold palette "because that's what ships."
- Leaving the system unstated in a brief. **Never leave it implied** — this is the single most
  common way commissioned work comes back wrong.
- Treating either palette's hexes as locked. Both are starting values until the Brand Style
  Guide.
