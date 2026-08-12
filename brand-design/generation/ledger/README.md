# Generation Ledger

Every generation, with its verdict. **An unregistered generation cannot become a recipe and
cannot be audited.**

## Files

| File | What |
|---|---|
| `YYYY-MM.md` | The human ledger — one row per generation, written by `/generate-asset` |
| `pull-log.jsonl` | The machine log — written by `.claude/hooks/pull-log.py`, appended on every generation and design pull |

## Why both

The `.md` is what a person reads. The `.jsonl` is **evidence**.

A model can write anything into a markdown ledger, including a row for a generation that never
happened. `pull-log.jsonl` is written by a hook the model does not control, so the
`visual-review` agent uses it to check receipts: if a receipt claims a plate was generated from
named moves, the log either corroborates it or it doesn't.

**Self-reported tool use is a claim. The hook log is not.**

## Row format

```markdown
### <YYYY-MM-DD> — <kebab-name>
**Track:** photographic | engraved | mascot   **Model:** <model + settings>
**Moves:** [move:...] [move:...]
**Style ref:** <path, mascot track>
**Prompt head:** <first ~200 chars, verbatim>
**Gates:** prompt-lint 0 · palette-check 0 · text-in-image 3 · spec-check 0
**Verdict:** SHIP / FIX / BOUNCE — <one line why>
**Used:** <where it went, or "not used">
```

**Record the gate exit codes verbatim**, including the `3`s. A `3` on `text-in-image` means the
lettering was never machine-verified — anyone reusing that generation needs to know a human read
it by eye, or that nobody did.

## Housekeeping

One file per month. Do not rewrite history: if a generation was later withdrawn, **append the
withdrawal to its row** rather than deleting it. The withdrawn Bruzo Fest set is more useful as
a record than as a gap.
