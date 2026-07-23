#!/usr/bin/env python3
"""Probe template inheritance and MiSans availability in the local DOCX path."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import Pt, RGBColor
from lxml import etree


NHD_RED = "E1262B"
STYLE_NAME = "NHD Probe Heading"
FONT_NAME = "MiSans VF"
TEMPLATE_CONTENT_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml"
DOCX_CONTENT_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"


def make_template(path: Path) -> None:
    document = Document()
    style = document.styles.add_style(STYLE_NAME, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = document.styles["Normal"]
    style.font.name = FONT_NAME
    style.font.size = Pt(24)
    style.font.bold = True
    style.font.color.rgb = RGBColor.from_string(NHD_RED)
    document.save(path)

    with zipfile.ZipFile(path, "r") as source:
        entries = {item.filename: source.read(item.filename) for item in source.infolist()}
    content_types = etree.fromstring(entries["[Content_Types].xml"])
    for override in content_types.findall(f"{{{CT_NS}}}Override"):
        if override.get("PartName") == "/word/document.xml":
            override.set("ContentType", TEMPLATE_CONTENT_TYPE)
    entries["[Content_Types].xml"] = etree.tostring(
        content_types, xml_declaration=True, encoding="UTF-8", standalone=True
    )
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as target:
        for name, data in entries.items():
            target.writestr(name, data)


def copy_as_working_docx(template: Path, document: Path) -> None:
    with zipfile.ZipFile(template, "r") as source:
        entries = {item.filename: source.read(item.filename) for item in source.infolist()}
    content_types = etree.fromstring(entries["[Content_Types].xml"])
    for override in content_types.findall(f"{{{CT_NS}}}Override"):
        if override.get("PartName") == "/word/document.xml":
            override.set("ContentType", DOCX_CONTENT_TYPE)
    entries["[Content_Types].xml"] = etree.tostring(
        content_types, xml_declaration=True, encoding="UTF-8", standalone=True
    )
    with zipfile.ZipFile(document, "w", zipfile.ZIP_DEFLATED) as target:
        for name, data in entries.items():
            target.writestr(name, data)


def make_report(template: Path, report: Path) -> None:
    working_docx = report.with_name("probe-working.docx")
    copy_as_working_docx(template, working_docx)
    document = Document(working_docx)
    heading = document.add_paragraph("Template inheritance probe", style=STYLE_NAME)
    heading.add_run(" - MiSans VF")
    body = document.add_paragraph("The generated report must preserve the template style.")
    body.style = document.styles["Normal"]
    document.save(report)


def read_main_content_type(path: Path) -> str | None:
    with zipfile.ZipFile(path) as archive:
        root = etree.fromstring(archive.read("[Content_Types].xml"))
    for override in root.findall(f"{{{CT_NS}}}Override"):
        if override.get("PartName") == "/word/document.xml":
            return override.get("ContentType")
    return None


def assert_style(path: Path) -> None:
    document = Document(path)
    style = document.styles[STYLE_NAME]
    color = style.font.color.rgb
    if style.font.name != FONT_NAME:
        raise RuntimeError(f"template font is {style.font.name!r}, expected {FONT_NAME!r}")
    if style.font.size != Pt(24):
        raise RuntimeError(f"template size is {style.font.size!s}, expected 24 pt")
    if style.font.bold is not True:
        raise RuntimeError("template heading is not bold")
    if color is None or str(color).upper() != NHD_RED:
        raise RuntimeError(f"template color is {color!s}, expected {NHD_RED}")
    if not any(paragraph.style.name == STYLE_NAME for paragraph in document.paragraphs):
        raise RuntimeError("generated report did not retain the template heading style")


def make_fontconfig(output_dir: Path, font_dir: Path | None) -> dict[str, str]:
    if font_dir is None:
        return {}
    if not font_dir.is_dir():
        raise RuntimeError(f"font directory does not exist: {font_dir}")
    config_dir = output_dir / "fontconfig"
    cache_dir = config_dir / "cache"
    config_dir.mkdir(exist_ok=True)
    cache_dir.mkdir(exist_ok=True)
    config = config_dir / "fonts.conf"
    config.write_text(
        "<?xml version=\"1.0\"?>\n"
        "<!DOCTYPE fontconfig SYSTEM \"fonts.dtd\">\n"
        "<fontconfig>\n"
        f"  <dir>{font_dir}</dir>\n"
        f"  <cachedir>{cache_dir}</cachedir>\n"
        "</fontconfig>\n",
        encoding="utf-8",
    )
    return {"FONTCONFIG_FILE": str(config), "FONTCONFIG_PATH": str(config_dir)}


def render_and_check_font(report: Path, output_dir: Path, soffice: str, font_env: dict[str, str]) -> str:
    output_dir.mkdir(parents=True, exist_ok=True)
    profile = output_dir / "lo-profile"
    profile.mkdir(exist_ok=True)
    environment = os.environ | font_env
    subprocess.run(
        [
            soffice,
            "--headless",
            f"-env:UserInstallation=file://{profile}",
            "--convert-to",
            "pdf",
            "--outdir",
            str(output_dir),
            str(report),
        ],
        check=True,
        capture_output=True,
        text=True,
        env=environment,
    )
    pdf = output_dir / f"{report.stem}.pdf"
    if not pdf.exists():
        raise RuntimeError("LibreOffice did not create a PDF")
    pdffonts = shutil.which("pdffonts")
    if not pdffonts:
        return "unknown (pdffonts unavailable)"
    result = subprocess.run([pdffonts, str(pdf)], check=True, capture_output=True, text=True)
    return "available" if "MiSans" in result.stdout else "substituted or unavailable"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, help="Keep probe artifacts in this directory.")
    parser.add_argument("--soffice", default=shutil.which("soffice"), help="LibreOffice executable.")
    parser.add_argument("--font-dir", type=Path, help="Directory containing MiSans VF for LibreOffice.")
    args = parser.parse_args()

    temporary = args.output_dir is None
    output_dir = args.output_dir or Path(tempfile.mkdtemp(prefix="nhd-docx-probe-"))
    output_dir.mkdir(parents=True, exist_ok=True)
    template = output_dir / "probe.dotx"
    report = output_dir / "probe-report.docx"

    try:
        make_template(template)
        if read_main_content_type(template) != TEMPLATE_CONTENT_TYPE:
            raise RuntimeError("probe template is not a DOTX package")
        make_report(template, report)
        if read_main_content_type(report) != DOCX_CONTENT_TYPE:
            raise RuntimeError("report saved from template is not a DOCX package")
        assert_style(report)
        font_result = "not rendered (soffice unavailable)"
        font_env = make_fontconfig(output_dir, args.font_dir)
        if args.soffice:
            font_result = render_and_check_font(report, output_dir, args.soffice, font_env)
        print(f"PASS: template inheritance verified; MiSans render status: {font_result}")
        return 0
    finally:
        if temporary:
            shutil.rmtree(output_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
