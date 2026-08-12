---
name: audit-drift
description: Sweep shipped and stored assets against the system and write a dated finding of where things have wandered. Use monthly, before a Style Guide milestone, or when someone asks whether the brand is actually consistent. This is the artifact that proves the brain's value.
---

# Audit drift

Where have shipped assets wandered off the system? Answer it with evidence, on a date, in a file
someone can read a year from now.

---

## 1. Integrity first — does the system describe reality?

```bash
python3 .claude/hooks/session-start.py
```

Then check by hand what the hook can't:

- Every `assets/manifest.json` path resolves.
- Every folder the READMEs describe still exists **with the contents claimed**. This is not
  hypothetical: `assets/README.md` and `assets/stickers/README.md` described six `bruzo-fest`
  `.svg` files after they had been deleted and the folder renamed to `brewzle-fest`.
- Docs past their `refresh_by`.
- Broken internal markdown links.

**A doc describing files that no longer exist is drift**, and it is the most dangerous kind
because everything downstream inherits it.

## 2. Run the gates over everything shipped

```bash
for f in assets/stickers/*/*.png; do
  python3 scripts/check-all.py "$f" --track mascot --placement sticker --physical 3x3in --quiet
done
```

Do the same for `assets/print/tasting-cards/` (engraved) and
`moodboard/approved/` (photographic).

Tally the roll-ups. **Report the inconclusives separately from the passes** — an exit `3` is not
a pass, and a sweep that folds them together overstates how clean things are.

## 3. Check the system against itself

Drift is not only assets wandering from docs. Docs wander from each other:

- Does `brand/color-palette.md` still match `brand/palette.json`? The `.md` is the source of
  truth; a mismatch is a bug in the `.json`.
- Do the `vocabulary/` moves still match what `brand/` and `specs/` describe?
- Does every ✅ **verified** mark still have a file behind it? A verified move whose evidence was
  deleted has silently become **inferred**.
- Has anything in `docs/UNKNOWNS.md` actually been decided without the row being closed?
- Do the three tracks still cover everything in `assets/`? Assets belonging to no defined track
  are the clearest possible drift signal.

## 4. Write the finding

`drift/YYYY-MM-<scope>.md`:

```markdown
# Drift audit — <scope>, <date>

**Swept:** <what, how many files>
**Method:** <which gates, which docs compared>

## Roll-up
| Verdict | Count |
|---|---|
| pass / bounce / inconclusive | |

## Findings
### <N>. <title>  — severity: blocking / material / cosmetic
**What:** <the drift, with file paths>
**Evidence:** <gate output, commit, or doc passage>
**Why it happened:** <the mechanism, not the person>
**Fix:** <the specific change>
**Prevents recurrence:** <a gate, a rule, a lens entry — or "nothing, this will recur">

## What the system got right
<where a gate caught something before it shipped — this is the value evidence>

## Unknowns touched
<rows in docs/UNKNOWNS.md this audit depended on or should close>
```

## 5. Rules for the finding

**Name the mechanism, never the person.** "Generated lettering was committed before the spelling
was confirmed" is useful. Who did it is not.

**Separate blocking from cosmetic.** An audit where everything is urgent gets ignored entirely.

**Record what the system caught, not only what it missed.** The gates that fired are the
evidence this repo is worth maintaining — and that section is what you point at when someone
asks whether the brain earns its keep.

**"Prevents recurrence: nothing"** is an honest and useful answer. Write it when it is true
rather than inventing a control that won't exist.

## 6. Close the loop

Every finding lands somewhere or it didn't happen:

| Finding type | Goes to |
|---|---|
| A rule people keep breaking | A gate in `scripts/`, or a hook |
| Tribal knowledge that was missing | `visual-lens.md`, sourced and dated |
| A genuinely undecided question | `docs/UNKNOWNS.md` |
| A decision worth its rationale | `decisions/NNNN-<slug>.md` |
| A doc that lies | Fix the doc in the same pass |

An audit that produces only a document is an audit that will produce the same document next
month.
