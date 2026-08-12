# System Reconciliation — North Star vs. Live Figma System

**This is the open question the Style Guide has to close.** The written creative direction in
this folder and the executable token set in Figma are not the same system. Every asset we
generate and every brief we hand an agency inherits whichever one we don't resolve, so it has
to be resolved once, explicitly, rather than per-asset.

Extracted token set: [`../references/figma-extract/design-system-tokens.md`](../references/figma-extract/design-system-tokens.md)

## Where they diverge

| | North Star (this folder) | Live Figma system | Verdict |
|---|---|---|---|
| **Canvas** | Near-black `#1A1614` | Light / white; neutrals run to `#FFFFFF` | **Open** — the biggest gap. Dark-luxe vs. the current light look. |
| **Accent** | Brass `#B08D57` | Primary orange `#9E5700`, Secondary gold `#E9C16F` | **Open.** Gold `#E9C16F` is the closest existing token but reads lighter and more yellow than brass. |
| **Text on dark** | Parchment `#F3ECE0` | Tertiary 100 `#F8F3E8` | **Effectively aligned** — near-identical. Pick one and delete the other. |
| **Reserve colour** | Oxblood `#5E1914` | No equivalent token exists | **Gap.** Needs adding if Vault / allocated is going to have its own colour. |
| **Body typeface** | Inter | Satoshi on the branding board; Inter in the type-scale tokens | **Conflict, three ways.** Must be settled before the Style Guide locks. |
| **Headline typeface** | Playfair Display | Playfair Display | **Aligned.** |
| **Buttons** | No boxed buttons — text + brass chevron | Full-pill buttons, black and orange | **Open.** The scope says homepage first, so this is a homepage decision. |
| **Corners** | Not specified | Rounded throughout, `full` on buttons | **Open** — hard corners read more editorial; rounded reads friendlier. |
| **Green** | "No flat green accent panels" | Green feedback ramp exists | **Not a conflict.** Semantic states are fine; the rule is about decorative panels. |

## What is already settled

Per the redesign scope: this is a design-system refinement, not a rebrand, and not a change to
the customer journey. The process is **homepage first → lock the system on the version we
prefer → roll out to remaining pages.** So these questions get answered by designing the
homepage, not by debating them in the abstract.

Also settled: Playfair Display for headlines, mobile over desktop, no animations, the new PDP
is the reference to match, and a more premium icon set is the one planned change throughout.

## How to decide

Design the homepage twice if needed — once in the current light system, once in the dark-luxe
North Star — and pick. Whichever wins becomes the locked system, and the losing values get
deleted from Figma rather than left around to be picked up by accident.

**Until this is closed:** generated imagery follows the North Star (dark, brass, near-black —
imagery is where the direction is least contested), and UI work follows the live Figma tokens.
Say which one you're working in when you brief anyone.
