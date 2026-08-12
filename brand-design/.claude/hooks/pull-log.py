#!/usr/bin/env python3
"""PostToolUse hook: log every generation and design pull.

Self-reported tool use is a claim. This log is evidence.

The visual-review agent checks its claims against this file: if a receipt says a plate was
generated from a named recipe, or that the Figma design context was pulled, the log either
corroborates it or it doesn't. The model cannot write this file, so it cannot be lied to
about what actually happened.

Appends JSONL to generation/ledger/pull-log.jsonl. Never blocks; never fails loudly.
"""
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(os.environ.get("CLAUDE_PROJECT_DIR", Path(__file__).resolve().parents[2]))
LOG = REPO / "generation" / "ledger" / "pull-log.jsonl"

WATCH = re.compile(
    r"generate_image|generate_video|generate_3d|marketing_studio|upscale_image|"
    r"remove_background|outpaint_image|reframe|get_design_context|get_screenshot|"
    r"get_variable_defs|get_metadata|use_figma",
    re.I,
)

PROMPT_KEYS = ("prompt", "text", "description", "positive_prompt")


def find_prompts(obj, out, depth=0):
    if depth > 6:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and k.lower() in PROMPT_KEYS and len(v) > 12:
                out.append(v)
            else:
                find_prompts(v, out, depth + 1)
    elif isinstance(obj, list):
        for v in obj:
            find_prompts(v, out, depth + 1)


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    tool = payload.get("tool_name", "")
    if not WATCH.search(tool):
        return 0

    ti = payload.get("tool_input", {}) or {}
    prompts = []
    find_prompts(ti, prompts)

    entry = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tool": tool,
        "moves": sorted({m for p in prompts for m in re.findall(r"\[move:([a-z0-9-]+)\]", p)}),
        "n_prompts": len(prompts),
        "prompt_head": (prompts[0][:300] if prompts else None),
        "model": ti.get("model") or ti.get("model_name"),
        "style_reference": ti.get("style_reference") or ti.get("reference_image"),
        "ok": not payload.get("tool_error"),
    }

    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as f:
            f.write(json.dumps(entry) + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
