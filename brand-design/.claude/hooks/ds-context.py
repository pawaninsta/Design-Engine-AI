#!/usr/bin/env python3
"""UserPromptSubmit hook: inject the vocabulary index and the hard-rules digest.

A reminder to go read the catalogue gets skipped; the catalogue itself does not.

Under-retrieval is the default failure of a model that already feels competent -- it will
not go read the sticker spec, because it already knows how to design a sticker. This hook
removes "I didn't know that was the rule" as a possible excuse, for a few hundred tokens a
turn.

Only fires for visually-relevant prompts, so ordinary chatter stays cheap.
"""
import os
import re
import sys
from pathlib import Path

REPO = Path(os.environ.get("CLAUDE_PROJECT_DIR", Path(__file__).resolve().parents[2]))

# Fire when the turn is plausibly about making, judging or briefing a visual asset.
TRIGGER = re.compile(
    r"\b(design|image|imagery|photo|photograph|plate|render|generat|prompt|sticker|badge|"
    r"seal|logo|mark|lockup|brand|palette|colou?r|hex|brass|oxblood|parchment|typeface|font|"
    r"typography|packag|box|label|print|dieline|bleed|die.?cut|mascot|engrav|illustration|"
    r"icon|hero|banner|card|tile|moodboard|reference|asset|figma|visual|look|style|aesthetic|"
    r"higgsfield|recraft|gpt.?image|marketing.?studio)\b",
    re.I,
)

HARD_RULES = """\
HARD RULES (outrank everything):
 0. Artwork is GENERATED via Higgsfield MCP, never hand-authored. No hand-written <svg>.
 1. The mark is never generated -- composite from assets/manifest.json. Partner marks are
    never recoloured by us; request versions from the supplier.
 2. Bottles are `unbranded, blank label`. Real labels are composited. Never depict a product
    that doesn't exist as though it does.
 3. Rendered text is scoped by track: photographic = NONE, ever. Engraved/mascot = only
    strings in generation/approved-copy.json. Spelling is a hard gate (BRUZO -> BREWZLE).
 4. Palette by NAME, never hex in prose. Imagery = North Star; UI = Figma tokens; say which.
    Oxblood is Vault/trophy/allocated ONLY.
 5. Print specs are pass/fail: bleed, dieline, cut path, dpi, colour mode, line weight.
 6. Never mix the two illustration systems (engraved vs mascot) in one composition.

Never freehand a prompt -- assemble it from generation/prompt-grammar.md using [move:*] tags,
then run scripts/prompt-lint.py BEFORE spending. Every deliverable carries a receipt.
"""


def main():
    prompt = sys.stdin.read()
    if not TRIGGER.search(prompt):
        return 0

    index = REPO / "vocabulary" / "INDEX.md"
    print("<visual-brain-context>")
    print(HARD_RULES)
    if index.exists():
        print(index.read_text())
    else:
        print(f"WARNING: {index} is missing -- the vocabulary index should always exist.")
    print("</visual-brain-context>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
