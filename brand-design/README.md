# Whiskey Library — Brand Design System

The single home for our brand's visual direction. Written direction, mood board, reference
library, image-generation specs, and owned image assets.

**This is not app code.** No components, no build step. It exists so that every image we
generate, every asset we make, and every brief we hand an agency comes from the same place and
comes out looking like the same brand.

> **A collector's library rendered in a glass — allocated, rare, quietly premium. Spirits-led,
> wine a strong second. Warm brass on near-black, editorial restraint, the hush of a candlelit
> cellar.**

Notion mood board: https://app.notion.com/p/3b995f215d41819b8ec5f32191953341

---

## Read this first

The written direction here and the live Figma design system **are not currently the same
system** — dark-luxe brass-on-black versus a light, black-and-orange token set. Neither is
wrong; they just haven't been reconciled. Before using either, read
[`brand/system-reconciliation.md`](brand/system-reconciliation.md).

Until it's closed: **imagery follows the North Star, UI follows the Figma tokens, and every
brief says which one it's in.**

## Rule zero

**Visual assets are generated through the Higgsfield MCP, never hand-authored.** No hand-written
SVG, no drawn approximations, no placeholders. This binds people and AI assistants alike — if
you are an assistant about to emit `<svg>` for a brand asset, stop and generate it instead.
Prompts, direction and indexes are ours to write; artwork is not. Full rule and model table:
[`specs/image-generation-spec.md`](specs/image-generation-spec.md).

---

## For assistants: this repo is instructions, not documentation

[`CLAUDE.md`](CLAUDE.md) is the operating contract and it loads every session. It carries the
hard rules, the precedence order when sources conflict, the map, and the receipt every
deliverable has to produce. **Read it before making, briefing or judging anything.**

The failure mode it exists to prevent: *an asset that could have been made without this repo is
a failed asset, even when it looks good.*

| Layer | Where | What it does |
|---|---|---|
| **Contract** | [`CLAUDE.md`](CLAUDE.md) | Hard rules, precedence, the map, receipts |
| **Tribal knowledge** | [`visual-lens.md`](visual-lens.md) | What failed and why. **Outranks generic design practice** |
| **Vocabulary** | [`vocabulary/`](vocabulary/) | Named moves (`[move:*]`), and [`out-of-play.md`](vocabulary/out-of-play.md) — the forbidden aesthetic with reasons |
| **Grammar** | [`generation/prompt-grammar.md`](generation/prompt-grammar.md) | Prompts are **assembled from named moves, never freehand** |
| **Gates** | [`scripts/`](scripts/) | Four deterministic checks. `prompt-lint` runs **before you spend** |
| **Judgment** | [`.claude/agents/visual-review.md`](.claude/agents/visual-review.md) | Views the asset against the board; hard bounces cite the rule |
| **Per-type specs** | [`asset-types/`](asset-types/) | Sticker, packaging, web imagery, print card |
| **Manifest** | [`assets/manifest.json`](assets/manifest.json) | **Which file is the real one.** Resolve every asset through it |
| **Named blanks** | [`docs/UNKNOWNS.md`](docs/UNKNOWNS.md) | What the brand hasn't decided. *A named blank beats a confident guess* |
| **Decisions** | [`decisions/`](decisions/) | Why it's like this. Most "obvious improvements" were rejected here |

Anything execution-shaped routes through a skill in `.claude/skills/`: `generate-asset` ·
`brief-asset` · `review-asset` · `harvest-reference` · `promote-recipe` · `audit-drift`.

Quick check on any candidate asset:

```bash
python3 scripts/check-all.py <image> --track mascot --placement sticker --physical 3x3in
```

Exit `0` pass · `1` bounce · **`3` inconclusive — that is a real answer, not a pass.** Arced
lettering defeats OCR, so most mascot badges land there and need reading by eye.

---

## Folder map

```
brand-design/
├── brand/                        The locked creative direction
│   ├── visual-north-star.md      The one sentence everything answers to
│   ├── color-palette.md          Brass, oxblood, parchment, cellar stone, amber
│   ├── typography.md             Playfair Display + a sans, and the eyebrow
│   ├── photography-and-imagery.md  Real bottles, styled scenes, text-safe zones
│   ├── composition-and-overlays.md The Millesima overlay system
│   ├── logo-and-marks.md         The identity and how to place it
│   ├── illustration-and-badges.md  The engraved gold-on-parchment style
│   ├── do-and-dont.md            The short version
│   └── system-reconciliation.md  ⚠️ Where direction and Figma disagree
│
├── moodboard/
│   ├── reference/                    Drafted references by bucket, awaiting review
│   ├── approved/                 Approved references — our assets only
│   ├── approved/                     Owned AI-generated plates, indexed
│
├── references/
│   ├── reference-brands.md       Who we study and exactly what for
│   ├── inspiration-links.md      Running list — drop raw links here
│   └── figma-extract/            Tokens pulled from the live Figma system
│
├── specs/
│   ├── image-generation-spec.md  The prompt formula
│   ├── scene-library.md          Reusable scenes any bottle drops into
│   └── briefing-checklist.md     Run before generating or commissioning
│
├── assets/
│   ├── logos/whiskey-library/    Our identity — .ai / .pdf / .jpg
│   ├── logos/partner-brands/     Distillery marks for brand pages
│   ├── stickers/brewzle-fest/    Generated mascot-badge stickers (.png)
│   ├── print/tasting-cards/      Mystery Box card backs
│   └── fonts/                    Empty until licences are confirmed
│
└── guidelines/                   Future Brand Style Guide — separate effort
```

## How to use it

**Generating an image.** Pick a scene from [`specs/scene-library.md`](specs/scene-library.md),
build the prompt with [`specs/image-generation-spec.md`](specs/image-generation-spec.md), check
it against [`specs/briefing-checklist.md`](specs/briefing-checklist.md), then file the result in
`moodboard/approved/` with an index row.

**Briefing a designer or agency.** Send the five documents listed in
[`specs/briefing-checklist.md`](specs/briefing-checklist.md) and say which system the work is
in. Accept the work against the same checklist.

**Adding a reference.** Raw links go in
[`references/inspiration-links.md`](references/inspiration-links.md). Images go into a bucket in
`moodboard/reference/`. Kishan drafts, Pawan approves, and **only approved, owned assets move to
`moodboard/approved/`** — third-party reference imagery stays in `reference/` as study material and
never ships.

**Changing the direction.** Edit the file, commit with a reason. `brand/` is the source of
truth; everything else supports it.

## Related

| | |
|---|---|
| Redesign scope | https://app.notion.com/p/3b995f215d4181aa806ddae895450811 |
| Figma — Design System | https://www.figma.com/design/kEkyCq5CsXLTmpoqi2NUyS/Design-System |
| Figma — New PDP Template (the reference to match) | https://www.figma.com/design/bdkdIJQomA236SBTyDZj9A/New-PDP-Template---WL |
| Figma — Website Redesign + Site Audit | https://www.figma.com/design/itfAlTDDrcYU6u9xFr2j6g/Website---redesign |

`guidelines/` is deliberately empty. The Brand Style Guide is a separate effort and is where
the starting values in `brand/` finally get locked.
