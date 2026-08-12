---
name: harvest-reference
description: Add a visual reference to the library with its extractable move named. Use when someone shares inspiration, a link, or a screenshot worth keeping. Turns a pretty picture into something that actually changes an output.
---

# Harvest a reference

An inspiration folder full of images you liked is decoration. It changes no output, because
"here are 40 nice boxes" gives a model nothing to act on.

**Every reference carries the extractable move.** Not what it is — what to take.

---

## 1. File it correctly, and know whose it is

| Kind | Goes in | Rule |
|---|---|---|
| Third-party study material | `moodboard/reference/<bucket>/` | **Never ships. Never moves to `approved/`.** Not ours. |
| Our own asset | `moodboard/approved/` or `assets/` | Ours only |
| A raw link, unsorted | `references/inspiration-links.md` | No discipline required |

The six buckets: hero mood · bottle in scene · textures & materials · type & overlays ·
lighting · palette in the wild. Aim for **4–6 images each** — a coherent set, not a scrapbook.

`moodboard/reference/` is deny-listed for writes in `.claude/settings.json`. That is deliberate:
adding third-party material is a human decision. Ask before adding, and note that
`reference/sticker-style/` is the one folder in there that IS ours.

## 2. Write the board entry

In `references/boards/<theme>.md`:

```markdown
## REF-0NN — <source>, saved <date>

![](<relative path>)

**The move:** <the abstracted, reusable technique — NOT a description of the picture>
**Why it's ours:** <tie it to the North Star or a named brand principle>
**Producibility:** <can we actually make this? with what, at what cost, confirmed by whom>
**Classification:** in-play / adjacent / out-of-play
**Do NOT take:** <the part of this reference that is wrong for us>
```

## 3. The four fields that make it worth having

**The move is named and abstracted.** "Flood-colour interior on an otherwise unprinted box" is
reusable across assets. "Nice box" is not. If you cannot state the move in one sentence, you
have not extracted it yet.

**Tie it to brand strategy**, so it survives a taste argument. A reference defended by "I like
it" loses to the next person who doesn't.

**Producibility, with evidence.** A cost, a vendor, a date — the difference between inspiration
and a wish. Mark it **stated** if nobody has confirmed it.

**"Do NOT take" is the most valuable line and the one everyone skips.** Half of what makes a
good reference good is wrong for us. The triage in `moodboard/reference/README.md` already works
this way — most entries there are **Partial**: take the staging, leave the cool grey; take the
light, leave the food styling.

## 4. Classify honestly

| Mark | Means |
|---|---|
| **in-play** ✅ | We have shipped this. There is a file. |
| **adjacent** ◐ | Provably producible, not yet done. **The expansion frontier.** |
| **out-of-play** | Wrong for us — and it goes in `vocabulary/out-of-play.md` **with the reason** |

Never promote a mark in the retelling. An adjacent move described as verified is how the system
starts lying.

## 5. Reclassify what moved

When something adjacent gets shipped, promote it to in-play and point at the file. When a
reference gets cut, move its lesson to `out-of-play.md` with the reason — a ban with no reason
gets argued away the first time a deadline is close.

## 6. Know which buckets are starving

Per the triage and `visual-lens.md`, the two buckets that matter most are **empty**:

- **brass-on-black palette in the wild** — no usable reference, found or generated
- **oxblood reserve moments** — same

Every candidate offered for these was a green set and was cut. **Stop trying to fill them with
found references — they get filled with generated plates.** If someone brings you a reference
for these buckets, check it is not another green set before getting excited.

## 7. If it earned its place

Promote the link into `references/reference-brands.md` with a note on **exactly what to study**
— not a general aspiration. Millesima is the primary anchor; everything else is one specific
lesson.
