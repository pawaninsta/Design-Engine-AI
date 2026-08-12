#!/usr/bin/env python3
"""SessionStart hook: verify the manifest resolves and warn on stale docs.

A manifest entry that doesn't resolve is a blocker, not a detail -- half the value of this
repo is "which file is the real logo", and that value is zero the moment a path is wrong.

This is not hypothetical here: the six Bruzo Fest sticker .svg files referenced by
assets/README.md and assets/stickers/README.md were removed from the working tree, and
nothing warned anybody.
"""
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

REPO = Path(os.environ.get("CLAUDE_PROJECT_DIR", Path(__file__).resolve().parents[2]))


def check_manifest():
    out = []
    mp = REPO / "assets" / "manifest.json"
    if not mp.exists():
        return [f"BLOCKER  assets/manifest.json is missing"]
    try:
        m = json.loads(mp.read_text())
    except json.JSONDecodeError as e:
        return [f"BLOCKER  assets/manifest.json is not valid JSON: {e}"]

    root = REPO / "assets"
    missing, checked = [], 0
    for lk in m.get("logo", {}).get("lockups", []):
        for key in ("master", "print", "preview"):
            rel = lk.get(key)
            if not rel:
                continue
            checked += 1
            if not (root / rel).exists():
                missing.append(f"{lk['id']}.{key} -> {rel}")

    if missing:
        out.append(f"BLOCKER  {len(missing)} manifest path(s) do not resolve:")
        out.extend(f"           {x}" for x in missing[:8])
    else:
        out.append(f"ok       manifest: {checked} logo path(s) resolve")

    st = m.get("stickers", {})
    status = st.get("status", "")
    if re.search(r"IN FLUX|UNAPPROVED|DO NOT USE", status, re.I):
        out.append(f"WARN     stickers: {status}")
        out.append("           Nothing in assets/stickers/ is approved for print. Read the "
                   "lettering by eye before citing or shipping any sticker file.")
    return out


def check_broken_links():
    """Markdown links pointing at files that no longer exist."""
    out, broken = [], []
    for md in REPO.rglob("*.md"):
        if ".git" in md.parts or "node_modules" in md.parts:
            continue
        try:
            text = md.read_text(errors="ignore")
        except OSError:
            continue
        # Strip fenced code blocks first. Templates legitimately contain example links
        # like ![](<relative path>), and flagging those trains people to ignore this check.
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in re.finditer(r"\[[^\]]*\]\(([^)#?]+)\)", text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / target).exists():
                broken.append(f"{md.relative_to(REPO)} -> {target}")
    if broken:
        out.append(f"WARN     {len(broken)} broken internal link(s):")
        out.extend(f"           {b}" for b in broken[:8])
        if len(broken) > 8:
            out.append(f"           ... and {len(broken) - 8} more")
    return out


def check_refresh():
    out = []
    today = date.today().isoformat()
    for rel in ("brand/palette.json", "assets/manifest.json", "generation/approved-copy.json"):
        p = REPO / rel
        if not p.exists():
            continue
        try:
            by = json.loads(p.read_text()).get("refresh_by")
        except json.JSONDecodeError:
            continue
        if by and by < today:
            out.append(f"WARN     {rel} is past refresh_by ({by}) -- do not silently trust it")
    return out


def main():
    lines = []
    lines += check_manifest()
    lines += check_refresh()
    lines += check_broken_links()

    blockers = [x for x in lines if x.startswith("BLOCKER")]
    print("<visual-brain-integrity>")
    for line in lines:
        print(line)
    if blockers:
        print("\nResolve blockers before citing any asset path as authoritative.")
    print("</visual-brain-integrity>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
