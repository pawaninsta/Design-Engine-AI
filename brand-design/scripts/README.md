# Scripts — the mechanical layer

Deterministic gates. **They cannot be talked out of a flag**, which is the entire point: a model
reviewing its own work rationalises anything, and these do not reason.

They are deliberately dumb. Knowing *which* flags matter is the judgment layer's job —
`.claude/agents/visual-review.md`, which can actually see the image.

## The four gates

| Script | When | Proves |
|---|---|---|
| `prompt-lint.py` | **Before** generating | The prompt is assembled from named moves, carries its required negatives and clauses, has no slop, no raw hex, no unapproved lettering. |
| `palette-check.py` | After | Dominant colours vs the brand palette in LAB, by ΔE. Turns "close enough" into a number. |
| `text-in-image.py` | After | Every rendered string is approved and correctly spelled. |
| `spec-check.py` | After | Dimensions, aspect, effective print DPI, colour mode, weight. |

`check-all.py` runs the three post-generation gates together and rolls up the verdict.

**`prompt-lint.py` is the one to trust most.** It runs pre-spend — the structural advantage this
domain has over any after-the-fact review. It is also enforced: `.claude/hooks/prompt-gate.py`
blocks a generation call whose prompt fails the checks that can be judged without the job file.

## Running them

```bash
python3 scripts/prompt-lint.py job.json

python3 scripts/check-all.py <image> --track mascot --placement sticker --physical 3x3in --print

python3 scripts/palette-check.py <image> --track photographic
python3 scripts/text-in-image.py <image> --track mascot --verbose
python3 scripts/spec-check.py   <image> --placement hero
```

Job file shape for `prompt-lint.py`:

```json
{
  "track": "mascot",
  "prompt": "[move:masc-round-badge] ...",
  "negative": "no watermark, no signature, no engraved, no misspelled text",
  "lettering": ["WHISKEY LIBRARY", "BREWZLE FEST"],
  "style_reference": "moodboard/reference/sticker-style/wl-sticker-heroes-we-call-dad.png"
}
```

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Pass |
| `1` | Hard bounce — do not ship |
| `2` | The gate could not run (missing file, missing dependency) |
| `3` | **Inconclusive** — nothing provably wrong, nothing provably right |

**Exit 3 is a real answer, not a failure of nerve.** It exists because a gate that guesses is
worse than one that says it doesn't know. Route it to the visual-review agent.

## What these can and cannot prove

Honest limits, because a gate trusted beyond its evidence is how bad work ships with a receipt.

**`text-in-image.py`** reads straight text well and *arced* text badly. Measured on our own
stickers, tesseract recovers only fragments — `LIB` from LIBRARY, `THE` from a tagline. So it is
asymmetric on purpose:

- A confident read matching a **retired or unapproved** string → hard bounce. Reliable, and it
  is the `BRUZO FEST` case.
- Poor coverage on a track that should carry text → **inconclusive**, escalated to the agent.

Across the twelve current Brewzle Fest stickers this yields 2 bounces, 1 pass and 9 inconclusive
— the 9 being ring-arced lettering. That is the tool working correctly, not failing. **It never
fabricates a pass.**

**`palette-check.py`** judges what *carries* the frame (≥4% share), so slivers and speculars are
ignored. It runs **advisory** on the mascot track, where ring colour is a documented variable
(cream / charcoal / navy / forest green / burnt orange), and **binding** on photographic and
engraved. Validated against a known-bad case: it independently rejects the green Macallan set
that the team hand-cut, on 5 off-palette greens carrying 55% of the frame.

**`spec-check.py`** is arithmetic and therefore exact — but its *placement table* is our
assumption, and its print numbers are **stated, not confirmed with a vendor**
(`docs/UNKNOWNS.md` #4). The real print gate is `--physical` + `--min-dpi`, not a pixel floor.

**None of them** can tell you whether an asset looks like Whiskey Library. Mechanical clean is
necessary, not sufficient.

## Dependencies

```bash
pip install Pillow pytesseract
brew install tesseract
```

All present on this machine as of 2026-08-11 (Pillow 12.2.0, tesseract at
`/opt/homebrew/bin/tesseract`). Without tesseract, `text-in-image.py` returns `3` rather than
failing — it degrades to inconclusive rather than pretending.
