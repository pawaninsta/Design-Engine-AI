#!/usr/bin/env python3
"""prompt-lint: deterministic scan of an image prompt BEFORE it costs anything.

The mechanical layer. The judgment layer is the visual-review agent, which looks at the
resulting image. This one never sees an image -- it reads the prompt and refuses to spend
on a prompt that is already wrong.

Deterministic on purpose: it cannot be talked out of a flag.

Usage:
    ./prompt-lint.py <job.json>
    ./prompt-lint.py -            # read JSON from stdin

Job shape:
    {
      "track":     "photographic" | "engraved" | "mascot",
      "prompt":    "...",
      "negative":  "...",
      "lettering": ["WHISKEY LIBRARY", "BREWZLE FEST"],   # strings to be RENDERED
      "style_reference": "path/to/sticker.png"            # mascot track
    }

Exit 0 = clean (warnings allowed), 1 = at least one ERROR.
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TRACKS = ("photographic", "engraved", "mascot")

# --- The AI-slop vocabulary -------------------------------------------------
# These words do not describe our brand. They describe the model's house style,
# and they summon the whole out-of-play family at once.
SLOP = {
    "hyperrealistic", "photorealistic 8k", "8k", "4k", "ultra detailed",
    "highly detailed", "octane render", "unreal engine", "cinematic lighting",
    "dramatic lighting", "volumetric", "bokeh", "lens flare", "god rays",
    "masterpiece", "award winning", "trending on artstation", "stunning",
    "breathtaking", "epic", "vibrant", "glossy", "sleek", "shiny",
    "hyper detailed", "ray tracing", "studio lighting", "rim light",
}

# Brand-banned language. These steer an image model toward gold-plated stock
# imagery -- the opposite of premium-through-restraint.
BRAND_BANNED = {"luxury", "luxurious", "exclusive", "curated", "premium feel", "opulent"}

# Depictions the photographic track never generates.
BANNED_DEPICTION_PHOTO = {
    "logo", "wordmark", "brand mark", "label text", "packaging copy",
    "signage", "lettering", "typography", "text on",
}
# "branded bottle" was removed 2026-08-12 with the hard rule 2 amendment -- a branded bottle is
# now the REQUIRED subject, supplied as reference media rather than drawn from a description.

# Asking the model to draw a blank label is now itself the failure.
BLANK_LABEL = ("unbranded", "blank label", "unlabelled", "unlabeled", "no label")

# Required negative terms, per track. Sourced from generation/negatives.md.
REQUIRED_NEGATIVES = {
    "photographic": {"text", "watermark", "logo", "signature", "rim light", "second light source"},
    "engraved":     {"watermark", "signature", "fills", "gradients", "cartoon"},
    "mascot":       {"watermark", "signature", "engraved", "misspelled"},
}

# Positive-prompt clauses each track must carry.
REQUIRED_POSITIVE = {
    "photographic": [
        # Hard rule 2 was AMENDED 2026-08-12 (Pawan): every bottle is a real bottle, never a
        # blank label. The rule now requires the real product to be ATTACHED as reference media
        # and referred to in the prompt -- so we check for that reference, not for "unbranded".
        # A prompt that still asks for a blank label is now the failure.
        (r"reference image|from the reference|as supplied",
         "SUBJECT must be a REAL product attached as reference media and referred to in the "
         "prompt (hard rule 2, amended 2026-08-12). Blank labels are no longer acceptable "
         "output -- attach the Shopify product image, or ask which bottle it should carry."),
        (r"text-safe", "the text-safe zone must be stated explicitly, with its position"),
        (r"near-black", "background must be stated as near-black -- not grey, not brown"),
        (r"matte|no sheen", "FINISH slot missing -- the anti-gloss instruction is mandatory"),
        (r"falloff", "falloff must be stated; it IS the text-safe zone"),
    ],
    "engraved": [
        (r"monoline|line art", "engraved work is line art only"),
        (r"no fills|without fills", "must state no fills -- the model defaults to filling shapes"),
    ],
    "mascot": [
        (r"round badge|badge", "the mascot form is a round badge"),
        (r"arc", "WHISKEY LIBRARY arcs the top; the occasion arcs the bottom"),
    ],
}


def load_approved_copy():
    p = REPO / "generation" / "approved-copy.json"
    if not p.exists():
        return None
    return json.loads(p.read_text())


def norm(s):
    """Uppercase, collapse whitespace, strip punctuation that OCR/prompts vary on."""
    return re.sub(r"[^A-Z0-9& ]", "", re.sub(r"\s+", " ", s.upper())).strip()


# Negations that legitimately precede an out-of-play term. The FINISH slot and the
# negative prompt both say things like "no rim light" -- flagging those would punish
# the prompt for obeying the grammar.
_NEGATION = re.compile(r"(?:\b(?:no|not|never|without|avoid|free of|minus)\b[\s,]*)$")


def mentions(text, term):
    """True if `term` appears as whole words and is NOT negated at that occurrence.

    Word-boundary matching stops 'branded bottle' matching inside 'unbranded bottle'.
    """
    for m in re.finditer(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", text):
        if not _NEGATION.search(text[max(0, m.start() - 24):m.start()]):
            return True
    return False


def lint(job):
    track = job.get("track", "")
    prompt = job.get("prompt", "") or ""
    negative = job.get("negative", "") or ""
    lettering = job.get("lettering", []) or []
    style_ref = job.get("style_reference")

    p, n = prompt.lower(), negative.lower()
    out = []          # (severity, code, message)

    def err(code, msg):
        out.append(("ERROR", code, msg))

    def warn(code, msg):
        out.append(("WARN", code, msg))

    # --- track ---
    if track not in TRACKS:
        err("BAD-TRACK", f"track must be one of {TRACKS}, got {track!r}")
        return out

    if not prompt.strip():
        err("EMPTY-PROMPT", "prompt is empty")
        return out

    # --- named moves: the freehand detector ---
    moves = re.findall(r"\[move:([a-z0-9-]+)\]", prompt)
    if not moves:
        err("NO-NAMED-MOVE",
            "no [move:...] tag -- built freehand instead of from the grammar. "
            "See generation/prompt-grammar.md and vocabulary/INDEX.md")

    # --- slop ---
    hits = sorted(w for w in SLOP if mentions(p, w))
    if hits:
        if len(hits) >= 3:
            err("SLOP-CLUSTER", f"model-default aesthetic language: {', '.join(hits)}")
        else:
            warn("SLOP", f"model-default aesthetic language: {', '.join(hits)}")

    # --- brand ban list ---
    for w in sorted(BRAND_BANNED):
        if mentions(p, w):
            err("BRAND-BANNED", f"'{w}' is on the brand ban list -- premium comes from restraint")

    # --- banned depictions (photographic only) ---
    if track == "photographic":
        for w in sorted(BANNED_DEPICTION_PHOTO):
            if mentions(p, w):
                err("BANNED-DEPICTION",
                    f"'{w}' -- the model must not render this on a photographic plate; "
                    "composite it instead (hard rule 1/3)")

    # --- blank labels are now the failure (hard rule 2, amended 2026-08-12) ---
    if track == "photographic":
        for w in BLANK_LABEL:
            if w in p:
                err("BLANK-LABEL",
                    f"'{w}' -- blank and unbranded labels are no longer acceptable output. "
                    "Attach the real Shopify product as reference media and refer to it in the "
                    "prompt, or ask which bottle the plate should carry.")

    # --- required negatives ---
    missing = sorted(w for w in REQUIRED_NEGATIVES[track] if w not in n)
    if missing:
        err("MISSING-NEGATIVE",
            f"negative lacks required terms for track '{track}': {', '.join(missing)}")

    # --- required positive clauses ---
    for pattern, msg in REQUIRED_POSITIVE[track]:
        if not re.search(pattern, p):
            err("MISSING-CLAUSE", msg)

    # --- raw hex in prose ---
    for m in re.finditer(r"#[0-9a-fA-F]{6}\b", prompt):
        err("RAW-HEX",
            f"{m.group(0)} in prompt prose -- use the palette NAME. "
            "(Hex belongs in the `colors` API field, not the prompt.)")

    # --- lettering ---
    approved = load_approved_copy()
    if track == "photographic" and lettering:
        err("TEXT-ON-PHOTO",
            f"photographic track renders NO text, but lettering was declared: {lettering}")

    if lettering and approved:
        allowed = set()
        for group in approved.get("allowed", {}).values():
            allowed.update(norm(s) for s in group)
        retired = {norm(k): v for k, v in approved.get("retired", {}).items()}

        for s in lettering:
            ns = norm(s)
            if ns in retired:
                err("RETIRED-STRING", f"'{s}' is retired: {retired[ns]}")
            elif ns not in allowed:
                err("UNAPPROVED-STRING",
                    f"'{s}' is not in generation/approved-copy.json. "
                    "Add it there (spelled as it will appear) before generating.")

        required = (approved.get("required", {}) or {}).get(track, [])
        have = {norm(s) for s in lettering}
        for req in required:
            if norm(req) not in have:
                err("MISSING-REQUIRED-STRING",
                    f"track '{track}' must render '{req}' -- it is the constant that makes the set a set")

    if track == "mascot" and lettering and not approved:
        warn("NO-COPY-FILE", "generation/approved-copy.json not found -- lettering unchecked")

    # --- mascot style reference ---
    if track == "mascot":
        if not style_ref:
            err("NO-STYLE-REFERENCE",
                "mascot track requires a style reference image -- describing the style "
                "reproduces the style but not the character. See vocabulary/illustration.md")
        else:
            bad = ("engraved-portrait", "logo-on-black")
            if any(b in str(style_ref) for b in bad):
                err("WRONG-STYLE-REFERENCE",
                    f"{style_ref} is not a mascot badge (System A / identity sticker) -- "
                    "it will pull the generation off-system")
            elif not (REPO / str(style_ref).lstrip("./")).exists() and not Path(style_ref).exists():
                warn("STYLE-REF-UNRESOLVED", f"style reference not found on disk: {style_ref}")

    # --- cross-system contamination (hard rule 6) ---
    if track == "engraved" and re.search(r"mascot|eagle|cartoon|cel.?shad", p):
        err("SYSTEM-MIX", "engraved track must not summon the mascot system (hard rule 6)")
    if track == "mascot" and re.search(r"engrav|banknote|heraldic crest|etching", p):
        err("SYSTEM-MIX", "mascot track must not summon the engraved system (hard rule 6)")

    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    raw = sys.stdin.read() if sys.argv[1] == "-" else Path(sys.argv[1]).read_text()
    try:
        job = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"ERROR  BAD-JSON  {e}")
        return 1

    findings = lint(job)
    errors = [f for f in findings if f[0] == "ERROR"]

    for sev, code, msg in findings:
        print(f"{sev:5}  {code:24}  {msg}")

    if not findings:
        n_moves = len(re.findall(r"\[move:", job.get("prompt", "")))
        print(f"clean  track={job.get('track')}  moves={n_moves}")
    print(f"\n{len(errors)} error(s), {len(findings) - len(errors)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
