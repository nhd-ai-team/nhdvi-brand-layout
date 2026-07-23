#!/usr/bin/env python3
"""Build the distributable NHD Word report template from approved skill assets."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from lxml import etree


ROOT = Path(__file__).resolve().parents[1]
LOGO_SVG = ROOT / "assets/assets/logo/logo_x.svg"
FONT_NAME = "MiSans VF"
NHD_RED = "E1262B"
GRAY_100 = "0F0F0F"
GRAY_50 = "757575"
GRAY_20 = "E0E0E0"
GRAY_80 = "2E2E2E"
WHITE = "FFFFFF"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
TEMPLATE_CONTENT_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml"


def set_style_font(style, *, size: float, color: str, bold: bool = False) -> None:
    style.font.name = FONT_NAME
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)
    r_pr = style.element.get_or_add_rPr()
    r_fonts = r_pr.rFonts
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    for attribute in ("ascii", "hAnsi", "eastAsia", "cs"):
        r_fonts.set(qn(f"w:{attribute}"), FONT_NAME)


def add_paragraph_style(document: Document, name: str, *, size: float, color: str, bold: bool, line_spacing: float, before: float, after: float):
    style = document.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = document.styles["Normal"]
    set_style_font(style, size=size, color=color, bold=bold)
    style.paragraph_format.line_spacing = line_spacing
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    return style


def add_table_style(document: Document) -> None:
    styles = document.styles.element
    style = OxmlElement("w:style")
    style.set(qn("w:type"), "table")
    style.set(qn("w:styleId"), "NHDTable")
    style.set(qn("w:customStyle"), "1")
    name = OxmlElement("w:name")
    name.set(qn("w:val"), "NHD Table")
    style.append(name)
    based_on = OxmlElement("w:basedOn")
    based_on.set(qn("w:val"), "TableNormal")
    style.append(based_on)
    style.append(OxmlElement("w:qFormat"))

    tbl_pr = OxmlElement("w:tblPr")
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        border = OxmlElement(f"w:{edge}")
        border.set(qn("w:val"), "single")
        border.set(qn("w:sz"), "4")
        border.set(qn("w:color"), GRAY_20)
        borders.append(border)
    tbl_pr.append(borders)
    style.append(tbl_pr)

    cell_pr = OxmlElement("w:tcPr")
    margins = OxmlElement("w:tcMar")
    for side in ("top", "start", "bottom", "end"):
        margin = OxmlElement(f"w:{side}")
        margin.set(qn("w:w"), "120")
        margin.set(qn("w:type"), "dxa")
        margins.append(margin)
    cell_pr.append(margins)
    style.append(cell_pr)

    first_row = OxmlElement("w:tblStylePr")
    first_row.set(qn("w:type"), "firstRow")
    header_cell = OxmlElement("w:tcPr")
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), GRAY_80)
    header_cell.append(shading)
    first_row.append(header_cell)
    run_pr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    for attribute in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn(f"w:{attribute}"), FONT_NAME)
    run_pr.append(fonts)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), WHITE)
    run_pr.append(color)
    run_pr.append(OxmlElement("w:b"))
    first_row.append(run_pr)
    style.append(first_row)
    styles.append(style)


def add_page_number(paragraph) -> None:
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run()
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    run._r.addnext(field)


def convert_svg_to_png(svg: Path, output: Path) -> None:
    subprocess.run(["sips", "-s", "format", "png", str(svg), "--out", str(output)], check=True, capture_output=True)


def set_template_content_type(path: Path) -> None:
    with zipfile.ZipFile(path, "r") as source:
        entries = {item.filename: source.read(item.filename) for item in source.infolist()}
    content_types = etree.fromstring(entries["[Content_Types].xml"])
    for override in content_types.findall(f"{{{CT_NS}}}Override"):
        if override.get("PartName") == "/word/document.xml":
            override.set("ContentType", TEMPLATE_CONTENT_TYPE)
    entries["[Content_Types].xml"] = etree.tostring(content_types, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as target:
        for name, data in entries.items():
            target.writestr(name, data)


def build(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    document = Document()
    section = document.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)
    section.header_distance = Cm(0.8)
    section.footer_distance = Cm(0.8)

    normal = document.styles["Normal"]
    set_style_font(normal, size=11, color=GRAY_100)
    normal.paragraph_format.line_spacing = 1.7
    normal.paragraph_format.space_after = Pt(8)

    add_paragraph_style(document, "NHD Report Title", size=30, color=NHD_RED, bold=True, line_spacing=1.15, before=0, after=12)
    add_paragraph_style(document, "NHD Subtitle", size=15, color=GRAY_50, bold=False, line_spacing=1.4, before=0, after=20)
    add_paragraph_style(document, "NHD Heading 1", size=24, color=GRAY_100, bold=True, line_spacing=1.25, before=24, after=12)
    add_paragraph_style(document, "NHD Heading 2", size=18, color=GRAY_100, bold=True, line_spacing=1.3, before=20, after=8)
    add_paragraph_style(document, "NHD Heading 3", size=15, color=GRAY_100, bold=True, line_spacing=1.4, before=16, after=6)
    add_paragraph_style(document, "NHD Heading 4", size=13, color=GRAY_100, bold=True, line_spacing=1.4, before=14, after=4)
    add_paragraph_style(document, "NHD Heading 5", size=12, color=GRAY_100, bold=True, line_spacing=1.4, before=12, after=4)
    add_paragraph_style(document, "NHD Caption", size=9, color=GRAY_50, bold=False, line_spacing=1.5, before=6, after=10)
    add_paragraph_style(document, "NHD Footer", size=8, color=GRAY_50, bold=False, line_spacing=1.4, before=0, after=0)
    add_table_style(document)

    with tempfile.TemporaryDirectory(prefix="nhd-template-") as temporary:
        logo_png = Path(temporary) / "nhd-logo.png"
        convert_svg_to_png(LOGO_SVG, logo_png)
        header = section.header
        header.is_linked_to_previous = False
        header_paragraph = header.paragraphs[0]
        header_paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        header_paragraph.add_run().add_picture(str(logo_png), width=Cm(3.2))

    footer = section.footer
    footer.is_linked_to_previous = False
    footer_left = footer.paragraphs[0]
    footer_left.style = document.styles["NHD Footer"]
    footer_left.text = "江苏新宏大集团 | NEW HONGDA"
    footer_right = footer.add_paragraph(style="NHD Footer")
    add_page_number(footer_right)

    document.add_paragraph("[报告标题]", style="NHD Report Title")
    document.add_paragraph("[副标题 / 文档编号 / 日期]", style="NHD Subtitle")
    document.add_paragraph("", style="Normal")
    document.add_paragraph("[摘要或说明]", style="Normal")
    document.save(output)
    set_template_content_type(output)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "assets/templates/nhd-report.dotx")
    args = parser.parse_args()
    build(args.output)
    print(f"[OK] wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
