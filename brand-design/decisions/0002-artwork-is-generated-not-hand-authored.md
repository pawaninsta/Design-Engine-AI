# 0002 — Artwork is generated, never hand-authored (rule zero)

**Status:** accepted
**Date:** 2026-08-11 (established in commit `231eda5`)
**Applies to:** every logo, sticker, badge, seal, icon, illustration and photographic plate

## Context

An assistant asked for a sticker will helpfully emit `<svg>`. It is fast, it looks plausible,
and it is wrong: hand-authored vector art does not match the engraved style, does not match the
palette, and **quietly becomes a fake brand asset the moment someone reuses it.**

The failure is not that the output is bad. It is that it is *good enough to be reused* while
belonging to no system.

## Decision

**Every brand asset is produced through the Higgsfield MCP and filed as the model returned it.**

No hand-written SVG, no CSS shapes, no drawn approximation, no "quick placeholder." This binds
people and AI assistants alike.

Written direction, prompts, indexes and briefs are ours to write. **Artwork is not.**

| Job | Model |
|---|---|
| Photographic plates, bottle-in-scene, hero imagery | `marketing_studio_image` |
| Engraved illustration, badges, seals (System A) | `recraft_v4_1`, `model_type: "vector"` |
| Mascot badges, stickers (System B) | `gpt_image_2` + style reference |

That the output is an `.svg` file is fine — `recraft_v4_1` returns genuine vector paths, which
is what a print shop needs for die-cutting. **What matters is that a model generated it, not
that someone typed it.**

## Consequences

**Buys:** a single provenance for every asset, and a style that cannot drift by hand. It also
makes the pipeline auditable — `generation/ledger/pull-log.jsonl` records what was actually
generated, which a hand-drawn file would not appear in.

**Costs:** you cannot make a two-minute tweak by editing a path. A change means a regeneration,
which is slower and sometimes worse than the edit would have been.

**Also:** it puts real weight on the prompt layer. If prompts are freehand, the consistency this
buys is lost anyway — which is why `generation/prompt-grammar.md` and `scripts/prompt-lint.py`
exist alongside this rule rather than as a nicety.

## What this rules out

- Hand-writing SVG for a brand asset, by anyone, for any reason including "just a placeholder."
- Tracing or redrawing the logo. The mark is **placed** from `assets/manifest.json`.
- Recreating a partner's mark — see `0004`.
- Editing a generated asset's paths by hand rather than regenerating it.
