"""Build the downloadable versions of the glossary from resources/iso_terms.xlsx.

Writes to docs/_static/downloads/:
  advISO_Glossary_of_Terms.pdf   formatted A4 PDF
  advISO_Glossary_of_Terms.xlsx  the published columns, one row per term
  advISO_Glossary_of_Terms.csv   the same, as CSV

Run from the repository root after editing the spreadsheet, alongside
bin/create_glossary.py. Needs pandas, openpyxl and reportlab.
"""
import html
import os
import re
from datetime import date

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

INPUT = "resources/iso_terms.xlsx"
OUT_DIR = "docs/_static/downloads"
NAME = "advISO_Glossary_of_Terms"
SITE = "https://adviso-glossary.readthedocs.io/"
LOGO = "docs/_static/images/logo.png"
SAME_MEANING = {"as above", "same as above", "as above."}

TEAL, TEAL_DARK, TEAL_BG = colors.HexColor("#774E94"), colors.HexColor("#5E3D76"), colors.HexColor("#F9F2FF")
GREY, GREY_BG = colors.HexColor("#7A8494"), colors.HexColor("#F5F7FA")
BIO_BG = colors.HexColor("#F1F7F6")
BIO, BIO_DARK = colors.HexColor("#4E8A85"), colors.HexColor("#3F6965")
AMBER, AMBER_BG = colors.HexColor("#774E94"), colors.HexColor("#F9F2FF")
INK, MUTED, RULE = colors.HexColor("#14171C"), colors.HexColor("#5B6270"), colors.HexColor("#E1E4E8")


def clean(v):
    v = "" if v is None else str(v).strip()
    return "" if v.lower() == "nan" else v


def release():
    m = re.search(r"^release\s*=\s*['\"]([^'\"]+)", open("docs/conf.py").read(), re.M)
    return m.group(1) if m else ""


def load(include_drafts=True):
    frames = [(pd.read_excel(INPUT, sheet_name="Sheet1"), False)]
    if include_drafts:
        frames.append((pd.read_excel(INPUT, sheet_name="Draft terms"), True))
    rows = []
    for df, draft in frames:
      for _, r in df.iterrows():
          term = clean(r.get("Term"))
          if not term:
              continue
          bio = clean(r.get("Bioinformatics translation"))
          same = bio.lower() in SAME_MEANING
          refs = []
          names = [x.strip() for x in clean(r.get("Ontological reference(s)")).split("|") if x.strip()]
          links = [x.strip() for x in clean(r.get("Link to reference")).split("|") if x.strip()]
          if names and len(names) == len(links):
              for n, l in zip(names, links):
                  refs.append((n.split("[")[0].strip(), l))
          rows.append({
              "Term": term,
              "Definition (laboratory, ISO)": clean(r.get("Definition")),
              "Example (laboratory)": clean(r.get("Example usage")),
              "Bioinformatics translation": "Same meaning in bioinformatics: the laboratory definition applies as written." if same else bio,
              "Example (bioinformatics)": clean(r.get("Bioinformatics example sentence")),
              "Common confusion": clean(r.get("Common Confusion/ Motivation")),
              "Ontology references": "; ".join(f"{n} ({l})" for n, l in refs),
              "Source": clean(r.get("Source")),
              "Status": "Draft for review" if draft else "Published",
              "_draft": draft, "_same": same, "_refs": refs,
          })
    rows.sort(key=lambda x: x["Term"].lower())
    return rows


def write_tables(rows):
    cols = [c for c in rows[0] if not c.startswith("_")]
    df = pd.DataFrame([{c: r[c] for c in cols} for r in rows])
    df.to_csv(os.path.join(OUT_DIR, NAME + ".csv"), index=False, encoding="utf-8-sig")
    path = os.path.join(OUT_DIR, NAME + ".xlsx")
    with pd.ExcelWriter(path, engine="openpyxl") as xw:
        df.to_excel(xw, index=False, sheet_name="Glossary")
        ws = xw.sheets["Glossary"]
        from openpyxl.styles import Alignment, Font, PatternFill
        widths = [28, 60, 60, 60, 60, 50, 40, 40, 18]
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[chr(64 + i)].width = w
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="A9741F")
            c.alignment = Alignment(vertical="center", wrap_text=True)
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(vertical="top", wrap_text=True)
            row[0].font = Font(bold=True)
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = ws.dimensions
        about = xw.book.create_sheet("About")
        for i, line in enumerate([
            "advISO Glossary of Terms",
            f"Release {release()}, downloaded version generated {date.today():%d %B %Y}.",
            f"The current version is at {SITE}",
            "Examples are drawn from Pathogen Exemplar, the fictional worked example used across the advISO Guide Series.",
            "Entries with a Source include contributions from the advISO October 2026 Pilot Site Workshop.",
            "Entries with the Status \"Draft for review\" are proposed terms not yet reviewed by the advISO team; their wording may change.",
            "Shared under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/).",
        ], 1):
            about.cell(i, 1, line).font = Font(bold=(i == 1), size=14 if i == 1 else 11)
        about.column_dimensions["A"].width = 110


def p(text):
    return html.escape(text).replace("\n\n", "<br/><br/>").replace("\n", "<br/>")


def write_pdf(rows):
    S = {
        "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=26, leading=31, textColor=INK),
        "lead": ParagraphStyle("lead", fontName="Helvetica", fontSize=11.5, leading=16, textColor=INK, spaceAfter=8),
        "small": ParagraphStyle("small", fontName="Helvetica", fontSize=9, leading=13, textColor=MUTED, spaceAfter=4),
        "letter": ParagraphStyle("letter", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=TEAL_DARK, spaceBefore=10, spaceAfter=4),
        "term": ParagraphStyle("term", fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=INK, spaceAfter=3),
        "label": ParagraphStyle("label", fontName="Helvetica-Bold", fontSize=7, leading=9, textColor=MUTED, spaceAfter=2),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=13.2, textColor=INK, alignment=TA_LEFT),
        "ex": ParagraphStyle("ex", fontName="Helvetica-Oblique", fontSize=9, leading=12.5, textColor=colors.HexColor("#3C424C"), leftIndent=8, spaceBefore=4),
        "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=8.5, leading=12, textColor=MUTED, spaceBefore=3),
    }
    S["blabel"] = ParagraphStyle("blabel", parent=S["label"], textColor=BIO_DARK)
    S["alabel"] = ParagraphStyle("alabel", parent=S["label"], textColor=colors.HexColor("#5E3D76"))

    W = A4[0] - 36 * mm

    def block(label_style, label, text, example, bar, bg):
        inner = [Paragraph(label, label_style), Paragraph(p(text), S["body"])]
        if example:
            inner.append(Paragraph(f"Example: &#8220;{html.escape(example)}&#8221;", S["ex"]))
        t = Table([[inner]], colWidths=[W])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), bg),
            ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
            ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9),
            ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ]))
        return t

    rel = release()
    today = f"{date.today().day} {date.today():%B %Y}"

    def footer(canvas, doc):
        canvas.saveState()
        y = 11 * mm
        canvas.setStrokeColor(RULE)
        canvas.line(18 * mm, y + 5 * mm, A4[0] - 18 * mm, y + 5 * mm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(TEAL_DARK)
        txt = "advISO Glossary of Terms"
        canvas.drawString(18 * mm, y, txt)
        canvas.linkURL(SITE, (18 * mm, y - 2, 18 * mm + canvas.stringWidth(txt, "Helvetica", 8), y + 8), relative=0)
        canvas.setFillColor(MUTED)
        canvas.drawCentredString(A4[0] / 2, y, f"Release {rel} · {today}")
        canvas.drawRightString(A4[0] - 18 * mm, y, f"Page {doc.page}")
        canvas.restoreState()

    out = os.path.join(OUT_DIR, NAME + ".pdf")
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm,
                          bottomMargin=20 * mm, title="advISO Glossary of Terms",
                          author="advISO project", subject=f"Release {rel}")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=footer)])

    story = []
    if os.path.exists(LOGO):
        from io import BytesIO
        from PIL import Image as PILImage
        im = PILImage.open(LOGO)
        im.thumbnail((500, 700))
        buf = BytesIO()
        im.save(buf, "PNG", optimize=True)
        buf.seek(0)
        logo = Image(buf, width=34 * mm, height=34 * mm * 2118 / 1572)
        band = Table([[logo]], colWidths=[50 * mm], hAlign="LEFT")
        band.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), TEAL),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("ROUNDEDCORNERS", [6, 6, 6, 6]),
        ]))
        story += [band, Spacer(1, 8 * mm)]
    story += [
        Paragraph("advISO Glossary of Terms", S["title"]), Spacer(1, 4 * mm),
        Paragraph("A shared glossary of ISO 15189 terms, each with what it means in the laboratory alongside what it means for bioinformatics, giving wet laboratory and bioinformatics staff a common language.", S["lead"]),
        Paragraph("The examples are drawn from Pathogen Exemplar, the fictional worked example used across the advISO Guide Series, in which a regional laboratory sets up a whole-genome sequencing service called Exemplar sequencing. Entries marked <b>Pilot Site Workshop</b> include definitions contributed by participants at the advISO October 2026 Pilot Site Workshop.", S["lead"]),
        Spacer(1, 3 * mm),
        Paragraph(f"Release {rel} · {sum(not r['_draft'] for r in rows)} terms and {sum(r['_draft'] for r in rows)} draft terms · generated {today}", S["small"]),
        Paragraph("Entries marked <b>Draft for review</b> are proposed terms that have not yet been reviewed by the advISO team, and their wording may change.", S["small"]),
        Paragraph(f'This is a snapshot. The current version, and the forms for suggesting a new term or a change, are at <a href="{SITE}" color="#5E3D76">{SITE}</a>.', S["small"]),
        Paragraph('Shared under <a href="https://creativecommons.org/licenses/by-sa/4.0/" color="#5E3D76">CC BY-SA 4.0</a>. You are free to share and adapt it, with attribution.', S["small"]),
        Spacer(1, 6 * mm),
    ]

    current = None
    for r in rows:
        letter = r["Term"][0].upper()
        lead = []
        if letter != current:
            lead = [Paragraph(letter, S["letter"])]  # kept with the first entry below
            current = letter
        tags = []
        if r["_draft"]:
            tags.append('<font color="#9B2C3A" size="8">  DRAFT FOR REVIEW</font>')
        if r["_same"]:
            tags.append('<font color="#3F6965" size="8">  SAME MEANING IN BIOINFORMATICS</font>')
        if r["Source"]:
            tags.append('<font color="#17A2B8" size="8">  PILOT SITE WORKSHOP</font>')
        head = Paragraph(f'<a name="{re.sub(r"[^a-z0-9]+", "-", r["Term"].lower())}"/>{html.escape(r["Term"])}{"".join(tags)}', S["term"])
        parts = [block(S["label"], "IN THE LABORATORY (ISO)", r["Definition (laboratory, ISO)"], r["Example (laboratory)"], GREY, GREY_BG), Spacer(1, 3)]
        bio = r["Bioinformatics translation"] or "No bioinformatics translation yet."
        parts += [block(S["blabel"], "IN BIOINFORMATICS", bio, r["Example (bioinformatics)"], BIO, BIO_BG)]
        if r["Common confusion"]:
            parts += [Spacer(1, 3), block(S["alabel"], "COMMON CONFUSION", r["Common confusion"], "", AMBER, AMBER_BG)]
        meta = []
        if r["Source"]:
            meta.append(html.escape(r["Source"]))
        if r["_refs"]:
            meta.append("Ontology: " + ", ".join(f'<a href="{html.escape(l)}" color="#5E3D76">{html.escape(n)}</a>' for n, l in r["_refs"]))
        for m in meta:
            parts.append(Paragraph(m, S["meta"]))
        story += [KeepTogether(lead + [head] + parts), Spacer(1, 7)]

    doc.build(story)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    import sys
    rows = load(include_drafts="--no-drafts" not in sys.argv)
    write_tables(rows)
    write_pdf(rows)
    print(f"Wrote {len(rows)} terms to {OUT_DIR}/{NAME}.pdf, .xlsx and .csv")
