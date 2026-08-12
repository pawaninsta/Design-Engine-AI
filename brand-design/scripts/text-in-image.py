#!/usr/bin/env python3
"""text-in-image: OCR a generated asset and check what it renders against approved copy.

Not a generic "does it contain text" check -- that would be useless on the mascot badge,
where an arced WHISKEY LIBRARY *is* the composition. It answers the question that actually
cost us a set: **is the rendered text the text we approved, spelled correctly?**

Six stickers shipped reading BRUZO FEST before anyone confirmed the festival is BREWZLE
FEST. A model renders letterforms confidently and wrongly, and generated lettering looks
finished, which is exactly what stops people proofreading it.

WHAT THIS CAN AND CANNOT PROVE
------------------------------
Line-based OCR reads straight text well and *arced* text badly. Measured on our own
stickers, tesseract recovers only fragments ("LIB", "WL", "THE") from an arced ring
wordmark. So this script is deliberately asymmetric:

  * A confident read matching a RETIRED or unapproved string  -> HARD BOUNCE. Trustworthy:
    a false positive here is cheap to dismiss, and this is the BRUZO case.
  * Poor or no coverage on a track that should carry text     -> INCONCLUSIVE (exit 3),
    escalated to the visual-review agent, which can actually read the image.

It never fabricates a pass. An INCONCLUSIVE is a real answer, not a failure of nerve --
claiming otherwise would make the gate a nuisance everyone routes around.

Usage:
    ./text-in-image.py <image> --track photographic|engraved|mascot [--verbose]

Exit 0 = pass, 1 = hard bounce, 3 = inconclusive (needs a human or the vision agent).
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CONF_STRONG = 75       # a read we will act on
CONF_WEAK = 45         # a read worth showing but not acting on
FUZZ = 0.82            # difflib ratio at which a read "is" a known string
MIN_TOKENS_FOR_COVERAGE = 3


def norm(s):
    return re.sub(r"[^A-Z0-9& ]", "", re.sub(r"\s+", " ", s.upper())).strip()


def is_wordlike(t):
    """Filter OCR noise picked out of illustration linework."""
    n = norm(t)
    return len(n) >= 3 and sum(c.isalpha() for c in n) / len(n) >= 0.6


def ocr_words(path):
    """Union of PSM 6 (block) and PSM 11 (sparse). Returns [(text, conf)] deduped."""
    import pytesseract
    from PIL import Image

    img = Image.open(path).convert("RGB")
    if max(img.size) < 1600:
        f = 1600 / max(img.size)
        img = img.resize((int(img.width * f), int(img.height * f)))

    found = {}
    for psm in (6, 11):
        try:
            d = pytesseract.image_to_data(
                img, config=f"--psm {psm}", output_type=pytesseract.Output.DICT)
        except Exception:
            continue
        for txt, conf in zip(d["text"], d["conf"]):
            txt = (txt or "").strip()
            try:
                conf = float(conf)
            except (TypeError, ValueError):
                continue
            if txt and conf >= CONF_WEAK and is_wordlike(txt):
                k = norm(txt)
                if conf > found.get(k, (None, -1))[1]:
                    found[k] = (txt, conf)
    return sorted(found.values(), key=lambda t: -t[1])


def best_match(token, candidates, substring_boost=True):
    """Closest candidate and its score.

    `substring_boost` treats a token that is a clean sub-word of a candidate as a strong
    match, because OCR splits "WHISKEY LIBRARY" into two separate reads.

    It MUST be off when matching retired strings. "FEST" is a substring of both the retired
    "BRUZO FEST" and the correct "BREWZLE FEST" -- boosting it there bounces the correctly
    spelled asset, which is how a gate loses the room's trust. A retired string must be
    matched on its own distinctive token (hence "BRUZO" is listed as a retired key in its
    own right, not only inside the phrase).
    """
    best, score = None, 0.0
    for c in candidates:
        r = difflib.SequenceMatcher(None, token, c).ratio()
        if substring_boost and token and len(token) >= 4 and token in c:
            r = max(r, 0.95)
        if r > score:
            best, score = c, r
    return best, score


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--track", required=True,
                    choices=["photographic", "engraved", "mascot"])
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    cfg_path = REPO / "generation" / "approved-copy.json"
    if not cfg_path.exists():
        print(f"ERROR  generation/approved-copy.json not found at {cfg_path}")
        return 2
    cfg = json.loads(cfg_path.read_text())

    allowed = []
    for group in cfg.get("allowed", {}).values():
        allowed.extend(norm(s) for s in group)
    retired = {norm(k): v for k, v in cfg.get("retired", {}).items()}
    required = [norm(s) for s in (cfg.get("required", {}) or {}).get(args.track, [])]

    try:
        words = ocr_words(args.image)
    except ImportError as e:
        print(f"INCONCLUSIVE  needs pytesseract + tesseract: {e}")
        return 3

    strong = [(t, c) for t, c in words if c >= CONF_STRONG]

    print(f"image  {args.image}")
    print(f"track  {args.track}")
    print(f"OCR    {len(strong)} strong read(s) (conf>={CONF_STRONG}), "
          f"{len(words) - len(strong)} weak\n")

    bounces, notes = [], []

    # ------------------------------------------------------------------ photographic
    if args.track == "photographic":
        if strong:
            for t, c in strong:
                print(f"  READ        {t!r:32} conf={c:.0f}")
            bounces.append(
                f"{len(strong)} text element(s) rendered on a photographic plate. "
                "Hard rule 3: copy is live overlay, never baked in.")
        elif words:
            for t, c in words:
                print(f"  weak        {t!r:32} conf={c:.0f}")
            notes.append("Only weak reads -- likely texture misread as glyphs. "
                         "Confirm by eye that the frame carries no lettering.")
            print()
            report(bounces, notes)
            return 3
        else:
            print("  no text detected -- clean")
        print()
        return report(bounces, notes)

    # ------------------------------------------------- engraved / mascot: allow-listed
    # 1. Act on confident reads of known-bad strings. This is the reliable half.
    unknowns = []
    for t, c in words:
        n = norm(t)
        rm, rs = best_match(n, list(retired), substring_boost=False)
        am, asc = best_match(n, allowed)

        # A short read that sits inside an approved phrase is a FRAGMENT of correct text,
        # not invented copy -- OCR returns "LIB" from LIBRARY and "THE" from a tagline.
        fragment = len(n) >= 3 and any(n in a for a in allowed)

        if rs >= FUZZ and rs > asc:
            tag = "RETIRED" if c >= CONF_STRONG else "retired?"
            print(f"  {tag:11} {t!r:32} conf={c:.0f}  ~ {rm}")
            if c >= CONF_STRONG:
                bounces.append(f"'{t}' matches retired string '{rm}': {retired[rm]}")
            else:
                notes.append(f"weak read {t!r} resembles retired '{rm}' -- verify by eye.")
        elif asc >= FUZZ:
            if args.verbose or c >= CONF_STRONG:
                print(f"  {'OK' if asc > 0.97 else 'OK~':11} {t!r:32} "
                      f"conf={c:.0f}  ~ {am} ({asc:.2f})")
        elif fragment:
            hit = next(a for a in allowed if n in a)
            if args.verbose or c >= CONF_STRONG:
                print(f"  {'FRAGMENT':11} {t!r:32} conf={c:.0f}  in '{hit}'")
        elif c >= CONF_STRONG:
            print(f"  UNKNOWN     {t!r:32} conf={c:.0f}  closest={am} ({asc:.2f})")
            unknowns.append(t)
        elif args.verbose:
            print(f"  noise       {t!r:32} conf={c:.0f}")

    # 2. Coverage. If OCR barely read anything, we cannot claim the required strings
    #    are absent -- arced type is exactly the case OCR fails on.
    recovered = " ".join(norm(t) for t, _ in words)
    missing = []
    for req in required:
        toks = req.split()
        if all(any(difflib.SequenceMatcher(None, tk, norm(t)).ratio() >= FUZZ or tk in recovered
                   for t, _ in words) for tk in toks):
            continue
        missing.append(req)

    good_coverage = len(strong) >= MIN_TOKENS_FOR_COVERAGE

    # 2b. Unknown strings are only actionable when OCR is actually working. Under poor
    #     coverage (arced type) a stray read is far more likely a fragment or linework
    #     misread than invented copy -- escalate instead of bouncing.
    for t in unknowns:
        if good_coverage:
            bounces.append(
                f"'{t}' is not in approved-copy.json. Either a misspelling or invented copy.")
        else:
            notes.append(
                f"unrecognised read {t!r} under poor OCR coverage -- probably a fragment, "
                "but confirm by eye.")

    if missing:
        if good_coverage:
            for req in missing:
                bounces.append(
                    f"required string '{req}' not found, and OCR coverage was good "
                    f"({len(strong)} strong reads) -- treat as genuinely absent.")
        else:
            notes.append(
                f"required string(s) {missing} not recovered, but OCR coverage is poor "
                f"({len(strong)} strong reads). Arced ring lettering defeats line-based OCR. "
                "INCONCLUSIVE -- the visual-review agent must read this by eye.")

    print()
    code = report(bounces, notes)
    if code == 0 and any("INCONCLUSIVE" in n for n in notes):
        return 3
    return code


def report(bounces, notes):
    for n in notes:
        print(f"NOTE   {n}")
    if bounces:
        for b in bounces:
            print(f"BOUNCE {b}")
        print(f"\nFAIL: {len(bounces)} hard bounce(s).")
        return 1
    if notes:
        print("\nINCONCLUSIVE: nothing provably wrong, nothing provably right. Escalate.")
        return 3
    print("PASS: all rendered text is approved and correctly spelled.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
