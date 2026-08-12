# Bounced

Kept, not deleted — a rejection you don't record is a rejection you will earn again.

## `bf26-opelika-bottling-plant.png`

**Bounced 2026-08-11. Hard rule-3 violation: unapproved rendered copy, including a fabricated
historical claim about a real venue.**

Renders, on the building and water tower:

| String | Status |
|---|---|
| `OPELIKA ALABAMA` | approved |
| `OPELIKA BOTTLING WORKS` | **not in `generation/approved-copy.json`** |
| `EST. 1906` | **not approved, and invented.** Brewzle Fest 2026 is held at the Bottling Plant Event Center in Opelika. The model attached a founding date to a real building. We have no source for it and it is very likely wrong. |

Putting an invented founding year on a real venue on a co-branded festival sticker is the kind
of error that gets noticed by exactly the people the sticker is for.

**`scripts/text-in-image.py` returned INCONCLUSIVE on this file** — zero strong OCR reads. The
signage is small background lettering and the ring type is arced, so the checker was blind to
both. It was caught by zooming in and looking. Same pattern as
`brewzle-fest-diecut/brewzle-fest-rickhouse.png`, which renders the invented
`KENTUCKY RICKHOUSE No. 7` and which the checker actively **PASSED**.

**The lesson:** on the mascot track the checker cannot clear a file. It can only catch a
confident wrong read. Background signage in a generated scene is unapproved copy by default —
either prompt it out, or zoom in and read every legible surface before approving.
