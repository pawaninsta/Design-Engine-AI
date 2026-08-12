# Composition Vocabulary

The framing and layout moves. Direction lives in `brand/composition-and-overlays.md`; this file
names the moves so a prompt or a layout brief can cite them.

Composition splits in two, and the split matters: some moves are **generated** (they constrain
what the image model puts in frame) and some are **placed** (they happen in layout, after the
image exists). Confusing the two is how copy ends up baked into a plate.

Marks: **✅ verified** · **◐ adjacent** · **○ inferred**.

---

## Generated — these go in the prompt `[move:comp-*]`

The image model must leave room. It will not do this unless told, explicitly, every time.

| Move | Fragment | Mark |
|---|---|---|
| `comp-text-safe-lower-third` | `composition reserves a clear, uncluttered text-safe zone in the lower third` | ✅ |
| `comp-text-safe-right-third` | `composition reserves a clear, uncluttered text-safe zone on the right third` | ✅ |
| `comp-text-safe-left-third` | `composition reserves a clear, uncluttered text-safe zone on the left third` | ✅ |
| `comp-negative-space-majority` | `most of the frame quiet and empty, the subject small and deliberate` | ✅ |
| `comp-off-centre-subject` | `subject placed off-centre, not centred in frame` | ✅ |

**The text-safe zone is the single rule most likely to be broken by a generated image if it
isn't stated explicitly.** It is not a stylistic preference — it is what makes one scene
reusable across campaigns, locales and price points. State the position, every time.

`comp-negative-space-majority` is the editorial-restraint move: *"the frame should feel like it
could hold more and chooses not to."* Where there is a choice between adding an element and
removing one, remove. Clutter reads cheap, and the brand is built on the opposite claim.

## Placed — these happen in layout, never in the prompt

Putting any of these in a prompt is a hard failure. Copy is live text, always.

### `comp-millesima-stack` ✅

Over a full-bleed photograph, stack four things **and nothing else**:

1. **Eyebrow** — Inter, all-caps, tracked out, small.
2. **Headline** — Playfair Display, large, short.
3. **Subline** — Inter, one line where possible, two at most.
4. **Chevron** — a brass `›`.

The eyebrow is the smallest thing on the page and does the most structural work: it names the
category or moment so the headline underneath can stay short.

**No boxed buttons.** The chevron *is* the call to action. A rectangle with a fill around the
words is the fastest way to make a premium page look like a template.

### `comp-gradient-scrim` ✅
A dark-to-transparent gradient beneath the text stack. Guarantees legibility without flattening
the photograph. **A gradient, never a solid panel — if you can see where it ends, it is too
strong.**

### `comp-card-label-bottom-left` ✅
Card labels sit bottom-left with a brass chevron. **Consistent placement across every card is
what makes a grid read as a system rather than a collection.**

### `comp-brass-underline-one-word` ✅
A brass underline may accent **one** key word in a headline. One word, not a phrase.

### `comp-quiet-discount` ✅
Discounts are quiet and typographic — "up to X% off with code". Never a garish badge, and
**never a strikethrough on an allocated or Vault bottle.**

### `comp-logo-on-dark-quiet` ✅
The mark goes over the darkest, quietest part of the frame, or over the scrim — **never over the
bottle or the label.** Clear space of at least the emblem's height. Below ~120px wide, emblem
only.

### `comp-partner-shelf` ✅
Partner marks get a fixed height, generous clear space and one placement, so a page of them
reads as a curated shelf rather than logo soup. Never restyled to match us.

## Headline behaviour

A Playfair headline crowded by other elements loses the entire effect — the serif needs negative
space around it to read as editorial rather than as decoration. Set it large and give it room.

Body copy stays quiet. Prices are body weight, brass coloured, and never compete with the
headline.

## Aspect ratios

| Use | Ratio |
|---|---|
| Hero / full-bleed banner | 16:9 |
| Card / tile | 4:5 or 1:1 |
| Mobile hero | 4:5 |
| Texture / material plate | 1:1 |

**Mobile takes priority over desktop when the scale has to give.** Placement-specific safe areas
and weight budgets are in `asset-types/web-imagery.md`.

## Frontier ◐

- ◐ **`comp-text-safe-upper-third`** — implied by `scene-barrel-head-macro` ("upper or lower
  third") but never actually shipped as an upper-third overlay. Mark adjacent if used.
- ○ **Full-bleed with no overlay at all.** Editorial restraint taken to its end — an image that
  carries a section with no words on it. Inferred from the north star, not stated anywhere.
