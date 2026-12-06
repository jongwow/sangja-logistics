# /// script
# requires-python = ">=3.11"
# ///
"""Counterexample check for tools/blog/prose_guard.py.

Run: uv run tests/blog/check_prose_guard.py
Exit 0 = guard passes wording-only edits and fails every protected edit.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("prose_guard", ROOT / "tools" / "blog" / "prose_guard.py")
assert spec is not None and spec.loader is not None
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)

BASE = """---
title: "t"
draft: true
---

<!--
note
-->

# 제목

> [!warning] AI 초안 — 저자 검토 전
> 주문 한 건에서 남는 돈은 1,245원이다. 이것은 매우 중요한 사실이라고 할 수 있다.
>
> [저자가 쓸 곳] 왜 하필 물류인지.

| 주문 1건 | 원 |
|---|---:|
| 매출 | 4,761 |

손익분기는 하루 1,315건이다 [R10]. 가격은 \\$10이다. 자세한 건 `business.md`와 [링크](https://example.com/a)에 있다.

```bash
uv run tests/economics/check_unit_economics.py
```
"""

PASS = {
    "identical": BASE,
    "wording only": BASE.replace("이것은 매우 중요한 사실이라고 할 수 있다.", "이게 중요하다."),
}
FAIL = {
    "number in prose": BASE.replace("1,315건", "1,316건"),
    "table cell": BASE.replace("| 매출 | 4,761 |", "| 매출 | 4,762 |"),
    "heading": BASE.replace("# 제목", "# 다른 제목"),
    "frontmatter": BASE.replace("draft: true", "draft: false"),
    "html comment": BASE.replace("note", "memo"),
    "code fence": BASE.replace("check_unit_economics.py\n```", "check_profiles.py\n```"),
    "inline code": BASE.replace("`business.md`", "`business2.md`"),
    "link url": BASE.replace("https://example.com/a", "https://example.com/b"),
    "ref tag": BASE.replace("[R10]", ""),
    "katex escape": BASE.replace("\\$10", "$10"),
    "review marker": BASE.replace("> [!warning] AI 초안 — 저자 검토 전\n", "> [!note]\n"),
    "author slot": BASE.replace("[저자가 쓸 곳] ", ""),
}

failures = []
for name, after in PASS.items():
    if errs := guard.diff(BASE, after):
        failures.append(f"should pass but failed: {name}: {errs}")
for name, after in FAIL.items():
    assert after != BASE, f"fixture did not change: {name}"
    if not guard.diff(BASE, after):
        failures.append(f"should fail but passed: {name}")

if failures:
    print("FAIL")
    for f in failures:
        print(f"  - {f}")
    sys.exit(1)
print(f"OK prose guard: {len(PASS)} pass cases, {len(FAIL)} counterexamples caught")
