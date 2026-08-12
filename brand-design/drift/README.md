# Drift Audits

Where shipped assets have wandered off the system, on a date, with evidence.

**This is the artifact that proves the brain's value.** When someone asks whether maintaining
this repo is worth it, the answer is a drift audit showing what the gates caught before it
shipped — not an assertion that the system is good.

## Cadence

Monthly, plus before any Brand Style Guide milestone. Run `/audit-drift`.

## Naming

`YYYY-MM-<scope>.md` — e.g. `2026-09-stickers.md`, `2026-09-full.md`.

## What an audit covers

1. **Integrity** — does the system still describe reality? Manifest paths, folder contents,
   `refresh_by` dates, broken links.
2. **Gates over everything shipped** — and report inconclusives **separately** from passes. An
   exit `3` is not a pass, and folding them together overstates how clean things are.
3. **The system against itself** — `palette.json` vs `color-palette.md`, vocabulary vs `brand/`,
   ✅ verified marks whose evidence was deleted, decided-but-unclosed UNKNOWNS, assets belonging
   to no track.

## Currently empty

No audit has run. The first one has a clear target: the eighteen sticker files generated on
2026-08-11, none of which is approved for print, and two of which fail hard gates.

## Rules

**Name the mechanism, never the person.** "Generated lettering was committed before the spelling
was confirmed" is useful; who did it is not.

**Separate blocking from cosmetic.** An audit where everything is urgent gets ignored entirely.

**Record what the system caught, not only what it missed.**

**"Prevents recurrence: nothing" is an honest answer.** Write it when it is true rather than
inventing a control that will not exist.

**Every finding lands somewhere** — a gate, `visual-lens.md`, `docs/UNKNOWNS.md`, a decision, or
a doc fix — or it didn't happen. An audit that produces only a document will produce the same
document next month.
