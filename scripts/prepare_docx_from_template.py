#!/usr/bin/env python3
"""Copy an NHD DOTX package into a writable DOCX base for python-docx."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

from lxml import etree


CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
DOCX_CONTENT_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"


def prepare(template: Path, output: Path) -> None:
    with zipfile.ZipFile(template, "r") as source:
        entries = {item.filename: source.read(item.filename) for item in source.infolist()}
    root = etree.fromstring(entries["[Content_Types].xml"])
    for override in root.findall(f"{{{CT_NS}}}Override"):
        if override.get("PartName") == "/word/document.xml":
            override.set("ContentType", DOCX_CONTENT_TYPE)
    entries["[Content_Types].xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as target:
        for name, data in entries.items():
            target.writestr(name, data)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    prepare(args.template, args.output)
    print(f"[OK] prepared {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
