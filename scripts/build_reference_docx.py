#!/usr/bin/env python3
"""Tạo templates/reference-luan-van.docx (Pandoc reference + hệ LV_*). ADR-010."""

from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "templates" / "reference-luan-van.docx"
CFG_PATH = ROOT / "templates" / "format-luan-van.yaml"


def load_cfg() -> dict:
    try:
        import yaml
    except ImportError:
        # Fallback tối thiểu nếu thiếu PyYAML
        return {
            "page": {
                "margin_top_cm": 3.5,
                "margin_bottom_cm": 3.0,
                "margin_left_cm": 3.5,
                "margin_right_cm": 2.0,
            },
            "typography": {
                "font": "Times New Roman",
                "body_pt": 13,
                "line_spacing": 1.5,
                "first_line_indent_cm": 1.0,
            },
        }
    with CFG_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def set_run_font(style, font_name: str, size_pt: float, bold=None, color=None):
    font = style.font
    font.name = font_name
    font.size = Pt(size_pt)
    if bold is not None:
        font.bold = bold
    if color is not None:
        font.color.rgb = color
    # East Asia / ASCII
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), font_name)


def set_paragraph_format(
    style,
    *,
    alignment=None,
    space_before_pt=0,
    space_after_pt=6,
    line_spacing=1.5,
    first_indent_cm=None,
    left_indent_cm=None,
    hanging_indent_cm=None,
    keep_with_next=False,
    widow_control=True,
):
    pf = style.paragraph_format
    if alignment is not None:
        pf.alignment = alignment
    pf.space_before = Pt(space_before_pt)
    pf.space_after = Pt(space_after_pt)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line_spacing
    if hanging_indent_cm is not None:
        # Treo dòng: left indent dương, first line âm
        pf.left_indent = Cm(hanging_indent_cm)
        pf.first_line_indent = Cm(-hanging_indent_cm)
    elif first_indent_cm is not None:
        pf.first_line_indent = Cm(first_indent_cm)
        if left_indent_cm is not None:
            pf.left_indent = Cm(left_indent_cm)
    else:
        pf.first_line_indent = Cm(0)
        if left_indent_cm is not None:
            pf.left_indent = Cm(left_indent_cm)
    pPr = style.element.get_or_add_pPr()

    def upsert_bool(tag: str, val: bool):
        el = pPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            pPr.append(el)
        el.set(qn("w:val"), "true" if val else "false")

    if widow_control:
        upsert_bool("w:widowControl", True)
    if keep_with_next:
        upsert_bool("w:keepNext", True)


def ensure_style(doc: Document, name: str, base: str = "Normal"):
    try:
        return doc.styles[name]
    except KeyError:
        return doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)


def configure_builtin(doc: Document, font: str, body_pt: float, ls: float, indent_cm: float):
    black = RGBColor(0, 0, 0)

    normal = doc.styles["Normal"]
    set_run_font(normal, font, body_pt, bold=False, color=black)
    set_paragraph_format(
        normal,
        alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before_pt=0,
        space_after_pt=6,
        line_spacing=ls,
        first_indent_cm=indent_cm,
        keep_with_next=False,
    )

    # Pandoc Heading 1–3 → sẽ map sang LV_* ở post-process; vẫn cấu hình đen
    specs = [
        ("Heading 1", body_pt, True, 18, 10, True),
        ("Heading 2", body_pt, True, 14, 8, True),
        ("Heading 3", body_pt, True, 12, 6, True),
        ("Title", body_pt, True, 0, 12, False),
    ]
    for name, size, bold, sb, sa, kwn in specs:
        try:
            st = doc.styles[name]
        except KeyError:
            continue
        set_run_font(st, font, size, bold=bold, color=black)
        set_paragraph_format(
            st,
            alignment=WD_ALIGN_PARAGRAPH.LEFT if name != "Title" else WD_ALIGN_PARAGRAPH.CENTER,
            space_before_pt=sb,
            space_after_pt=sa,
            line_spacing=ls,
            first_indent_cm=0,
            keep_with_next=kwn,
        )

    for name in ("Body Text", "First Paragraph", "Compact", "Caption", "Image Caption", "Table Caption", "Bibliography", "TOC Heading"):
        try:
            st = doc.styles[name]
        except KeyError:
            continue
        set_run_font(st, font, body_pt if name != "TOC Heading" else 14, bold=(name == "TOC Heading"), color=black)


def add_lv_styles(doc: Document, font: str, body_pt: float, ls: float, indent_cm: float):
    black = RGBColor(0, 0, 0)
    # name, size, bold, align, sb, sa, first_indent, keep_next, hanging
    definitions = [
        ("LV_Cover_Institution", 14, False, WD_ALIGN_PARAGRAPH.CENTER, 0, 6, 0, False, None),
        ("LV_Cover_Title", 14, True, WD_ALIGN_PARAGRAPH.CENTER, 10, 10, 0, False, None),
        ("LV_Cover_Author", 14, False, WD_ALIGN_PARAGRAPH.CENTER, 4, 4, 0, False, None),
        ("LV_Cover_Metadata", 14, False, WD_ALIGN_PARAGRAPH.CENTER, 2, 2, 0, False, None),
        ("LV_Chapter", 14, True, WD_ALIGN_PARAGRAPH.CENTER, 12, 10, 0, True, None),
        ("LV_Heading_1", 14, True, WD_ALIGN_PARAGRAPH.LEFT, 14, 8, 0, True, None),
        ("LV_Heading_2", 14, True, WD_ALIGN_PARAGRAPH.LEFT, 12, 6, 0, True, None),
        ("LV_Heading_3", 14, True, WD_ALIGN_PARAGRAPH.LEFT, 10, 6, 0, True, None),
        ("LV_Body", body_pt, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 6, indent_cm, False, None),
        ("LV_Body_NoIndent", body_pt, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 6, 0, False, None),
        ("LV_List", body_pt, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 3, 0, False, None),
        ("LV_Table_Title", body_pt, True, WD_ALIGN_PARAGRAPH.CENTER, 12, 6, 0, True, None),
        ("LV_Table_Header", body_pt, True, WD_ALIGN_PARAGRAPH.CENTER, 0, 0, 0, False, None),
        ("LV_Table_Body", body_pt, False, WD_ALIGN_PARAGRAPH.LEFT, 0, 0, 0, False, None),
        ("LV_Table_Note", 11, False, WD_ALIGN_PARAGRAPH.LEFT, 3, 6, 0, False, None),
        ("LV_Figure_Title", body_pt, True, WD_ALIGN_PARAGRAPH.CENTER, 6, 12, 0, False, None),
        ("LV_Reference", body_pt, False, WD_ALIGN_PARAGRAPH.JUSTIFY, 0, 6, 0, False, 1.0),
        ("LV_Appendix_Title", 14, True, WD_ALIGN_PARAGRAPH.CENTER, 12, 10, 0, True, None),
    ]
    for name, size, bold, align, sb, sa, fi, kwn, hang in definitions:
        st = ensure_style(doc, name)
        set_run_font(st, font, size, bold=bold, color=black)
        set_paragraph_format(
            st,
            alignment=align,
            space_before_pt=sb,
            space_after_pt=sa,
            line_spacing=ls,
            first_indent_cm=fi if hang is None else None,
            hanging_indent_cm=hang,
            keep_with_next=kwn,
        )


def apply_page_setup(doc: Document, cfg: dict):
    page = cfg["page"]
    for sec in doc.sections:
        sec.page_width = Cm(21.0)
        sec.page_height = Cm(29.7)
        sec.top_margin = Cm(page["margin_top_cm"])
        sec.bottom_margin = Cm(page["margin_bottom_cm"])
        sec.left_margin = Cm(page["margin_left_cm"])
        sec.right_margin = Cm(page["margin_right_cm"])
        sec.gutter = Cm(page.get("binding_gutter_cm") or 0)
        sec.header_distance = Cm(1.25)
        sec.footer_distance = Cm(1.25)


def seed_body(doc: Document):
    """Pandoc cần một số đoạn mẫu để nhận style."""
    doc.add_paragraph("Reference document — luận văn (ADR-010).", style="Normal")
    for name in (
        "LV_Cover_Institution",
        "LV_Cover_Title",
        "LV_Heading_1",
        "LV_Heading_2",
        "LV_Heading_3",
        "LV_Body",
        "LV_Table_Title",
        "LV_Reference",
    ):
        doc.add_paragraph(f"Mẫu style {name}", style=name)


def main() -> int:
    cfg = load_cfg()
    typo = cfg["typography"]
    font = typo["font"]
    body_pt = float(typo["body_pt"])
    ls = float(typo["line_spacing"])
    indent = float(typo.get("first_line_indent_cm", 1.0))

    doc = Document()
    apply_page_setup(doc, cfg)
    configure_builtin(doc, font, body_pt, ls, indent)
    add_lv_styles(doc, font, body_pt, ls, indent)

    # Xóa paragraph mặc định trống nếu có, rồi seed
    if doc.paragraphs:
        p0 = doc.paragraphs[0]
        if not p0.text.strip():
            p0.text = ""
    seed_body(doc)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(f"Wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
