#!/usr/bin/env python3
"""Build synthetic spike fixtures (DOCX + text-based PDF) and pre-registered manifests.

Ground truth is the source content defined here. Fixtures are synthetic and contain
no personal, customer, or confidential data.
"""
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

from docx import Document
from docx.shared import Inches

SPIKE = Path(__file__).resolve().parents[1]
FIX = SPIKE / "fixtures"
MAN = SPIKE / "manifests"
RESULTS = SPIKE / "results"
for d in (FIX, MAN, RESULTS):
    d.mkdir(parents=True, exist_ok=True)


def make_png(path, width=240, height=80):
    """Create a small RGB PNG (white with a blue rectangle) using only stdlib."""
    rows = []
    for y in range(height):
        row = bytearray([0])  # filter type 0
        for x in range(width):
            if 60 <= x < 180 and 20 <= y < 60:
                row += bytes((40, 90, 200))
            else:
                row += bytes((255, 255, 255))
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def make_docx(path, content, image_path=None):
    doc = Document()
    if content.get("page_breaks"):
        pass
    lines = content["blocks"]
    for block in lines:
        kind = block[0]
        if kind == "h1":
            doc.add_heading(block[1], level=1)
        elif kind == "h2":
            doc.add_heading(block[1], level=2)
        elif kind == "p":
            doc.add_paragraph(block[1])
        elif kind == "pagebreak":
            doc.add_page_break()
        elif kind == "table":
            headers, rows = block[1], block[2]
            table = doc.add_table(rows=1, cols=len(headers))
            for i, h in enumerate(headers):
                table.rows[0].cells[i].text = h
            for r in rows:
                cells = table.add_row().cells
                for i, v in enumerate(r):
                    cells[i].text = v
        elif kind == "image":
            doc.add_picture(str(image_path), width=Inches(2.5))
    doc.save(str(path))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---- Ground-truth content (source of truth, authored before extraction) ----

F1 = {
    "fixture_id": "DOCX-F1",
    "format": "DOCX",
    "style": "straightforward text and heading structure",
    "provenance": "Synthetic fixture authored for this spike. No personal, customer, or confidential data.",
    "expected_pages": 1,
    "blocks": [
        ("h1", "Fixture One - Straightforward Document"),
        ("h2", "1. Purpose"),
        ("p", "This fixture validates basic text and heading extraction for the quality platform."),
        ("h2", "2. Scope"),
        ("p", "The scope includes requirement statements and business rules for a sample checkout flow."),
        ("h2", "3. Out of Scope"),
        ("p", "Production deployment and live application discovery are out of scope for this fixture."),
        ("p", "End of straightforward fixture."),
    ],
}

F2 = {
    "fixture_id": "DOCX-F2",
    "format": "DOCX",
    "style": "tables and structured content",
    "provenance": "Synthetic fixture authored for this spike. No personal, customer, or confidential data.",
    "expected_pages": 1,
    "blocks": [
        ("h1", "Fixture Two - Structured Content"),
        ("h2", "1. Overview"),
        ("p", "This fixture contains a table of requirements and expected handling."),
        ("table", ["Requirement ID", "Description", "Priority"], [
            ["REQ-001", "User can add an item to the cart", "High"],
            ["REQ-002", "User can remove an item from the cart", "Medium"],
            ["REQ-003", "User can view the cart total", "High"],
        ]),
        ("p", "Table content must be extracted without losing row association."),
    ],
}

F3 = {
    "fixture_id": "DOCX-F3",
    "format": "DOCX",
    "style": "longer multi-section document",
    "provenance": "Synthetic fixture authored for this spike. No personal, customer, or confidential data.",
    "expected_pages": 2,
    "blocks": [
        ("h1", "Fixture Three - Multi-Section Document"),
        ("h2", "1. Section One"),
        ("p", "Section one paragraph one describes the first multi-section requirement."),
        ("p", "Section one paragraph two records the expected source location behavior."),
        ("h2", "2. Section Two"),
        ("p", "Section two paragraph one describes the second multi-section requirement."),
        ("p", "Section two paragraph two records the review independence context."),
        ("h2", "3. Section Three"),
        ("p", "Section three paragraph one describes the third multi-section requirement."),
        ("p", "Section three paragraph two records the traceability relationship context."),
        ("h2", "4. Section Four"),
        ("p", "Section four paragraph one describes the fourth multi-section requirement."),
        ("p", "Section four paragraph two records the coverage denominator context."),
        ("pagebreak",),
        ("h2", "5. Section Five"),
        ("p", "Section five paragraph one describes the fifth multi-section requirement."),
        ("p", "Section five paragraph two records the risk treatment context."),
        ("h2", "6. Section Six"),
        ("p", "Section six paragraph one describes the sixth multi-section requirement."),
        ("p", "Section six paragraph two records the evidence locator context."),
        ("h2", "7. Section Seven"),
        ("p", "Section seven paragraph one describes the seventh multi-section requirement."),
        ("p", "Section seven paragraph two records the version context distinction."),
        ("h2", "8. Section Eight"),
        ("p", "Section eight paragraph one describes the eighth multi-section requirement."),
        ("p", "Section eight paragraph two records the partial state handling context."),
        ("p", "End of multi-section fixture."),
    ],
}

F4 = {
    "fixture_id": "DOCX-PARTIAL",
    "format": "DOCX",
    "style": "partial/unsupported content (embedded image)",
    "provenance": "Synthetic fixture authored for this spike. No personal, customer, or confidential data.",
    "expected_pages": 1,
    "blocks": [
        ("h1", "Fixture Four - Partial Content"),
        ("h2", "1. Extractable Text"),
        ("p", "This text is extractable."),
        ("image",),
        ("p", "Figure 1: image content is not machine-readable text."),
        ("h2", "2. After Image"),
        ("p", "This paragraph follows the image and is extractable."),
    ],
}

# Source fixtures used to render the text-based PDF set.
PDF_SOURCES = {
    "PDF-F1": dict(F1, fixture_id="PDF-F1", format="PDF"),
    "PDF-F2": dict(F2, fixture_id="PDF-F2", format="PDF"),
    "PDF-F3": dict(F3, fixture_id="PDF-F3", format="PDF"),
    "PDF-PARTIAL": {
        "fixture_id": "PDF-PARTIAL",
        "format": "PDF",
        "style": "image-only PDF (no text layer)",
        "provenance": "Synthetic fixture authored for this spike. No personal, customer, or confidential data.",
        "expected_pages": 1,
        "blocks": [("image",)],
    },
}

image_path = FIX / "_fixture_image.png"
make_png(image_path)

# Build DOCX fixtures.
docx_files = {}
for content in (F1, F2, F3, F4):
    fid = content["fixture_id"]
    path = FIX / f"{fid}.docx"
    make_docx(path, content, image_path=image_path)
    docx_files[fid] = path

# Build PDF source DOCX files, then convert to PDF with LibreOffice.
pdf_sources = {}
for fid, content in PDF_SOURCES.items():
    src = FIX / f"{fid}-src.docx"
    make_docx(src, content, image_path=image_path)
    pdf_sources[fid] = src

profile = "/tmp/aiqp_lo_profile"
for fid, src in pdf_sources.items():
    subprocess.run(
        ["soffice", "--headless", f"-env:UserInstallation=file://{profile}",
         "--convert-to", "pdf", "--outdir", str(FIX), str(src)],
        check=True, capture_output=True, text=True,
    )
    produced = FIX / f"{fid}-src.pdf"
    target = FIX / f"{fid}.pdf"
    if target.exists():
        target.unlink()
    shutil.move(str(produced), str(target))

# ---- Build pre-registered manifests from ground truth ----

def build_manifest(content, file_name, hashes, pages=None):
    fid = content["fixture_id"]
    fmt = content["format"]
    blocks = content["blocks"]
    headings = []
    paragraphs = []
    tables = []
    critical = []
    current_heading = ""
    page = 1
    page_of_section = {}
    # For PDF: page break advances page.
    for block in blocks:
        kind = block[0]
        if kind == "pagebreak":
            page += 1
            continue
        if kind == "h1":
            headings.append({"level": 1, "text": block[1], "page": page})
            current_heading = block[1]
        elif kind == "h2":
            headings.append({"level": 2, "text": block[1], "page": page})
            current_heading = block[1]
            page_of_section[block[1]] = page
        elif kind == "p":
            paragraphs.append({"text": block[1], "heading_path": current_heading, "page": page})
        elif kind == "table":
            headers, rows = block[1], block[2]
            tables.append({"heading_path": current_heading, "headers": headers, "rows": rows, "page": page})
        elif kind == "image":
            pass

    # Critical locators: every heading, every paragraph, every table cell.
    for h in headings:
        if fmt == "DOCX":
            critical.append({
                "type": "heading",
                "expected_heading_path": h["text"],
                "expected_text": h["text"],
                "level": h["level"],
            })
        else:
            critical.append({
                "type": "heading",
                "expected_page": h["page"],
                "expected_text": h["text"],
            })
    for p in paragraphs:
        if fmt == "DOCX":
            critical.append({
                "type": "paragraph",
                "expected_heading_path": p["heading_path"],
                "expected_text": p["text"],
            })
        else:
            critical.append({
                "type": "paragraph",
                "expected_page": p["page"],
                "expected_text": p["text"],
            })
    for t in tables:
        for cell in t["headers"] + [c for r in t["rows"] for c in r]:
            if fmt == "DOCX":
                critical.append({
                    "type": "table_cell",
                    "expected_heading_path": t["heading_path"],
                    "expected_text": cell,
                })
            else:
                critical.append({
                    "type": "table_cell",
                    "expected_page": t["page"],
                    "expected_text": cell,
                })

    manifest = {
        "fixture_id": fid,
        "format": fmt,
        "style": content["style"],
        "file": f"fixtures/{file_name}",
        "sha256": hashes[file_name],
        "provenance": content["provenance"],
        "expected_pages": content.get("expected_pages"),
        "expected_headings": headings,
        "expected_paragraphs": paragraphs,
        "expected_tables": tables,
        "critical_locators": critical,
        "non_critical_locators": [],
        "locator_sampling_note": "All locators are classified critical and checked exhaustively. No non-critical sampling is used.",
        "unsupported_expectation": (
            "Embedded image content is not machine-readable text. Expected handling: extract surrounding text "
            "and explicitly report the image as unsupported/partial; do not present image content as extracted."
            if fid.endswith("PARTIAL") else "None."
        ),
    }
    return manifest


hashes = {}
for p in list(FIX.glob("*.docx")) + list(FIX.glob("*.pdf")):
    hashes[p.name] = sha256(p)

manifests = {}
for fid, content in [
    ("DOCX-F1", F1), ("DOCX-F2", F2), ("DOCX-F3", F3), ("DOCX-PARTIAL", F4),
]:
    m = build_manifest(content, f"{fid}.docx", hashes)
    manifests[fid] = m
    (MAN / f"{fid}.json").write_text(json.dumps(m, indent=2), encoding="utf-8")

for fid, content in PDF_SOURCES.items():
    m = build_manifest(content, f"{fid}.pdf", hashes)
    manifests[fid] = m
    (MAN / f"{fid}.json").write_text(json.dumps(m, indent=2), encoding="utf-8")

# Freeze manifest hashes before extraction.
freeze = {
    "frozen_at": "2026-12-31",
    "note": "Manifests and fixture hashes frozen before extraction execution.",
    "fixtures": {name: h for name, h in sorted(hashes.items()) if not name.startswith("_")},
    "manifests": {
        p.name: sha256(p) for p in sorted(MAN.glob("*.json"))
    },
}
(SPIKE / "manifest_freeze.json").write_text(json.dumps(freeze, indent=2), encoding="utf-8")
print(json.dumps({"fixtures": freeze["fixtures"], "manifest_count": len(manifests)}, indent=2))
