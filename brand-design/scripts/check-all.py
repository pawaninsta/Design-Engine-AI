#!/usr/bin/env python3
"""check-all: run every mechanical gate against a candidate asset.

Convenience runner so a reviewer has one command instead of four, and so nobody skips the
one that matters. Reports each gate's exit code and rolls them up.

Usage:
    ./check-all.py <image> --track mascot --placement sticker --physical 3x3in --print
    ./check-all.py <image> --track photographic --placement hero

Roll-up:
    0  every gate passed
    1  at least one hard bounce
    3  nothing failed, but something is INCONCLUSIVE and needs the visual-review agent
"""
import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LABEL = {0: "PASS", 1: "BOUNCE", 2: "ERROR", 3: "INCONCLUSIVE"}


def run(script, args):
    cmd = [sys.executable, str(HERE / script)] + args
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).rstrip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--track", required=True,
                    choices=["photographic", "engraved", "mascot"])
    ap.add_argument("--placement")
    ap.add_argument("--physical")
    ap.add_argument("--print", action="store_true")
    ap.add_argument("--quiet", action="store_true", help="verdict lines only")
    args = ap.parse_args()

    if not Path(args.image).exists():
        print(f"ERROR  no such file: {args.image}")
        return 2

    jobs = [
        ("palette-check.py", [args.image, "--track", args.track]),
        ("text-in-image.py", [args.image, "--track", args.track]),
    ]
    spec_args = [args.image]
    if args.placement:
        spec_args += ["--placement", args.placement]
    if args.physical:
        spec_args += ["--physical", args.physical]
    if args.print:
        spec_args += ["--print"]
    if len(spec_args) > 1:
        jobs.append(("spec-check.py", spec_args))
    else:
        print("note: no --placement/--physical given, skipping spec-check\n")

    results = {}
    for script, a in jobs:
        code, out = run(script, a)
        results[script] = code
        print(f"{'=' * 70}\n{script}  ->  {LABEL.get(code, code)}\n{'=' * 70}")
        if not args.quiet:
            print(out)
        print()

    print("=" * 70)
    print(f"{'ROLL-UP':<22}{Path(args.image).name}   track={args.track}")
    print("=" * 70)
    for script, code in results.items():
        print(f"  {script:<22} {LABEL.get(code, code)}")

    if any(c == 1 for c in results.values()):
        print("\nBOUNCE: at least one hard gate failed. Do not ship.")
        return 1
    if any(c == 3 for c in results.values()):
        print("\nINCONCLUSIVE: no gate failed, but something could not be proven either way.\n"
              "Hand this to the visual-review agent -- it can read the image. Most often this\n"
              "is arced lettering that defeats OCR, which is exactly the case that cost us a\n"
              "sticker set. Read the strings off the image by eye.")
        return 3
    if any(c == 2 for c in results.values()):
        print("\nERROR: a gate could not run.")
        return 2
    print("\nPASS: every mechanical gate is clean. Mechanical clean is not the same as on-brand"
          " --\nthe visual-review agent still decides whether it looks like us.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
