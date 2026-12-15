#!/usr/bin/env python3
"""Điền số trang (offset từ Đặt vấn đề) vào danh mục bảng/hình và mục lục.

Công thức: printed = (pdf_index - pdf_index_ĐẶT_VẤN_ĐỀ) + 1
Không phụ thuộc vị trí chữ số in (footer dưới-phải).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


LABEL_RE = re.compile(r"(Bảng|Hình)\s+(\d+\.\d+)\.")
TOC_LINK_RE = re.compile(r"^\[([^\]]+)\]\([^)]+\)\s*$")


def pdf_pages(pdf: Path) -> list[str]:
    text = subprocess.check_output(
        ["pdftotext", "-layout", str(pdf), "-"],
        text=True,
        errors="replace",
    )
    return text.split("\f")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s or "")
    s = s.replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def is_skip_page(page_text: str) -> bool:
    head = "\n".join(page_text.splitlines()[:12]).upper()
    return any(
        x in head
        for x in (
            "DANH MỤC BẢNG",
            "DANH MỤC HÌNH",
            "DANH MỤC BIỂU",
            "DANH MỤC CHỮ",
            "MỤC LỤC",
            "LỜI CẢM ƠN",
            "LỜI CAM ĐOAN",
            "PHỤ BÌA",
        )
    )


def find_dat_van_de_index(pages: list[str]) -> int | None:
    for i, pg in enumerate(pages):
        if is_skip_page(pg):
            continue
        for ln in pg.splitlines()[:15]:
            if norm(ln).upper() == "ĐẶT VẤN ĐỀ":
                return i
        # heading gần đầu trang
        head = "\n".join(pg.splitlines()[:8])
        if "ĐẶT VẤN ĐỀ" in head and "MỤC LỤC" not in head.upper():
            return i
    return None


def printed_from_index(pdf_idx: int, start_idx: int) -> int:
    return pdf_idx - start_idx + 1


def build_caption_page_map(pages: list[str], start_idx: int) -> dict[str, int]:
    found: dict[str, int] = {}
    for i, pg in enumerate(pages):
        if is_skip_page(pg):
            continue
        if i < start_idx:
            continue
        for m in LABEL_RE.finditer(pg):
            key = f"{m.group(1)} {m.group(2)}"
            if key not in found:
                found[key] = printed_from_index(i, start_idx)
    return found


def build_heading_page_map(pages: list[str], start_idx: int) -> dict[str, int]:
    """Map normalized heading text → printed page (first occurrence in body)."""
    found: dict[str, int] = {}
    for i, pg in enumerate(pages):
        if is_skip_page(pg):
            continue
        if i < start_idx:
            continue
        for ln in pg.splitlines():
            t = norm(ln)
            if len(t) < 3 or len(t) > 120:
                continue
            # Bỏ dòng chỉ là số trang / quá ngắn
            if re.fullmatch(r"\d{1,3}", t):
                continue
            key = t.upper()
            if key not in found:
                # Chỉ ghi nhận dòng giống heading (không phải đoạn văn dài nhiều dấu phẩy)
                if t.count(",") > 3:
                    continue
                found[key] = printed_from_index(i, start_idx)
    return found


def cell_text(tc) -> str:
    return "".join(t.text or "" for t in tc.findall(".//" + qn("w:t"))).strip()


def set_cell_text(tc, text: str) -> None:
    paragraphs = tc.findall(qn("w:p"))
    if not paragraphs:
        return
    first = paragraphs[0]
    for p in paragraphs:
        for child in list(p):
            if child.tag != qn("w:pPr"):
                p.remove(child)
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    first.append(r)


def label_key_from_title(title: str) -> str | None:
    m = LABEL_RE.match(title.strip())
    if not m:
        return None
    return f"{m.group(1)} {m.group(2)}"


def iter_list_tables(doc: Document):
    headings = ("DANH MỤC BẢNG", "DANH MỤC HÌNH ẢNH", "DANH MỤC BIỂU ĐỒ")
    active = False
    for child in doc.element.body:
        if child.tag == qn("w:p"):
            text = "".join(t.text or "" for t in child.findall(".//" + qn("w:t"))).strip().upper()
            if any(text.startswith(h) for h in headings):
                active = True
                continue
            if text.startswith("DANH MỤC CHỮ") or text.startswith("ĐẶT VẤN ĐỀ") or text.startswith("CHƯƠNG"):
                active = False
            continue
        if child.tag == qn("w:tbl") and active:
            yield child


def paragraph_plain(p) -> str:
    return "".join(t.text or "" for t in p._p.findall(".//" + qn("w:t"))).strip()


def clear_paragraph_runs(p) -> None:
    for child in list(p._p):
        if child.tag != qn("w:pPr"):
            p._p.remove(child)


def ensure_right_dot_tab(p, pos_dxa: int = 8790) -> None:
    """Tab phải + leader chấm tới cột số trang (~khổ chữ 15,5 cm)."""
    pPr = p._p.get_or_add_pPr()
    tabs = pPr.find(qn("w:tabs"))
    if tabs is not None:
        pPr.remove(tabs)
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "right")
    tab.set(qn("w:leader"), "dot")
    tab.set(qn("w:pos"), str(pos_dxa))
    tabs.append(tab)
    pPr.append(tabs)


def strip_list_numbering(p) -> None:
    """Bỏ bullet/numbering Word (w:numPr) trên dòng mục lục."""
    pPr = p._p.get_or_add_pPr()
    numPr = pPr.find(qn("w:numPr"))
    if numPr is not None:
        pPr.remove(numPr)


def toc_level_from_title(title: str) -> int:
    """1 = chương/Đặt vấn đề; 2 = x.y; 3 = x.y.z."""
    t = norm(title)
    upper = t.upper()
    if re.match(r"^\d+\.\d+\.\d+", t):
        return 3
    if re.match(r"^\d+\.\d+\.", t) or re.match(r"^\d+\.\d+\s", t) or re.match(r"^\d+\.\d+$", t):
        return 2
    if (
        upper.startswith("ĐẶT VẤN ĐỀ")
        or upper.startswith("CHƯƠNG")
        or upper.startswith("KẾT LUẬN")
        or upper.startswith("KHUYẾN NGHỊ")
        or upper.startswith("KIẾN NGHỊ")
        or upper.startswith("TÀI LIỆU THAM KHẢO")
        or upper.startswith("PHỤ LỤC")
    ):
        return 1
    # Mặc định coi như mục cấp 2 nếu bắt đầu bằng số chương
    if re.match(r"^\d+\.", t):
        return 2
    return 1


# Thụt lề trái theo cấp (twips): 0 / 0,63 cm / 1,27 cm
_TOC_LEFT_TWIPS = {1: 0, 2: 360, 3: 720}


def _prepare_toc_paragraph(p, title: str, doc: Document | None = None) -> str:
    """Chuẩn hóa title + style/thụt lề dòng mục lục; trả về title đã làm sạch."""
    title = re.sub(r"\s+\d+\s*$", "", title).strip()
    title = re.sub(r"\.+$", "", title).strip()
    clear_paragraph_runs(p)
    strip_list_numbering(p)
    pPr = p._p.get_or_add_pPr()
    if doc is not None:
        try:
            st = doc.styles["LV_Body_NoIndent"]
            pStyle = pPr.find(qn("w:pStyle"))
            if pStyle is None:
                pStyle = OxmlElement("w:pStyle")
                pPr.insert(0, pStyle)
            pStyle.set(qn("w:val"), st.style_id)
        except KeyError:
            pass
    level = toc_level_from_title(title)
    # Mục lục cấp 1 (CHƯƠNG / KL / KN / TLTK / PHỤ LỤC…): thống nhất chữ hoa Unicode
    if level == 1:
        title = title.upper()
    left = _TOC_LEFT_TWIPS.get(level, 0)
    ind = pPr.find(qn("w:ind"))
    if ind is not None:
        pPr.remove(ind)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), str(left))
    ind.set(qn("w:firstLine"), "0")
    pPr.append(ind)
    return title


def set_toc_paragraph(p, title: str, page_num: int, doc: Document | None = None) -> None:
    title = _prepare_toc_paragraph(p, title, doc)
    ensure_right_dot_tab(p)
    r1 = OxmlElement("w:r")
    t1 = OxmlElement("w:t")
    t1.set(qn("xml:space"), "preserve")
    t1.text = title
    r1.append(t1)
    p._p.append(r1)
    r_tab = OxmlElement("w:r")
    r_tab.append(OxmlElement("w:tab"))
    p._p.append(r_tab)
    r2 = OxmlElement("w:r")
    t2 = OxmlElement("w:t")
    t2.text = str(page_num)
    r2.append(t2)
    p._p.append(r2)


def set_toc_paragraph_title_only(p, title: str, doc: Document | None = None) -> None:
    """Dòng mục lục không số trang (TLTK / Phụ lục)."""
    title = _prepare_toc_paragraph(p, title, doc)
    r1 = OxmlElement("w:r")
    t1 = OxmlElement("w:t")
    t1.set(qn("xml:space"), "preserve")
    t1.text = title
    r1.append(t1)
    p._p.append(r1)


def toc_title_from_paragraph(text: str) -> str | None:
    text = norm(text)
    if not text or text.upper() in ("MỤC LỤC",):
        return None
    m = TOC_LINK_RE.match(text)
    if m:
        return norm(m.group(1))
    # Pandoc DOCX thường chỉ còn plain text / hyperlink text
    text = re.sub(r"\s+\d+\s*$", "", text).strip()
    if len(text) < 3:
        return None
    return text


def lookup_heading_page(title: str, heading_map: dict[str, int]) -> int | None:
    key = norm(title).upper()
    if key in heading_map:
        return heading_map[key]
    # Khớp tiền tố (heading PDF có thể ngắn hơn / dài hơn nhẹ)
    for k, pn in heading_map.items():
        if k.startswith(key) or key.startswith(k):
            if abs(len(k) - len(key)) <= 40:
                return pn
    return None


def fill_list_tables(doc: Document, page_map: dict[str, int]) -> tuple[int, list[str]]:
    filled = 0
    missing: list[str] = []
    for tbl in iter_list_tables(doc):
        for tr in tbl.findall(qn("w:tr")):
            cells = tr.findall(qn("w:tc"))
            if len(cells) < 2:
                continue
            title = cell_text(cells[0])
            key = label_key_from_title(title)
            if not key:
                continue
            pn = page_map.get(key)
            if pn is None:
                missing.append(key)
                continue
            set_cell_text(cells[1], str(pn))
            filled += 1
    return filled, missing


def fill_toc(doc: Document, heading_map: dict[str, int]) -> tuple[int, list[str]]:
    filled = 0
    missing: list[str] = []
    in_toc = False
    for p in doc.paragraphs:
        text = paragraph_plain(p)
        upper = text.upper()
        if upper.startswith("MỤC LỤC"):
            in_toc = True
            continue
        if not in_toc:
            continue
        if (
            upper.startswith("DANH MỤC")
            or upper.startswith("ĐẶT VẤN ĐỀ")
            or upper.startswith("CHƯƠNG")
            or upper.startswith("LỜI ")
            or upper.startswith("PHỤ BÌA")
        ):
            # Hết khối mục lục khi gặp nội dung thân / danh mục
            # Nhưng dòng TOC cũng chứa "ĐẶT VẤN ĐỀ" / "CHƯƠNG" — chỉ break nếu style là chapter
            try:
                sname = p.style.name if p.style else ""
            except Exception:
                sname = ""
            if sname in ("LV_Chapter", "Heading 1", "LV_Heading_1") or upper.startswith("DANH MỤC"):
                break
        title = toc_title_from_paragraph(text)
        if not title:
            continue
        # Bỏ dòng chỉ bullet rỗng
        if title in ("-", "•", "–"):
            continue
        title_u = title.upper()
        # TLTK + Phụ lục: có trong mục lục nhưng không điền số trang in (ADR-032)
        if title_u.startswith("TÀI LIỆU THAM KHẢO") or title_u.startswith("PHỤ LỤC"):
            set_toc_paragraph_title_only(p, title, doc)
            continue
        pn = lookup_heading_page(title, heading_map)
        if pn is None:
            missing.append(title)
            continue
        set_toc_paragraph(p, title, pn, doc)
        filled += 1
    return filled, missing


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("docx")
    ap.add_argument("pdf")
    args = ap.parse_args()
    docx = Path(args.docx)
    pdf = Path(args.pdf)
    if not docx.is_file() or not pdf.is_file():
        print("ERROR: thiếu DOCX hoặc PDF", file=sys.stderr)
        return 2

    pages = pdf_pages(pdf)
    start_idx = find_dat_van_de_index(pages)
    if start_idx is None:
        print("ERROR: không tìm thấy ĐẶT VẤN ĐỀ trong PDF", file=sys.stderr)
        return 2
    print(f"Đặt vấn đề @ PDF page {start_idx + 1} → printed 1")

    caption_map = build_caption_page_map(pages, start_idx)
    heading_map = build_heading_page_map(pages, start_idx)
    print(f"Caption→page: {len(caption_map)}; heading keys: {len(heading_map)}")
    for k in sorted(caption_map.keys()):
        print(f"  {k} → {caption_map[k]}")

    doc = Document(str(docx))
    n_list, miss_list = fill_list_tables(doc, caption_map)
    n_toc, miss_toc = fill_toc(doc, heading_map)
    doc.save(str(docx))

    print(f"Filled list rows={n_list}, TOC lines={n_toc} → {docx}")
    if miss_list:
        print(f"WARNING: danh mục thiếu map: {', '.join(miss_list)}", file=sys.stderr)
    if miss_toc:
        print(f"WARNING: mục lục thiếu map ({len(miss_toc)}): {miss_toc[:8]}...", file=sys.stderr)

    if n_list == 0 and n_toc == 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
