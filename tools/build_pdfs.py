"""Render the two editable Markdown sources into consistent, printable guides."""
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import Font
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Preformatted, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "amazon-ergo-codex-kit"
OUT = ROOT / "output/pdf"
FONTS = Path("/System/Library/Fonts/Supplemental")
for name, filename in (("Guide", "Arial.ttf"), ("GuideBold", "Arial Bold.ttf"), ("GuideItalic", "Arial Italic.ttf"), ("GuideMono", "Courier New.ttf"), ("GuideMonoBold", "Courier New Bold.ttf")):
    if (FONTS / filename).exists():
        pdfmetrics.registerFont(TTFont(name, str(FONTS / filename)))
    else:
        fallback = {"Guide": "Helvetica", "GuideBold": "Helvetica-Bold", "GuideItalic": "Helvetica-Oblique", "GuideMono": "Courier", "GuideMonoBold": "Courier-Bold"}[name]
        pdfmetrics.registerFont(Font(name, fallback, "WinAnsiEncoding"))
pdfmetrics.registerFontFamily("Guide", normal="Guide", bold="GuideBold", italic="GuideItalic", boldItalic="GuideBold")
NAVY = colors.HexColor("#122C43")
TEAL = colors.HexColor("#007F83")
LIGHT = colors.HexColor("#F1F5F8")
BODY = colors.HexColor("#243B4D")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="GuideBody", fontName="Guide", fontSize=10, leading=14.5, textColor=BODY, spaceAfter=9))
styles.add(ParagraphStyle(name="GuideTitle", fontName="GuideBold", fontSize=29, leading=34, textColor=NAVY, spaceBefore=18, spaceAfter=18))
styles.add(ParagraphStyle(name="GuideH2", fontName="GuideBold", fontSize=19, leading=24, textColor=NAVY, spaceBefore=8, spaceAfter=14, keepWithNext=True))
styles.add(ParagraphStyle(name="GuideH3", fontName="GuideBold", fontSize=12.4, leading=17, textColor=TEAL, spaceBefore=10, spaceAfter=7, keepWithNext=True))
styles.add(ParagraphStyle(name="GuideBullet", parent=styles["GuideBody"], leftIndent=12, firstLineIndent=-10, spaceAfter=5))
styles.add(ParagraphStyle(name="GuideCell", fontName="Guide", fontSize=9, leading=12.5, textColor=BODY))
styles.add(ParagraphStyle(name="GuideCellHead", parent=styles["GuideCell"], fontName="GuideBold", textColor=colors.white))
styles.add(ParagraphStyle(name="GuideCode", fontName="GuideMonoBold", fontSize=8.5, leading=12, textColor=NAVY))


def inline(text):
    text = escape(text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" color="#007F83">\1</a>', text)
    text = re.sub(r"`([^`]+)`", r'<font name="GuideMono" size="8.6">\1</font>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    return text


def build_story(source):
    lines = source.splitlines()
    story, i = [], 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line == "<!-- pagebreak -->":
            story.append(PageBreak())
            i += 1
        elif line.startswith("```"):
            i += 1
            code = []
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            block = "\n".join(code)
            widest = max((pdfmetrics.stringWidth(s, "GuideMonoBold", 8.5) for s in code), default=0)
            if widest > 463:
                raise ValueError(f"Code line too long ({widest:.1f}pt): {max(code, key=len)}")
            box = Table([[Preformatted(block, styles["GuideCode"])]], colWidths=[483])
            box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]))
            story.extend([Spacer(1, 3), box, Spacer(1, 12)])
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [cell.strip() for cell in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"[:\- ]+", cell) for cell in cells):
                    rows.append(cells)
                i += 1
            count = len(rows[0])
            widths = {2: [160, 323], 3: [140, 150, 193], 4: [83, 74, 175, 151]}.get(count)
            table = Table([[Paragraph(inline(cell), styles["GuideCellHead" if n == 0 else "GuideCell"]) for cell in row] for n, row in enumerate(rows)], colWidths=widths, repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [LIGHT, colors.white]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LINEBELOW", (0, -1), (-1, -1), 0.5, colors.HexColor("#D9E3EA")),
            ]))
            story.extend([table, Spacer(1, 12)])
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            style = "GuideTitle" if level == 1 else "GuideH2" if level == 2 else "GuideH3"
            story.append(Paragraph(inline(line.lstrip("# ")), styles[style]))
            i += 1
        elif line.startswith("- ") or re.match(r"^\d+\. ", line):
            prefix = "- " if line.startswith("- ") else re.match(r"^\d+\. ", line).group()
            story.append(Paragraph(inline(line), styles["GuideBullet"]))
            i += 1
        else:
            parts = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||```|<!--|- |\d+\. )", lines[i]):
                parts.append(lines[i].strip())
                i += 1
            story.append(Paragraph(inline(" ".join(parts)), styles["GuideBody"]))
    return story


def footer(canvas, doc, label):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(TEAL)
    canvas.rect(0, height - 9, width, 9, fill=1, stroke=0)
    canvas.setFont("GuideBold", 8)
    canvas.setFillColor(NAVY)
    canvas.drawString(56, height - 37, "AMAZON ERGO + CODEX")
    canvas.setFont("Guide", 8)
    canvas.drawRightString(width - 56, height - 37, label.upper())
    canvas.setStrokeColor(colors.HexColor("#D9E3EA"))
    canvas.line(56, 42, width - 56, 42)
    canvas.setFillColor(BODY)
    canvas.setFont("Guide", 8)
    canvas.drawString(56, 28, "FREE LEARNING KIT  |  3 DECEMBER 2026")
    canvas.drawRightString(width - 56, 28, str(doc.page))
    canvas.restoreState()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for stem, label in (("guidebook", "Step-by-step guide"), ("video-execution-plan", "Creator production plan")):
        document = SimpleDocTemplate(str(OUT / f"{stem}.pdf"), pagesize=A4, rightMargin=56, leftMargin=56, topMargin=58, bottomMargin=58, title="Amazon Ergo with Codex - " + label, author="Sachin Uppal", allowSplitting=1)
        document.build(build_story((KIT / f"{stem}.md").read_text()), onFirstPage=lambda c, d, label=label: footer(c, d, label), onLaterPages=lambda c, d, label=label: footer(c, d, label))
        print(OUT / f"{stem}.pdf")


if __name__ == "__main__":
    main()
