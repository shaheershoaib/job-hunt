"""Render a fact-linked resume as DOCX and, when available, PDF."""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


SECTIONS = {name.casefold(): name for name in (
    "Experience", "Education", "Skills", "Projects", "Certifications",
)}


def filename_part(value):
    return re.sub(r"[^\w-]+", "_", value).strip("_-")


def build_document(resume, fact_ids):
    try:
        from docx import Document
        from docx.oxml.ns import qn
        from docx.shared import Inches, Pt
    except ImportError as error:
        raise ValueError("install python-docx in the Python environment used for rendering") from error

    document = Document()
    normal = document.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.line_spacing = 1.05
    document.styles["List Bullet"].font.name = "Arial"
    document.styles["List Bullet"].paragraph_format.space_after = Pt(2)
    bullet_levels = document.part.numbering_part.element.xpath(".//w:lvl[w:numFmt[@w:val='bullet']]")
    for level in bullet_levels:
        level.find(qn("w:lvlText")).set(qn("w:val"), "•")
        font = level.find("w:rPr/w:rFonts", namespaces=level.nsmap)
        font.set(qn("w:ascii"), "Arial")
        font.set(qn("w:hAnsi"), "Arial")
    page = document.sections[0]
    page.top_margin = page.bottom_margin = Inches(0.65)
    page.left_margin = page.right_margin = Inches(0.7)

    name = f"{resume['first_name'].strip()} {resume['last_name'].strip()}"
    title = document.add_paragraph().add_run(name)
    title.bold = True
    title.font.size = Pt(19)
    if resume.get("contact"):
        document.add_paragraph(" | ".join(resume["contact"]))

    for section in resume["sections"]:
        name = section["name"].strip()
        label = SECTIONS.get(name.casefold())
        if label is None:
            raise ValueError(f"section {name!r} is not allowed")
        heading = document.add_paragraph()
        heading.paragraph_format.space_before = Pt(7)
        heading.paragraph_format.keep_with_next = True
        heading.add_run(label).bold = True
        for entry_index, entry in enumerate(section["entries"], 1):
            if entry.get("heading"):
                heading = document.add_paragraph()
                heading.paragraph_format.keep_with_next = bool(entry.get("detail") or entry["bullets"])
                heading.add_run(entry["heading"]).bold = True
            if entry.get("detail"):
                detail = document.add_paragraph(entry["detail"])
                detail.paragraph_format.keep_with_next = bool(entry["bullets"])
            for bullet_index, bullet in enumerate(entry["bullets"], 1):
                where = f"{label}, entry {entry_index}, bullet {bullet_index}"
                fact = bullet.get("fact") if isinstance(bullet, dict) else None
                if not isinstance(fact, str) or not fact.strip():
                    raise ValueError(f"{where}: missing fact ID")
                if fact not in fact_ids:
                    raise ValueError(f"{where}: unknown fact ID {fact!r}")
                if not isinstance(bullet.get("text"), str) or not bullet["text"].strip():
                    raise ValueError(f"{where}: missing bullet text")
                document.add_paragraph(bullet["text"], style="List Bullet")
    document.core_properties.author = ""
    return document


def convert_pdf(soffice, docx, staging):
    pdf = docx.with_suffix(".pdf")
    try:
        subprocess.run(
            [soffice, f"-env:UserInstallation={(staging / 'lo-profile').as_uri()}",
             "--headless", "--convert-to", "pdf", "--outdir", str(staging), str(docx)],
            check=True, capture_output=True, timeout=60,
        )
        if pdf.is_file() and pdf.stat().st_size > 0:
            return pdf
    except (OSError, subprocess.SubprocessError):
        pass
    print("render_resume: LibreOffice PDF conversion failed. Use the DOCX.", file=sys.stderr)
    return None


def render(resume, facts, output):
    first = filename_part(resume["first_name"])
    last = filename_part(resume["last_name"])
    company = filename_part(resume.get("company", ""))
    if not first or not last or (resume.get("company") and not company):
        raise ValueError("first and last name, and company when supplied, must form a filename")
    stem = f"{first}_{last}_Resume" + (f"_{company}" if company else "")
    document = build_document(resume, {fact["id"] for fact in facts})

    output = output.expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    soffice = shutil.which("soffice")
    mac_soffice = Path("/Applications/LibreOffice.app/Contents/MacOS/soffice")
    if soffice is None and mac_soffice.is_file():
        soffice = str(mac_soffice)
    with tempfile.TemporaryDirectory(dir=output) as directory:
        staging = Path(directory)
        docx = staging / f"{stem}.docx"
        document.save(docx)
        pdf = convert_pdf(soffice, docx, staging) if soffice else None
        for file in (docx, pdf):
            if file is not None:
                target = output / file.name
                file.replace(target)
                print(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("resume", type=Path)
    parser.add_argument("facts", type=Path)
    parser.add_argument("out_dir", type=Path)
    args = parser.parse_args()
    try:
        resume = json.loads(args.resume.expanduser().read_text(encoding="utf-8"))
        facts = json.loads(args.facts.expanduser().read_text(encoding="utf-8"))
        render(resume, facts, args.out_dir)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"render_resume: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
