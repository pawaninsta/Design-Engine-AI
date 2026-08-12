# Refresh Schedule

**Never silently trust a doc past its date.** A file with no date and no denominators eventually
lies, and the lie is invisible because nothing about a stale document looks stale.

`.claude/hooks/session-start.py` checks the `refresh_by` field on the machine-readable files and
warns on session start.

---

## Dated files

| File | `refresh_by` | Who | What "refreshing" means |
|---|---|---|---|
| `brand/palette.json` | 2026-11-11 | Design | Re-verify against `color-palette.md` **and a real print proof** — screen and press drift |
| `assets/manifest.json` | 2026-11-11 | Design | Re-verify every path resolves; close gaps (`8.pdf`, `Whiskey r4`) |
| `generation/approved-copy.json` | 2026-11-11 | Design + whoever owns the occasion | Confirm third-party names against their own materials |

## Cadence

**Monthly**
- `/audit-drift` — sweep shipped assets, write the dated finding
- Reference harvest — new inspiration in, each with its extracted move; reclassify anything that
  moved from adjacent ◐ to in-play ✅ because it shipped

**Quarterly**
- Re-verify the palette against **actual print proofs**, not screens
- Confirm vendor constraints and replace `stated` numbers in `asset-types/` with real ones
- Close resolved rows in `docs/UNKNOWNS.md`
- Re-check that every ✅ **verified** mark still has a file behind it. A verified move whose
  evidence was deleted has silently become **inferred**, and nothing announces that

**Per-generation** — ledger discipline. Not scheduled; enforced by `/generate-asset`.

**Event-driven** — refresh immediately when:
- The Brand Style Guide locks anything (most of `brand/` becomes verified rather than starting values)
- `brand/system-reconciliation.md` closes (`decisions/0001` gets superseded)
- A printer is chosen (most of `docs/UNKNOWNS.md` closes at once)
- An image model changes (negatives and grammar phrasing are model-specific)

## The two dates that matter most

**`brand/system-reconciliation.md` has no date and needs one.** It is the largest open question
in the repo and it currently has no owner and no deadline, which is how it stays open.

**Brewzle Fest is 29 August 2026.** Sticker work has a real, external deadline, and the
co-brand partner question (`docs/UNKNOWNS.md`) will be answered by the first sticker whether or
not anyone decides it deliberately.

## Adding a date

Anything asserting a fact about the outside world — a vendor constraint, a licence, a partner's
name, a colour build — gets a `refresh_by`. Anything asserting our own taste does not: the North
Star doesn't expire, but the claim that Satoshi is commercially licensed does.
