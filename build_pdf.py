import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from questions import SECTIONS
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
D="/usr/share/fonts/truetype/dejavu/"
for n,f in [("DV","DejaVuSans.ttf"),("DV-B","DejaVuSans-Bold.ttf"),("DV-I","../liberation/LiberationSans-Italic.ttf"),("DV-BI","../liberation/LiberationSans-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(n, D+f))
addMapping("DV",0,0,"DV"); addMapping("DV",1,0,"DV-B"); addMapping("DV",0,1,"DV-I"); addMapping("DV",1,1,"DV-BI")
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, KeepTogether, PageBreak)

NAVY = colors.HexColor("#1F3A5F")
HL = colors.HexColor("#FFF176")      # highlighter yellow
HL_BORDER = colors.HexColor("#F9A825")
EXPL_BG = colors.HexColor("#EEF3F8")
GREY = colors.HexColor("#555555")

st = dict(
    title=ParagraphStyle("t", fontName="DV-B", fontSize=24, leading=30, textColor=NAVY, alignment=1),
    sub=ParagraphStyle("s", fontName="DV", fontSize=12, leading=17, textColor=GREY, alignment=1),
    body=ParagraphStyle("b", fontName="DV", fontSize=10, leading=14),
    sec=ParagraphStyle("sec", fontName="DV-B", fontSize=14, leading=18, textColor=colors.white),
    q=ParagraphStyle("q", fontName="DV-B", fontSize=10.2, leading=13.5, spaceAfter=3),
    opt=ParagraphStyle("o", fontName="DV", fontSize=9.8, leading=12.5),
    optc=ParagraphStyle("oc", fontName="DV-B", fontSize=9.8, leading=12.5),
    expl=ParagraphStyle("e", fontName="DV-I", fontSize=8.8, leading=11.5, textColor=colors.HexColor("#333333")),
    key=ParagraphStyle("k", fontName="DV", fontSize=8.5, leading=11),
)

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def on_page(c, doc):
    c.saveState()
    c.setFont("DV", 8)
    c.setFillColor(GREY)
    c.drawString(18*mm, 10*mm, "OMFS Board Review - High-Yield Single Best Answer Questions")
    c.drawRightString(A4[0]-18*mm, 10*mm, f"Page {doc.page}")
    c.restoreState()

def section_bar(title):
    t = Table([[Paragraph(esc(title), st["sec"])]], colWidths=[174*mm])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), NAVY),
                           ("LEFTPADDING", (0,0), (-1,-1), 8), ("TOPPADDING", (0,0), (-1,-1), 6),
                           ("BOTTOMPADDING", (0,0), (-1,-1), 6)]))
    return t

def question_block(n, stem, opts, ans, expl):
    rows, styles = [], [("VALIGN", (0,0), (-1,-1), "TOP"),
                        ("LEFTPADDING", (0,0), (-1,-1), 4), ("RIGHTPADDING", (0,0), (-1,-1), 4),
                        ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]
    for i, o in enumerate(opts):
        L = "ABCDE"[i]
        if L == ans:
            rows.append([Paragraph(f"<b>{L}.</b>", st["optc"]),
                         Paragraph(esc(o) + "  <font color='#2E7D32'>&#10004; CORRECT</font>", st["optc"])])
            styles += [("BACKGROUND", (0,i), (-1,i), HL), ("BOX", (0,i), (-1,i), 0.8, HL_BORDER)]
        else:
            rows.append([Paragraph(f"{L}.", st["opt"]), Paragraph(esc(o), st["opt"])])
    ot = Table(rows, colWidths=[8*mm, 160*mm]); ot.setStyle(TableStyle(styles))
    et = Table([[Paragraph("<b>Why:</b> " + esc(expl), st["expl"])]], colWidths=[168*mm])
    et.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), EXPL_BG),
                            ("LINEBEFORE", (0,0), (0,-1), 2.5, NAVY),
                            ("LEFTPADDING", (0,0), (-1,-1), 6), ("TOPPADDING", (0,0), (-1,-1), 4),
                            ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    return KeepTogether([Paragraph(f"Q{n}. {esc(stem)}", st["q"]), ot, Spacer(1, 3), et, Spacer(1, 9)])

def build(out):
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                          topMargin=16*mm, bottomMargin=18*mm,
                          title="OMFS Board Review - High-Yield SBA Questions", author="Claude")
    doc.addPageTemplates([PageTemplate(frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height)],
                                       onPage=on_page)])
    total = sum(len(i) for _, i in SECTIONS)
    s = [Spacer(1, 45*mm),
         Paragraph("Oral &amp; Maxillofacial Surgery", st["title"]),
         Paragraph("Board Exam Review", st["title"]), Spacer(1, 6*mm),
         Paragraph(f"{total} High-Yield Single Best Answer Questions<br/>with highlighted answers and explanations", st["sub"]),
         Spacer(1, 14*mm)]
    legend = Table([[Paragraph("<b>B.</b> Correct answer is highlighted like this  <font color='#2E7D32'>&#10004; CORRECT</font>", st["optc"])]],
                   colWidths=[120*mm])
    legend.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), HL), ("BOX", (0,0), (-1,-1), 0.8, HL_BORDER),
                                ("LEFTPADDING", (0,0), (-1,-1), 8), ("TOPPADDING", (0,0), (-1,-1), 5),
                                ("BOTTOMPADDING", (0,0), (-1,-1), 5)]))
    legend.hAlign = "CENTER"
    s += [legend, Spacer(1, 16*mm)]
    note = ("<b>About these questions.</b> Real past papers from the Kurdistan, Iraqi, Arab, Saudi, ABOMS (USA) and "
            "FRCS (OMFS) boards are not published, so this is not a copy of any real exam. These are original questions "
            "on the topics those boards test most often. They follow the published blueprints (ABOMS Qualifying "
            "Examination, Saudi Board Part One and Final, and the Iraqi Board curriculum) and the standard textbooks: "
            "Hupp <i>Contemporary OMFS</i> 7th ed., Peterson/Miloro, Fonseca, Neville <i>Oral &amp; Maxillofacial "
            "Pathology</i>, AJCC 8th ed., AHA 2021 and AAOMS 2022 MRONJ position paper. "
            "Guidelines change, so check figures you are unsure of against your current textbook.")
    s += [Paragraph(note, st["body"]), Spacer(1, 6*mm)]
    toc = [[Paragraph("<b>Section</b>", st["key"]), Paragraph("<b>Questions</b>", st["key"])]]
    n = 1
    for title, items in SECTIONS:
        toc.append([Paragraph(esc(title), st["key"]), Paragraph(f"Q{n}–Q{n+len(items)-1}", st["key"])]); n += len(items)
    tt = Table(toc, colWidths=[120*mm, 40*mm])
    tt.setStyle(TableStyle([("LINEBELOW", (0,0), (-1,0), 0.8, NAVY), ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, EXPL_BG]),
                            ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]))
    tt.hAlign = "CENTER"
    s += [tt, PageBreak()]

    n = 1; key = []
    for title, items in SECTIONS:
        s += [section_bar(title), Spacer(1, 7)]
        for stem, opts, ans, expl in items:
            s.append(question_block(n, stem, opts, ans, expl)); key.append((n, ans)); n += 1
    # Quick answer key
    s += [PageBreak(), section_bar("Quick Answer Key"), Spacer(1, 8)]
    cols = 8; data = []
    for i in range(0, len(key), cols):
        row = [Paragraph(f"<b>{q}.</b> <font backColor='#FFF176'> {a} </font>", st["key"]) for q, a in key[i:i+cols]]
        row += [""] * (cols - len(row)); data.append(row)
    kt = Table(data, colWidths=[21.75*mm]*cols)
    kt.setStyle(TableStyle([("GRID", (0,0), (-1,-1), 0.3, colors.HexColor("#BBBBBB")),
                            ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3)]))
    s.append(kt)
    doc.build(s)

if __name__ == "__main__":
    build(sys.argv[1])
