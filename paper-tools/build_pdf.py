#!/usr/bin/env python3
"""PDF export fallback (ReportLab) when no LaTeX engine is available.
Renders ../paper.md faithfully: headings, paragraphs, lists, tables, code/Mermaid blocks.
Requires: pip install reportlab  (user site ok; build.sh sets PYTHONPATH)."""
import re, pathlib, html, textwrap
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                Preformatted, HRFlowable, KeepTogether, PageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
F="/usr/share/fonts/truetype/liberation/"
for name,file in [("Serif","LiberationSerif-Regular.ttf"),("Serif-Bold","LiberationSerif-Bold.ttf"),
 ("Serif-Italic","LiberationSerif-Italic.ttf"),("Serif-BoldItalic","LiberationSerif-BoldItalic.ttf"),
 ("Sans","LiberationSans-Regular.ttf"),("Sans-Bold","LiberationSans-Bold.ttf"),
 ("Sans-Italic","LiberationSans-Italic.ttf"),("Sans-BoldItalic","LiberationSans-BoldItalic.ttf"),
 ("Mono","LiberationMono-Regular.ttf")]:
    pdfmetrics.registerFont(TTFont(name,F+file))
pdfmetrics.registerFontFamily("Serif",normal="Serif",bold="Serif-Bold",italic="Serif-Italic",boldItalic="Serif-BoldItalic")
pdfmetrics.registerFontFamily("Sans",normal="Sans",bold="Sans-Bold",italic="Sans-Italic",boldItalic="Sans-BoldItalic")

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(__file__).resolve().parent / "paper.pdf"
lines = (ROOT / "paper.md").read_text(encoding="utf-8").splitlines()

S = {
 "title": ParagraphStyle("t", fontName="Serif-Bold", fontSize=19, leading=24, alignment=TA_CENTER, spaceAfter=10),
 "meta": ParagraphStyle("m", fontName="Serif-Italic", fontSize=10.5, leading=14, alignment=TA_CENTER, spaceAfter=6),
 "h2": ParagraphStyle("h2", fontName="Sans-Bold", fontSize=13.5, leading=17, spaceBefore=16, spaceAfter=7),
 "h3": ParagraphStyle("h3", fontName="Sans-Bold", fontSize=11.5, leading=15, spaceBefore=12, spaceAfter=5),
 "h4": ParagraphStyle("h4", fontName="Sans-BoldItalic", fontSize=10.5, leading=14, spaceBefore=10, spaceAfter=4),
 "body": ParagraphStyle("b", fontName="Serif", fontSize=10.5, leading=14.5, alignment=TA_JUSTIFY, spaceAfter=6),
 "li": ParagraphStyle("li", parent=ParagraphStyle("x", fontName="Serif", fontSize=10.5, leading=14.5),
                      leftIndent=14, bulletIndent=4, spaceAfter=3, alignment=TA_JUSTIFY),
 "cap": ParagraphStyle("c", fontName="Sans-Bold", fontSize=9.5, leading=13, spaceBefore=10, spaceAfter=4),
 "cell": ParagraphStyle("cell", fontName="Sans", fontSize=7.8, leading=10),
 "cellh": ParagraphStyle("cellh", fontName="Sans-Bold", fontSize=7.8, leading=10, textColor=colors.white),
 "code": ParagraphStyle("code", fontName="Mono", fontSize=7.4, leading=9.4, leftIndent=6, spaceAfter=8),
 "ref": ParagraphStyle("r", fontName="Serif", fontSize=9.5, leading=13, leftIndent=16, firstLineIndent=-16, spaceAfter=4),
}

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r'<font face="Mono" size="9">\1</font>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", s)
    return s

story, i, in_refs = [], 0, False
while i < len(lines):
    l = lines[i]
    if l.startswith("```"):
        j = i + 1
        while j < len(lines) and not lines[j].startswith("```"): j += 1
        code = "\n".join(textwrap.fill(x, 108, subsequent_indent="    ") if len(x) > 108 else x
                         for x in lines[i+1:j])
        story.append(Preformatted(code, S["code"]))
        i = j + 1; continue
    if l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells): rows.append(cells)
            i += 1
        if rows:
            ncol = max(len(r) for r in rows)
            rows = [r + [""] * (ncol - len(r)) for r in rows]
            data = [[Paragraph(inline(c), S["cellh"] if k == 0 else S["cell"]) for c in r]
                    for k, r in enumerate(rows)]
            w = 170 * mm / ncol
            t = Table(data, colWidths=[w] * ncol, repeatRows=1)
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#334155")),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#94a3b8")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f1f5f9")]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            story += [t, Spacer(1, 6)]
        continue
    m = re.match(r"(#{1,4})\s+(.*)", l)
    if m:
        lvl, txt = len(m.group(1)), m.group(2)
        in_refs = txt.strip() == "References" or (in_refs and lvl > 2)
        story.append(Paragraph(inline(txt), S["title" if lvl == 1 else f"h{lvl}"]))
        i += 1; continue
    if re.fullmatch(r"-{3,}", l.strip()):
        story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#94a3b8"),
                                spaceBefore=6, spaceAfter=8)); i += 1; continue
    if not l.strip():
        i += 1; continue
    if re.match(r"\*\*(Table|Figure) \d+\.\*\*", l):
        story.append(Paragraph(inline(l), S["cap"])); i += 1; continue
    lm = re.match(r"\s*(?:[-*]|\d+\.)\s+(.*)", l)
    if lm:
        story.append(Paragraph(inline(lm.group(1)), S["li"], bulletText="•")); i += 1; continue
    # paragraph: gather wrapped lines
    buf = [l.strip()]; i += 1
    while i < len(lines) and lines[i].strip() and not re.match(r"#{1,4}\s|\||```|\s*(?:[-*]|\d+\.)\s", lines[i]):
        buf.append(lines[i].strip()); i += 1
    txt = " ".join(buf)
    style = S["meta"] if len(story) < 4 else (S["ref"] if in_refs and re.match(r"\[\d+\]", txt) else S["body"])
    story.append(Paragraph(inline(txt), style))

def footer(canvas, doc):
    canvas.saveState(); canvas.setFont("Sans", 8); canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawCentredString(A4[0] / 2, 12 * mm, f"Bounded Creative Agent — design and synthesis paper  ·  {doc.page}")
    canvas.restoreState()

SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                  topMargin=18*mm, bottomMargin=18*mm,
                  title="From Ringmaster to Bounded Creative Agent",
                  author="Duck (founder/creative director); Muse research company").build(
                  story, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT)
