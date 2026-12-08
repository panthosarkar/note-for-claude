#!/usr/bin/env python3
"""Build a study-note PDF from a JSON file.

Usage: make_note.py note.json output.pdf
See references/template.md for the JSON format.
"""
import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
import json
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

import matplotlib
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

_FD = os.path.join(matplotlib.get_data_path(), "fonts", "ttf")
for _n, _f in (("Sans", "DejaVuSans.ttf"), ("Sans-Bold", "DejaVuSans-Bold.ttf"),
               ("Sans-Italic", "DejaVuSans-Oblique.ttf"),
               ("Sans-BoldItalic", "DejaVuSans-BoldOblique.ttf")):
    pdfmetrics.registerFont(TTFont(_n, os.path.join(_FD, _f)))
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold",
                              italic="Sans-Italic", boldItalic="Sans-BoldItalic")

BLUE = colors.HexColor("#1F4E79")
LIGHT = colors.HexColor("#FFF4CC")
GREY = colors.HexColor("#444444")

S = {
    "title": ParagraphStyle("title", fontName="Sans-Bold", fontSize=24,
                            leading=28, textColor=BLUE, spaceAfter=6),
    "desc": ParagraphStyle("desc", fontName="Sans", fontSize=12,
                           leading=17, textColor=GREY, spaceAfter=8),
    "body": ParagraphStyle("body", fontName="Sans", fontSize=12,
                           leading=17, alignment=TA_LEFT),
    "class": ParagraphStyle("class", fontName="Sans-Bold", fontSize=15,
                            leading=19, textColor=BLUE, spaceBefore=10,
                            spaceAfter=6),
    "type": ParagraphStyle("type", fontName="Sans", fontSize=12.5,
                           leading=17, spaceBefore=8, spaceAfter=2),
    "bullet": ParagraphStyle("bullet", fontName="Sans", fontSize=12,
                             leading=16, leftIndent=34, firstLineIndent=-10),
    "trick": ParagraphStyle("trick", fontName="Sans-Italic", fontSize=11.5,
                            leading=15, leftIndent=24, textColor=colors.HexColor("#8A5A00")),
    "simple": ParagraphStyle("simple", fontName="Sans", fontSize=11.5,
                             leading=15, leftIndent=24, textColor=colors.HexColor("#1B6B3A")),
    "h2": ParagraphStyle("h2", fontName="Sans-Bold", fontSize=15, leading=19,
                         textColor=BLUE, spaceBefore=14, spaceAfter=6),
    "key": ParagraphStyle("key", fontName="Sans", fontSize=12, leading=17,
                          leftIndent=26, firstLineIndent=-26, spaceAfter=3),
    "caption": ParagraphStyle("caption", fontName="Sans-Italic", fontSize=10,
                              leading=13, textColor=GREY, alignment=1, spaceAfter=8),
}


def e(text):
    return escape(str(text))


def trick_box(text):
    p = Paragraph("<b>Memory trick:</b> " + e(text), S["body"])
    t = Table([[p]], colWidths=[16.5 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#E0B400")),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def image_blocks(imgs):
    out = []
    for img in imgs:
        path = img["path"]
        if not os.path.exists(path):
            raise FileNotFoundError(f"image not found: {path}")
        from reportlab.lib.utils import ImageReader
        w, h = ImageReader(path).getSize()
        width = min(16 * cm, w)
        height = width * h / w
        if height > 11 * cm:
            height = 11 * cm
            width = height * w / h
        block = [Image(path, width=width, height=height)]
        if img.get("caption"):
            block.append(Paragraph(e(img["caption"]), S["caption"]))
        out.append(KeepTogether(block))
        out.append(Spacer(1, 6))
    return out


def images_for(note, slot):
    return image_blocks([i for i in note.get("images", [])
                         if i.get("after", "classification") == slot])


ANGLE = "\u27a4"   # level 1: angle arrow
STRAIGHT = "\u2192"  # level 2: straight arrow


def render_type(t, level, index):
    """Level 1 = angle arrow, level 2 = straight arrow, level 3+ = numbered list."""
    if level == 1:
        mark = ANGLE
    elif level == 2:
        mark = STRAIGHT
    else:
        mark = "%d." % index
    ind = 16 * (level - 1)
    head = ParagraphStyle("h%d" % level, parent=S["type"], leftIndent=ind + 18,
                          firstLineIndent=-18, spaceBefore=8 if level == 1 else 4)
    bullet = ParagraphStyle("b%d" % level, parent=S["bullet"], leftIndent=ind + 34,
                            firstLineIndent=-12)
    note_style = lambda base: ParagraphStyle("n%d" % level, parent=base, leftIndent=ind + 22)
    desc = ": " + e(t["description"]) if t.get("description") else ""
    block = [Paragraph("%s <b>%s</b>%s" % (mark, e(t["name"]), desc), head)]
    for pt in t.get("points", []):
        block.append(Paragraph("\u2022&nbsp; " + e(pt), bullet))
    if t.get("simple"):
        block.append(Paragraph("<b>In simple words:</b> " + e(t["simple"]), note_style(S["simple"])))
    if t.get("trick"):
        block.append(Paragraph("<b>Trick:</b> " + e(t["trick"]), note_style(S["trick"])))
    out = [KeepTogether(block)]
    out += image_blocks(t.get("images", []))  # diagram right under the point it explains
    for i, sub in enumerate(t.get("subtypes", []), 1):
        out += render_type(sub, level + 1, i)
    return out


def build(note, out_path):
    story = [Paragraph(e(note["title"]), S["title"])]
    if note.get("description"):
        story.append(Paragraph(e(note["description"]), S["desc"]))
    if note.get("memory_trick"):
        story.append(trick_box(note["memory_trick"]))
    if note.get("simple"):
        story.append(Spacer(1, 4))
        story.append(Paragraph("<b>In simple words:</b> " + e(note["simple"]), S["simple"]))
    story += images_for(note, "intro")

    cls = note.get("classification")
    if cls:
        story.append(Paragraph("<u>%s</u>" % e(cls["name"]), S["class"]))
        for t in cls["types"]:
            story += render_type(t, 1, 0)
        story += images_for(note, "classification")

    if note.get("key_points"):
        story.append(Paragraph("Key points", S["h2"]))
        for i, kp in enumerate(note["key_points"], 1):
            story.append(Paragraph("%s <b>%d</b> : %s" % (ANGLE, i, e(kp)), S["key"]))
    story += images_for(note, "key_points")

    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=2 * cm, bottomMargin=2 * cm, title=note["title"])
    doc.build(story)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: make_note.py note.json output.pdf")
    with open(sys.argv[1], encoding="utf-8") as f:
        build(json.load(f), sys.argv[2])
    print("Wrote", sys.argv[2])
