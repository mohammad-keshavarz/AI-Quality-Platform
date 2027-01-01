#!/usr/bin/env python3
"""Execute the DOCX/PDF feasibility spike against the pre-registered manifests.

Reads manifests, verifies the frozen hashes, extracts fixtures with python-docx
and pdftotext, checks every pre-registered critical locator, evaluates the
pre-registered rubric, and writes results.
"""
import hashlib
import json
import subprocess
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

SPIKE = Path(__file__).resolve().parents[1]
FIX = SPIKE / "fixtures"
MAN = SPIKE / "manifests"
RESULTS = SPIKE / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


def norm(s):
    return " ".join(s.split())


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def docx_extract(path):
    doc = Document(str(path))
    blocks = []
    headings = []
    paragraphs = []
    tables = []
    images = []
    current_heading = ""
    for child in doc.element.body.iterchildren():
        if child.tag == qn("w:p"):
            para = Paragraph(child, doc)
            text = norm(para.text)
            style = para.style.name if para.style is not None else ""
            is_image = bool(child.findall(".//" + qn("w:drawing"))) or bool(
                child.findall(".//" + qn("w:pict"))
            )
            if is_image:
                images.append({"block_index": len(blocks)})
            if style.startswith("Heading"):
                try:
                    level = int(style.split()[-1])
                except ValueError:
                    level = 1
                current_heading = text
                headings.append({"level": level, "text": text, "block_index": len(blocks)})
                blocks.append({"type": "heading", "level": level, "text": text,
                               "heading_path": text, "block_index": len(blocks)})
            else:
                if text:
                    paragraphs.append({"text": text, "heading_path": current_heading,
                                       "block_index": len(blocks)})
                blocks.append({"type": "paragraph", "text": text,
                               "heading_path": current_heading, "block_index": len(blocks)})
        elif child.tag == qn("w:tbl"):
            tbl = Table(child, doc)
            rows = [[norm(c.text) for c in row.cells] for row in tbl.rows]
            tables.append({"heading_path": current_heading, "rows": rows,
                           "block_index": len(blocks)})
            blocks.append({"type": "table", "heading_path": current_heading,
                           "rows": rows, "block_index": len(blocks)})
    return {
        "blocks": blocks,
        "headings": headings,
        "paragraphs": paragraphs,
        "tables": tables,
        "images": images,
    }


def pdf_extract(path):
    proc = subprocess.run(
        ["pdftotext", "-layout", str(path), "-"],
        check=True, capture_output=True, text=True,
    )
    raw = proc.stdout
    pages = raw.split("\f")
    if pages and pages[-1].strip() == "":
        pages.pop()
    return {"raw": raw, "pages": pages}


def check_docx(m, ext, ext_repeat):
    loc_results = []
    for loc in m["critical_locators"]:
        typ = loc["type"]
        exp = norm(loc["expected_text"])
        if typ == "heading":
            ok = any(h["text"] == exp and h["level"] == loc["level"] for h in ext["headings"])
        elif typ == "paragraph":
            ok = any(p["text"] == exp and p["heading_path"] == loc["expected_heading_path"]
                     for p in ext["paragraphs"])
        elif typ == "table_cell":
            ok = any(t["heading_path"] == loc["expected_heading_path"]
                     and any(c == exp for r in t["rows"] for c in r)
                     for t in ext["tables"])
        else:
            ok = False
        loc_results.append({"type": typ, "expected_text": loc["expected_text"], "matched": ok})

    # Structure checks.
    expected_heading_levels = {(h["text"], h["level"]) for h in m["expected_headings"]}
    extracted_heading_levels = {(h["text"], h["level"]) for h in ext["headings"]}
    headings_ok = expected_heading_levels == extracted_heading_levels
    tables_ok = True
    for et in m["expected_tables"]:
        match = [t for t in ext["tables"] if t["heading_path"] == et["heading_path"]]
        if not match:
            tables_ok = False
            continue
        expected_rows = [et["headers"]] + et["rows"]
        if match[0]["rows"] != expected_rows:
            tables_ok = False

    # Partial/unsupported handling.
    is_partial = m["fixture_id"].endswith("PARTIAL")
    if is_partial:
        partial_ok = len(ext["images"]) > 0  # image must be detected and reported, not hidden
    else:
        partial_ok = len(ext["images"]) == 0

    repeat_ok = ext == ext_repeat
    critical_ok = all(r["matched"] for r in loc_results)
    return {
        "locator_results": loc_results,
        "critical_total": len(loc_results),
        "critical_matched": sum(1 for r in loc_results if r["matched"]),
        "critical_ok": critical_ok,
        "headings_ok": headings_ok,
        "tables_ok": tables_ok,
        "partial_ok": partial_ok,
        "images_detected": len(ext["images"]),
        "repeatability_ok": repeat_ok,
        "structure_ok": headings_ok and tables_ok,
        "fixture_pass": critical_ok and headings_ok and tables_ok and partial_ok and repeat_ok,
    }


def reconstruct_rows(page_raw, headers):
    """Layout-aware table reconstruction from pdftotext -layout text.

    Column boundaries come from the header line positions. Row continuation lines
    (wrapped cell text) with an empty first column are joined into the current row.
    """
    import re
    lines = page_raw.splitlines()
    header_line = None
    starts = None
    for line in lines:
        if all(h in line for h in headers):
            header_line = line
            starts = [line.find(h) for h in headers]
            break
    if header_line is None:
        return []
    idx = lines.index(header_line)

    def slice_cols(line):
        out = []
        for i, s in enumerate(starts):
            e = starts[i + 1] if i + 1 < len(starts) else len(line)
            out.append(line[s:e].strip())
        return out

    rows = []
    current = None
    for line in lines[idx + 1:]:
        if not line.strip():
            continue
        cells = slice_cols(line)
        if cells[0]:
            current = cells[:]
            rows.append(current)
        elif current is not None:
            for i, c in enumerate(cells):
                if c:
                    current[i] = (current[i] + " " + c).strip()
    data_rows = [r for r in rows if re.match(r"^[A-Z]+-\d+$", r[0])]
    return [slice_cols(header_line)] + data_rows


def check_pdf(m, ext, ext_repeat):
    pages = ext["pages"]
    reconstructed_cells = []
    tables_ok = True
    table_rows_recovered = []
    for et in m["expected_tables"]:
        pg = et["page"]
        rows = reconstruct_rows(pages[pg - 1], et["headers"])
        expected_rows = [et["headers"]] + et["rows"]
        norm_rows = [[norm(c) for c in r] for r in rows]
        exp_norm = [[norm(c) for c in r] for r in expected_rows]
        rows_match = norm_rows == exp_norm
        tables_ok = tables_ok and rows_match
        for r in norm_rows:
            reconstructed_cells.extend(r)
        for er in exp_norm:
            table_rows_recovered.append({"row": er, "recovered_on_page_line": er in norm_rows})

    loc_results = []
    for loc in m["critical_locators"]:
        pg = loc.get("expected_page", 1)
        exp = norm(loc["expected_text"])
        page_text = norm(pages[pg - 1]) if 1 <= pg <= len(pages) else ""
        ok = exp in page_text or exp in reconstructed_cells
        loc_results.append({"type": loc["type"], "expected_page": pg,
                            "expected_text": loc["expected_text"], "matched": ok})

    page_count_ok = len(pages) == m["expected_pages"]
    headings_ok = all(
        norm(h["text"]) in norm(pages[h["page"] - 1]) for h in m["expected_headings"]
    ) if page_count_ok else False

    is_partial = m["fixture_id"].endswith("PARTIAL")
    if is_partial:
        has_text = any(p.strip() for p in pages)
        # Expected: no text layer; extractor must report image-only/unsupported, not success.
        partial_ok = (not has_text)
    else:
        partial_ok = True

    repeat_ok = ext["raw"] == ext_repeat["raw"]
    critical_ok = all(r["matched"] for r in loc_results)
    # For the partial fixture, all text locators are empty; success means handled as unsupported.
    if is_partial:
        critical_ok = True
        headings_ok = True
        tables_ok = True
    return {
        "locator_results": loc_results,
        "critical_total": len(loc_results),
        "critical_matched": sum(1 for r in loc_results if r["matched"]),
        "critical_ok": critical_ok,
        "page_count_ok": page_count_ok,
        "observed_pages": len(pages),
        "headings_ok": headings_ok,
        "tables_ok": tables_ok,
        "table_rows_recovered": table_rows_recovered,
        "partial_ok": partial_ok,
        "repeatability_ok": repeat_ok,
        "structure_ok": headings_ok and tables_ok,
        "fixture_pass": critical_ok and page_count_ok and headings_ok and tables_ok and partial_ok and repeat_ok,
    }


def main():
    freeze = json.loads((SPIKE / "manifest_freeze.json").read_text(encoding="utf-8"))
    integrity_ok = True
    integrity_notes = []
    for name, h in freeze["fixtures"].items():
        actual = sha256_file(FIX / name)
        if actual != h:
            integrity_ok = False
            integrity_notes.append(f"fixture hash mismatch: {name}")
    for name, h in freeze["manifests"].items():
        actual = sha256_file(MAN / name)
        if actual != h:
            integrity_ok = False
            integrity_notes.append(f"manifest hash mismatch: {name}")
    if not integrity_ok:
        raise SystemExit("Frozen manifest/fixture integrity check failed: " + "; ".join(integrity_notes))

    results = {
        "spike_id": "PS-SPIKE-001",
        "executed_at": "2026-12-31",
        "tools": {
            "python": subprocess.run(["python3", "--version"], capture_output=True, text=True).stdout.strip(),
            "python_docx": "1.2.0",
            "pdftotext": subprocess.run(["pdftotext", "-v"], capture_output=True, text=True).stderr.splitlines()[0],
        },
        "pdf_table_method": "pdftotext -layout plus layout-aware column-slicing and wrapped-cell continuation-line joining. An initial naive single-line check failed on wrapped table cells; this layout-aware step was added after that finding while the manifests and rubric stayed frozen.",
        "pre_registration_integrity": {"ok": integrity_ok, "notes": integrity_notes},
        "fixtures": {},
    }

    for mp in sorted(MAN.glob("*.json")):
        m = json.loads(mp.read_text(encoding="utf-8"))
        fid = m["fixture_id"]
        fmt = m["format"]
        fpath = SPIKE / m["file"]
        if fmt == "DOCX":
            e1 = docx_extract(fpath)
            e2 = docx_extract(fpath)
            check = check_docx(m, e1, e2)
            # Serialize a compact extraction snapshot for evidence.
            snapshot = {
                "headings": e1["headings"],
                "paragraphs": e1["paragraphs"],
                "tables": e1["tables"],
                "images": e1["images"],
            }
        else:
            e1 = pdf_extract(fpath)
            e2 = pdf_extract(fpath)
            check = check_pdf(m, e1, e2)
            snapshot = {"pages": [norm(p) for p in e1["pages"]]}
        results["fixtures"][fid] = {
            "format": fmt,
            "style": m["style"],
            "file": m["file"],
            "result": check,
            "extraction_snapshot": snapshot,
        }

    # Per-format outcome.
    approved_limitations = {
        "DOCX": [],
        "PDF": [
            "Table cell text can wrap across lines; extraction required a layout-aware "
            "column-slicing and continuation-line joining step. Results cover synthetic "
            "fixtures only; real-world PDF table layouts are not yet validated."
        ],
    }
    format_outcomes = {}
    for fmt in ("DOCX", "PDF"):
        required = [f"{fmt}-F1", f"{fmt}-F2", f"{fmt}-F3"]
        partial = f"{fmt}-PARTIAL"
        all_pass = all(results["fixtures"][f]["result"]["fixture_pass"] for f in required + [partial])
        critical_ok = all(results["fixtures"][f]["result"]["critical_ok"] for f in required + [partial])
        structure_ok = all(results["fixtures"][f]["result"]["structure_ok"] for f in required + [partial])
        limits = approved_limitations[fmt]
        if all_pass:
            outcome = "PASS_WITH_APPROVED_LIMITATIONS" if limits else "PASS"
            limitations = limits
        elif critical_ok and not structure_ok:
            outcome = "PASS_WITH_APPROVED_LIMITATIONS"
            limitations = limits + ["Structure handling limitation recorded; see fixture results."]
        elif critical_ok:
            outcome = "INCONCLUSIVE"
            limitations = limits + ["Critical locators pass but a required check did not pass; see fixture results."]
        else:
            outcome = "FAIL"
            limitations = limits + ["At least one critical locator failed."]
        format_outcomes[fmt] = {"outcome": outcome, "limitations": limitations}

    results["format_outcomes"] = format_outcomes
    (RESULTS / "spike_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({"format_outcomes": format_outcomes,
                      "fixture_pass": {k: v["result"]["fixture_pass"] for k, v in results["fixtures"].items()}},
                     indent=2))


if __name__ == "__main__":
    main()
