"""Tiện ích định dạng Word (.docx) chuẩn học thuật cho bộ hồ sơ KHKT."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

COLOR_NAVY = RGBColor(0x0B, 0x25, 0x45)
COLOR_TEAL = RGBColor(0x0F, 0x76, 0x6E)
COLOR_TEXT = RGBColor(0x1E, 0x29, 0x3B)
COLOR_MUTED = RGBColor(0x47, 0x55, 0x69)

HEX_NAVY = "0B2545"
HEX_TEAL = "0F766E"
HEX_LIGHT_ROW = "F8FAFC"
HEX_CALLOUT_BG = "F0FDFA"
HEX_BORDER = "CBD5E1"


def tao_tai_lieu_chuan(co_bia_anh: Path | None = None, ngang: bool = False) -> Document:
    """Khởi tạo Document khổ A4 (dọc hoặc ngang), lề chuẩn, có tùy chọn trang bìa toàn trang ở Section 0."""
    doc = Document()

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(13)
    normal.font.color.rgb = COLOR_TEXT

    if co_bia_anh is not None:
        sec0 = doc.sections[0]
        sec0.orientation = WD_ORIENT.PORTRAIT
        sec0.page_width = Cm(21.0)
        sec0.page_height = Cm(29.7)
        sec0.top_margin = Cm(0.0)
        sec0.bottom_margin = Cm(0.0)
        sec0.left_margin = Cm(0.0)
        sec0.right_margin = Cm(0.0)
        sec0.header_distance = Cm(0.0)
        sec0.footer_distance = Cm(0.0)

        p_cov = doc.add_paragraph()
        p_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cov.paragraph_format.space_before = Pt(0)
        p_cov.paragraph_format.space_after = Pt(0)
        p_cov.paragraph_format.line_spacing = 1.0
        # Chèn hơi nhỏ hơn 29.7cm một chút (29.55cm) để không bao giờ tràn trang 2
        p_cov.add_run().add_picture(str(co_bia_anh), width=Cm(20.95))

        sec = doc.add_section()
    else:
        sec = doc.sections[0]

    if ngang:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width = Cm(29.7)
        sec.page_height = Cm(21.0)
        sec.top_margin = Cm(1.8)
        sec.bottom_margin = Cm(1.8)
        sec.left_margin = Cm(2.0)
        sec.right_margin = Cm(1.8)
    else:
        sec.orientation = WD_ORIENT.PORTRAIT
        sec.page_width = Cm(21.0)
        sec.page_height = Cm(29.7)
        sec.top_margin = Cm(2.0)
        sec.bottom_margin = Cm(2.0)
        sec.left_margin = Cm(3.0)
        sec.right_margin = Cm(2.0)
    sec.header_distance = Cm(1.0)
    sec.footer_distance = Cm(1.0)

    if co_bia_anh is not None:
        sec.footer.is_linked_to_previous = False
        sec.header.is_linked_to_previous = False

    return doc


def bat_so_trang_footer(doc: Document, text_trai: str = "") -> None:
    """Bật đánh số trang ở chân trang của section cuối cùng."""
    sec = doc.sections[-1]
    footer = sec.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    if text_trai:
        r_left = p.add_run(text_trai + "   |   Trang ")
        r_left.font.name = "Times New Roman"
        r_left.font.size = Pt(10)
        r_left.font.color.rgb = COLOR_MUTED
    else:
        r_lbl = p.add_run("Trang ")
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.size = Pt(10)
        r_lbl.font.color.rgb = COLOR_MUTED

    fld1 = OxmlElement("w:fldSimple")
    fld1.set(qn("w:instr"), "PAGE")
    p._p.append(fld1)


def them_quoc_hieu_header(
    doc: Document,
    nhan_phu_luc: str | None = None,
    so_giao_duc: str = "SỞ GDĐT TỈNH GIA LAI",
    truong: str = "TRƯỜNG THPT QUỐC HỌC QUY NHƠN",
    rong_cm: float = 16.0,
) -> None:
    """Thêm phần đầu hành chính chuẩn: Quốc hiệu – Tiêu ngữ và đơn vị dự thi."""
    if nhan_phu_luc:
        p_pl = doc.add_paragraph()
        p_pl.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_pl.paragraph_format.space_before = Pt(0)
        p_pl.paragraph_format.space_after = Pt(4)
        r_pl = p_pl.add_run(nhan_phu_luc)
        r_pl.font.name = "Times New Roman"
        r_pl.font.size = Pt(12)
        r_pl.bold = True

    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    w0 = round(rong_cm * 0.42, 2)
    w1 = round(rong_cm - w0, 2)
    tbl.columns[0].width = Cm(w0)
    tbl.columns[1].width = Cm(w1)

    # Xóa viền bảng
    tblPr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)

    c0 = tbl.cell(0, 0)
    c0.width = Cm(6.7)
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.paragraph_format.space_after = Pt(0)
    r0a = p0.add_run(so_giao_duc + "\n")
    r0a.font.name = "Times New Roman"
    r0a.font.size = Pt(10.0)
    r0b = p0.add_run(truong + "\n")
    r0b.font.name = "Times New Roman"
    r0b.font.size = Pt(9.8)
    r0b.bold = True
    r0c = p0.add_run("──────────")
    r0c.font.name = "Times New Roman"
    r0c.font.size = Pt(9.0)

    c1 = tbl.cell(0, 1)
    c1.width = Cm(9.3)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_after = Pt(0)
    r1a = p1.add_run("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM\n")
    r1a.font.name = "Times New Roman"
    r1a.font.size = Pt(10.0)
    r1a.bold = True
    r1b = p1.add_run("Độc lập – Tự do – Hạnh phúc\n")
    r1b.font.name = "Times New Roman"
    r1b.font.size = Pt(10.5)
    r1b.bold = True
    r1c = p1.add_run("─────────────────")
    r1c.font.name = "Times New Roman"
    r1c.font.size = Pt(9.0)


def them_tieu_de_chinh(doc: Document, tieu_de: str, phu_de: str | None = None) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3 if phu_de else 8)
    r = p.add_run(tieu_de)
    r.font.name = "Times New Roman"
    r.font.size = Pt(15)
    r.bold = True
    r.font.color.rgb = COLOR_NAVY
    if phu_de:
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(8)
        r2 = p2.add_run(phu_de)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11.5)
        r2.italic = True


def them_heading_1(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    # Thêm đường gạch chân thanh mảnh dưới Heading 1
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="8" w:space="3" w:color="{HEX_TEAL}"/>'
        "</w:pBdr>"
    )
    pPr.append(pBdr)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.bold = True
    r.font.color.rgb = COLOR_NAVY


def them_heading_2(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.bold = True
    r.font.color.rgb = COLOR_TEAL


def them_heading_3(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.bold = True
    r.italic = True
    r.font.color.rgb = COLOR_TEXT


def them_doan(
    doc: Document,
    text: str,
    size: float = 13.0,
    bold: bool = False,
    italic: bool = False,
    align: WD_ALIGN_PARAGRAPH = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_after: float = 5.0,
    first_line_cm: float = 0.0,
) -> None:
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.2
    if first_line_cm:
        p.paragraph_format.first_line_indent = Cm(first_line_cm)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    return p


def them_doan_mixed(
    doc: Document,
    segments: list[tuple[str, bool, bool]],
    size: float = 13.0,
    align: WD_ALIGN_PARAGRAPH = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_after: float = 5.0,
    left_indent_cm: float = 0.0,
) -> None:
    """Thêm đoạn văn gồm nhiều phần (text, bold, italic)."""
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.2
    if left_indent_cm:
        p.paragraph_format.left_indent = Cm(left_indent_cm)
    for txt, bld, itl in segments:
        r = p.add_run(txt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        r.bold = bld
        r.italic = itl


def them_gach_dau_dong(
    doc: Document,
    nhan_dam: str | None,
    noi_dung: str,
    ky_hieu: str = "• ",
    size: float = 13.0,
) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.7)
    p.paragraph_format.first_line_indent = Cm(-0.35)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3.5)
    p.paragraph_format.line_spacing = 1.18
    r_bul = p.add_run(ky_hieu)
    r_bul.font.name = "Times New Roman"
    r_bul.font.size = Pt(size)
    if nhan_dam:
        r_lbl = p.add_run(nhan_dam)
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.size = Pt(size)
        r_lbl.bold = True
    r_txt = p.add_run(noi_dung)
    r_txt.font.name = "Times New Roman"
    r_txt.font.size = Pt(size)


def them_hop_nhan_manh(doc: Document, tieu_de: str, noi_dung: str, hex_bg: str = HEX_CALLOUT_BG, hex_border: str = HEX_TEAL) -> None:
    """Tạo hộp ghi chú/công thức nền nhẹ có viền trái nhấn mạnh."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.0)

    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_bg}"/>')
    tcPr.append(shd)
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        f'<w:right w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        f'<w:left w:val="single" w:sz="24" w:color="{hex_border}"/>'
        "</w:tcBorders>"
    )
    tcPr.append(borders)
    margins = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="100" w:type="dxa"/><w:bottom w:w="100" w:type="dxa"/>'
        '<w:left w:w="160" w:type="dxa"/><w:right w:w="140" w:type="dxa"/>'
        "</w:tcMar>"
    )
    tcPr.append(margins)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.18
    if tieu_de:
        r_t = p.add_run(tieu_de + "\n")
        r_t.font.name = "Times New Roman"
        r_t.font.size = Pt(12)
        r_t.bold = True
        r_t.font.color.rgb = COLOR_NAVY
    r_c = p.add_run(noi_dung)
    r_c.font.name = "Times New Roman"
    r_c.font.size = Pt(12)
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(4)


def them_hop_code(doc: Document, tieu_de: str, code_text: str) -> None:
    """Chèn khung mã nguồn gọn đẹp cho Phụ lục V."""
    if tieu_de:
        them_doan(doc, tieu_de, size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.0)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>'))
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:color="94A3B8"/>'
        '<w:bottom w:val="single" w:sz="6" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="6" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="6" w:color="94A3B8"/>'
        "</w:tcBorders>"
    ))
    tcPr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="90" w:type="dxa"/><w:bottom w:w="90" w:type="dxa"/>'
        '<w:left w:w="140" w:type="dxa"/><w:right w:w="140" w:type="dxa"/>'
        "</w:tcMar>"
    ))
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.08
    r = p.add_run(code_text.strip())
    r.font.name = "Consolas"
    r.font.size = Pt(9.2)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(4)


def them_bang(
    doc: Document,
    headers: list[str],
    rows: list[list[str]],
    col_widths_cm: list[float] | None = None,
    font_size: float = 11.0,
    center_cols: set[int] | None = None,
) -> None:
    """Tạo bảng chuẩn có dòng tiêu đề nền navy chữ trắng và xen kẽ nền nhạt."""
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:color="{HEX_NAVY}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:color="{HEX_NAVY}"/>'
        f'<w:left w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        f'<w:right w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:color="{HEX_BORDER}"/>'
        "</w:tblBorders>"
    ))

    # Lặp lại header khi bảng qua trang mới
    trPr0 = tbl.rows[0]._tr.get_or_add_trPr()
    trPr0.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if col_widths_cm:
            cell.width = Cm(col_widths_cm[j])
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{HEX_NAVY}"/>'))
        tcPr.append(parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            '<w:top w:w="70" w:type="dxa"/><w:bottom w:w="70" w:type="dxa"/>'
            '<w:left w:w="90" w:type="dxa"/><w:right w:w="90" w:type="dxa"/>'
            "</w:tcMar>"
        ))
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Times New Roman"
        r.font.size = Pt(font_size)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    cset = center_cols or set()
    for i, row_data in enumerate(rows, start=1):
        trPr = tbl.rows[i]._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        fill_hex = HEX_LIGHT_ROW if i % 2 == 0 else "FFFFFF"
        for j, val in enumerate(row_data):
            cell = tbl.cell(i, j)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if col_widths_cm:
                cell.width = Cm(col_widths_cm[j])
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))
            tcPr.append(parse_xml(
                f'<w:tcMar {nsdecls("w")}>'
                '<w:top w:w="60" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
                '<w:left w:w="90" w:type="dxa"/><w:right w:w="90" w:type="dxa"/>'
                "</w:tcMar>"
            ))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in cset else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(font_size)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(4)


def them_hinh(doc: Document, img_path: Path, caption: str, width_cm: float = 13.5) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Cm(width_cm))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(7)
    r = p_cap.add_run(caption)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.italic = True
    r.font.color.rgb = COLOR_MUTED


def them_cap_hinh_doi(
    doc: Document,
    img_trai: Path,
    cap_trai: str,
    img_phai: Path,
    cap_phai: str,
    width_each_cm: float = 7.4,
) -> None:
    """Chèn 2 ảnh song song trong bảng không viền để so sánh hoặc tiết kiệm diện tích."""
    tbl = doc.add_table(rows=2, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    ))
    for col_idx, (img, cap) in enumerate([(img_trai, cap_trai), (img_phai, cap_phai)]):
        c_img = tbl.cell(0, col_idx)
        c_img.width = Cm(8.0)
        c_img.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p0 = c_img.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_after = Pt(2)
        p0.add_run().add_picture(str(img), width=Cm(width_each_cm))

        c_cap = tbl.cell(1, col_idx)
        c_cap.width = Cm(8.0)
        p1 = c_cap.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_after = Pt(4)
        r = p1.add_run(cap)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.italic = True
        r.font.color.rgb = COLOR_MUTED

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(4)
