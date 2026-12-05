# /// script
# requires-python = ">=3.11"
# ///
"""Guard a style-only rewrite of a blog manuscript (constitution §9.6).

A humanizer pass may change wording only. This script compares the manuscript
before and after the pass and fails if anything that carries facts or structure
changed: frontmatter, HTML comments, fenced code (incl. mermaid), table rows,
headings, inline code, links, numbers, reference tags, KaTeX dollar escapes,
and the review markers that gate publishing.

Run: uv run tools/blog/prose_guard.py BEFORE.md AFTER.md
Exit 0 = only prose wording changed, 1 = protected content changed, 2 = usage error.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

FENCE = re.compile(r"^(```|~~~)")
INLINE_CODE = re.compile(r"`[^`\n]+`")
LINK_URL = re.compile(r"\]\(([^)\s]+)\)")
WIKILINK = re.compile(r"\[\[[^\]]+\]\]")
REF_TAG = re.compile(r"\[R\d{2}\]")
NUMBER = re.compile(r"[-+]?\d[\d,]*(?:\.\d+)?%?")
MARKERS = ("[!warning] AI 초안 — 저자 검토 전", "[저자가 쓸 곳]")


def split(text: str) -> dict[str, Any]:
    """Split a manuscript into protected parts and free prose."""
    lines = text.split("\n")
    parts: dict[str, list[str]] = {"frontmatter": [], "comments": [], "fences": [],
                                   "tables": [], "headings": [], "prose": []}
    i = 0
    if lines and lines[0].strip() == "---":
        j = next((k for k in range(1, len(lines)) if lines[k].strip() == "---"), None)
        if j is not None:
            parts["frontmatter"].append("\n".join(lines[: j + 1]))
            i = j + 1
    fence: list[str] | None = None
    comment: list[str] | None = None
    for line in lines[i:]:
        if fence is not None:
            fence.append(line)
            if FENCE.match(line.strip()):
                parts["fences"].append("\n".join(fence))
                fence = None
            continue
        if comment is not None:
            comment.append(line)
            if "-->" in line:
                parts["comments"].append("\n".join(comment))
                comment = None
            continue
        s = line.strip()
        if FENCE.match(s):
            fence = [line]
        elif s.startswith("<!--"):
            if "-->" in s:
                parts["comments"].append(line)
            else:
                comment = [line]
        elif s.startswith("|"):
            parts["tables"].append(s)
        elif s.startswith("#"):
            parts["headings"].append(s)
        else:
            parts["prose"].append(line)
    if fence is not None:
        parts["fences"].append("\n".join(fence) + "\n<UNCLOSED FENCE>")
    prose = "\n".join(parts["prose"])
    return {
        **{k: v for k, v in parts.items() if k != "prose"},
        "inline_code": Counter(INLINE_CODE.findall(prose)),
        "links": Counter(LINK_URL.findall(prose)) + Counter(WIKILINK.findall(prose)),
        "ref_tags": Counter(REF_TAG.findall(prose)),
        # numbers inside inline code are already covered by inline_code
        "numbers": Counter(NUMBER.findall(INLINE_CODE.sub(" ", prose))),
        "katex_dollar": prose.count("\\$"),
        "markers": {m: prose.count(m) for m in MARKERS},
    }


def diff(before: str, after: str) -> list[str]:
    a, b = split(before), split(after)
    errors: list[str] = []
    for key in ("frontmatter", "comments", "fences", "tables", "headings"):
        if a[key] != b[key]:
            n = sum(1 for x, y in zip(a[key], b[key]) if x != y) + abs(len(a[key]) - len(b[key]))
            errors.append(f"{key}: {n} item(s) changed (before {len(a[key])}, after {len(b[key])})")
    for key in ("inline_code", "links", "ref_tags", "numbers"):
        if a[key] != b[key]:
            lost = sorted((a[key] - b[key]).elements())
            new = sorted((b[key] - a[key]).elements())
            errors.append(f"{key}: lost {lost[:10]} / added {new[:10]}")
    if a["katex_dollar"] != b["katex_dollar"]:
        errors.append(f"katex_dollar: {a['katex_dollar']} -> {b['katex_dollar']}")
    for m in MARKERS:
        if a["markers"][m] != b["markers"][m]:
            errors.append(f"marker '{m}': {a['markers'][m]} -> {b['markers'][m]}")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__.strip().splitlines()[-2], file=sys.stderr)
        return 2
    before = Path(argv[1]).read_text(encoding="utf-8")
    after = Path(argv[2]).read_text(encoding="utf-8")
    errors = diff(before, after)
    if errors:
        print("FAIL protected content changed:")
        for e in errors:
            print(f"  - {e}")
        return 1
    changed = sum(1 for x, y in zip(before.split("\n"), after.split("\n")) if x != y)
    print(f"OK prose-only change ({changed} line(s) differ)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
