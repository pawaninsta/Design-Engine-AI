# Recipes

Proven prompts that shipped. **Check here before writing a new one.**

## Currently empty — on purpose

A recipe is **earned**, via `/promote-recipe`, and only when all three are true:

1. It passed review (SHIP, not FIX).
2. It was **actually used** — shipped, printed or sent. Not "we liked it."
3. It is reproducible from the ledger.

Nothing has met that bar yet. As of 2026-08-11 nothing generated has been approved for print.

**Seeding this folder would defeat the point**, exactly like padding
`moodboard/approved/`. An empty recipe book is an honest one — it says the compounding
loop hasn't started, which is true.

## Why this folder is the point

After thirty generations you should mostly be running proven recipes with one slot swapped —
cheaper, faster, and far more consistent than prompting from scratch.

That is what makes this repo a brain rather than a wrapper: **every win becomes reusable
inventory.** Without this folder, every generation starts from zero and the system never
compounds.

## Format

See `.claude/skills/promote-recipe/SKILL.md`. The two fields people skip:

- **"The slots you swap"** — without it, a recipe is just a saved prompt. The value is knowing
  which single variable moves and what must stay fixed.
- **"What it does NOT do"** — a recipe used outside its range produces confident, wrong output.

Record the gate exit codes from when it shipped. A recipe whose `text-in-image` returned `3`
does not inherit trust it never had — every reuse still needs a human to read the lettering.
