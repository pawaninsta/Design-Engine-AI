---
name: promote-recipe
description: Turn a generation that shipped and held up into a reusable named recipe. Use after an asset has passed review and actually been used. This is the compounding loop — it is what makes the repo a brain rather than a wrapper.
---

# Promote a recipe

A generation that shipped and worked is **inventory**. Left in the ledger it is history; promoted
to a recipe it is reusable.

After thirty generations you should be mostly running proven recipes with one slot swapped —
cheaper, faster, and far more consistent than prompting from scratch. That is the whole point.

---

## 1. Earn it — three gates, no exceptions

A recipe is promoted only when **all three** are true:

1. **It passed review.** The visual-review agent said SHIP, not FIX.
2. **It was actually used.** Shipped to a real surface, printed, or sent. Not "we liked it."
3. **It is reproducible.** The prompt, the moves, the model and the settings are recorded in the
   ledger, and re-running them gets you the same kind of asset.

If any is false, leave it in the ledger. `generation/recipes/` is deliberately empty until
something earns it — **seeding it would defeat the point**, exactly like padding
`moodboard/approved/`.

## 2. Write it

`generation/recipes/<kebab-name>.md`:

```markdown
# Recipe — <name>

**Track:** photographic | engraved | mascot
**Model:** <model + settings>
**Promoted:** <date>, from `generation/ledger/<YYYY-MM>.md`
**Proven by:** <the asset that shipped, and where it went>

## What it makes
<one line>

## The prompt

[move:...] [move:...] [move:...]
<the full assembled prompt, verbatim as it ran>

**Negative:** <verbatim>
**Style reference:** <path, mascot track>
**API fields:** colors / background_color / resolution (engraved track)

## The slots you swap

| Slot | Swap to | Leave alone |
|---|---|---|
| SCENE | any `scene-*` | everything else |

## What it does NOT do
<the limits — where this recipe breaks down and you need a fresh prompt>

## Gate results when it shipped
prompt-lint · palette-check · text-in-image · spec-check  — with exit codes
```

## 3. The two fields people skip

**"The slots you swap."** A recipe without this is just a saved prompt. The value is knowing
which single variable moves and what must stay fixed — the fixed remainder is what makes plates
look like siblings.

**"What it does NOT do."** A recipe used outside its range produces confident, wrong output.
State where it breaks: the scene it can't hold, the ratio it distorts at, the occasion whose
tagline is too long to arc.

## 4. Record the gate results verbatim

Copy the exit codes from when it shipped. A future reviewer needs to know whether
`text-in-image.py` returned `0` or `3` for this recipe — if it was `3` (arced lettering, the
normal case for mascot badges), every reuse also needs a human to read the lettering by eye.

**A recipe does not inherit trust it never had.**

## 5. Update the index and the vocabulary

- Add a row to `generation/recipes/README.md`.
- If the recipe proved an **adjacent** move, promote it to **verified** in the relevant
  `vocabulary/` file and cite the shipped file as evidence. That is how the vocabulary grows
  without drifting.
- If it taught something durable about the brand, write it into `visual-lens.md`, dated.

## 6. Retire recipes that stop working

A recipe whose model has changed, whose style reference has been superseded, or whose output
stopped passing review gets **retired, not quietly edited**. Move it to a `## Retired` section
with the date and the reason.

A recipe that silently stopped working is worse than no recipe, because it carries the authority
of having once shipped.
