#!/usr/bin/env python3
"""Validate the declared NHD layout spec, never the rendered artwork."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED = {"scene", "output_intent", "audience", "language", "canvas", "brand", "grid", "color", "typography", "modules", "validation"}
SCENES = {"social-video", "website-banner", "sales-document", "dashboard-ui", "office-document", "ppt", "offline-material", "brand-audit"}
INTENTS = {"audit", "optimize", "generate", "template", "validate"}
GRID_COLUMNS = {2, 4, 8, 16, 32, 64}
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
SIZE = re.compile(r"^(\d+(?:\.\d+)?)\s*(px|mm|cm)$")


def check(spec: object) -> dict:
    failures, warnings = [], []
    if not isinstance(spec, dict):
        return {"status": "FAIL", "scope": "declared_spec_only", "artwork_verified": False,
                "failures": ["scene spec must be a JSON object"], "warnings": []}
    missing = sorted(REQUIRED - set(spec))
    if missing:
        failures.append("missing top-level fields: " + ", ".join(missing))
    if spec.get("scene") not in SCENES:
        failures.append("scene is not a recognized scene")
    if spec.get("output_intent") not in INTENTS:
        failures.append("output_intent is not recognized")
    if spec.get("audience") not in {"internal", "external"}:
        failures.append("audience must be internal or external")
    if spec.get("language") not in {"zh", "en", "bilingual"}:
        failures.append("language is not recognized")

    canvas = spec.get("canvas")
    if not isinstance(canvas, dict):
        failures.append("canvas must be an object")
    else:
        width, height = canvas.get("width"), canvas.get("height")
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 for v in (width, height)):
            failures.append("canvas width and height must be positive numbers")
        if canvas.get("unit") not in {"px", "mm", "cm"}:
            failures.append("canvas.unit must be px, mm, or cm")
        ratio = canvas.get("ratio")
        if not isinstance(ratio, str) or not re.fullmatch(r"\d+(?:\.\d+)?:\d+(?:\.\d+)?", ratio):
            failures.append("canvas.ratio must be a positive W:H ratio")
        elif isinstance(width, (int, float)) and isinstance(height, (int, float)) and width > 0 and height > 0:
            x, y = map(float, ratio.split(":"))
            if x == 0 or y == 0 or abs(width / height - x / y) / (x / y) > 0.01:
                failures.append("canvas dimensions do not match ratio")

    brand = spec.get("brand")
    if not isinstance(brand, dict):
        failures.append("brand must be an object")
    else:
        if brand.get("font") != "MiSans VF":
            failures.append("brand.font must be MiSans VF")
        if brand.get("logo_variant") not in {"brand-red", "white", "black-special-approval"}:
            failures.append("brand.logo_variant is invalid")
        if not brand.get("logo_clearspace"):
            failures.append("brand.logo_clearspace must be declared")
        if not brand.get("logo_position"):
            failures.append("brand.logo_position must be declared")
        size = brand.get("logo_min_height")
        match = SIZE.fullmatch(str(size)) if size is not None else None
        if not match:
            failures.append("brand.logo_min_height must have a size and unit")
        elif float(match[1]) <= 0:
            failures.append("brand.logo_min_height must be positive")
        elif canvas and isinstance(canvas, dict) and canvas.get("unit") == "px" and match[2] == "px" and float(match[1]) < 20:
            failures.append("digital logo height must be at least 20 px")

    grid = spec.get("grid")
    if not isinstance(grid, dict):
        failures.append("grid must be an object")
    else:
        if type(grid.get("columns")) is not int or grid["columns"] not in GRID_COLUMNS:
            failures.append("grid.columns must be one of 2, 4, 8, 16, 32, 64")
        for key in ("margin", "gutter"):
            value = grid.get(key)
            match = SIZE.fullmatch(str(value)) if value is not None else None
            if not match or float(match[1]) < 0:
                failures.append(f"grid.{key} must be a non-negative size with unit")

    color = spec.get("color")
    if not isinstance(color, dict):
        failures.append("color must be an object")
    else:
        for key in ("background", "text_primary", "brand", "error"):
            if not isinstance(color.get(key), str) or not HEX.fullmatch(color[key]):
                failures.append(f"color.{key} must be a hex color")
        if str(color.get("brand", "")).upper() != "#E1262B":
            failures.append("color.brand must be #E1262B")
        if str(color.get("error", "")).upper() != "#B91C2C":
            failures.append("color.error must be #B91C2C")
        if str(color.get("warning", "")).upper() == "#D97706" and str(color.get("background", "")).upper() == "#FFFFFF":
            warnings.append("warning orange on white needs contrast review before use as small text")

    typography = spec.get("typography")
    if not isinstance(typography, list) or not typography:
        failures.append("typography must contain at least one type role")
    elif any(not isinstance(item, dict) or not item.get("role") or not item.get("size") for item in typography):
        failures.append("each typography role needs role and size")
    modules = spec.get("modules")
    if not isinstance(modules, list) or not modules:
        failures.append("modules must contain at least one layout module")
    elif any(not isinstance(item, dict) or not item.get("id") or not item.get("type") for item in modules):
        failures.append("each module needs id and type")
    validation = spec.get("validation")
    if not isinstance(validation, dict):
        failures.append("validation must be an object")
    else:
        for key in ("logo", "font", "grid", "color", "contrast", "text_fit"):
            if validation.get(key) not in {"pass", "fail", "pending"}:
                failures.append(f"validation.{key} must be pass, fail, or pending")
        if any(value == "fail" for value in validation.values()):
            failures.append("validation contains a failed check")
        if any(value == "pending" for value in validation.values()):
            warnings.append("one or more declared checks are pending")
    return {"status": "FAIL" if failures else "PASS_WITH_WARNINGS" if warnings else "SPEC_PASS",
            "scope": "declared_spec_only", "artwork_verified": False,
            "failures": failures, "warnings": warnings}


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_scene_spec.py path/to/scene-spec.json", file=sys.stderr)
        return 2
    try:
        spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "FAIL", "scope": "declared_spec_only", "artwork_verified": False,
                          "failures": [f"cannot read JSON spec: {exc}"], "warnings": []}, ensure_ascii=False, indent=2))
        return 1
    result = check(spec)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
