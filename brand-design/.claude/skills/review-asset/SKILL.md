---
name: review-asset
description: Judge an existing or incoming visual asset against the Whiskey Library system — work back from a designer or agency, a generated candidate, or something already shipped. Runs the mechanical gates then the visual-review agent, and returns hard bounces with the rule each violates.
---

# Review an asset

Decide whether it is **ours**, not whether it is nice. Those are different questions and only
the first is yours to answer.

---

## 1. Establish what you are judging

- **Track** — photographic / engraved / mascot. Everything downstream depends on it.
- **Placement** — decides the spec numbers.
- **Which system** — North Star (imagery) or Figma tokens (UI).
- **Provenance** — generated here, from an agency, or already shipped? An agency piece is judged
  against the brief it was given (`specs/briefing-checklist.md`); a shipped piece against what
  the system says today, which may have moved.

If the asset carries the mark, resolve it through `assets/manifest.json` — not from memory of a
filename.

## 2. Run the gates

```bash
python3 scripts/check-all.py <image> --track <track> --placement <placement> [--physical 3x3in --print]
```

Exit `1` = hard bounce. Exit `3` = **inconclusive, and that is your work to finish**, not a
pass. Read the lettering off the image yourself and check every string against
`generation/approved-copy.json`, character by character.

## 3. Hand to the visual-review agent

`.claude/agents/visual-review.md` loads the method, looks at the in-play board, views the
candidate, checks the receipt against `generation/ledger/pull-log.jsonl`, and applies the
facts-vs-flavour calibration.

Use it rather than judging inline — an independent reviewer that treats claims as claims is the
whole mechanism. It will not bounce for taste, and it will not let a hard rule slide.

## 4. Reconcile with the open questions

Check `docs/UNKNOWNS.md` before finalising. Do not bounce something for breaking a rule that
hasn't been decided, and do not bless something whose correctness depends on an open question —
say which unknown it rides on.

Common ones that bite here: dark-luxe vs the live light system, the three-way body typeface
conflict, no CMYK build for brass or oxblood, no confirmed printer specs.

## 5. Report

```
VERDICT: SHIP / FIX / BOUNCE

HARD BOUNCES     <finding> — violates <file + passage>. Fixing it buys: <what>.
SOFT FINDINGS    <finding> — <why it matters>.
MARKS            <adjacent/inferred standards used; open UNKNOWNs this depends on>
```

Rank by severity. **A finding that wouldn't change the decision is not a finding** — cut it.

## 6. Write down what you learned

If the review surfaced something durable — a rejected direction, a vendor limit, a rule with a
real exception — add it to `visual-lens.md`, sourced and dated, in the same pass.

**A rejection you don't record is a rejection you will earn again.** If it revealed a gap in the
system rather than in the asset, add it to `docs/UNKNOWNS.md` instead.
