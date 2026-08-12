#!/usr/bin/env python3
"""PreToolUse hook: block an image generation whose prompt is already wrong.

This is the teeth. A lint that exists and a lint that RUNS are different things, and the
difference is this file. It runs pre-spend -- the whole advantage the visual domain has over
Parker's after-the-fact checks.

Reads the tool call, extracts whatever looks like a prompt, and applies the subset of
scripts/prompt-lint.py that can be judged without knowing the track: slop clusters, the brand
ban list, raw hex in prose, and the freehand detector.

Track-specific rules (required negatives, approved copy, style reference) need the job JSON,
so they stay in prompt-lint.py and the /generate-asset skill runs them explicitly.

Blocks with permissionDecision=deny. Fails OPEN on any internal error -- a broken hook must
never stop the user working.
"""
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

PROMPT_KEYS = ("prompt", "text", "description", "positive_prompt", "instruction")


def deny(reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }))
    sys.exit(0)


def collect_prompts(obj, found, depth=0):
    """Walk the tool input for prompt-shaped strings (batches nest them in lists)."""
    if depth > 6:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and k.lower() in PROMPT_KEYS and len(v) > 12:
                found.append(v)
            else:
                collect_prompts(v, found, depth + 1)
    elif isinstance(obj, list):
        for v in obj:
            collect_prompts(v, found, depth + 1)


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0                                  # fail open

    tool = payload.get("tool_name", "")
    if not re.search(r"generate_image|generate_video|marketing_studio", tool, re.I):
        return 0

    prompts = []
    collect_prompts(payload.get("tool_input", {}), prompts)
    if not prompts:
        return 0

    # Load scripts/prompt-lint.py by path -- its filename has a hyphen, so it is not
    # importable by name. Single source of truth: the gate and the linter share one word list.
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "wl_prompt_lint", REPO / "scripts" / "prompt-lint.py")
        lint_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(lint_mod)
        SLOP, BRAND_BANNED, mentions = lint_mod.SLOP, lint_mod.BRAND_BANNED, lint_mod.mentions
    except Exception:
        return 0                                  # fail open -- a broken hook never blocks work

    problems = []
    for p in prompts:
        low = p.lower()
        slop = sorted(w for w in SLOP if mentions(low, w))
        if len(slop) >= 3:
            problems.append(f"SLOP-CLUSTER: {', '.join(slop)}")
        banned = sorted(w for w in BRAND_BANNED if mentions(low, w))
        if banned:
            problems.append(f"BRAND-BANNED: {', '.join(banned)}")
        hexes = re.findall(r"#[0-9a-fA-F]{6}\b", p)
        if hexes:
            problems.append(f"RAW-HEX in prompt prose: {', '.join(hexes)} -- use the palette NAME "
                            "(hex belongs in the `colors` API field)")
        if not re.search(r"\[move:[a-z0-9-]+\]", p):
            problems.append("NO-NAMED-MOVE: no [move:...] tag -- this prompt was written "
                            "freehand instead of assembled from generation/prompt-grammar.md")

    if problems:
        deny(
            "Blocked by the Whiskey Library visual brain BEFORE spending on a generation.\n\n"
            + "\n".join(f"  - {x}" for x in dict.fromkeys(problems))
            + "\n\nFix the prompt, then re-run. Build it from generation/prompt-grammar.md "
              "using named moves from vocabulary/INDEX.md, and validate with:\n"
              "  python3 scripts/prompt-lint.py <job.json>\n"
              "See vocabulary/out-of-play.md for why each of these is blocked."
        )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)                               # fail open, always
