# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Compute and sanity-check P0 unit economics, plus one-at-a-time sensitivity (CH01).

Run: uv run tests/economics/check_unit_economics.py [economics.yaml]
Exit 0 = sanity checks pass (a loss-making result is reported, not a failure), 1 = check failure.
"""
from __future__ import annotations

import copy
import math
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
ECON = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "configs" / "economics" / "p0-unit-economics.yaml"
PROFILE = ROOT / "configs" / "profiles" / "p0-launch.yaml"
MIN_WAGE_2026 = 10320  # KRW/h, statutory minimum wage for 2026

# One-at-a-time sensitivity: (section, key, low, high). Ranges are judgment calls, not measured bounds.
SENSITIVITY = [
    ("variable_costs", "labor_utilization", 0.60, 0.85),     # industry average ~75-85% (vendor blogs)
    ("variable_costs", "carrier_cost_per_parcel", 2000, 2400),
    ("variable_costs", "pick_seconds_per_line", 30, 60),
    ("drivers", "return_rate", 0.03, 0.10),
    ("drivers", "return_fault_share", 0.04, 0.20),            # 0.2%-1.0% of orders mis-shipped/damaged
    ("drivers", "days_of_cover", 14, 30),
    ("fees", "outbound_per_order", 900, 1200),
]

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def validate(e: dict, p: dict) -> None:
    d, f, v, fx = e["drivers"], e["fees"], e["variable_costs"], e["fixed_costs_monthly"]
    check(e.get("classification") == "ASSUMPTION", "classification must be ASSUMPTION")
    check(e.get("profile") == p["id"], f"profile mismatch: {e.get('profile')} vs {p['id']}")
    for section in (d, f, v, fx):
        for k, val in section.items():
            check(isinstance(val, (int, float)) and not isinstance(val, bool) and val >= 0,
                  f"{k} must be a non-negative number ({val!r})")
    check(0 <= d["return_rate"] < 1, "return_rate must be in [0, 1)")
    check(0 <= d["return_fault_share"] <= 1, "return_fault_share must be in [0, 1]")
    check(0 <= d["reship_share_of_fault_returns"] <= 1, "reship_share_of_fault_returns must be in [0, 1]")
    check(0 < v["labor_utilization"] <= 1, "labor_utilization must be in (0, 1]")
    check(v["labor_per_hour"] >= MIN_WAGE_2026, f"labor_per_hour below 2026 minimum wage {MIN_WAGE_2026}")
    check(f["shipping_per_parcel"] >= v["carrier_cost_per_parcel"], "shipping fee below carrier cost")
    check(f["packaging_per_order"] >= v["packaging_cost_per_order"], "packaging fee below material cost")
    check(f["return_shipping_per_parcel"] >= v["return_carrier_cost_per_parcel"], "return shipping fee below carrier cost")


def compute(e: dict, p: dict) -> dict:
    d, f, v, fx = e["drivers"], e["fees"], e["variable_costs"], e["fixed_costs_monthly"]
    orders_day = p["daily_orders"]
    lines = p["mean_lines_per_order"]
    units = lines * d["units_per_line"]
    days = e["operating_days_per_month"]
    orders_month = orders_day * days
    inventory_cbm = orders_day * units * d["days_of_cover"] * d["unit_volume_cbm"]
    fault = d["return_rate"] * d["return_fault_share"]          # fault returns per shipped order
    reship = fault * d["reship_share_of_fault_returns"]          # re-shipments per shipped order
    paid = 1 / v["labor_utilization"]                            # paid seconds per net work second

    # Revenue per shipped order (KRW).
    rev = {
        "outbound": f["outbound_per_order"] + f["outbound_per_extra_line"] * max(lines - 1, 0),
        "packaging": f["packaging_per_order"],
        "shipping": f["shipping_per_parcel"] * d["parcels_per_order"],
        "inbound (steady state: units in = units out)": f["inbound_per_unit"] * units,
        "storage (monthly fee / monthly orders)": inventory_cbm * f["storage_per_cbm_month"] / orders_month,
        # Non-fault returns are re-billed (processing + freight); fault returns are absorbed by Sangja.
        "returns (non-fault: processing + freight re-billed)": (
            (d["return_rate"] - fault) * (f["return_per_return"] + f["return_shipping_per_parcel"])
        ),
    }
    # Net work seconds per shipped order. Hybrid labor model approximated by utilization factor.
    outbound_s = lines * v["pick_seconds_per_line"] + v["pack_seconds_per_order"]
    labor_s = units * v["receive_seconds_per_unit"] + outbound_s + d["return_rate"] * v["return_inspect_seconds"]
    cost = {
        "carrier": v["carrier_cost_per_parcel"] * d["parcels_per_order"],
        "packaging material": v["packaging_cost_per_order"],
        f"labor ({labor_s:.1f} s net / {v['labor_utilization']:.0%} = {labor_s * paid:.1f} s paid)":
            labor_s * paid / 3600 * v["labor_per_hour"],
        "return freight (all returns)": d["return_rate"] * v["return_carrier_cost_per_parcel"],
        # Re-ship the correct order for fault returns at Sangja's cost: carrier + packaging + pick/pack labor.
        "re-shipment of fault returns": reship * (
            v["carrier_cost_per_parcel"] + v["packaging_cost_per_order"]
            + outbound_s * paid / 3600 * v["labor_per_hour"]
        ),
    }
    rev_o, cost_o = sum(rev.values()), sum(cost.values())
    cm_o = rev_o - cost_o
    fixed = sum(fx.values())
    return {
        "rev": rev, "cost": cost, "rev_o": rev_o, "cost_o": cost_o, "cm_o": cm_o,
        "orders_month": orders_month, "fixed": fixed,
        "cm_month": cm_o * orders_month, "profit": cm_o * orders_month - fixed,
        # Smallest whole daily volume with non-negative operating profit.
        "breakeven": math.ceil(fixed / (cm_o * days)) if cm_o > 0 else float("inf"),
        "inventory_cbm": inventory_cbm,
        "net_hours_day": labor_s * orders_day / 3600,
        "paid_hours_day": labor_s * paid * orders_day / 3600,
        "ship_spread_o": rev["shipping"] - cost["carrier"],
    }


def main() -> int:
    e = yaml.safe_load(ECON.read_text())
    p = yaml.safe_load(PROFILE.read_text())
    validate(e, p)
    if failures:
        print("\n".join(f"FAIL {m}" for m in failures))
        return 1
    r = compute(e, p)

    def row(k: str, val: float) -> None:
        print(f"| {k} | {val:,.0f} |")

    print("| revenue per order (KRW) | |\n|---|---:|")
    for k, val in r["rev"].items():
        row(k, val)
    row("**total**", r["rev_o"])
    print("\n| variable cost per order (KRW) | |\n|---|---:|")
    for k, val in r["cost"].items():
        row(k, val)
    row("**total**", r["cost_o"])
    print("\n| P0 monthly | |\n|---|---:|")
    row("orders/month", r["orders_month"])
    row("contribution margin/order (KRW)", r["cm_o"])
    print(f"| contribution margin rate | {r['cm_o'] / r['rev_o']:.1%} |")
    print(f"| CM rate excl. outbound shipping (revenue and spread) | "
          f"{(r['cm_o'] - r['ship_spread_o']) / (r['rev_o'] - r['rev']['shipping']):.1%} |")
    row("contribution margin/month (KRW)", r["cm_month"])
    row("fixed cost/month (KRW)", r["fixed"])
    row("operating profit/month (KRW)", r["profit"])
    row("breakeven orders/day", r["breakeven"])
    print(f"| inventory on hand (CBM) | {r['inventory_cbm']:,.1f} |")
    print(f"| direct labor hours/day (net) | {r['net_hours_day']:,.1f} |")
    print(f"| direct labor hours/day (paid) | {r['paid_hours_day']:,.1f} |")

    print("\n| sensitivity (one at a time) | base | low → profit/month, breakeven | high → profit/month, breakeven |")
    print("|---|---:|---:|---:|")
    for section, key, low, high in SENSITIVITY:
        cells = []
        for val in (low, high):
            e2 = copy.deepcopy(e)
            e2[section][key] = val
            r2 = compute(e2, p)
            cells.append(f"{val:,} → {r2['profit'] / 1e4:,.0f}만, {r2['breakeven']:,}")
        print(f"| {key} | {e[section][key]:,} | {cells[0]} | {cells[1]} |")

    print("\nOK unit economics sanity checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
