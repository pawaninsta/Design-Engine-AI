#!/usr/bin/env python3
"""spec-check: is this file actually usable where it is going?

Pure arithmetic, and it is the difference between a file the printer accepts and a two-day
delay. Checks dimensions, aspect ratio, effective DPI at the intended physical size, colour
mode, transparency and file weight.

Usage:
    ./spec-check.py <image> --placement hero|card|mobile-hero|texture
    ./spec-check.py <image> --physical 3x3in --min-dpi 300
    ./spec-check.py <image> --aspect 16:9 --min-width 2400 --max-kb 400

Placements come from asset-types/web-imagery.md and vocabulary/composition.md.

Exit 0 = pass, 1 = fail. Warnings do not fail the run.
"""
import argparse
import re
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("ERROR  spec-check needs Pillow:  pip install Pillow")
    sys.exit(2)

# name -> (aspect w, aspect h, min width px, max KB, note)
PLACEMENTS = {
    "hero":        (16, 9, 2400, 500, "full-bleed banner"),
    "card":        (4, 5, 1200, 250, "card / tile"),
    "card-square": (1, 1, 1200, 250, "square tile"),
    "mobile-hero": (4, 5, 1400, 300, "mobile hero -- mobile takes priority when scale gives"),
    "texture":     (1, 1, 1600, 400, "texture / material plate"),
    # 900px = 3in at 300dpi, the smallest sticker we would run. The real gate is
    # --physical + --min-dpi, not a pixel floor, because sticker sizes vary.
    "sticker":     (1, 1, 900, None, "die-cut sticker; --physical 3x3in is the real gate"),
}

PRINT_MIN_DPI = 300


def parse_physical(s):
    """'3x3in' or '80x80mm' -> (w_in, h_in)."""
    m = re.fullmatch(r"([\d.]+)\s*x\s*([\d.]+)\s*(in|mm|cm)", s.strip(), re.I)
    if not m:
        raise ValueError(f"cannot parse physical size {s!r} (try 3x3in or 80x80mm)")
    w, h, unit = float(m[1]), float(m[2]), m[3].lower()
    factor = {"in": 1.0, "mm": 1 / 25.4, "cm": 1 / 2.54}[unit]
    return w * factor, h * factor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--placement", choices=sorted(PLACEMENTS))
    ap.add_argument("--aspect", help="e.g. 16:9")
    ap.add_argument("--min-width", type=int)
    ap.add_argument("--max-kb", type=int)
    ap.add_argument("--physical", help="intended print size, e.g. 3x3in")
    ap.add_argument("--min-dpi", type=int, default=PRINT_MIN_DPI)
    ap.add_argument("--print", action="store_true", help="apply print rules (CMYK, dpi)")
    args = ap.parse_args()

    path = Path(args.image)
    if not path.exists():
        print(f"ERROR  no such file: {path}")
        return 2

    im = Image.open(path)
    w, h = im.size
    kb = path.stat().st_size / 1024
    mode = im.mode
    dpi = im.info.get("dpi")

    fails, warns = [], []

    aspect_wh = None
    min_width = args.min_width
    max_kb = args.max_kb

    if args.placement:
        aw, ah, mw, mk, note = PLACEMENTS[args.placement]
        aspect_wh = (aw, ah)
        min_width = min_width or mw
        max_kb = max_kb or mk
        print(f"placement  {args.placement}  ({note})")

    if args.aspect:
        a, b = args.aspect.split(":")
        aspect_wh = (float(a), float(b))

    print(f"file       {path.name}")
    print(f"size       {w} x {h} px   ({w/h:.3f} ratio)")
    print(f"mode       {mode}" + (f"   dpi={dpi}" if dpi else "   dpi=not embedded"))
    print(f"weight     {kb:.0f} KB\n")

    # --- aspect ---
    if aspect_wh:
        want = aspect_wh[0] / aspect_wh[1]
        got = w / h
        drift = abs(got - want) / want
        line = (f"aspect     want {aspect_wh[0]:g}:{aspect_wh[1]:g} ({want:.3f}), "
                f"got {got:.3f}, drift {drift:.1%}")
        if drift <= 0.01:
            print(f"OK    {line}")
        elif drift <= 0.03:
            print(f"WARN  {line}")
            warns.append("aspect ratio is off by up to 3% -- will crop visibly in a fixed slot")
        else:
            print(f"FAIL  {line}")
            fails.append(f"aspect ratio is wrong ({got:.3f} vs {want:.3f})")

    # --- resolution ---
    if min_width:
        if w >= min_width:
            print(f"OK    width      {w} >= {min_width} px")
        else:
            print(f"FAIL  width      {w} < {min_width} px")
            fails.append(f"width {w}px is below the {min_width}px minimum for this placement")

    # --- effective dpi at physical size ---
    if args.physical:
        try:
            pw, ph = parse_physical(args.physical)
        except ValueError as e:
            print(f"ERROR  {e}")
            return 2
        eff_w, eff_h = w / pw, h / ph
        eff = min(eff_w, eff_h)
        line = f"print dpi  {eff:.0f} at {args.physical} (need {args.min_dpi})"
        if eff >= args.min_dpi:
            print(f"OK    {line}")
        else:
            print(f"FAIL  {line}")
            fails.append(
                f"effective {eff:.0f} dpi at {args.physical} is below {args.min_dpi} -- "
                "it will print soft. Regenerate larger or upscale before the printer sees it.")

    # --- weight ---
    if max_kb:
        if kb <= max_kb:
            print(f"OK    weight     {kb:.0f} <= {max_kb} KB")
        else:
            print(f"WARN  weight     {kb:.0f} > {max_kb} KB")
            warns.append(f"file is {kb:.0f}KB against a {max_kb}KB budget -- compress before ship")

    # --- colour mode ---
    if args.print:
        if mode == "CMYK":
            print("OK    mode       CMYK")
        else:
            print(f"WARN  mode       {mode} -- print work is usually CMYK")
            warns.append(
                f"{mode}, not CMYK. Note we have NO CMYK build for brass or oxblood on file "
                "(docs/UNKNOWNS.md #3) -- converting without a proofed build is a guess.")
        if not dpi:
            warns.append("no DPI metadata embedded -- set it so the printer's software agrees "
                         "with your intended physical size")
    elif mode not in ("RGB", "RGBA", "P", "L"):
        print(f"WARN  mode       {mode} unexpected for screen use")

    if mode == "RGBA":
        alpha = im.getchannel("A")
        lo, hi = alpha.getextrema()
        if lo < 255:
            print("OK    alpha      transparency present "
                  "(expected for a die-cut sticker, wrong for a full-bleed plate)")

    # --- report ---
    print()
    for wmsg in warns:
        print(f"WARN   {wmsg}")
    for f in fails:
        print(f"FAIL   {f}")

    if fails:
        print(f"\nFAIL: {len(fails)} blocking issue(s). A file that cannot be printed or "
              "placed is broken regardless of how it looks on screen.")
        return 1
    print(f"\nPASS{' with ' + str(len(warns)) + ' warning(s)' if warns else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
