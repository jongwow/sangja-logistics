# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Unit/arithmetic consistency check for configs/profiles/*.yaml (CH01).

Run: uv run tests/profiles/check_profiles.py [profile_dir]
Exit 0 = all checks pass, 1 = at least one failure.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
PROFILE_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "configs" / "profiles"
ORDER = ["P0", "P1", "P2"]

REQUIRED = {
    "centers": int,
    "daily_orders": int,
    "active_skus": int,
    "clients": int,
    "mean_lines_per_order": (int, float),
    "events_per_order_target": (int, float),
    "operating_hours": (int, float),
    "burst_multiplier": (int, float),
}
# Stated values in the constitution are rounded; rates to 2-3 significant figures.
RATE_REL_TOL = 0.02
# "daily events approx" is explicitly approximate (e.g. 30,000 x 33 = 990,000 stated as ~1,000,000).
EVENTS_REL_TOL = 0.05
STATED_KEYS = ["daily_events_approx", "avg_order_rate_per_s", "burst_order_rate_per_s"]
# Growth-axis fields that must strictly increase P0 < P1 < P2.
GROWTH_FIELDS = ["centers", "daily_orders", "active_skus", "clients"]

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def derive(p: dict) -> dict:
    seconds = p["operating_hours"] * 3600
    avg_orders = p["daily_orders"] / seconds
    events = p["daily_orders"] * p["events_per_order_target"]
    return {
        "daily_lines": p["daily_orders"] * p["mean_lines_per_order"],
        "orders_per_center": p["daily_orders"] / p["centers"],
        "avg_order_rate_per_s": avg_orders,
        "burst_order_rate_per_s": avg_orders * p["burst_multiplier"],
        "daily_events": events,
        "avg_event_rate_per_s": events / seconds,
        "burst_event_rate_per_s": events / seconds * p["burst_multiplier"],
    }


def load() -> dict[str, dict]:
    profiles = {}
    for f in sorted(PROFILE_DIR.glob("*.yaml")):
        p = yaml.safe_load(f.read_text())
        check(p.get("classification") == "ASSUMPTION", f"{f.name}: classification must be ASSUMPTION")
        for key, typ in REQUIRED.items():
            v = p.get(key)
            check(isinstance(v, typ) and not isinstance(v, bool), f"{f.name}: {key} missing or wrong type ({v!r})")
            check(isinstance(v, (int, float)) and v > 0, f"{f.name}: {key} must be > 0 ({v!r})")
        check(0 < p.get("operating_hours", 0) <= 24, f"{f.name}: operating_hours must be in (0, 24]")
        check(p.get("mean_lines_per_order", 0) >= 1, f"{f.name}: mean_lines_per_order must be >= 1")
        stated = p.get("stated")
        for key in STATED_KEYS:
            check(isinstance(stated, dict) and isinstance(stated.get(key), (int, float)),
                  f"{f.name}: stated.{key} missing — constitution cross-check would be skipped")
        profiles[p["id"]] = p
    check(sorted(profiles) == ORDER, f"expected profiles {ORDER}, got {sorted(profiles)}")
    return profiles


def main() -> int:
    profiles = load()
    if failures:
        print("\n".join(f"FAIL {m}" for m in failures))
        return 1

    derived = {k: derive(profiles[k]) for k in ORDER}

    for k in ORDER:
        d, s = derived[k], profiles[k]["stated"]
        for field, tol in [
            ("avg_order_rate_per_s", RATE_REL_TOL),
            ("burst_order_rate_per_s", RATE_REL_TOL),
        ]:
            check(math.isclose(d[field], s[field], rel_tol=tol),
                  f"{k}: {field} derived {d[field]:.4f} vs stated {s[field]} (tol {tol:.0%})")
        check(math.isclose(d["daily_events"], s["daily_events_approx"], rel_tol=EVENTS_REL_TOL),
              f"{k}: daily_events derived {d['daily_events']:,.0f} vs stated {s['daily_events_approx']:,} (tol {EVENTS_REL_TOL:.0%})")

    for field in GROWTH_FIELDS:
        vals = [profiles[k][field] for k in ORDER]
        check(vals == sorted(vals) and len(set(vals)) == len(vals), f"{field} must strictly increase P0<P1<P2: {vals}")

    # Report table (units in header).
    cols = [
        ("centers", "centers", "{:,}"),
        ("daily_orders", "orders/day", "{:,}"),
        ("daily_lines", "lines/day", "{:,.0f}"),
        ("orders_per_center", "orders/day/center", "{:,.0f}"),
        ("operating_hours", "op h/day", "{}"),
        ("avg_order_rate_per_s", "orders/s avg", "{:.3f}"),
        ("burst_order_rate_per_s", "orders/s x10", "{:.2f}"),
        ("daily_events", "events/day", "{:,.0f}"),
        ("avg_event_rate_per_s", "events/s avg", "{:.1f}"),
        ("burst_event_rate_per_s", "events/s x10", "{:,.0f}"),
    ]
    print("| metric | " + " | ".join(ORDER) + " |")
    print("|---|" + "---:|" * len(ORDER))
    for key, label, fmt in cols:
        row = [fmt.format(profiles[k][key] if key in profiles[k] else derived[k][key]) for k in ORDER]
        print(f"| {label} | " + " | ".join(row) + " |")

    print()
    if failures:
        print("\n".join(f"FAIL {m}" for m in failures))
        return 1
    print(f"OK {len(ORDER)} profiles, all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
