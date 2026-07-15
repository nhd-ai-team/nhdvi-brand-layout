#!/usr/bin/env python3
"""Lightweight validator for NHD brand layout scene specs."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED_TOP_LEVEL = {
    "scene",
    "output_intent",
    "audience",
    "language",
    "canvas",
    "brand",
    "grid",
    "color",
    "typography",
    "modules",
    "validation",
}

VALID_GRID_COLUMNS = {2, 4, 8, 16, 32, 64}
BRAND_RED = "#E1262B"
ERROR_RED = "#B91C2C"
FONT = "MiSans VF"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("scene spec must be a JSON object")
    return data


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_scene_spec.py path/to/scene-spec.json", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    spec = load_json(path)
    failures: list[str] = []
    warnings: list[str] = []

    missing = sorted(REQUIRED_TOP_LEVEL - set(spec))
    if missing:
        failures.append(f"missing top-level fields: {', '.join(missing)}")

    brand = spec.get("brand", {})
    if isinstance(brand, dict):
        if brand.get("font") != FONT:
            failures.append("brand.font must be MiSans VF")
        if not brand.get("logo_clearspace"):
            failures.append("brand.logo_clearspace must be declared")
        if not brand.get("logo_variant"):
            failures.append("brand.logo_variant must be declared")
    else:
        failures.append("brand must be an object")

    grid = spec.get("grid", {})
    if isinstance(grid, dict):
        columns = grid.get("columns")
        if columns not in VALID_GRID_COLUMNS:
            failures.append("grid.columns must be one of 2, 4, 8, 16, 32, 64")
        for key in ("margin", "gutter"):
            if not grid.get(key):
                warnings.append(f"grid.{key} is not declared")
    else:
        failures.append("grid must be an object")

    color = spec.get("color", {})
    if isinstance(color, dict):
        if color.get("brand", "").upper() != BRAND_RED:
            failures.append("color.brand must be #E1262B")
        if color.get("error", "").upper() != ERROR_RED:
            failures.append("color.error must be #B91C2C")
        if color.get("brand", "").upper() == color.get("error", "").upper():
            failures.append("brand red cannot be reused as error red")
    else:
        failures.append("color must be an object")

    typography = spec.get("typography", [])
    if not isinstance(typography, list) or not typography:
        warnings.append("typography should contain at least one type role")

    modules = spec.get("modules", [])
    if not isinstance(modules, list) or not modules:
        warnings.append("modules should contain at least one layout module")

    status = "FAIL" if failures else "PASS"
    print(json.dumps({"status": status, "failures": failures, "warnings": warnings}, ensure_ascii=False, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
