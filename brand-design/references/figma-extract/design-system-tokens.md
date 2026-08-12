# Figma Design System — Extracted Tokens

Pulled directly from the live Figma design system on 2026-08-11. **This is a record of what
exists today, not a statement of what we want.** The creative direction lives in
[`../../brand/`](../../brand/); the gaps between the two are in
[`../../brand/system-reconciliation.md`](../../brand/system-reconciliation.md).

**Source:** [Design System](https://www.figma.com/design/kEkyCq5CsXLTmpoqi2NUyS/Design-System)
— single page, "Style guide", containing Typography, Spacing, Radius, Stroke, Color and Effect
systems plus a "Whiskey Library — Branding Design System" board dated February 1, 2026.

---

## Brand board (the branding section, Feb 1 2026)

Screenshot: [`design-system-branding-section.png`](design-system-branding-section.png)

- **Headline** — Playfair Display
- **Subheadline** — Satoshi Bold
- **Body** — Satoshi Regular
- **Swatches** — `#FFFFFF`, `#F8F3E8`, `#F8F3E8`, `#9E5700`, `#E9C16F`
- **Buttons** — fully rounded pills: black primary, white outlined secondary, orange primary alt

Note this board is **light-background, black-and-orange**. It is the current shipped look.

---

## Color

### Primary — orange

| Step | Hex | | Step | Hex |
|---|---|---|---|---|
| 100 | `#FFD7A7` | | 600 | `#CA6F00` |
| 200 | `#FFC47B` | | 700 | `#9E5700` |
| 300 | `#FFB04F` | | 800 | `#723F00` |
| 400 | `#FF9C23` | | 900 | `#462600` |
| 500 | `#F68700` | | | |

### Secondary — gold

| Step | Hex | | Step | Hex |
|---|---|---|---|---|
| 100 | `#F8EACF` | | 600 | `#C38D1E` |
| 200 | `#F0D69F` | | 700 | `#A07418` |
| 300 | `#E9C16F` | | 800 | `#7E5B13` |
| 400 | `#E4B24C` | | 900 | `#5B420E` |
| 500 | `#DEA32A` | | | |

### Tertiary — parchment / cream

| Step | Hex | | Step | Hex |
|---|---|---|---|---|
| 100 | `#F8F3E8` | | 600 | `#C2983B` |
| 200 | `#EDE1C5` | | 700 | `#9F7C30` |
| 300 | `#E3CFA2` | | 800 | `#7C6126` |
| 400 | `#D8BC7F` | | 900 | `#59461B` |
| 500 | `#CEAA5D` | | | |

### Neutral

`#FFFFFF` · `#E3E3E3` · `#C6C6C6` · `#AAAAAA` · `#8E8E8E` · `#717171` · `#555555` · `#393939`
· `#1C1C1C` · `#000000` (100 → 1000)

### Feedback

| State | Hexes |
|---|---|
| Red | `#FB3748` `#D00416` `#FEBCC2` `#FC7A85` `#F5051A` `#BE0414` `#87030E` |
| Yellow | `#FFDB43` `#DFB400` `#FFF3C0` `#FFE782` `#FFD008` `#CBA400` `#907500` |
| Green | `#84EBB4` `#1FC16B` `#C1F5DA` `#46E18F` `#189653` `#116B3C` |

---

## Typography scale

Font system declares **Inter** and **Playfair Display**.

| Token | Size | Family (as documented) |
|---|---|---|
| Headings/H-1 | 68 px | Inter Bold / Playfair Display Bold |
| Headings/H-2 | 56 px | " |
| Headings/H-3 | 46 px | " |
| Headings/H-4 | 38 px | " |
| Headings/H-5 | 32 px | " |
| Headings/H-6 | 26 px | " |
| Headings/H-7 | 22 px | " |
| Body/B-1 | 18 px | Inter Medium |
| Body/B-2 | 16 px | Inter Regular |
| Body/B-3 | 14 px | Inter Regular |
| Body/B-4 | 12 px | Inter Regular |
| Body/B-5 | 10 px | Inter Regular |
| Body/B-6 | 8 px | Inter Regular |

Letter spacing is 0 px across the scale.

---

## Spacing

`0 · 2 · 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48 · 56 · 64 · 72`

## Radius

`none` … `999` / `full`. The system is built on rounded corners; buttons are full pills.

## Stroke

Documented as its own token set in the "Stroke System" frame.

## Effects (elevation)

| Token | Value |
|---|---|
| `E0` | No shadow (transparent) |
| `E1` | `0 1 10` @ 12% + `0 4 5` @ 14% + `0 2 4` @ 20% |
| `E2` | `0 1 18` @ 12% + `0 6 10` @ 14% + `0 3 5` @ 20% |
| `E3` | `0 2 16` @ 12% + `0 7 10` @ 14% + `0 4 5` @ 20% |

---

## Other Figma files in scope

| File | Link | Why it matters |
|---|---|---|
| New PDP Template | https://www.figma.com/design/bdkdIJQomA236SBTyDZj9A/New-PDP-Template---WL | The reference everything else must match. |
| Website Redesign + Site Audit | https://www.figma.com/design/itfAlTDDrcYU6u9xFr2j6g/Website---redesign?node-id=110-33 | Audit findings driving the homepage restructure. |
| Whiskey Library (design file) | https://www.figma.com/design/D0evPXk6hygKzwvRYJqLnk/Whiskey-Library | General design file. |
| Customer Portal Dashboard | https://www.figma.com/design/wtiKmT9rgEiFeY63rFvIqm/Customer-Portal-Dashboard---Whiskey-Library | Out of core scope; visual alignment only. |
