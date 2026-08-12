---
name: generate-asset
description: Generate a Whiskey Library visual asset end to end — photographic plate, engraved vector, or mascot badge. Use whenever someone asks for an image, plate, sticker, badge, seal, hero, or texture to be made. Runs the prompt grammar, the pre-spend lint, generation, the mechanical gates, visual review, and registration in the ledger.
---

# Generate an asset

**Never freehand a prompt.** Prose regresses to the model's defaults and you get twelve images
that aren't siblings. Assemble from `generation/prompt-grammar.md` using named moves.

Rule zero: artwork is generated through the **Higgsfield MCP**, never hand-authored. If you find
yourself about to write `<svg>`, stop.

---

## 1. Intake — refuse an incomplete brief

Establish, and do not guess:

- **Track** — photographic / engraved / mascot. This decides the model, the grammar and whether
  lettering is allowed at all.
- **Placement** — where it goes. Pull aspect, minimum width and weight budget from
  `asset-types/web-imagery.md` or the relevant `asset-types/*.md`.
- **Occasion** — mascot badges only. **No occasion means the brief is incomplete — ask.** Every
  one of the nine existing stickers has a reason to exist; a decorative one dilutes them.
- **Which system** — imagery follows the North Star; UI follows Figma tokens
  (`brand/system-reconciliation.md`). Say which in the receipt.

## 2. Check for an existing recipe first

```bash
ls generation/recipes/
```

A proven recipe beats a fresh prompt. If one fits, run it with the slots swapped and skip to
step 5. This is the compounding loop — after thirty generations most work is recipe reuse.

## 3. Load, and actually look

- `vocabulary/INDEX.md` + the track's detail file
- `brand/color-palette.md` — colours by **name**
- `vocabulary/out-of-play.md` — the named enemies
- `visual-lens.md` — it outranks generic practice
- **View the reference images**: `moodboard/reference/sticker-style/` for mascot,
  `assets/print/tasting-cards/` for engraved, `moodboard/approved/` for photographic
  (currently empty — say so).

## 4. Compose from the grammar

Fill every slot from a named move. Write the job file:

```json
{
  "track": "mascot",
  "prompt": "[move:masc-round-badge] [move:masc-top-arc-wordmark] ...",
  "negative": "<standing + per-track, from generation/negatives.md>",
  "lettering": ["WHISKEY LIBRARY", "BREWZLE FEST"],
  "style_reference": "moodboard/reference/sticker-style/wl-sticker-heroes-we-call-dad.png"
}
```

**Before writing any `lettering` value, add it to `generation/approved-copy.json`** — spelled
exactly as it will appear, and verified against a real source. This is the step that was skipped
when six stickers shipped reading `BRUZO FEST`.

## 5. Lint — the pre-spend gate

```bash
python3 scripts/prompt-lint.py job.json
```

Fix and re-run until clean. Do not argue with it; it cannot be argued with. `.claude/hooks/prompt-gate.py`
will block the generation call anyway.

## 6. Generate a small batch

Variants, not one shot. Use `generate_image_batch` + `jobs_wait`, then `show_generation_by_ids`.

| Track | Model | Key settings |
|---|---|---|
| photographic | `marketing_studio_image` | reference media where useful |
| engraved | `recraft_v4_1` | `model_type: "vector"`, `resolution: "2k"`, `colors` + `background_color` passed explicitly |
| mascot | `gpt_image_2` | high quality, **style reference attached** |

Pass the palette as the `colors` **API field** on the engraved track — never as prose.

## 7. Mechanical gates on every candidate

```bash
python3 scripts/check-all.py <image> --track <track> --placement <placement> [--physical 3x3in --print]
```

`1` = drop it. `3` = **inconclusive, not pass** — carry it to step 8 and read the lettering by
eye. Arced ring text defeats OCR; 9 of the 12 current stickers land here.

## 8. Visual review

Hand survivors to the **visual-review** agent. It views the candidate against the in-play board
and returns hard bounces with the passage each violates. It is also where every exit-3 gets
resolved by actually reading the image.

## 9. Post-process

`remove_background` (die-cut), `upscale_image` (print dpi), `reframe` (aspect),
`outpaint_image` (extend a text-safe zone). Re-run `spec-check.py` after — post-processing
changes the numbers.

## 10. Register in the ledger

Append to `generation/ledger/YYYY-MM.md`: date, track, moves, model, prompt head, gate results,
verdict, where used. An unregistered generation cannot become a recipe and cannot be audited.

## 11. If it shipped and held up

Run `/promote-recipe`. That is what makes this a brain rather than a wrapper.

---

## Receipt

Every delivery carries one:

```
Track:        photographic | engraved | mascot        System: North Star | Figma
Moves used:   [move:...] [move:...]
Palette:      colour NAMES
References:   which board entries / style reference
Assets placed: manifest ids + master paths
Checks:       prompt-lint · palette-check · text-in-image · spec-check (exit codes)
Lettering:    every rendered string + approved status
Marks:        anything adjacent or inferred rather than verified
```

Check your own receipt before sending. A raw hex in Palette, a file not in the manifest under
Assets, or an empty Moves on a make task means the work is wrong — **rebuild it, don't caveat
it.**

## Refuse rather than improvise

- No occasion on a mascot badge → ask.
- A string you cannot verify the spelling of → stop and ask. This is the expensive one.
- A partner or co-brand mark → **never generated.** Reserve a cartouche and composite the
  supplied file. If the file doesn't exist, the asset doesn't either.
- An asset type with no defined track → do not invent one. Log it in `docs/UNKNOWNS.md`.
