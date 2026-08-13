# Table banner — 42 × 17 in cloth

An event table banner / tablecloth front panel. **North Star system, engraved track (System
A)** — the first use of the frontier move `eng-inverse-on-near-black` (parchment line art on
near-black). Ornamental monoline frame with wheat/oak sprigs and the nosing-glass · cask ·
acorn icon row, centre reserve held quiet, and the real mark composited from the master.

| File | What it is |
|---|---|
| `wl-table-banner-42x17.svg` | **The print master.** Full vector, 42in × 17in canvas. |
| `wl-table-banner-42x17-proof-150dpi.png` | Raster proof, 6300 × 2550 px, 150 dpi metadata embedded. RGB — see printer notes. |
| `artwork/frame-raw-model-output.svg` | The frame artwork exactly as the model returned it (5 off-palette tonal greys included). |
| `artwork/frame-palette-snapped.svg` | The same artwork after the deterministic palette snap — exactly two fills: parchment `#F3ECE0`, dark-chrome `#1A1614`. |
| `_bounced/v2-solid-fill-corners.svg` | Rejected variant — solid-filled acanthus corners + grey third tone (breaks *line art only, no fills, never a third colour*). |
| `_bounced/v3-filled-wreath-gradient.svg` | Rejected variant — filled wreath, second grey tone, a literal `<linearGradient>`, no top frame. |

## Receipt

```
Track:        engraved (System A)                     System: North Star
Moves used:   [move:eng-ornamental-frame] [move:eng-icon-row]
              [move:eng-inverse-on-near-black] (frontier ◐, first use)
              [move:comp-negative-space-majority]
Palette:      parchment on dark-chrome (artwork, two fills exactly);
              the mark keeps its master colours (cream/gold) untouched
References:   assets/print/tasting-cards/1.png (System A definition);
              assets/logos/whiskey-library/3.jpg (lockup preview)
Assets placed: emblem-wordmark-stacked (lockup 3) — master
              assets/logos/whiskey-library/3.ai / 3.pdf. Vector-extracted from
              3.pdf, background plate dropped, mark paths untouched, never
              regenerated. Clear space = emblem height on all four sides
              (the maximum size the reserve allows under that rule).
Checks:       prompt-lint 0 (pre-spend, all 3 variants) ·
              spec-check 0 (aspect 42:17 exact, 150 dpi at 42x17in; WARN RGB) ·
              text-in-image 3 → resolved by eye: the only lettering is the
              composited master wordmark, reading exactly WHISKEY LIBRARY
              (approved identity string) ·
              palette-check 1 — measurement artifact on fine monoline work:
              the gate thumbnails to 200 px and averages hairlines into the
              ground as mid-greys. Full-res pixel census: 85% dark-chrome,
              8% parchment, <0.5% AA blends; the snapped artwork SVG contains
              exactly two fill values. See docs/UNKNOWNS.md.
Lettering:    WHISKEY LIBRARY (composited master artwork — not model-rendered)
Marks:        eng-inverse-on-near-black is ◐ adjacent until this ships and
              holds up. All fabric print constraints are STATED, not
              vendor-confirmed — see docs/UNKNOWNS.md.
Generation:   Higgsfield recraft_v4_1, model_type vector, resolution 2k,
              16:9, colors=["#F3ECE0"], background_color="#1A1614".
              Jobs 97274036 (shipped) · fcac18eb (bounced) · 1870222a (bounced),
              2026-08-13. Ledger: generation/ledger/2026-08.md.
```

## Geometry

- Canvas 4200 × 1700 units = 42 × 17 in (100 units/in).
- Artwork panel 2975 × 1700 units (29.75 in wide), centred; the flanking
  6.125 in each side is flat dark-chrome ground — `comp-negative-space-majority`
  speaking, and where the cloth drapes.
- Mark: 3.52 × 2.50 in, optical centre of the reserve (canvas y 725–975),
  clear space to the nearest ornament = one emblem height above and below.

## Visual review — 2026-08-13, verdict FIX, fixes applied

The visual-review gate returned **FIX** on the artwork. Outcome per finding:

- **Hard bounce (aspect):** the 16:9 artwork master cannot make a 42×17 print directly, and
  its `preserveAspectRatio="none"` would stretch silently. **Fixed** — the final master is a
  true 42×17 canvas with the artwork placed at exact aspect (`xMidYMid meet`) on extended
  dark-chrome ground, and `artwork/frame-palette-snapped.svg` now declares `xMidYMid meet`.
  ⚠️ `artwork/frame-raw-model-output.svg` is kept **byte-exact as the model returned it**
  (it carries the signed Recraft C2PA provenance manifest, which any edit invalidates — the
  snapped copy's signature is already void, so the raw file is the provenance master). It
  still says `preserveAspectRatio="none"`: never place it directly.
- **Acorn asymmetry from the palette snap:** left acorn body flattened, right kept hatch
  strokes. An all-greys→dark alternative snap was built and compared at 2×: it damages both
  acorns worse. **Accepted as a known nit** — fixing it needs vector surgery on generated
  artwork (rule zero) or a re-spend; the team can call for either.
- **Unregistered generation:** fixed — ledger row, manifest entry, UNKNOWNS #21/#22 landed
  in commit `ac5478e`.
- **Open team calls (not defaulted here):** (1) the drawing's hand is heavier than the
  tasting cards — silhouette/woodcut weight rather than fine banknote line. Arguably right at
  banner viewing distance, but sanctioning a "banner-weight" cut of System A is the team's
  decision — UNKNOWNS #23. (2) The icon-row glass came back a stemmed goblet, not the cards'
  Glencairn; name the glass shape explicitly in any re-spend.

## Printer notes (stated, not confirmed — UNKNOWNS #3/#4)

- Deliver the **SVG master** where the vendor accepts vector; the PNG proof is
  for approval, not separation.
- RGB only. **No CMYK build for brass or oxblood exists on file** — do not
  convert without a proofed build.
- Bleed, seam allowance, substrate and minimum line weight for cloth are
  unconfirmed with any vendor. The finest monolines are ~2 px at 2688 — on a
  42 in print that is roughly 0.03 in; confirm it survives fabric before running.
