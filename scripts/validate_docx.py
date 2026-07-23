#!/usr/bin/env python3
"""Validate NHD DOCX template usage and the highest-risk brand regressions."""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from lxml import etree


W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}
NHD_RED = "E1262B"
GRAY_100 = "0F0F0F"
REQUIRED_STYLES = {
    "NHD Report Title",
    "NHD Subtitle",
    "NHD Heading 1",
    "NHD Heading 2",
    "NHD Heading 3",
    "NHD Heading 4",
    "NHD Heading 5",
    "NHD Caption",
    "NHD Footer",
    "NHD Table",
}
HEADING_STYLES = {
    "NHD Report Title",
    "NHD Heading 1",
    "NHD Heading 2",
    "NHD Heading 3",
    "NHD Heading 4",
    "NHD Heading 5",
}
SEMANTIC_WARNING = re.compile(r"注意|风险|警告|warning|risk", re.IGNORECASE)
# Word built-in heading/title styles render blue from the theme even when no
# explicit color is set, so flag them by identity rather than by color. Match
# both the styleId form (e.g. "Heading1", "Title") and the display-name form
# (e.g. "heading 1", "Title").
BUILTIN_HEADING = re.compile(r"^(heading\s*[1-9]|title|subtitle)$", re.IGNORECASE)


@dataclass(frozen=True)
class Style:
    name: str
    based_on: str | None
    properties: dict[str, str]


def q(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def normalized(value: str | None) -> str | None:
    return value.upper() if value else None


def text_of(element: etree._Element) -> str:
    return "".join(element.xpath(".//w:t/text()", namespaces=NS)).strip()


def properties_of(r_pr: etree._Element | None) -> dict[str, str]:
    if r_pr is None:
        return {}
    properties: dict[str, str] = {}
    fonts = r_pr.find("w:rFonts", NS)
    if fonts is not None:
        for attribute in ("ascii", "hAnsi", "eastAsia", "cs"):
            value = fonts.get(q(attribute))
            if value:
                properties["font"] = value
                break
    color = r_pr.find("w:color", NS)
    if color is not None and color.get(q("val")) and color.get(q("val")) != "auto":
        properties["color"] = normalized(color.get(q("val"))) or ""
    size = r_pr.find("w:sz", NS)
    if size is not None and size.get(q("val")):
        properties["size"] = size.get(q("val")) or ""
    if r_pr.find("w:b", NS) is not None:
        properties["bold"] = "true"
    return properties


def load_styles(archive: zipfile.ZipFile) -> tuple[dict[str, Style], dict[str, str]]:
    root = etree.fromstring(archive.read("word/styles.xml"))
    styles: dict[str, Style] = {}
    ids_by_name: dict[str, str] = {}
    for node in root.findall("w:style", NS):
        style_id = node.get(q("styleId"))
        name = node.find("w:name", NS)
        if not style_id or name is None or not name.get(q("val")):
            continue
        style_name = name.get(q("val")) or ""
        based_on = node.find("w:basedOn", NS)
        styles[style_id] = Style(
            name=style_name,
            based_on=based_on.get(q("val")) if based_on is not None else None,
            properties=properties_of(node.find("w:rPr", NS)),
        )
        ids_by_name[style_name] = style_id
    return styles, ids_by_name


def resolve_style(style_id: str | None, styles: dict[str, Style]) -> tuple[str, dict[str, str]]:
    chain: list[Style] = []
    seen: set[str] = set()
    while style_id and style_id not in seen and style_id in styles:
        seen.add(style_id)
        style = styles[style_id]
        chain.append(style)
        style_id = style.based_on
    values: dict[str, str] = {}
    for style in reversed(chain):
        values.update(style.properties)
    return (chain[0].name if chain else "", values)


def paragraph_style_id(paragraph: etree._Element) -> str | None:
    node = paragraph.find("w:pPr/w:pStyle", NS)
    return node.get(q("val")) if node is not None else None


def run_properties(paragraph: etree._Element, inherited: dict[str, str]) -> Iterable[tuple[str, dict[str, str]]]:
    for run in paragraph.findall("w:r", NS):
        text = text_of(run)
        if not text:
            continue
        values = dict(inherited)
        values.update(properties_of(run.find("w:rPr", NS)))
        yield text, values


def iter_parts(archive: zipfile.ZipFile) -> Iterable[tuple[str, etree._Element]]:
    for name in archive.namelist():
        if name == "word/document.xml" or re.fullmatch(r"word/(header|footer)\d+\.xml", name):
            yield name, etree.fromstring(archive.read(name))


def has_header_logo(archive: zipfile.ZipFile) -> bool:
    return any(
        re.fullmatch(r"word/header\d+\.xml", name) and b"<w:drawing" in archive.read(name)
        for name in archive.namelist()
    )


def validate(path: Path) -> dict:
    failures: list[str] = []
    warnings: list[str] = []
    details: dict[str, list[str]] = {
        "heading_color": [],
        "builtin_style": [],
        "font": [],
        "empty_table_header": [],
    }

    with zipfile.ZipFile(path) as archive:
        styles, ids_by_name = load_styles(archive)
        missing = sorted(REQUIRED_STYLES - set(ids_by_name))
        if missing:
            failures.append(f"missing NHD template styles: {', '.join(missing)}")
        if not has_header_logo(archive):
            failures.append("NHD template header logo is missing")

        footer_xml = b"".join(archive.read(name) for name in archive.namelist() if re.fullmatch(r"word/footer\d+\.xml", name))
        if b"PAGE" not in footer_xml:
            failures.append("NHD template PAGE field is missing from the footer")

        for part_name, root in iter_parts(archive):
            for paragraph in root.findall(".//w:p", NS):
                text = text_of(paragraph)
                if not text:
                    continue
                style_id = paragraph_style_id(paragraph)
                style_name, inherited = resolve_style(style_id, styles)
                if (style_id and BUILTIN_HEADING.match(style_id)) or BUILTIN_HEADING.match(style_name):
                    message = f"{part_name}: Word built-in heading style {style_name or style_id!r} in {text[:80]!r}"
                    failures.append(message)
                    details["builtin_style"].append(message)
                colors: set[str] = set()
                for _, values in run_properties(paragraph, inherited):
                    font = values.get("font")
                    if font and font != "MiSans VF":
                        message = f"{part_name}: non-MiSans font {font!r} in {text[:80]!r}"
                        failures.append(message)
                        details["font"].append(message)
                    color = values.get("color")
                    if color:
                        colors.add(color)
                        if style_name in HEADING_STYLES and color not in {NHD_RED, GRAY_100}:
                            message = f"{part_name}: invalid heading color #{color} in {text[:80]!r}"
                            failures.append(message)
                            details["heading_color"].append(message)
                if NHD_RED in colors and SEMANTIC_WARNING.search(text):
                    warnings.append(f"{part_name}: brand red appears with warning/risk language in {text[:80]!r}")

            for table in root.findall(".//w:tbl", NS):
                rows = table.findall("w:tr", NS)
                if len(rows) < 2:
                    continue
                first_row = rows[0].findall("w:tc", NS)
                remaining_rows = rows[1:]
                header_blank = first_row and all(not text_of(cell) for cell in first_row)
                data_exists = any(text_of(cell) for row in remaining_rows for cell in row.findall("w:tc", NS))
                if header_blank and data_exists:
                    message = f"{part_name}: data table has an empty first-row header"
                    failures.append(message)
                    details["empty_table_header"].append(message)

    status = "FAIL" if failures else "PASS"
    return {"status": status, "failures": failures, "warnings": warnings, "details": details}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate NHD DOCX brand hard gates")
    parser.add_argument("input_docx", type=Path)
    args = parser.parse_args()
    if not args.input_docx.is_file():
        parser.error(f"DOCX file not found: {args.input_docx}")
    report = validate(args.input_docx)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
