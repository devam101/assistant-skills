#!/usr/bin/env python3
"""Optional deterministic math helper for a purchase assessment.

Usage:
    python scripts/purchase_metrics.py --input-json '{"upfront_price":1000,"horizon_months":24,"uses_per_month_expected":4}'

This tool performs arithmetic only. It cannot decide whether a purchase is
worthwhile and does not read, write, or transmit personal records.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import json
from typing import Any


_COST_FIELDS = (
    "upfront_price", "accessories", "upfront_other", "monthly_recurring",
    "annual_maintenance", "expected_resale", "alternative_tco",
    "comfortable_allocation", "uses_per_month_low", "uses_per_month_expected",
)


def decimal_value(data: dict[str, Any], key: str, default: int | None = 0) -> Decimal | None:
    if key not in data or data[key] is None:
        if default is None:
            return None
        return Decimal(default)
    value = data[key]
    if isinstance(value, bool):
        raise ValueError(f"{key} must be numeric, not boolean")
    try:
        number = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError(f"{key} must be numeric") from exc
    if not number.is_finite() or number < 0:
        raise ValueError(f"{key} must be finite and nonnegative")
    return number


def calc(data: dict[str, Any]) -> dict[str, Any]:
    """Return arithmetic scenarios, not a purchase recommendation.

    Fields: upfront_price, accessories, upfront_other, monthly_recurring,
    annual_maintenance, expected_resale, horizon_months, uses_per_month_low,
    uses_per_month_expected, comfortable_allocation, alternative_tco.
    """
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    duration = decimal_value(data, "horizon_months", default=None)
    if duration is None or duration <= 0:
        raise ValueError("horizon_months must be provided and positive")
    values = {key: decimal_value(data, key, 0 if key not in
              ("alternative_tco", "comfortable_allocation", "uses_per_month_low", "uses_per_month_expected")
              else None) for key in _COST_FIELDS}
    upfront = values["upfront_price"] + values["accessories"] + values["upfront_other"]
    recurring = values["monthly_recurring"] * duration
    maintenance = values["annual_maintenance"] * duration / Decimal(12)
    tco = upfront + recurring + maintenance - values["expected_resale"]

    def amt(n: Decimal | None) -> float | None:
        if n is None:
            return None
        return float(n.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

    result: dict[str, Any] = {
        "horizon_months": amt(duration),
        "upfront_total": amt(upfront),
        "recurring_over_horizon": amt(recurring),
        "maintenance_over_horizon": amt(maintenance),
        "resale_estimate": amt(values["expected_resale"]),
        "estimated_total_ownership_cost": amt(tco),
    }
    for field, suffix in (("uses_per_month_low", "low"), ("uses_per_month_expected", "expected")):
        v = values[field]
        if v is not None:
            total_uses = v * duration
            result[f"uses_{suffix}"] = amt(total_uses)
            result[f"cost_per_use_{suffix}"] = amt(tco / total_uses) if total_uses else None
    if values["comfortable_allocation"] is not None:
        allocation = values["comfortable_allocation"]
        result["upfront_share_of_allocation_pct"] = amt(upfront / allocation * 100) if allocation else None
        result["tco_share_of_allocation_pct"] = amt(tco / allocation * 100) if allocation else None
    if values["alternative_tco"] is not None:
        result["incremental_tco_vs_alternative"] = amt(tco - values["alternative_tco"])
    result["notes"] = [
        "All figures are arithmetic based on user-supplied assumptions, not verified market values.",
        "Cost-per-use is descriptive, not a measure of enjoyment or purchase worthiness.",
        "Comfortable allocation must refer to a comparable time horizon before interpreting TCO share.",
    ]
    if tco < 0:
        result["notes"].append("Estimated resale exceeds modeled costs; verify the resale assumption.")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-json", required=True, help="JSON object with costs and usage assumptions")
    args = parser.parse_args()
    try:
        parsed = json.loads(args.input_json)
        result = calc(parsed)
    except (ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=True, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
