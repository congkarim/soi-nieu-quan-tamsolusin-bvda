#!/usr/bin/env python3
"""
Post-process DOCX luận văn sau Pandoc (ADR-010 + rà soát PRE_DATA).

Sections:
  0 cover (khung, không số)
  1 front matter (không số)
  2 thân: ĐẶT VẤN ĐỀ → hết kết luận (Ả Rập footer, bắt đầu 1)
  3 back: TLTK + phụ lục (không số)
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Twips

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CFG = ROOT / "templates" / "format-luan-van.yaml"

MAJOR_PAGE_BREAK_PREFIXES = (
    "PHỤ BÌA",
    "LỜI CAM ĐOAN",
    "LỜI CẢM ƠN",
    "MỤC LỤC",
    "DANH MỤC",
    "ĐẶT VẤN ĐỀ",
    "CHƯƠNG",
    "KẾT LUẬN",
    "KHUYẾN NGHỊ",
    "KIẾN NGHỊ",
    "TÀI LIỆU THAM KHẢO",
    "PHỤ LỤC",
)


def load_cfg(path: Path) -> dict:
    import yaml

    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def cover_frame_page(cover_cfg: dict) -> dict:
    return {
        "margin_top_cm": float(cover_cfg.get("margin_top_cm", 2.0)),
        "margin_bottom_cm": float(cover_cfg.get("margin_bottom_cm", 2.0)),
        "margin_left_cm": float(cover_cfg.get("margin_left_cm", 2.5)),
        "margin_right_cm": float(cover_cfg.get("margin_right_cm", 2.0)),
        "binding_gutter_cm": 0,
    }


def cover_text_page(cover_cfg: dict) -> dict:
    pad = float(cover_cfg.get("inner_pad_cm", 0.7))
    fr = cover_frame_page(cover_cfg)
    return {
        "margin_top_cm": fr["margin_top_cm"] + pad,
        "margin_bottom_cm": fr["margin_bottom_cm"] + pad,
        "margin_left_cm": fr["margin_left_cm"] + pad,
        "margin_right_cm": fr["margin_right_cm"] + pad,
        "binding_gutter_cm": 0,
    }


def apply_margins(section, page: dict) -> None:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(page["margin_top_cm"])
    section.bottom_margin = Cm(page["margin_bottom_cm"])
    section.left_margin = Cm(page["margin_left_cm"])
    section.right_margin = Cm(page["margin_right_cm"])
    section.gutter = Cm(page.get("binding_gutter_cm") or 0)


def set_page_borders(
    sectPr,
    *,
    sz: int = 24,
    space_pt: int = 6,
    val: str = "single",
    offset_from: str = "page",
    space_by_edge: dict | None = None,
) -> None:
    existing = sectPr.find(qn("w:pgBorders"))
    if existing is not None:
        sectPr.remove(existing)
    borders = OxmlElement("w:pgBorders")
    off = offset_from if offset_from in ("text", "page") else "page"
    borders.set(qn("w:offsetFrom"), off)
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), str(sz))
        sp = space_pt
        if space_by_edge and edge in space_by_edge:
            sp = space_by_edge[edge]
        el.set(qn("w:space"), str(int(sp)))
        el.set(qn("w:color"), "000000")
        borders.append(el)
    sectPr.append(borders)


def clear_page_borders(sectPr) -> None:
    existing = sectPr.find(qn("w:pgBorders"))
    if existing is not None:
        sectPr.remove(existing)


def ensure_pgNumType(sectPr, fmt: str | None, start: int | None = None) -> None:
    el = sectPr.find(qn("w:pgNumType"))
    if fmt is None or fmt == "none":
        if el is not None:
            sectPr.remove(el)
        return
    if el is None:
        el = OxmlElement("w:pgNumType")
        sectPr.append(el)
    el.set(qn("w:fmt"), fmt)
    if start is not None:
        el.set(qn("w:start"), str(start))


def add_page_number_field(paragraph, *, align=WD_ALIGN_PARAGRAPH.CENTER) -> None:
    paragraph.alignment = align
    for r in list(paragraph.runs):
        r._element.getparent().remove(r._element)
    run = paragraph.add_run()
    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_char_separate = OxmlElement("w:fldChar")
    fld_char_separate.set(qn("w:fldCharType"), "separate")
    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char_begin)
    run2 = paragraph.add_run()
    run2._r.append(instr)
    run3 = paragraph.add_run()
    run3._r.append(fld_char_separate)
    run4 = paragraph.add_run(" ")
    run5 = paragraph.add_run()
    run5._r.append(fld_char_end)


def clear_hf(part) -> None:
    part.is_linked_to_previous = False
    for p in list(part.paragraphs):
        p.clear()
    if not part.paragraphs:
        part.add_paragraph()


def configure_page_number(section, *, show_number: bool, position: str = "bottom_right") -> None:
    """Đặt số trang: bottom_right (mặc định dự án), top_center, bottom_center."""
    clear_hf(section.header)
    section.header.paragraphs[0].text = ""
    clear_hf(section.footer)
    section.footer.paragraphs[0].text = ""
    if not show_number:
        return
    pos = (position or "bottom_right").lower()
    if pos in ("top_center", "header_center", "top"):
        add_page_number_field(section.header.paragraphs[0], align=WD_ALIGN_PARAGRAPH.CENTER)
    elif pos in ("bottom_right", "footer_right", "right"):
        add_page_number_field(section.footer.paragraphs[0], align=WD_ALIGN_PARAGRAPH.RIGHT)
    else:
        add_page_number_field(section.footer.paragraphs[0], align=WD_ALIGN_PARAGRAPH.CENTER)


def configure_footer(section, *, show_number: bool) -> None:
    # Giữ tương thích gọi cũ → số trang footer giữa
    configure_page_number(section, show_number=show_number, position="bottom_center")


def iter_body_paragraphs(doc: Document):
    body = doc.element.body
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            yield child


def paragraph_text(p_elem) -> str:
    texts = []
    for t in p_elem.iter(qn("w:t")):
        if t.text:
            texts.append(t.text)
    return "".join(texts)


def find_paragraph_elem(doc: Document, needle: str, *, contains: bool = True, headings_only: bool = True):
    """Tìm đoạn chứa needle. Mặc định chỉ heading — tránh khớp dòng mục lục."""
    needle_norm = " ".join(needle.split()).casefold()
    # Map XML elem → style name via python-docx paragraphs
    style_by_elem = {}
    for p in doc.paragraphs:
        try:
            style_by_elem[p._p] = p.style.name if p.style else ""
        except Exception:
            style_by_elem[p._p] = ""

    for p_elem in iter_body_paragraphs(doc):
        text = " ".join(paragraph_text(p_elem).split()).casefold()
        if not text:
            continue
        if contains:
            matched = needle_norm in text
        else:
            matched = text == needle_norm
        if not matched:
            continue
        if headings_only:
            sname = style_by_elem.get(p_elem, "")
            if not (
                sname.startswith("Heading")
                or sname.startswith("LV_Chapter")
                or sname.startswith("LV_Heading")
                or sname.startswith("LV_Appendix")
                or sname in ("TOC Heading", "Title")
            ):
                continue
            # Tránh khớp nhầm tiêu đề chương chứa cụm (vd. TỔNG QUAN TÀI LIỆU)
            if needle_norm == "tài liệu tham khảo" and not text.startswith("tài liệu tham khảo"):
                continue
        return p_elem
    return None


def insert_section_break_before(target_p, sect_props_builder) -> None:
    new_p = OxmlElement("w:p")
    pPr = OxmlElement("w:pPr")
    sectPr = OxmlElement("w:sectPr")
    sect_props_builder(sectPr)
    pPr.append(sectPr)
    new_p.append(pPr)
    target_p.addprevious(new_p)


def base_sectPr_from_config(sectPr, page: dict) -> None:
    pgSz = OxmlElement("w:pgSz")
    pgSz.set(qn("w:w"), "11906")
    pgSz.set(qn("w:h"), "16838")
    sectPr.append(pgSz)

    def twips_cm(c: float) -> str:
        return str(int(round(c * 567)))

    pgMar = OxmlElement("w:pgMar")
    pgMar.set(qn("w:top"), twips_cm(page["margin_top_cm"]))
    pgMar.set(qn("w:right"), twips_cm(page["margin_right_cm"]))
    pgMar.set(qn("w:bottom"), twips_cm(page["margin_bottom_cm"]))
    pgMar.set(qn("w:left"), twips_cm(page["margin_left_cm"]))
    pgMar.set(qn("w:header"), "720")
    pgMar.set(qn("w:footer"), "720")
    pgMar.set(qn("w:gutter"), twips_cm(page.get("binding_gutter_cm") or 0))
    sectPr.append(pgMar)


def style_exists(doc: Document, name: str) -> bool:
    try:
        _ = doc.styles[name]
        return True
    except KeyError:
        return False


def set_page_break_before(p) -> None:
    pPr = p._p.get_or_add_pPr()
    pb = pPr.find(qn("w:pageBreakBefore"))
    if pb is None:
        pb = OxmlElement("w:pageBreakBefore")
        pPr.append(pb)
    pb.set(qn("w:val"), "true")


def is_major_heading_paragraph(p) -> bool:
    """Chỉ ngắt trang trước heading cấp chương (H1), không áp H2/H3 hay dòng mục lục."""
    try:
        sname = p.style.name if p.style else ""
    except Exception:
        sname = ""
    if not sname:
        return False
    if sname in ("TOC Heading", "Title"):
        return True
    if sname in ("LV_Chapter", "LV_Appendix_Title", "Heading 1", "LV_Heading_1"):
        return True
    # Pandoc có thể để Heading 1 chưa map
    if sname.startswith("Heading 1"):
        return True
    return False


def apply_major_page_breaks(doc: Document) -> int:
    n = 0
    first = True
    for p in doc.paragraphs:
        text = (p.text or "").strip()
        if not text:
            continue
        upper = text.upper()
        is_major = any(upper.startswith(pref) for pref in MAJOR_PAGE_BREAK_PREFIXES)
        # Dòng mục lục dạng "- CHƯƠNG…" / "• DANH MỤC…" không phải heading
        if is_major and not is_major_heading_paragraph(p):
            first = False
            continue
        if is_major:
            if first and upper.startswith("SỞ Y TẾ"):
                first = False
                continue
            # skip absolute first content of cover
            if first:
                first = False
                if not upper.startswith(
                    ("PHỤ BÌA", "LỜI", "MỤC", "DANH", "ĐẶT", "CHƯƠNG", "KẾT", "TÀI", "PHỤ")
                ):
                    continue
            set_page_break_before(p)
            n += 1
            first = False
        else:
            first = False
    return n


def map_styles(doc: Document, style_map: dict) -> int:
    count = 0
    for p in doc.paragraphs:
        try:
            sname = p.style.name if p.style else None
        except Exception:
            continue
        if not sname:
            continue
        target = style_map.get(sname)
        text = (p.text or "").strip()
        upper = text.upper()
        if sname.startswith("Heading 1") or (target == "LV_Heading_1"):
            if upper.startswith("PHỤ LỤC") or upper.startswith("PHU LUC"):
                target = "LV_Appendix_Title"
            elif upper.startswith("CHƯƠNG") or upper.startswith("CHUONG"):
                target = "LV_Chapter"
            elif upper.startswith("ĐẶT VẤN ĐỀ") or upper.startswith("KẾT LUẬN") or upper.startswith("DANH MỤC") or upper.startswith("MỤC LỤC") or upper.startswith("LỜI") or upper.startswith("PHỤ BÌA") or upper.startswith("TÀI LIỆU THAM KHẢO"):
                target = "LV_Chapter"
            elif not target:
                target = "LV_Heading_1"
        if not target:
            continue
        if not style_exists(doc, target):
            continue
        p.style = doc.styles[target]
        if target in ("LV_Chapter", "LV_Appendix_Title"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        count += 1

    for table in doc.tables:
        for ri, row in enumerate(table.rows):
            for cell in row.cells:
                for p in cell.paragraphs:
                    target = "LV_Table_Header" if ri == 0 else "LV_Table_Body"
                    if style_exists(doc, target):
                        try:
                            p.style = doc.styles[target]
                            count += 1
                        except Exception:
                            pass
    return count


def _set_keep_next_pPr(pPr) -> None:
    kn = pPr.find(qn("w:keepNext"))
    if kn is None:
        kn = OxmlElement("w:keepNext")
        pPr.append(kn)
    kn.set(qn("w:val"), "true")


def _set_keep_next_elem(p_elem) -> None:
    pPr = p_elem.find(qn("w:pPr"))
    if pPr is None:
        pPr = OxmlElement("w:pPr")
        p_elem.insert(0, pPr)
    _set_keep_next_pPr(pPr)


def _set_paragraph_jc(p, val: str) -> None:
    pPr = p._p.get_or_add_pPr()
    jc = pPr.find(qn("w:jc"))
    if jc is None:
        jc = OxmlElement("w:jc")
        pPr.append(jc)
    jc.set(qn("w:val"), val)


def _set_cell_valign(tc, val: str = "center") -> None:
    tcPr = tc.find(qn("w:tcPr"))
    if tcPr is None:
        tcPr = OxmlElement("w:tcPr")
        tc.insert(0, tcPr)
    vAlign = tcPr.find(qn("w:vAlign"))
    if vAlign is None:
        vAlign = OxmlElement("w:vAlign")
        tcPr.append(vAlign)
    vAlign.set(qn("w:val"), val)


def _set_tc_width(tc, dxa: int) -> None:
    tcPr = tc.find(qn("w:tcPr"))
    if tcPr is None:
        tcPr = OxmlElement("w:tcPr")
        tc.insert(0, tcPr)
    tcW = tcPr.find(qn("w:tcW"))
    if tcW is None:
        tcW = OxmlElement("w:tcW")
        tcPr.append(tcW)
    tcW.set(qn("w:w"), str(int(dxa)))
    tcW.set(qn("w:type"), "dxa")


def _cm_to_dxa(cm: float) -> int:
    return int(round(float(cm) * 567))


def _text_width_dxa(page: dict) -> int:
    text_w_cm = 21.0 - float(page["margin_left_cm"]) - float(page["margin_right_cm"])
    return _cm_to_dxa(text_w_cm)


def _cell_plain_text(cell) -> str:
    return " ".join((p.text or "").strip() for p in cell.paragraphs).strip()


def _is_numeric_cell(text: str) -> bool:
    """Ô ngắn kiểu n / % / (n %) — không gồm câu mô tả thống kê dài."""
    t = (text or "").strip()
    if not t:
        return True
    if t in ("-", "–", "—", "−"):
        return True
    if len(t) > 36:
        return False
    if re.fullmatch(r"\d+([.,]\d+)?%?", t):
        return True
    if re.fullmatch(r"\d+\s*\(\s*\d+([.,]\d+)?%?\s*\)", t):
        return True
    if re.fullmatch(r"\d+\s*/\s*\d+", t):
        return True
    if re.fullmatch(r"\d+([.,]\d+)?\s*[–-]\s*\d+([.,]\d+)?", t):
        return True
    if re.fullmatch(r"\d+([.,]\d+)?\s*±\s*\d+([.,]\d+)?", t):
        return True
    # Ít chữ cái liên tiếp (≥4) → nghiêng về số
    if re.search(r"\d", t) and not re.search(r"[A-Za-zÀ-ỹ]{4,}", t):
        return True
    return False


def _header_suggests_numeric(header: str) -> bool:
    h = (header or "").strip().lower()
    if not h:
        return False
    if h in ("n", "%", "p", "nr", "or", "rr", "hr", "ktc 95%", "ktc95%", "n/n", "mẫu số"):
        return True
    if re.fullmatch(r"n\s*(\(.*\))?", h):
        return True
    if re.fullmatch(r"%(\s*\(.*\))?", h):
        return True
    if h in ("n đánh giá được", "n bên đánh giá được", "n biến cố", "n/n (%)", "n/n(%)"):
        return True
    if h.startswith("ktc"):
        return True
    if "n/n" in h or h.endswith(", %") or h.endswith("%"):
        return True
    if "p-value" in h or h == "p value":
        return True
    return False


def _header_suggests_summary(header: str) -> bool:
    h = (header or "").strip().lower()
    if not h:
        return False
    return any(
        key in h
        for key in (
            "tóm tắt",
            "tuổi",
            "cỡ sỏi",
            "số ngày",
            "thay đổi cỡ",
            "khoảng tứ phân vị",
        )
    )


def _detect_numeric_columns(table, *, force_col0_text: bool = True) -> list[bool]:
    rows = list(table.rows)
    if not rows:
        return []
    n_cols = len(rows[0].cells)
    flags: list[bool] = []
    for ci in range(n_cols):
        if force_col0_text and ci == 0:
            flags.append(False)
            continue
        hdr = _cell_plain_text(rows[0].cells[ci]) if ci < len(rows[0].cells) else ""
        if _header_suggests_summary(hdr):
            flags.append(False)
            continue
        body_vals = []
        for ri, row in enumerate(rows):
            if ri == 0:
                continue
            if ci >= len(row.cells):
                continue
            body_vals.append(_cell_plain_text(row.cells[ci]))
        nonempty = [v for v in body_vals if v]
        if not nonempty:
            flags.append(_header_suggests_numeric(hdr))
            continue
        if _header_suggests_summary(hdr):
            flags.append(False)
            continue
        # Cột tóm tắt dài giữ cột chữ, trừ khi toàn ô là số / n/N / KTC ngắn.
        if any(len(v) > 48 for v in nonempty) and not all(_is_numeric_cell(v) for v in nonempty):
            flags.append(False)
            continue
        ok = sum(1 for v in nonempty if _is_numeric_cell(v))
        ratio = ok / len(nonempty)
        if _header_suggests_numeric(hdr):
            flags.append(ratio >= 0.6)
        else:
            flags.append(ratio >= 0.75)
    return flags


def _numeric_col_width_dxa(table, col_idx: int, table_cfg: dict) -> int:
    base = float(table_cfg.get("numeric_col_width_cm", 1.8))
    vmax = float(table_cfg.get("numeric_col_width_max_cm", 2.4))
    max_len = 0
    for row in table.rows:
        if col_idx >= len(row.cells):
            continue
        max_len = max(max_len, len(_cell_plain_text(row.cells[col_idx])))
    extra = max(0, max_len - 4) * 0.12
    # Cột n/N hoặc KTC cần rộng hơn cột n/% thuần.
    if max_len >= 9:
        vmax = max(vmax, float(table_cfg.get("numeric_col_width_range_cm", 3.2)))
    cm = min(vmax, max(base, base + extra))
    return _cm_to_dxa(cm)


def _row_tc_list(tr):
    return tr.findall(qn("w:tc"))


def _apply_research_table_grid(table, page: dict, table_cfg: dict, numeric_flags: list[bool]) -> None:
    tbl = table._tbl
    tblPr = tbl.tblPr
    if tblPr is None:
        tblPr = OxmlElement("w:tblPr")
        tbl.insert(0, tblPr)

    total = _text_width_dxa(page)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:w"), str(total))
    tblW.set(qn("w:type"), "dxa")

    layout = tblPr.find(qn("w:tblLayout"))
    if layout is None:
        layout = OxmlElement("w:tblLayout")
        tblPr.append(layout)
    layout.set(qn("w:type"), table_cfg.get("tbl_layout") or "fixed")

    n_cols = len(numeric_flags)
    if n_cols == 0:
        return

    widths = [0] * n_cols
    numeric_sum = 0
    text_idxs = []
    for ci, is_num in enumerate(numeric_flags):
        if is_num:
            w = _numeric_col_width_dxa(table, ci, table_cfg)
            widths[ci] = w
            numeric_sum += w
        else:
            text_idxs.append(ci)

    remain = max(total - numeric_sum, 0)
    if numeric_sum >= total and n_cols:
        # Cột số chiếm hết → chia đều toàn bảng
        each = total // n_cols
        widths = [each] * n_cols
        widths[-1] = total - each * (n_cols - 1)
    elif not text_idxs:
        each = total // n_cols
        widths = [each] * n_cols
        widths[-1] = total - each * (n_cols - 1)
    else:
        # Phần còn lại chia theo header + độ dài nội dung; sàn cột 0 (nhãn nhóm)
        weights = []
        for ci in text_idxs:
            hdr = _cell_plain_text(table.rows[0].cells[ci]) if table.rows else ""
            body_lens = [
                len(_cell_plain_text(row.cells[ci]))
                for row in list(table.rows)[1:]
                if ci < len(row.cells)
            ]
            avg_body = (sum(body_lens) / len(body_lens)) if body_lens else 0.0
            max_body = float(max(body_lens)) if body_lens else 0.0
            w = max(len(hdr), 6) + max_body * 0.4 + avg_body * 0.3
            if ci == 0:
                w = max(w, 22.0)
            weights.append(w)
        wsum = sum(weights) or 1.0
        assigned = 0
        for i, ci in enumerate(text_idxs):
            if i == len(text_idxs) - 1:
                widths[ci] = max(remain - assigned, 200)
            else:
                w = int(remain * weights[i] / wsum)
                widths[ci] = max(w, 200)
                assigned += widths[ci]
        # Đảm bảo cột 1 (index 0) ≥ ~2 cm nếu còn là cột chữ
        min_c0 = _cm_to_dxa(2.0)
        if 0 in text_idxs and widths[0] < min_c0 and remain >= min_c0:
            need = min_c0 - widths[0]
            # lấy từ cột chữ rộng nhất khác 0
            donors = [ci for ci in text_idxs if ci != 0]
            if donors:
                donor = max(donors, key=lambda c: widths[c])
                take = min(need, max(widths[donor] - 200, 0))
                widths[donor] -= take
                widths[0] += take

    tblGrid = tbl.find(qn("w:tblGrid"))
    if tblGrid is not None:
        tbl.remove(tblGrid)
    tblGrid = OxmlElement("w:tblGrid")
    for w in widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(int(w)))
        tblGrid.append(gc)
    tblPr_index = list(tbl).index(tblPr)
    tbl.insert(tblPr_index + 1, tblGrid)

    for tr in tbl.findall(qn("w:tr")):
        for ci, tc in enumerate(_row_tc_list(tr)):
            if ci < len(widths):
                _set_tc_width(tc, widths[ci])


def _merge_same_col1(table) -> None:
    rows = list(table.rows)
    if len(rows) < 3:
        return
    i = 1
    while i < len(rows):
        if not rows[i].cells:
            i += 1
            continue
        text = _cell_plain_text(rows[i].cells[0])
        if not text:
            i += 1
            continue
        j = i + 1
        while j < len(rows) and rows[j].cells and _cell_plain_text(rows[j].cells[0]) == text:
            j += 1
        if j - i >= 2:
            for k in range(i, j):
                tc = rows[k].cells[0]._tc
                tcPr = tc.find(qn("w:tcPr"))
                if tcPr is None:
                    tcPr = OxmlElement("w:tcPr")
                    tc.insert(0, tcPr)
                for old in tcPr.findall(qn("w:vMerge")):
                    tcPr.remove(old)
                vm = OxmlElement("w:vMerge")
                if k == i:
                    vm.set(qn("w:val"), "restart")
                else:
                    vm.set(qn("w:val"), "continue")
                    for p in rows[k].cells[0].paragraphs:
                        for run in p.runs:
                            run.text = ""
                        if not p.runs:
                            # xóa text nodes còn lại
                            for t in p._p.findall(".//" + qn("w:t")):
                                t.text = ""
                tcPr.append(vm)
        i = j


def _is_caption_keep_stop(text: str) -> bool:
    """Dừng chuỗi keep caption→bảng khi gặp caption/heading mới (không phải ghi chú)."""
    t = (text or "").strip()
    if not t:
        return False
    clean = t.lstrip("*_ ").strip()
    if clean.startswith("Bảng ") or clean.startswith("Hình "):
        return True
    if t.startswith("**Bảng") or t.startswith("**Hình"):
        return True
    upper = t.upper()
    for pref in (
        "CHƯƠNG",
        "ĐẶT VẤN ĐỀ",
        "KẾT LUẬN",
        "KHUYẾN NGHỊ",
        "KIẾN NGHỊ",
        "TÀI LIỆU THAM KHẢO",
        "PHỤ LỤC",
        "DANH MỤC",
        "MỤC LỤC",
        "LỜI CAM ĐOAN",
        "LỜI CẢM ƠN",
    ):
        if upper.startswith(pref):
            return True
    return False


def keep_research_table_captions(doc: Document) -> None:
    """Caption Bảng + mọi đoạn cầu nối tới w:tbl: keepNext; căn giữa title."""
    body = list(doc.element.body)
    for i, child in enumerate(body):
        if child.tag != qn("w:p"):
            continue
        text = _paragraph_plain_text(child)
        clean = text.lstrip("*_ ").strip()
        if not (clean.startswith("Bảng ") or text.startswith("**Bảng")):
            continue
        # Style + center
        pPr = child.find(qn("w:pPr"))
        if pPr is None:
            pPr = OxmlElement("w:pPr")
            child.insert(0, pPr)
        if style_exists(doc, "LV_Table_Title"):
            pStyle = pPr.find(qn("w:pStyle"))
            if pStyle is None:
                pStyle = OxmlElement("w:pStyle")
                pPr.insert(0, pStyle)
            pStyle.set(qn("w:val"), doc.styles["LV_Table_Title"].style_id)
        jc = pPr.find(qn("w:jc"))
        if jc is None:
            jc = OxmlElement("w:jc")
            pPr.append(jc)
        jc.set(qn("w:val"), "center")

        j = i
        while j < len(body):
            el = body[j]
            if el.tag == qn("w:tbl"):
                break
            if el.tag == qn("w:p"):
                t = _paragraph_plain_text(el)
                if j > i and _is_caption_keep_stop(t):
                    break
                _set_keep_next_elem(el)
            j += 1


def space_after_research_tables(doc: Document, skip_tbls: set, space_pt: float) -> None:
    if space_pt <= 0:
        return
    before_twips = str(int(round(float(space_pt) * 20)))
    body = list(doc.element.body)
    for i, child in enumerate(body):
        if child.tag != qn("w:tbl"):
            continue
        if id(child) in skip_tbls:
            continue
        if i + 1 >= len(body):
            continue
        nxt = body[i + 1]
        if nxt.tag != qn("w:p"):
            continue
        pPr = nxt.find(qn("w:pPr"))
        if pPr is None:
            pPr = OxmlElement("w:pPr")
            nxt.insert(0, pPr)
        sp = pPr.find(qn("w:spacing"))
        if sp is None:
            sp = OxmlElement("w:spacing")
            pPr.append(sp)
        cur = sp.get(qn("w:before"))
        if cur is not None and int(cur) >= int(before_twips):
            continue
        sp.set(qn("w:before"), before_twips)


def apply_keep_and_widow(doc: Document, cfg: dict) -> None:
    widows = cfg.get("widows") or {}
    keep = bool(widows.get("keep_with_next_headings", True))
    widow = bool(widows.get("widow_control", True))
    keep_caption = bool(widows.get("keep_caption_with_table", True))
    heading_prefixes = ("LV_Heading", "LV_Chapter", "LV_Appendix", "Heading", "LV_Table_Title", "LV_Figure_Title")
    paragraphs = list(doc.paragraphs)
    for idx, p in enumerate(paragraphs):
        try:
            sname = p.style.name if p.style else ""
        except Exception:
            sname = ""
        text = (p.text or "").strip()
        pPr = p._p.get_or_add_pPr()
        if widow:
            wc = pPr.find(qn("w:widowControl"))
            if wc is None:
                wc = OxmlElement("w:widowControl")
                pPr.append(wc)
            wc.set(qn("w:val"), "true")
        if keep and any(sname.startswith(pref) for pref in heading_prefixes):
            _set_keep_next_pPr(pPr)
        if keep_caption and (
            text.startswith("Hình ")
            or text.startswith("*Hình ")
            or text.startswith("**Hình")
        ):
            if style_exists(doc, "LV_Figure_Title") and (
                text.startswith("Hình") or text.startswith("*Hình")
            ):
                p.style = doc.styles["LV_Figure_Title"]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # Hình phía trên chú thích: keep hình với caption sau
        if idx + 1 < len(paragraphs):
            nxt = (paragraphs[idx + 1].text or "").strip()
            has_drawing = bool(p._p.findall(".//" + qn("w:drawing"))) or bool(
                p._p.findall(".//" + qn("a:blip"))
            )
            if has_drawing and (nxt.startswith("Hình") or nxt.startswith("*Hình")):
                _set_keep_next_pPr(pPr)

    if keep_caption:
        keep_research_table_captions(doc)


def format_tables(doc: Document, table_cfg: dict, page: dict) -> None:
    border_val = table_cfg.get("border_val", "single")
    border_sz = str(table_cfg.get("border_sz", 4))
    cant_split = bool(table_cfg.get("cant_split_rows", True))
    header_bold = bool(table_cfg.get("header_bold", True))
    row_h = table_cfg.get("uniform_row_height_twips")
    merge_col1 = bool(table_cfg.get("merge_same_col1", True))
    numeric_center = bool(table_cfg.get("numeric_center", True))
    valign_center = bool(table_cfg.get("valign_center", True))
    keep_together = bool(table_cfg.get("prefer_keep_table_together", True))
    width_mode = table_cfg.get("width_mode") or "window"

    skip_tbls = set(id(t) for t in iter_front_list_of_object_tables(doc))
    skip_tbls.update(id(t) for t in iter_abbrev_glossary_tables(doc))

    for table in doc.tables:
        if id(table._tbl) in skip_tbls:
            continue
        tbl = table._tbl
        tblPr = tbl.tblPr
        if tblPr is None:
            tblPr = OxmlElement("w:tblPr")
            tbl.insert(0, tblPr)
        borders = tblPr.find(qn("w:tblBorders"))
        if borders is None:
            borders = OxmlElement("w:tblBorders")
            tblPr.append(borders)
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = borders.find(qn(f"w:{edge}"))
            if el is None:
                el = OxmlElement(f"w:{edge}")
                borders.append(el)
            el.set(qn("w:val"), border_val)
            el.set(qn("w:sz"), border_sz)
            el.set(qn("w:color"), "000000")
            el.set(qn("w:space"), "0")

        numeric_flags = _detect_numeric_columns(table, force_col0_text=True)
        if width_mode == "window" and numeric_flags:
            _apply_research_table_grid(table, page, table_cfg, numeric_flags)

        n_rows = len(table.rows)
        for ri, row in enumerate(table.rows):
            tr = row._tr
            trPr = tr.get_or_add_trPr()
            if cant_split:
                cs = trPr.find(qn("w:cantSplit"))
                if cs is None:
                    cs = OxmlElement("w:cantSplit")
                    trPr.append(cs)
            if row_h:
                trHeight = trPr.find(qn("w:trHeight"))
                if trHeight is None:
                    trHeight = OxmlElement("w:trHeight")
                    trPr.append(trHeight)
                trHeight.set(qn("w:val"), str(int(row_h)))
                trHeight.set(qn("w:hRule"), "atLeast")
            if ri == 0:
                th = trPr.find(qn("w:tblHeader"))
                if th is None:
                    th = OxmlElement("w:tblHeader")
                    trPr.append(th)
                if header_bold:
                    for cell in row.cells:
                        for p in cell.paragraphs:
                            for run in p.runs:
                                run.bold = True

            for ci, cell in enumerate(row.cells):
                tc = cell._tc
                if valign_center:
                    _set_cell_valign(tc, "center")
                is_num = ci < len(numeric_flags) and numeric_flags[ci]
                for p in cell.paragraphs:
                    if ri == 0 or (numeric_center and is_num):
                        _set_paragraph_jc(p, "center")
                    if keep_together and ri < n_rows - 1:
                        _set_keep_next_pPr(p._p.get_or_add_pPr())

        if merge_col1:
            _merge_same_col1(table)

    space_pt = float(table_cfg.get("space_after_table_pt") or 0)
    space_after_research_tables(doc, skip_tbls, space_pt)


FRONT_LIST_OF_OBJECT_HEADINGS = (
    "DANH MỤC BẢNG",
    "DANH MỤC HÌNH ẢNH",
    "DANH MỤC BIỂU ĐỒ",
)


def _paragraph_plain_text(p_elem) -> str:
    return "".join(t.text or "" for t in p_elem.findall(".//" + qn("w:t"))).strip()


def iter_front_list_of_object_tables(doc: Document):
    """Bảng ngay sau heading DANH MỤC BẢNG / HÌNH ẢNH / BIỂU ĐỒ."""
    active = False
    for child in doc.element.body:
        if child.tag == qn("w:p"):
            upper = _paragraph_plain_text(child).upper()
            if any(upper.startswith(h) for h in FRONT_LIST_OF_OBJECT_HEADINGS):
                active = True
                continue
            if upper.startswith("DANH MỤC CHỮ") or upper.startswith("ĐẶT VẤN ĐỀ") or upper.startswith(
                "CHƯƠNG"
            ):
                active = False
            continue
        if child.tag == qn("w:tbl") and active:
            yield child


def format_front_list_tables(doc: Document, page: dict) -> int:
    """Danh mục bảng/hình/biểu đồ: 2 cột, không viền, không tiêu đề, cột trang hẹp."""
    text_w_cm = 21.0 - float(page["margin_left_cm"]) - float(page["margin_right_cm"])
    col2_cm = 1.8
    col1_cm = max(text_w_cm - col2_cm, 8.0)
    col1_dxa = str(int(col1_cm * 567))
    col2_dxa = str(int(col2_cm * 567))
    total_dxa = str(int(text_w_cm * 567))
    n = 0

    for tbl in iter_front_list_of_object_tables(doc):
        tblPr = tbl.find(qn("w:tblPr"))
        if tblPr is None:
            tblPr = OxmlElement("w:tblPr")
            tbl.insert(0, tblPr)

        tblW = tblPr.find(qn("w:tblW"))
        if tblW is None:
            tblW = OxmlElement("w:tblW")
            tblPr.append(tblW)
        tblW.set(qn("w:w"), total_dxa)
        tblW.set(qn("w:type"), "dxa")

        layout = tblPr.find(qn("w:tblLayout"))
        if layout is None:
            layout = OxmlElement("w:tblLayout")
            tblPr.append(layout)
        layout.set(qn("w:type"), "fixed")

        borders = tblPr.find(qn("w:tblBorders"))
        if borders is not None:
            tblPr.remove(borders)
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = OxmlElement(f"w:{edge}")
            el.set(qn("w:val"), "nil")
            el.set(qn("w:sz"), "0")
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), "auto")
            borders.append(el)
        tblPr.append(borders)

        tblGrid = tbl.find(qn("w:tblGrid"))
        if tblGrid is not None:
            tbl.remove(tblGrid)
        tblGrid = OxmlElement("w:tblGrid")
        for w in (col1_dxa, col2_dxa):
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), w)
            tblGrid.append(gc)
        # insert after tblPr
        tblPr_index = list(tbl).index(tblPr)
        tbl.insert(tblPr_index + 1, tblGrid)

        for ri, tr in enumerate(tbl.findall(qn("w:tr"))):
            trPr = tr.find(qn("w:trPr"))
            if trPr is not None:
                th = trPr.find(qn("w:tblHeader"))
                if th is not None:
                    trPr.remove(th)

            cells = tr.findall(qn("w:tc"))
            widths = (col1_dxa, col2_dxa)
            aligns = ("both", "center")
            for ci, tc in enumerate(cells[:2]):
                tcPr = tc.find(qn("w:tcPr"))
                if tcPr is None:
                    tcPr = OxmlElement("w:tcPr")
                    tc.insert(0, tcPr)
                tcW = tcPr.find(qn("w:tcW"))
                if tcW is None:
                    tcW = OxmlElement("w:tcW")
                    tcPr.append(tcW)
                tcW.set(qn("w:w"), widths[ci])
                tcW.set(qn("w:type"), "dxa")
                vAlign = tcPr.find(qn("w:vAlign"))
                if vAlign is None:
                    vAlign = OxmlElement("w:vAlign")
                    tcPr.append(vAlign)
                vAlign.set(qn("w:val"), "center")

                for p in tc.findall(qn("w:p")):
                    pPr = p.find(qn("w:pPr"))
                    if pPr is None:
                        pPr = OxmlElement("w:pPr")
                        p.insert(0, pPr)
                    # Bỏ style bảng nghiên cứu nếu có
                    pStyle = pPr.find(qn("w:pStyle"))
                    if pStyle is not None:
                        pPr.remove(pStyle)
                    if style_exists(doc, "LV_Body_NoIndent"):
                        pStyle = OxmlElement("w:pStyle")
                        pStyle.set(qn("w:val"), doc.styles["LV_Body_NoIndent"].style_id)
                        pPr.insert(0, pStyle)

                    jc = pPr.find(qn("w:jc"))
                    if jc is None:
                        jc = OxmlElement("w:jc")
                        pPr.append(jc)
                    jc.set(qn("w:val"), aligns[ci])

                    ind = pPr.find(qn("w:ind"))
                    if ind is not None:
                        pPr.remove(ind)
                    ind = OxmlElement("w:ind")
                    ind.set(qn("w:firstLine"), "0")
                    ind.set(qn("w:left"), "0")
                    pPr.append(ind)

                    for r in p.findall(qn("w:r")):
                        rPr = r.find(qn("w:rPr"))
                        if rPr is None:
                            continue
                        for tag in ("w:b", "w:bCs"):
                            b = rPr.find(qn(tag))
                            if b is not None:
                                rPr.remove(b)
        n += 1
    return n


def iter_abbrev_glossary_tables(doc: Document):
    """Bảng glossary ngay sau DANH MỤC CHỮ VIẾT TẮT."""
    active = False
    for child in doc.element.body:
        if child.tag == qn("w:p"):
            upper = _paragraph_plain_text(child).upper()
            if upper.startswith("DANH MỤC CHỮ VIẾT TẮT"):
                active = True
                continue
            if any(upper.startswith(h) for h in FRONT_LIST_OF_OBJECT_HEADINGS) or upper.startswith(
                "ĐẶT VẤN ĐỀ"
            ):
                active = False
            continue
        if child.tag == qn("w:tbl") and active:
            yield child
            active = False


def format_abbrev_glossary_table(doc: Document, page: dict) -> int:
    """Cân cột VT hẹp; EN/VI rộng hơn; tiêu đề căn giữa–giữa."""
    text_w_cm = 21.0 - float(page["margin_left_cm"]) - float(page["margin_right_cm"])
    # Cột 1 (viết tắt) hẹp; hai cột thuật ngữ chia phần còn lại
    col1_cm = 2.4
    rest = text_w_cm - col1_cm
    col2_cm = rest * 0.48
    col3_cm = rest - col2_cm
    widths = [str(int(c * 567)) for c in (col1_cm, col2_cm, col3_cm)]
    total_dxa = str(int(text_w_cm * 567))
    n = 0

    for tbl in iter_abbrev_glossary_tables(doc):
        tblPr = tbl.find(qn("w:tblPr"))
        if tblPr is None:
            tblPr = OxmlElement("w:tblPr")
            tbl.insert(0, tblPr)
        tblW = tblPr.find(qn("w:tblW"))
        if tblW is None:
            tblW = OxmlElement("w:tblW")
            tblPr.append(tblW)
        tblW.set(qn("w:w"), total_dxa)
        tblW.set(qn("w:type"), "dxa")
        layout = tblPr.find(qn("w:tblLayout"))
        if layout is None:
            layout = OxmlElement("w:tblLayout")
            tblPr.append(layout)
        layout.set(qn("w:type"), "fixed")

        tblGrid = tbl.find(qn("w:tblGrid"))
        if tblGrid is not None:
            tbl.remove(tblGrid)
        tblGrid = OxmlElement("w:tblGrid")
        for w in widths:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), w)
            tblGrid.append(gc)
        tbl.insert(list(tbl).index(tblPr) + 1, tblGrid)

        for ri, tr in enumerate(tbl.findall(qn("w:tr"))):
            cells = tr.findall(qn("w:tc"))
            for ci, tc in enumerate(cells[:3]):
                tcPr = tc.find(qn("w:tcPr"))
                if tcPr is None:
                    tcPr = OxmlElement("w:tcPr")
                    tc.insert(0, tcPr)
                tcW = tcPr.find(qn("w:tcW"))
                if tcW is None:
                    tcW = OxmlElement("w:tcW")
                    tcPr.append(tcW)
                tcW.set(qn("w:w"), widths[ci])
                tcW.set(qn("w:type"), "dxa")
                vAlign = tcPr.find(qn("w:vAlign"))
                if vAlign is None:
                    vAlign = OxmlElement("w:vAlign")
                    tcPr.append(vAlign)
                vAlign.set(qn("w:val"), "center")

                for p in tc.findall(qn("w:p")):
                    pPr = p.find(qn("w:pPr"))
                    if pPr is None:
                        pPr = OxmlElement("w:pPr")
                        p.insert(0, pPr)
                    jc = pPr.find(qn("w:jc"))
                    if jc is None:
                        jc = OxmlElement("w:jc")
                        pPr.append(jc)
                    # Hàng tiêu đề: cả 3 cột giữa; thân: VT giữa, EN/VI trái
                    if ri == 0:
                        jc.set(qn("w:val"), "center")
                    elif ci == 0:
                        jc.set(qn("w:val"), "center")
                    else:
                        jc.set(qn("w:val"), "left")
        n += 1
    return n


def paragraph_has_drawing(p) -> bool:
    return bool(p._p.findall(".//" + qn("w:drawing")))


def pin_paragraph_to_margin_bottom(p) -> None:
    """Ghim đoạn (HÀ NỘI - năm) giữa-đáy hộp lề trang bìa."""
    pPr = p._p.get_or_add_pPr()
    existing = pPr.find(qn("w:framePr"))
    if existing is not None:
        pPr.remove(existing)
    frame = OxmlElement("w:framePr")
    frame.set(qn("w:wrap"), "around")
    frame.set(qn("w:vAnchor"), "margin")
    frame.set(qn("w:hAnchor"), "margin")
    frame.set(qn("w:yAlign"), "bottom")
    frame.set(qn("w:xAlign"), "center")
    pPr.append(frame)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def cm_to_pt(c: float) -> float:
    return float(c) * 72 / 2.54


def add_cover_frame_shape(section, cover_cfg: dict) -> None:
    """Hai hình chữ nhật VML: ngoài đậm, trong mỏng — bám lề khung bìa."""
    fr = cover_frame_page(cover_cfg)
    left = cm_to_pt(fr["margin_left_cm"])
    top = cm_to_pt(fr["margin_top_cm"])
    width = cm_to_pt(21.0 - fr["margin_left_cm"] - fr["margin_right_cm"])
    height = cm_to_pt(29.7 - fr["margin_top_cm"] - fr["margin_bottom_cm"])
    outer_pt = float(cover_cfg.get("border_outer_pt", 2.25))
    inner_pt = float(cover_cfg.get("border_inner_pt", 0.75))
    gap = float(cover_cfg.get("border_gap_pt", 3.0))
    inner_left = left + gap
    inner_top = top + gap
    inner_w = max(width - 2 * gap, 10)
    inner_h = max(height - 2 * gap, 10)
    from docx.oxml import parse_xml

    header = section.header
    header.is_linked_to_previous = False
    clear_hf(header)
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def vrect(ml: float, mt: float, w: float, h: float, weight: float) -> str:
        return (
            "<w:pict>"
            "<v:rect style=\"position:absolute;"
            "mso-position-horizontal-relative:page;"
            "mso-position-vertical-relative:page;"
            f"margin-left:{ml:.2f}pt;margin-top:{mt:.2f}pt;"
            f"width:{w:.2f}pt;height:{h:.2f}pt;"
            "z-index:-1\" filled=\"false\" stroked=\"true\" "
            f"strokecolor=\"black\" strokeweight=\"{weight:.2f}pt\"/>"
            "</w:pict>"
        )

    xml = (
        '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:v="urn:schemas-microsoft-com:vml">'
        + vrect(left, top, width, height, outer_pt)
        + vrect(inner_left, inner_top, inner_w, inner_h, inner_pt)
        + "</w:r>"
    )
    p._p.append(parse_xml(xml))


def apply_cover_border(sectPr, cover_cfg: dict, page: dict) -> None:
    if not cover_cfg.get("page_border", True):
        clear_page_borders(sectPr)
        return
    offset = cover_cfg.get("border_offset_from", "page")
    space_by_edge = None
    if offset == "page":
        space_by_edge = {
            "top": int(round(cm_to_pt(page["margin_top_cm"]))),
            "bottom": int(round(cm_to_pt(page["margin_bottom_cm"]))),
            "left": int(round(cm_to_pt(page["margin_left_cm"]))),
            "right": int(round(cm_to_pt(page["margin_right_cm"]))),
        }
    set_page_borders(
        sectPr,
        sz=int(cover_cfg.get("border_sz", 24)),
        space_pt=int(cover_cfg.get("border_space_pt", 6)),
        val=cover_cfg.get("border_style", "single"),
        offset_from=offset,
        space_by_edge=space_by_edge,
    )


def apply_cover_styles(doc: Document, end_marker: str) -> None:
    end = find_paragraph_elem(doc, end_marker)
    to_remove = []
    for p in doc.paragraphs:
        if end is not None and p._p is end:
            break
        text = (p.text or "").strip()
        upper = text.upper()
        has_drawing = paragraph_has_drawing(p)

        # Caption alt logo Pandoc — xóa, không in
        if text and not has_drawing and (
            upper.startswith("LOGO ") or text.lower().startswith("logo ")
        ):
            to_remove.append(p._p)
            continue

        if has_drawing:
            center_cover_drawing(doc, p)
            if not text:
                continue

        if not text:
            continue

        if len(text) > 60 and ("THOÁT VỊ" in upper or "TROCAR" in upper or "ĐÁNH GIÁ" in upper):
            if style_exists(doc, "LV_Cover_Title"):
                p.style = doc.styles["LV_Cover_Title"]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                continue
        if upper.startswith("SỞ Y TẾ"):
            if style_exists(doc, "LV_Cover_Institution"):
                p.style = doc.styles["LV_Cover_Institution"]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.bold = False
                continue
        if "BỆNH VIỆN ĐA KHOA ĐÔNG ANH" in upper and len(text) < 80:
            if style_exists(doc, "LV_Cover_Institution"):
                p.style = doc.styles["LV_Cover_Institution"]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    run.bold = True
                continue
        if "ĐỀ TÀI CƠ SỞ" in upper:
            if style_exists(doc, "LV_Cover_Metadata"):
                p.style = doc.styles["LV_Cover_Metadata"]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                continue
        if "Chủ nhiệm" in text or text.startswith("Thành viên"):
            # Khối tác giả gói bảng sau — không căn giữa từng dòng
            continue
        if text.startswith("-") or text.startswith("•") or text.startswith("–"):
            continue
        if "HÀ NỘI" in upper:
            if style_exists(doc, "LV_Cover_Metadata"):
                p.style = doc.styles["LV_Cover_Metadata"]
            pin_paragraph_to_margin_bottom(p)
            continue
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for elem in to_remove:
        parent = elem.getparent()
        if parent is not None:
            parent.remove(elem)


def center_cover_drawing(doc: Document, p) -> None:
    """Căn giữa logo: bỏ firstLine của LV_Body (gây lệch phải trên LibreOffice)."""
    if style_exists(doc, "LV_Body_NoIndent"):
        p.style = doc.styles["LV_Body_NoIndent"]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._p.get_or_add_pPr()
    ind = pPr.find(qn("w:ind"))
    if ind is not None:
        pPr.remove(ind)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:firstLine"), "0")
    ind.set(qn("w:left"), "0")
    pPr.append(ind)


def fix_cover_drawing_indent(doc: Document, end_marker: str) -> int:
    end = find_paragraph_elem(doc, end_marker)
    n = 0
    for p in doc.paragraphs:
        if end is not None and p._p is end:
            break
        if not paragraph_has_drawing(p):
            continue
        center_cover_drawing(doc, p)
        n += 1
    return n


def _cover_run(text: str, *, bold: bool = False):
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), "Times New Roman")
    rPr.append(rFonts)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "28")
    rPr.append(sz)
    szCs = OxmlElement("w:szCs")
    szCs.set(qn("w:val"), "28")
    rPr.append(szCs)
    if bold:
        b = OxmlElement("w:b")
        rPr.append(b)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def wrap_cover_author_block(doc: Document, end_marker: str, cover_cfg: dict | None = None) -> None:
    """Hai dòng căn giữa: 'Chủ nhiệm…: tên' / 'Thành viên…: A; B' — cách đề tài một khoảng."""
    cover_cfg = cover_cfg or {}
    space_before_cm = float(cover_cfg.get("author_space_before_cm") or 0.9)
    space_before_twips = str(int(space_before_cm * 567))

    end = find_paragraph_elem(doc, end_marker)
    collected = []
    collecting = False
    for p in list(doc.paragraphs):
        if end is not None and p._p is end:
            break
        text = (p.text or "").strip()
        if "Chủ nhiệm" in text:
            collecting = True
            collected.append(p)
            continue
        if not collecting:
            continue
        if "HÀ NỘI" in text.upper():
            break
        if text:
            collected.append(p)

    if not collected:
        return

    chu_name = ""
    tv_names: list[str] = []
    for p in collected:
        raw = (p.text or "").strip()
        if raw.startswith("Chủ nhiệm"):
            if ":" in raw:
                chu_name = raw.split(":", 1)[1].strip().lstrip("-•– ").strip()
            continue
        if raw.startswith("Thành viên"):
            if ":" in raw:
                rest = raw.split(":", 1)[1].strip()
                if rest:
                    for chunk in rest.replace(",", ";").split(";"):
                        name = chunk.strip().lstrip("-•– ").strip()
                        if name:
                            tv_names.append(name)
            continue
        name = raw.lstrip("-•– ").strip()
        if name:
            # Dòng list Markdown còn sót — gán CN nếu chưa có, không thì TV
            if not chu_name:
                chu_name = name
            else:
                tv_names.append(name)

    rows = [
        ("Chủ nhiệm đề tài: ", chu_name),
        ("Thành viên tham gia: ", "; ".join(tv_names)),
    ]
    if not any(name for _, name in rows):
        return

    def make_para(label: str, name: str, *, first: bool) -> "OxmlElement":
        p = OxmlElement("w:p")
        pPr = OxmlElement("w:pPr")
        pjc = OxmlElement("w:jc")
        pjc.set(qn("w:val"), "center")
        pPr.append(pjc)
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:before"), space_before_twips if first else "60")
        sp.set(qn("w:after"), "60")
        sp.set(qn("w:line"), "360")
        sp.set(qn("w:lineRule"), "auto")
        pPr.append(sp)
        ind = OxmlElement("w:ind")
        ind.set(qn("w:firstLine"), "0")
        ind.set(qn("w:left"), "0")
        pPr.append(ind)
        p.append(pPr)
        p.append(_cover_run(label, bold=True))
        if name:
            p.append(_cover_run(name, bold=False))
        return p

    anchor = collected[0]._p
    for i, (label, name) in enumerate(rows):
        anchor.addprevious(make_para(label, name, first=(i == 0)))

    for p in collected:
        parent = p._p.getparent()
        if parent is not None:
            parent.remove(p._p)


def wrap_front_signature_block(
    doc: Document,
    page: dict,
    start_marker: str,
    end_marker: str,
) -> None:
    """Khối chữ ký front matter: rộng ≥1/3 khung chữ, căn phải trang, chữ căn giữa."""
    start = find_paragraph_elem(doc, start_marker)
    end = find_paragraph_elem(doc, end_marker)
    if start is None:
        return

    collected = []
    seen_start = False
    for p in list(doc.paragraphs):
        if p._p is start:
            seen_start = True
            continue
        if not seen_start:
            continue
        if end is not None and p._p is end:
            break
        text = (p.text or "").strip()
        if not text:
            continue
        upper = text.upper()
        if (
            upper.startswith("HÀ NỘI")
            or upper.startswith("CHỦ NHIỆM")
            or upper.startswith("BS ")
            or text.startswith("Chủ nhiệm đề tài")
            or "NGUYỄN CHÚC CÔNG" in upper
        ):
            collected.append(p)

    if not collected:
        return

    text_w_cm = 21.0 - float(page["margin_left_cm"]) - float(page["margin_right_cm"])
    lines = [(p.text or "").strip() for p in collected]
    content_w_cm = max(len(t) * 0.32 for t in lines) + 0.5
    block_w_cm = max(text_w_cm / 3.0, content_w_cm)
    block_w_cm = min(block_w_cm, text_w_cm * 0.72)
    block_w_dxa = str(int(block_w_cm * 567))

    tbl = OxmlElement("w:tbl")
    tblPr = OxmlElement("w:tblPr")
    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "right")
    tblPr.append(jc)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), block_w_dxa)
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        el.set(qn("w:sz"), "0")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "auto")
        borders.append(el)
    tblPr.append(borders)
    tbl.append(tblPr)

    tblGrid = OxmlElement("w:tblGrid")
    gridCol = OxmlElement("w:gridCol")
    gridCol.set(qn("w:w"), block_w_dxa)
    tblGrid.append(gridCol)
    tbl.append(tblGrid)

    for p_src in collected:
        text = (p_src.text or "").strip()
        bold = any(bool(r.bold) for r in p_src.runs)
        if text.startswith("Chủ nhiệm"):
            bold = True
        tr = OxmlElement("w:tr")
        tc = OxmlElement("w:tc")
        tcPr = OxmlElement("w:tcPr")
        tcW = OxmlElement("w:tcW")
        tcW.set(qn("w:w"), block_w_dxa)
        tcW.set(qn("w:type"), "dxa")
        tcPr.append(tcW)
        tc.append(tcPr)
        p = OxmlElement("w:p")
        pPr = OxmlElement("w:pPr")
        pjc = OxmlElement("w:jc")
        pjc.set(qn("w:val"), "center")
        pPr.append(pjc)
        sp = OxmlElement("w:spacing")
        sp.set(qn("w:before"), "60")
        sp.set(qn("w:after"), "60")
        sp.set(qn("w:line"), "360")
        sp.set(qn("w:lineRule"), "auto")
        pPr.append(sp)
        ind = OxmlElement("w:ind")
        ind.set(qn("w:firstLine"), "0")
        ind.set(qn("w:left"), "0")
        pPr.append(ind)
        p.append(pPr)
        p.append(_cover_run(text, bold=bold))
        tc.append(p)
        tr.append(tc)
        tbl.append(tr)

    collected[0]._p.addprevious(tbl)
    for p in collected:
        parent = p._p.getparent()
        if parent is not None:
            parent.remove(p._p)


def wrap_thanks_signature_block(doc: Document, page: dict) -> None:
    """Lời cảm ơn + Lời cam đoan: cùng kiểu khối chữ ký bên phải."""
    wrap_front_signature_block(doc, page, "LỜI CẢM ƠN", "LỜI CAM ĐOAN")
    wrap_front_signature_block(doc, page, "LỜI CAM ĐOAN", "MỤC LỤC")


def process(doc: Document, cfg: dict) -> dict:
    page = cfg["page"]
    cover_cfg = cfg.get("cover") or {}
    pn_cfg = cfg.get("page_number") or {}
    style_map = cfg.get("styles") or {}
    table_cfg = cfg.get("table") or {}
    widows = cfg.get("widows") or {}

    stats = {"mapped": 0, "sections": 0, "page_breaks": 0}

    for sec in doc.sections:
        apply_margins(sec, page)

    cover_end = cover_cfg.get("end_marker") or "DANH MỤC CHỮ VIẾT TẮT"
    body_start = pn_cfg.get("start_arabic_at") or "ĐẶT VẤN ĐỀ"
    body_end = pn_cfg.get("end_arabic_before") or "TÀI LIỆU THAM KHẢO"
    decimal = pn_cfg.get("body_format") or "decimal"

    apply_cover_styles(doc, cover_end)
    stats["mapped"] = map_styles(doc, style_map)
    # map_styles có thể gắn lại LV_Body (có firstLine) → siết lại logo
    fix_cover_drawing_indent(doc, cover_end)
    apply_keep_and_widow(doc, cfg)
    format_tables(doc, table_cfg, page)
    format_front_list_tables(doc, page)
    format_abbrev_glossary_table(doc, page)
    wrap_cover_author_block(doc, cover_end, cover_cfg)
    wrap_thanks_signature_block(doc, page)
    if widows.get("page_break_before_major", True):
        stats["page_breaks"] = apply_major_page_breaks(doc)

    p_cover_end = find_paragraph_elem(doc, cover_end)
    p_body_start = find_paragraph_elem(doc, body_start)
    p_back_start = find_paragraph_elem(doc, body_end)

    cover_text = cover_text_page(cover_cfg)

    def build_cover_sectPr(sectPr):
        base_sectPr_from_config(sectPr, cover_text)
        clear_page_borders(sectPr)
        ensure_pgNumType(sectPr, None)

    def build_front_sectPr(sectPr):
        base_sectPr_from_config(sectPr, page)
        clear_page_borders(sectPr)
        ensure_pgNumType(sectPr, None)

    def build_body_sectPr(sectPr):
        base_sectPr_from_config(sectPr, page)
        clear_page_borders(sectPr)
        ensure_pgNumType(sectPr, decimal, start=1)

    # Insert from end to start
    if p_back_start is not None:
        insert_section_break_before(p_back_start, build_body_sectPr)
    if p_body_start is not None:
        insert_section_break_before(p_body_start, build_front_sectPr)
    if p_cover_end is not None:
        insert_section_break_before(p_cover_end, build_cover_sectPr)

    # Final section = back matter (no numbers)
    body_sect = doc.sections[-1]
    apply_margins(body_sect, page)
    clear_page_borders(body_sect._sectPr)
    ensure_pgNumType(body_sect._sectPr, None)

    nsec = len(doc.sections)
    stats["sections"] = nsec

    # Số trang: thân Đặt vấn đề→trước TLTK; cover/front/back (TLTK+phụ lục) không số
    pn_position = pn_cfg.get("position") or "bottom_right"
    # Expected: 0 cover, 1 front, 2 body, 3 back  (or fewer if markers missing)
    for i, sec in enumerate(doc.sections):
        if i == 0:
            apply_margins(sec, cover_text)
        else:
            apply_margins(sec, page)
        sec.header_distance = Cm(1.25)
        sec.footer_distance = Cm(1.0)
        clear_page_borders(sec._sectPr)
        show = False
        if i == 0:
            ensure_pgNumType(sec._sectPr, None)
            show = False
        elif nsec >= 4:
            if i == 2:
                ensure_pgNumType(sec._sectPr, decimal, start=1)
                show = True
            else:
                ensure_pgNumType(sec._sectPr, None)
                show = False
        elif nsec == 3:
            # cover | front | body+back merged — show numbers only if last is body-only
            if i == 2:
                ensure_pgNumType(sec._sectPr, decimal, start=1)
                show = True
            else:
                ensure_pgNumType(sec._sectPr, None)
                show = False
        else:
            if i == nsec - 1:
                ensure_pgNumType(sec._sectPr, decimal, start=1)
                show = True
            else:
                ensure_pgNumType(sec._sectPr, None)
                show = False
        configure_page_number(sec, show_number=show, position=pn_position)
        if i == 0 and cover_cfg.get("page_border", True):
            add_cover_frame_shape(sec, cover_cfg)

    return stats


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post-process luận văn DOCX (ADR-010)")
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", type=Path, default=None)
    parser.add_argument("-c", "--config", type=Path, default=DEFAULT_CFG)
    args = parser.parse_args(argv)

    if not args.input.is_file():
        print(f"ERROR: không thấy {args.input}", file=sys.stderr)
        return 2
    cfg = load_cfg(args.config)
    doc = Document(str(args.input))
    stats = process(doc, cfg)
    out = args.output or args.input
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    print(
        f"Formatted → {out} (styles_mapped={stats['mapped']}, "
        f"sections={stats['sections']}, page_breaks={stats['page_breaks']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
