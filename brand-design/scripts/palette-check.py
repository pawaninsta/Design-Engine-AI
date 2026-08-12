#!/usr/bin/env python3
"""palette-check: dominant colours of an image vs the brand palette, in LAB.

"Close enough" becomes a number. The band that matters is NEAR-MISS -- wildly off-palette
is obvious to a human, but a delta-E around 9 on brass is the one that survives review and
then reads as a printing defect.

Usage:
    ./palette-check.py <image> [--track photographic|engraved|mascot] [--system north-star|figma]

Binding by track:
    photographic, engraved  -> BINDING   (off-palette exits 1)
    mascot                  -> ADVISORY  (ring colour is a documented variable; reports only)

Needs Pillow. delta-E is CIE76 -- simple and adequate for a gate. Upgrade to delta-E 2000
if you ever start arguing about borderline cases.

Exit 0 = pass, 1 = off-palette on a binding track.
"""
import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("ERROR  palette-check needs Pillow:  pip install Pillow")
    sys.exit(2)

REPO = Path(__file__).resolve().parent.parent
ADVISORY_TRACKS = {"mascot"}

# Colours a legitimate asset contains that are not brand tokens. Reported, never failed.
STRUCTURAL = {
    "white":       (255, 255, 255),   # mascot die-cut border, light-system canvas
    "near-white":  (245, 245, 245),
    "black":       (0, 0, 0),         # engraved ground, deep shadow
}


def srgb_to_lab(rgb):
    def inv(c):
        c /= 255.0
        return ((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92
    r, g, b = (inv(v) for v in rgb)
    x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047
    y = (r * 0.2126 + g * 0.7152 + b * 0.0722) / 1.00000
    z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883

    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def de76(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def dominant(path, n=8):
    """Return [((r,g,b), share)] for the n dominant colours, largest share first."""
    im = Image.open(path).convert("RGB")
    im.thumbnail((200, 200))
    q = im.quantize(colors=n, method=Image.Quantize.FASTOCTREE)
    pal = q.getpalette()[: n * 3]
    counts = sorted(q.getcolors() or [], reverse=True)
    total = sum(c for c, _ in counts) or 1
    return [(tuple(pal[i * 3: i * 3 + 3]), c / total) for c, i in counts]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--track", default="photographic")
    ap.add_argument("--system", default=None, help="north-star (default, imagery) or figma (UI)")
    args = ap.parse_args()

    pal_path = REPO / "brand" / "palette.json"
    if not pal_path.exists():
        print(f"ERROR  brand/palette.json not found at {pal_path}")
        return 2
    cfg = json.loads(pal_path.read_text())

    system = args.system or cfg.get("default_system", "north-star")
    if system not in cfg["systems"]:
        print(f"ERROR  unknown system {system!r}")
        return 2

    brand = cfg["systems"][system]["colors"]
    tol = cfg["tolerance"]
    ok_max, near_max = tol["ok_max"], tol["near_miss_max"]
    min_share = tol["min_share_judged"]

    blab = {c["name"]: srgb_to_lab(hex_to_rgb(c["hex"])) for c in brand}
    slab = {k: srgb_to_lab(v) for k, v in STRUCTURAL.items()}
    reserved = {c["name"] for c in brand if c.get("reserved")}

    advisory = args.track in ADVISORY_TRACKS
    print(f"image   {args.image}")
    print(f"system  {system}   track  {args.track}"
          f"   [{'ADVISORY' if advisory else 'BINDING'}]")
    print(f"bands   OK <= {ok_max}    NEAR-MISS <= {near_max}    judged share >= {min_share:.0%}\n")

    failed = False
    judged = 0
    for rgb, share in dominant(args.image):
        if share < min_share:
            continue
        judged += 1
        lab = srgb_to_lab(rgb)

        name, d = min(((k, de76(lab, v)) for k, v in blab.items()), key=lambda t: t[1])
        sname, sd = min(((k, de76(lab, v)) for k, v in slab.items()), key=lambda t: t[1])

        if sd < d and sd <= near_max:
            print(f"{'STRUCTURAL':12} rgb{str(rgb):18} {share:6.1%}  "
                  f"= {sname} (dE {sd:.1f})  -- not a brand token, not a failure")
            continue

        verdict = "OK" if d <= ok_max else ("NEAR-MISS" if d <= near_max else "OFF-PALETTE")
        flag = ""
        if verdict == "OK" and name in reserved:
            flag = "  <-- RESERVED: Vault/trophy/allocated only"
        if verdict != "OK":
            failed = True
        print(f"{verdict:12} rgb{str(rgb):18} {share:6.1%}  "
              f"nearest={name:14} dE={d:.1f}{flag}")

    if judged == 0:
        print("no colour carried >= the minimum share -- image may be empty or uniform")

    print()
    if failed and advisory:
        print("ADVISORY: off-palette colours present. On the mascot track the ring colour is a "
              "documented variable (cream / charcoal / navy / forest green / burnt orange), "
              "so this is reported, not failed. Check it is a ring colour and not drift.")
        return 0
    if failed:
        print("FAIL: a colour carrying the frame is not a brand colour. "
              "NEAR-MISS is the dangerous band -- it reads as a printing defect, not a choice.")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
