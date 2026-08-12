# Typography

A characterful editorial serif over a neutral, legible sans. The pairing is what keeps
everything reading premium rather than merely dark.

| Role | Typeface | Treatment |
|---|---|---|
| Headlines | **Playfair Display** | Editorial serif, high contrast. Used large for heroes and section titles. |
| Body & UI | **Inter** | Clean modern sans. Captions, subcopy, navigation, prices. |
| Eyebrow | **Inter** | All-caps, tracked out, small. Sits above the headline. |

> **Body typeface is unresolved.** This document specifies Inter. The Figma branding board
> specifies **Satoshi** for subheadline and body, while the Figma type-scale tokens are built
> on Inter. One of the three has to win before the Style Guide locks. See
> [system-reconciliation.md](system-reconciliation.md).

## How it behaves

Headlines are set large and given room. A Playfair headline crowded by other elements loses
the entire effect — the serif needs negative space around it to read as editorial rather than
as decoration.

The eyebrow is the smallest thing on the page and does the most structural work: it names the
category or moment in all-caps, tracked out, so the headline underneath can stay short.

Body copy stays quiet. Sublines are one line where possible, two at most. Prices are body
weight, brass coloured, and never compete with the headline.

A brass underline may accent a single key word in a headline. One word, not a phrase.

## Scale

The working numeric scale lives in the Figma design system (headings 68 / 56 / 46 / 38 / 32 /
26 / 22 px, body 18 / 16 / 14 / 12 / 10 / 8 px) and is captured in
[../references/figma-extract/design-system-tokens.md](../references/figma-extract/design-system-tokens.md).
Mobile takes priority over desktop when the scale has to give.
