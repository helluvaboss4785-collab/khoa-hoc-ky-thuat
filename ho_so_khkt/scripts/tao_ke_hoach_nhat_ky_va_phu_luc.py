"""Tạo KẾ HOẠCH NGHIÊN CỨU, NHẬT KÝ NGHIÊN CỨU PHỤ LỤC V và các Phụ lục I, IVa, IVb."""
from __future__ import annotations

from pathlib import Path
import ast
import hashlib
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt

from docx_helpers import (
    tao_tai_lieu_chuan,
    bat_so_trang_footer,
    them_bang,
    them_cap_hinh_doi,
    them_doan,
    them_doan_mixed,
    them_gach_dau_dong,
    them_heading_1,
    them_heading_2,
    them_hop_code,
    them_hop_nhan_manh,
    them_quoc_hieu_header,
    them_tieu_de_chinh,
)

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "ho_so_khkt" / "assets"
WORD_DIR = ROOT / "ho_so_khkt" / "word"

TEN_DE_TAI = (
    "NGHIÊN CỨU, THIẾT KẾ HỆ THỐNG ĐO ĐỘ MẶN NƯỚC BẰNG KHÚC XẠ LASER VI SAI "
    "HAI NGĂN KẾT HỢP CAMERA ĐIỆN THOẠI PHỤC VỤ NUÔI TRỒNG THỦY SẢN VÀ NÔNG NGHIỆP"
)
LINH_VUC = "Vật lý kỹ thuật"


def _them_bang_khong_vien(doc, rows_text: list[list[str]], widths_cm: list[float], size: float = 11.5, bold_rows: set[int] | None = None) -> None:
    tbl = doc.add_table(rows=len(rows_text), cols=len(widths_cm))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    ))
    bset = bold_rows or set()
    for i, rdata in enumerate(rows_text):
        for j, txt in enumerate(rdata):
            c = tbl.cell(i, j)
            c.width = Cm(widths_cm[j])
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(txt)
            run.font.name = "Times New Roman"
            run.font.size = Pt(size)
            run.bold = i in bset


def tao_ke_hoach_nghien_cuu() -> Path:
    doc = tao_tai_lieu_chuan(co_bia_anh=ASSETS / "cover_ke_hoach.png")
    bat_so_trang_footer(doc, "Kế hoạch nghiên cứu • Huỳnh Gia An & Huỳnh Ngọc Khuê")

    them_quoc_hieu_header(doc)
    them_tieu_de_chinh(
        doc,
        "KẾ HOẠCH NGHIÊN CỨU",
        "Cuộc thi nghiên cứu khoa học, kỹ thuật cấp trường năm học 2026 – 2027",
    )

    them_doan_mixed(doc, [("1. Tên dự án: ", True, False), (f"“{TEN_DE_TAI}”", True, False)], size=12.5, space_after=3)
    them_doan_mixed(
        doc,
        [
            ("2. Lĩnh vực dự thi ", True, False),
            ("(theo Phụ lục 1 Quy chế ban hành kèm Thông tư số 84/2026/TT-BGDĐT; dự án liên ngành chọn theo nội dung nghiên cứu chính): ", False, True),
            (LINH_VUC, True, False),
        ],
        size=12.5, space_after=3,
    )
    them_doan_mixed(doc, [("Loại dự án: ", True, False), ("☐ Khoa học     ☒ Kỹ thuật", False, False)], size=12.5, space_after=3)
    them_doan_mixed(doc, [("Hình thức: ", True, False), ("☐ Cá nhân (01 học sinh)     ☒ Tập thể (02 học sinh)", False, False)], size=12.5, space_after=4)

    them_doan(doc, "3. Nhóm học sinh thực hiện:", size=12.5, bold=True, space_after=2)
    them_doan(doc, "a) Huỳnh Gia An (Nhóm trưởng) – Lớp: [...]", size=12.5, space_after=2, first_line_cm=0.5)
    them_doan(doc, "b) Huỳnh Ngọc Khuê (Thành viên) – Lớp: [...]", size=12.5, space_after=4, first_line_cm=0.5)
    them_doan_mixed(doc, [("4. Người hướng dẫn nghiên cứu: ", True, False), ("[Họ và tên GVHD]   Tổ chuyên môn: [...]", False, False)], size=12.5, space_after=4)
    them_doan_mixed(doc, [("5. Thông tin về nghiên cứu: ", True, False), ("Thời gian thực hiện dự kiến: từ ngày 05/10/2026 đến ngày 10/12/2026.", False, False)], size=12.5, space_after=8)

    them_heading_1(doc, "A. TỔNG QUAN VÀ MỤC TIÊU CỦA DỰ ÁN")

    them_heading_2(doc, "1. Lý do chọn đề tài")
    them_doan(
        doc,
        "Tại các khu vực ven biển miền Trung và vùng nuôi trồng thủy sản nước lợ, sự biến động độ mặn do nắng nóng, mưa lớn hay xâm nhập mặn diễn ra nhanh chóng, ảnh hưởng trực tiếp đến sức khỏe tôm nuôi (tôm sú, tôm thẻ chân trắng) và các loại cây trồng mẫn cảm mặn như lúa nước, sầu riêng. Việc kiểm tra độ mặn hằng ngày hiện chủ yếu dựa vào khúc xạ kế cầm tay đọc bằng mắt (phụ thuộc ánh sáng ngoài trời, không lưu lịch sử) hoặc máy đo điện tử chuyên dụng có giá thành cao. Xuất phát từ nhu cầu có một thiết bị đo chi phí thấp, dễ dùng với điện thoại thông minh sẵn có của người dân, nhóm lựa chọn thực hiện đề tài thiết kế hệ thống đo độ mặn nước bằng khúc xạ laser vi sai hai ngăn kết hợp camera điện thoại.",
    )

    them_heading_2(doc, "2. Xác định vấn đề nghiên cứu")
    them_doan(doc, "2.1. Câu hỏi nghiên cứu:", size=12.5, bold=True, space_after=3)
    them_gach_dau_dong(doc, None, "Làm thế nào thiết kế cấu trúc lăng kính hai ngăn để ghi đồng thời cả vạch nước cất tham chiếu và vạch mẫu đo trong cùng một khung ảnh, giúp giảm nhiễu do rung máy và trôi nguồn laser?")
    them_gach_dau_dong(doc, None, "Làm thế nào định vị tâm hai vạch sáng đạt độ chính xác dưới mức điểm ảnh (sub-pixel) ngay cả khi xuất hiện đốm laser (speckle) hoặc nền sáng không đều?")
    them_gach_dau_dong(doc, None, "Làm thế nào tích hợp yếu tố nhiệt độ T (theo công thức Quan–Fry 1995), kiểm soát bất định đo theo GUM và cảnh báo ngưỡng an toàn cho từng đối tượng nuôi/trồng trên điện thoại?")

    them_doan(doc, "2.2. Các giả thuyết thiết kế:", size=12.5, bold=True, space_after=3)
    them_gach_dau_dong(doc, None, "Khi chiếu chùm laser 650 nm vuông góc mặt vào của lăng kính tam giác vuông hai ngăn (A = 40°, góc đáy 90° và 50°), chiết suất thay đổi theo độ mặn làm vạch mẫu dịch chuyển một khoảng Δy trên màn so với vạch nước cất tham chiếu.")
    them_gach_dau_dong(doc, None, "Phép trừ vi sai Δy = y_mẫu − y_tc trong cùng khung hình giúp triệt tiêu phần lớn sai số chung, trong khi thuật toán khớp Gauss 1D theo từng cột ảnh cho phép xác định tâm vạch ổn định dưới 1 pixel.")
    them_gach_dau_dong(doc, None, "Kết hợp mô hình chiết suất Quan–Fry (1995) có ghi nhận nhiệt độ T_mẫu, T_tc và giao diện PWA ngoại tuyến giúp người nuôi vừa đo được độ mặn, vừa lưu nhật ký biến động ao nuôi.")

    them_heading_2(doc, "3. Mục tiêu nghiên cứu")
    them_gach_dau_dong(doc, None, "Thiết kế và chế tạo nguyên mẫu buồng lăng kính acrylic hai ngăn (40°–50°–90°) kết hợp nguồn laser đỏ 650 nm (Class 2) và màn hứng chuẩn.")
    them_gach_dau_dong(doc, None, "Xây dựng phần mềm Python phân tích ảnh (khớp Gauss 1D, phát hiện bão hòa, chỉ số đục tương đối, giải ngược độ mặn kèm bất định GUM) và ứng dụng web di động PWA.")
    them_gach_dau_dong(doc, None, "Kiểm thử độ bền vững thuật toán bằng mô phỏng số, thực hiện phép đo thử nghiệm bước đầu trên dung dịch NaCl pha chuẩn và lập lộ trình hiệu chuẩn đa nồng độ (0–35 ‰).")

    them_heading_2(doc, "4. Tính mới và tính thực tiễn")
    them_gach_dau_dong(doc, "Đo vi sai đồng thời trong cùng khung ảnh: ", "Khắc phục nhược điểm của phép đo một ngăn phải chụp đối chiếu từng lần hoặc phụ thuộc giá trị nền cố định.")
    them_gach_dau_dong(doc, "Chống lỗi đọc & bảo vệ chất lượng ảnh: ", "Tự động phân biệt đốm speckle cục bộ với bão hòa bẹt đỉnh, cảnh báo ngoài dải Quan–Fry (> 35 PSU hoặc > 30 °C) và kiểm tra chênh nhiệt độ hai ngăn.")
    them_gach_dau_dong(doc, "Chi phí hợp lý, gắn với khuyến nghị thực tế: ", "Sử dụng vật liệu acrylic và nguồn laser phổ thông, tích hợp bảng ngưỡng độ mặn cho tôm sú, tôm thẻ chân trắng, lúa, sầu riêng phục vụ học tập STEM và sản xuất.")

    them_heading_1(doc, "B. THIẾT KẾ, PHƯƠNG PHÁP NGHIÊN CỨU VÀ BIỆN PHÁP AN TOÀN")

    them_heading_2(doc, "1. Cấu hình phần cứng và an toàn thí nghiệm")
    them_gach_dau_dong(doc, "Nguồn sáng: ", "Thiết bị electronic RAYBOX LASER bước sóng 650 nm thuộc nhóm Class 2 (công suất thấp, dùng nguồn adapter điện áp thấp), đặt cách lăng kính 20 cm.")
    them_gach_dau_dong(doc, "Lăng kính hai ngăn: ", "Chế tạo từ mica/acrylic trong suốt thành hình lăng kính tam giác vuông góc đỉnh A = 40°, góc đáy 90° và 50°, vách ngăn kín chia khoang nước cất (0 ‰) và khoang mẫu đo.")
    them_gach_dau_dong(doc, "Màn hứng và thu nhận ảnh: ", "Giấy trắng phẳng đặt cách lăng kính D = 10 cm; sử dụng camera điện thoại chụp vuông góc vùng hai vạch laser.")
    them_gach_dau_dong(doc, "Biện pháp đảm bảo an toàn: ", "Tuyệt đối không chiếu tia laser trực tiếp vào mắt người hoặc qua bề mặt gương phản xạ ngược về phía người quan sát; bố trí tia chiếu ngang thấp sát mặt bàn; sử dụng dung dịch NaCl thực phẩm/phòng thí nghiệm không độc hại và giữ khô ráo khu vực adapter nguồn điện.")

    them_heading_2(doc, "2. Phương pháp xử lý ảnh và phân tích số liệu")
    them_gach_dau_dong(doc, "Tiền xử lý và tách vạch: ", "Chọn kênh màu R/Y có tương phản cao nhất; tách vùng vạch tham chiếu (trái) và vạch mẫu (phải); kiểm tra tỉ lệ cột bão hòa liên tiếp để loại ảnh cháy sáng.")
    them_gach_dau_dong(doc, "Định vị tâm dưới-pixel & quy đổi độ mặn: ", "Khớp Gauss 1D từng cột kèm loại ngoại lai 3σ theo MAD; tính hiệu Δy = y_mẫu − y_tc; giải ngược độ mặn từ đường chuẩn đa biến Δy(S, T, D) hoặc công thức Quan–Fry (1995) kèm bất định mở rộng k = 2.")
    them_gach_dau_dong(doc, "Kiểm định phần mềm & thử nghiệm thật: ", "Kiểm thử đơn vị/tích hợp tự động bằng pytest, đánh giá độ bền vững trên 100 seed mô phỏng nhiễu và đo kiểm thực tế với dung dịch NaCl pha chuẩn.")

    them_heading_2(doc, "3. Chi tiết tiến trình và phân công thực hiện")
    them_bang(
        doc,
        ["TT", "Nội dung công việc", "Sản phẩm cần đạt", "Thời gian", "Địa điểm", "Phân công"],
        [
            ["1", "Tổng quan tài liệu khúc xạ vi sai, công thức Quan–Fry (1995) và ngưỡng sinh học.", "Bản tổng hợp tài liệu & bảng so sánh công trình trước.", "05/10 – 12/10/2026", "Thư viện & tại nhà", "Gia An: 50%\nNgọc Khuê: 50%"],
            ["2", "Thiết kế hình học lăng kính hai ngăn (40°–50°–90°) và chuẩn bị Raybox Laser.", "Bản vẽ nguyên lý & thông số hình học.", "13/10 – 20/10/2026", "Tại nhà & Trường", "Ngọc Khuê (chính), Gia An"],
            ["3", "Gia công, dán kín lăng kính acrylic 2 ngăn; kiểm tra rò rỉ nước giữa hai khoang.", "Nguyên mẫu lăng kính hoàn chỉnh, kín nước.", "21/10 – 30/10/2026", "Tại nhà", "Ngọc Khuê (chính), Gia An"],
            ["4", "Lập trình lõi vật lý quang học (optics.py), khớp Gauss 1D (spot.py), bất định GUM.", "Thư viện xử lý lõi Python.", "31/10 – 12/11/2026", "Tại nhà", "Gia An (chính), Ngọc Khuê"],
            ["5", "Xây dựng ứng dụng web PWA (Starlette + JS ngoại tuyến), lưu SQLite và ngưỡng loài.", "Web App chạy được trên điện thoại & máy tính.", "13/11 – 20/11/2026", "Tại nhà", "Gia An (chính), Ngọc Khuê"],
            ["6", "Kiểm thử tự động (pytest) & chạy đánh giá thuật toán trên 100 seed mô phỏng.", "Kết quả 170 passed & bảng độ bền vững.", "21/11 – 26/11/2026", "Tại nhà", "Gia An: 70%\nNgọc Khuê: 30%"],
            ["7", "Lắp đặt hệ đo thực tế (20 cm / 10 cm), đo thử bước đầu mẫu NaCl 42 ‰ ở 25 °C.", "Ảnh chụp thực nghiệm & giá trị Δy = 20,96 px.", "27/11 – 30/11/2026", "Tại nhà", "Gia An: 50%\nNgọc Khuê: 50%"],
            ["8", "Lập kế hoạch hiệu chuẩn bổ sung (0–35 ‰), tổng hợp kết quả & đối chiếu mô hình.", "Bảng phân tích kết quả & khung thực nghiệm tiếp theo.", "01/12 – 05/12/2026", "Tại nhà", "Gia An: 50%\nNgọc Khuê: 50%"],
            ["9", "Hoàn thiện Báo cáo kết quả, Báo cáo tóm tắt, Nhật ký Phụ lục V và hồ sơ dự thi.", "Trọn bộ hồ sơ KHKT cấp trường.", "06/12 – 10/12/2026", "Trường & tại nhà", "Gia An: 50%\nNgọc Khuê: 50%"],
        ],
        col_widths_cm=[0.8, 4.3, 3.5, 2.5, 2.2, 2.7],
        font_size=9.8,
        center_cols={0, 3},
    )

    them_heading_1(doc, "C. TÀI LIỆU THAM KHẢO CHÍNH")
    refs = [
        "[1] Quan, X., & Fry, E. S. (1995). Empirical equation for the index of refraction of seawater. Applied Optics, 34(18), 3477–3480.",
        "[2] Hussain, I., Ahamad, K. U., & Nath, P. (2017). Smartphone platform optical salinity / photometric sensing with POF.",
        "[3] FAO – Water Quality for Agriculture (Annex 1) & AGRIS/FAO Aquaculture salinity guidelines.",
        "[4] Bộ TN&MT (2024). Thông tư 47/2024/TT-BTNMT; Trung tâm Khuyến nông Quốc gia & CropLife Việt Nam.",
        "[5] JCGM 100:2008 (GUM) & Thông tư 84/2026/TT-BGDĐT về Quy chế Cuộc thi KHKT.",
    ]
    for r in refs:
        them_doan(doc, r, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)

    them_doan(doc, "", size=8, space_after=4)
    _them_bang_khong_vien(
        doc,
        [
            ["GIÁO VIÊN HƯỚNG DẪN", "HỌC SINH THỰC HIỆN", "PHÊ DUYỆT CỦA TỔ TRƯỞNG CHUYÊN MÔN"],
            ["Đồng ý với kế hoạch\n(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)"],
            ["\n\n[Họ và tên GVHD]", "\nHuỳnh Gia An\nHuỳnh Ngọc Khuê", "\n\n[Họ và tên Tổ trưởng]"],
        ],
        widths_cm=[5.2, 5.4, 5.4],
        size=11.5,
        bold_rows={0},
    )

    out = WORD_DIR / "KẾ HOẠCH NGHIÊN CỨU.docx"
    doc.save(out)
    return out


def _set_para_text_keep_style(p, text: str) -> None:
    """Thay toàn bộ nội dung paragraph nhưng giữ nguyên định dạng run đầu tiên của mẫu."""
    if not p.runs:
        p.text = text
        return
    p.runs[0].text = text
    for r in p.runs[1:]:
        r.text = ""


def _set_para_parts_keep_style(p, parts: list[tuple[str, bool | None]]) -> None:
    """Thay nội dung paragraph bằng nhiều đoạn (text, bold) kế thừa font/cỡ chữ từ run đầu."""
    ref = p.runs[0] if p.runs else None
    font_name = ref.font.name if ref is not None else "Times New Roman"
    font_size = ref.font.size if ref is not None else Pt(12)
    font_color = ref.font.color.rgb if (ref is not None and ref.font.color) else None
    for r in p.runs:
        r.text = ""
    for idx, (txt, is_bold) in enumerate(parts):
        r = p.runs[idx] if idx < len(p.runs) else p.add_run()
        r.text = txt
        if font_name:
            r.font.name = font_name
        if font_size:
            r.font.size = font_size
        if font_color:
            r.font.color.rgb = font_color
        if is_bold is not None:
            r.bold = is_bold


def _set_cell_text_keep_style(cell, text: str, bold: bool | None = None) -> None:
    """Thay văn bản ô bảng giữ nguyên style paragraph/run gốc của mẫu."""
    ps = cell.paragraphs
    for p in ps[1:]:
        p._element.getparent().remove(p._element)
    p0 = ps[0]
    if p0.runs:
        p0.runs[0].text = text
        if bold is not None:
            p0.runs[0].bold = bold
        for r in p0.runs[1:]:
            r.text = ""
    else:
        r = p0.add_run(text)
        if bold is not None:
            r.bold = bold


def _remove_row(table, row_idx: int) -> None:
    tr = table.rows[row_idx]._tr
    table._tbl.remove(tr)


def tao_nhat_ky_phu_luc_v() -> Path:
    """Tạo NHẬT KÝ NGHIÊN CỨU PHỤ LỤC V giữ nguyên 100% bìa ngang, kết cấu bảng, font & cỡ chữ từ file mẫu."""
    mau_path = ASSETS / "mau_nhat_ky_phu_luc_v.docx"
    doc = Document(mau_path)

    # 1. Trang bìa ngang (giữ nguyên khung viền, ảnh, ribbon; chỉ thay tên đề tài)
    _set_para_text_keep_style(doc.paragraphs[11], "NGHIÊN CỨU, THIẾT KẾ HỆ THỐNG ĐO ĐỘ MẶN NƯỚC")
    _set_para_text_keep_style(doc.paragraphs[12], "BẰNG KHÚC XẠ LASER VI SAI HAI NGĂN KẾT HỢP CAMERA ĐIỆN THOẠI")
    _set_para_text_keep_style(doc.paragraphs[13], "PHỤC VỤ NUÔI TRỒNG THỦY SẢN VÀ NÔNG NGHIỆP")

    # 2. Mục I. THÔNG TIN CHUNG (P[29..33])
    _set_para_parts_keep_style(doc.paragraphs[29], [
        ("Tên dự án: ", False),
        (TEN_DE_TAI.upper(), False),
    ])
    _set_para_parts_keep_style(doc.paragraphs[30], [
        ("Lĩnh vực: ", False),
        (LINH_VUC, False),
    ])
    _set_para_parts_keep_style(doc.paragraphs[31], [
        ("Học sinh/nhóm trưởng: ", None),
        ("Huỳnh Gia An (Lớp: [...])   ", True),
        ("Thành viên (nếu có): ", None),
        ("Huỳnh Ngọc Khuê (Lớp: [...])", True),
    ])
    _set_para_parts_keep_style(doc.paragraphs[32], [
        ("Người hướng dẫn nghiên cứu 1: ", None),
        ("[Họ và tên GVHD]\t", True),
        ("Người hướng dẫn 2 (nếu có): ", None),
        ("Không", False),
    ])
    _set_para_parts_keep_style(doc.paragraphs[33], [
        ("Thời gian thực hiện: từ ngày 05/10/2026 đến ngày 10/12/2026.", None),
    ])

    # 3. Mục II. NHẬT KÝ THỰC HIỆN (T[0] gồm TT 1..4, T[1] gồm TT 5..9)
    log_rows = [
        ("1", "05/10 –\n12/10/2026", "Nghiên cứu tổng quan tài liệu, công thức Quan–Fry (1995), ngưỡng mặn sinh học.", "Thư viện trường & tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Tìm kiếm, đọc, đối chiếu tài liệu và trao đổi với giáo viên hướng dẫn.\nKết quả: Tổng hợp bảng so sánh với Hussain et al. (2017), ghi rõ dải hiệu lực Quan–Fry (0–30 °C, 0–35 PSU) và ngưỡng FAO/TT47/2024.", "Bản tổng hợp tài liệu; file ghi chú ngưỡng."),
        ("2", "13/10 –\n20/10/2026", "Thiết kế hình học quang học lăng kính hai ngăn và chọn nguồn sáng.", "Tại nhà & Trường", "Huỳnh Ngọc Khuê, Huỳnh Gia An", "Phương pháp: Tính toán định luật Snell, mô phỏng góc lệch tia và kiểm tra an toàn nguồn laser.\nKết quả: Chốt góc đỉnh lăng kính A = 40° (tam giác vuông 40°–50°–90°) và nguồn Raybox Laser 650 nm Class 2.", "Bản vẽ nguyên lý; ảnh nguồn Raybox Laser."),
        ("3", "21/10 –\n30/10/2026", "Gia công lăng kính acrylic hai ngăn và thử độ kín vách ngăn.", "Tại nhà", "Huỳnh Ngọc Khuê, Huỳnh Gia An", "Phương pháp: Cắt ghép tấm acrylic trong suốt chia hai buồng (tham chiếu và mẫu) và thử nghiệm chứa nước.\nKết quả: Hoàn thiện lăng kính hai ngăn kín nước, không rò rỉ giữa hai buồng.", "Ảnh chụp lăng kính hoàn chỉnh."),
        ("4", "31/10 –\n12/11/2026", "Lập trình mô-đun quang học, khớp Gauss 1D và truyền bất định GUM.", "Tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Lập trình Python (NumPy, SciPy, OpenCV), kiểm tra độ hội tụ khớp Gauss và công thức bất định.\nKết quả: Hoàn thiện các mô-đun core/optics.py, spot.py, measure.py, calibration.py, nhiet_ke.py và kiểm tra SHA-256.", "Kho mã nguồn Python trong thư mục core/."),
        ("5", "13/11 –\n20/11/2026", "Phát triển ứng dụng web tiến bộ (PWA) và giao diện lưu nhật ký.", "Tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Xây dựng backend Starlette/SQLite, giao diện HTML/JS và Service Worker dùng ngoại tuyến.\nKết quả: Ứng dụng chạy ổn định tại localhost:8000, hỗ trợ chụp/tải ảnh và tra cứu ngưỡng loài.", "Mã nguồn app/; ảnh chụp giao diện web."),
        ("6", "21/11 –\n26/11/2026", "Chạy kiểm thử tự động pytest và đánh giá 100 seed mô phỏng.", "Tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Kiểm thử đơn vị, tích hợp và mô phỏng Monte Carlo 100 hạt giống (sim/synth.py).\nKết quả: Đạt 170 passed, 1 skipped (bài ảnh thật chờ tập mẫu chuẩn); hoàn thành bảng độ bền vững thuật toán.", "Log pytest; file CSV kết quả 100 seed."),
        ("7", "27/11 –\n30/11/2026", "Bố trí hệ đo thật (20 cm / 10 cm) và đo thử bước đầu mẫu NaCl 42 ‰.", "Tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Pha dung dịch NaCl 42 ‰ ở 25 °C, chụp ảnh vạch laser trong phòng tối và phân tích bằng phần mềm.\nKết quả: Thu được 2 vạch tách rõ (Δy = 20,96 px) và ảnh đối chứng bão hòa để kiểm chứng cổng chất lượng.", "Bộ ảnh thật phần cứng & ảnh đo 42 ‰."),
        ("8", "01/12 –\n05/12/2026", "Hiệu chuẩn thực nghiệm 6 mốc 15–40 ‰ (25 °C) và dựng đường chuẩn thật.", "Tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Pha 6 mốc NaCl (15–40 ‰), khóa phơi sáng/lấy nét AE/AF ở cự ly cố định và hồi quy tuyến tính.\nKết quả: Δy = 7,95–18,07 px; khớp Δy = 1,6092 + 0,40527·S đạt R² = 0,9960, RMSE = 0,218 px, sai số ≤ 0,68 ‰.", "data/du_lieu_hieu_chuan_thuc.csv; outputs/he_so_hieu_chuan.json; 6 ảnh gốc."),
        ("9", "06/12 –\n10/12/2026", "Hoàn thiện sản phẩm, báo cáo nghiên cứu, nhật ký và hệ thống minh chứng.", "Trường & tại nhà", "Huỳnh Gia An, Huỳnh Ngọc Khuê", "Phương pháp: Tổng hợp, đối chiếu số liệu, rà soát liêm chính và chuẩn hóa thể thức Thông tư 84/2026/TT-BGDĐT.\nKết quả: Hoàn chỉnh Báo cáo kết quả, Báo cáo tóm tắt (IIIb), Kế hoạch, Nhật ký (V) và gói mã nguồn sạch.", "Trọn bộ hồ sơ PDF, Word và gói ZIP mã nguồn."),
    ]
    t0, t1 = doc.tables[0], doc.tables[1]
    for r_i in range(4):
        vals = log_rows[r_i]
        for c_i, val in enumerate(vals):
            _set_cell_text_keep_style(t0.rows[r_i + 1].cells[c_i], val, bold=(True if c_i == 0 else None))
        _set_cell_text_keep_style(t0.rows[r_i + 1].cells[7], "")

    # T[1] có 7 dòng dữ liệu (rows[1..7]); điền 5 dòng (5..9) và xóa 2 dòng cuối
    while len(t1.rows) > 6:
        _remove_row(t1, len(t1.rows) - 1)
    for r_i in range(5):
        vals = log_rows[4 + r_i]
        for c_i, val in enumerate(vals):
            _set_cell_text_keep_style(t1.rows[r_i + 1].cells[c_i], val, bold=(True if c_i == 0 else None))
        _set_cell_text_keep_style(t1.rows[r_i + 1].cells[7], "")

    # 4. Mục III. KÊ KHAI CÔNG VIỆC VÀ NGƯỜI THAM GIA (T[2], T[3])
    t2 = doc.tables[2]
    _set_cell_text_keep_style(t2.rows[1].cells[0], "Học sinh 1/nhóm trưởng:\nHuỳnh Gia An (Lớp: [...])")
    _set_cell_text_keep_style(t2.rows[1].cells[1], "Phụ trách thiết kế quang học, lập trình lõi thuật toán xử lý ảnh, phần mềm PWA và kiểm thử tự động.")
    _set_cell_text_keep_style(
        t2.rows[1].cells[2],
        "- Thiết lập phương trình khúc xạ Snell chính xác và mô hình Quan–Fry (1995) trong core/optics.py.\n"
        "- Lập trình thuật toán khớp Gauss 1D dưới-pixel, lọc đốm speckle và kiểm soát bão hòa (core/spot.py, core/measure.py).\n"
        "- Xây dựng ứng dụng PWA (Starlette/SQLite) và bộ kiểm thử pytest (170 passed).\n"
        "- Phối hợp lắp hệ đo và xử lý ảnh thử nghiệm N = 1 (Δy = 20,96 px) cùng chuỗi hiệu chuẩn thực nghiệm N = 6 (15–40 ‰, 25 °C, R² = 0,9960).",
    )
    _set_cell_text_keep_style(t2.rows[1].cells[3], "Mã nguồn Python/JS; log pytest (170 passed); kết quả mô phỏng 100 seed; ảnh & CSV/JSON hiệu chuẩn.")

    _set_cell_text_keep_style(t2.rows[2].cells[0], "Học sinh 2:\nHuỳnh Ngọc Khuê\n(Lớp: [...])")
    _set_cell_text_keep_style(t2.rows[2].cells[1], "Phụ trách chế tạo lăng kính 2 ngăn, bố trí thí nghiệm thực tế, tổng hợp ngưỡng sinh học và biên soạn báo cáo.")
    _set_cell_text_keep_style(
        t2.rows[2].cells[2],
        "- Gia công lăng kính acrylic hai ngăn tiết diện 40°–50°–90°, kiểm tra độ kín nước giữa ngăn tham chiếu và ngăn mẫu.\n"
        "- Thiết lập khoảng cách Raybox Laser 20 cm và màn trắng 10 cm, pha mẫu NaCl 42 ‰ và 6 mốc 15–40 ‰ ở 25 °C.\n"
        "- Tổng hợp ngưỡng độ mặn FAO, TT 47/2024/TT-BTNMT, Khuyến nông QG cho thủy sản & cây trồng.\n"
        "- Biên soạn Báo cáo kết quả, Kế hoạch, Nhật ký và Báo cáo tóm tắt.",
    )
    _set_cell_text_keep_style(t2.rows[2].cells[3], "Lăng kính vật lý hoàn chỉnh; 7 ảnh phần cứng/thí nghiệm & 6 ảnh hiệu chuẩn; bảng tổng hợp ngưỡng; bộ báo cáo.")

    t3 = doc.tables[3]
    _set_cell_text_keep_style(t3.rows[1].cells[0], "[Họ và tên GVHD]")
    _set_cell_text_keep_style(t3.rows[1].cells[1], "Người hướng dẫn nghiên cứu")
    _set_cell_text_keep_style(t3.rows[1].cells[2], "Trường THPT Quốc Học Quy Nhơn – Tổ [...]")
    _set_cell_text_keep_style(t3.rows[1].cells[3], "[SĐT / Email]")
    _set_cell_text_keep_style(t3.rows[1].cells[4], "Định hướng đề tài, duyệt kế hoạch nghiên cứu, hướng dẫn phương pháp thực nghiệm, kiểm tra an toàn laser Class 2 và góp ý hoàn thiện báo cáo.")
    _set_cell_text_keep_style(t3.rows[1].cells[5], "05/10/2026 – 10/12/2026")

    # 5. Mục IV. DỮ LIỆU NGHIÊN CỨU (P[54..63])
    danh_muc = [
        "\t1. Kế hoạch nghiên cứu, sơ đồ nguyên lý quang học lăng kính hai ngăn (A = 40°, 20 cm / 10 cm) và bảng phân công.",
        "2. Bộ mã nguồn đầy đủ dự án (core/, sim/, app/, scripts/, tests/) đóng gói trong MA_NGUON_KHKT_SALINITY.zip.",
        "3. Nhật ký kiểm thử tự động pytest (170 passed, 1 skipped) và bảng kết quả mô phỏng 100 seed (do_ben_vung_nhieu_seed_MO_PHONG.csv).",
        "4. Bộ ảnh chụp phần cứng thực tế (Raybox Laser 650 nm Class 2, lăng kính acrylic 2 ngăn, phòng tối & ảnh đối chứng bão hòa).",
        "5. Ảnh gốc và kết quả đo thử nghiệm bước đầu (N = 1): NaCl 42 ‰ ở 25 °C cho Δy = 20,96 px.",
        "6. Bộ 6 ảnh gốc hiệu chuẩn thực nghiệm (15–40 ‰ ở 25 °C, khóa AE/AF), tệp du_lieu_hieu_chuan_thuc.csv và he_so_hieu_chuan.json.",
        "7. Báo cáo kết quả nghiên cứu, Báo cáo tóm tắt (Phụ lục IIIb) và ảnh hoạt động nghiên cứu của học sinh.",
    ]
    for i, txt in enumerate(danh_muc):
        _set_para_text_keep_style(doc.paragraphs[54 + i], txt)
    for idx_extra in (61, 62):
        p_ex = doc.paragraphs[idx_extra]
        p_ex._element.getparent().remove(p_ex._element)

    # Tìm lại paragraph Nguyên tắc (bị dịch chỉ số do xóa 2 đoạn trên -> tìm theo text)
    for p in doc.paragraphs:
        if p.text.strip().startswith("Nguyên tắc bảo đảm tính trung thực và đạo đức"):
            _set_para_text_keep_style(
                p,
                "Nguyên tắc bảo đảm tính trung thực và đạo đức: Không tự đặt hoặc chỉnh sửa sai lệch số liệu đo Δy, "
                "nhiệt độ và nồng độ dung dịch chuẩn. Lưu giữ nguyên vẹn ảnh chụp gốc kèm mã băm SHA-256 để đối chứng; "
                "tách bạch rõ ràng giữa dữ liệu mô phỏng kiểm chứng thuật toán (MO_PHONG) và dữ liệu đo thực nghiệm (THUC_TE), "
                "nêu trung thực giới hạn phạm vi mẫu (15–40 ‰, 25 °C) khi trình bày kết quả.",
            )
        elif "lượng gas mô phỏng nhỏ" in p.text:
            _set_para_text_keep_style(
                p,
                "☐ Dự án có yếu tố rủi ro: có đánh giá bằng văn bản của người có chuyên môn độc lập với người hướng dẫn "
                "(hoặc của chuyên gia, tổ chức chuyên môn nếu vượt năng lực của Trường), hoàn thành trước khi thí nghiệm, "
                "can thiệp hoặc thu thập dữ liệu có rủi ro (Phụ lục IVa). (Dự án chỉ dùng nguồn Raybox Laser Class 2 điện áp thấp, "
                "dung dịch nước muối NaCl thông thường dưới sự giám sát trực tiếp của giáo viên hướng dẫn).",
            )
        elif p.text.strip().startswith("☑ a) Chỉ tra cứu"):
            if p.runs:
                p.runs[0].text = "☐"
        elif p.text.strip().startswith("b) Có sử dụng công cụ"):
            if p.runs:
                p.runs[0].text = "☑ b)"
        elif "ngày 27 tháng 11 năm 2026" in p.text:
            _set_para_text_keep_style(p, "           Quy Nhơn, ngày 10 tháng 12 năm 2026")

    # 6. Bảng chữ ký T[4]: xóa ảnh chữ ký scan cũ ở T4[0], thay tên đúng nhóm dự án
    t4 = doc.tables[4]
    c0 = t4.rows[0].cells[0]
    for elem in list(c0._tc.iter()):
        if elem.tag in (qn("w:drawing"), qn("w:pict")):
            parent = elem.getparent()
            if parent is not None:
                parent.remove(elem)
    _set_cell_text_keep_style(
        c0,
        "Người hướng dẫn nghiên cứu\n(Ký, ghi rõ họ tên)\n\n\n\n\n[Họ và tên GVHD]",
    )
    _set_cell_text_keep_style(
        t4.rows[0].cells[2],
        "Học sinh/Nhóm trưởng\n(Ký, ghi rõ họ tên)\n\n\n\n\nHuỳnh Gia An",
    )
    _set_cell_text_keep_style(
        t4.rows[0].cells[3],
        "Học sinh thành viên\n(Ký, ghi rõ họ tên)\n\n\n\n\nHuỳnh Ngọc Khuê",
    )

    out = WORD_DIR / "NHẬT KÝ NGHIÊN CỨU PHỤ LỤC V.docx"
    doc.save(out)
    return out


def tao_phu_luc_i() -> Path:
    doc = tao_tai_lieu_chuan(co_bia_anh=None)
    them_quoc_hieu_header(doc, nhan_phu_luc="Phụ lục I")
    them_tieu_de_chinh(
        doc,
        "PHIẾU ĐĂNG KÝ DỰ THI",
        "Cuộc thi nghiên cứu khoa học, kỹ thuật cấp trường năm học 2026–2027\n(Mỗi dự án lập 01 phiếu)",
    )
    them_doan_mixed(doc, [("Kính gửi: ", True, False), ("Ban Tổ chức Cuộc thi nghiên cứu khoa học, kỹ thuật cấp trường.", False, False)], size=12, space_after=3)
    them_doan(doc, "Chúng tôi đăng ký tham gia Cuộc thi với nội dung sau:", size=12, space_after=4)
    them_doan_mixed(doc, [("1. Tên dự án: ", True, False), (f"“{TEN_DE_TAI}”", True, False)], size=12, space_after=3)
    them_doan_mixed(
        doc,
        [
            ("2. Lĩnh vực dự thi ", True, False),
            ("(theo Phụ lục 1 Quy chế ban hành kèm Thông tư số 84/2026/TT-BGDĐT; dự án liên ngành chọn theo nội dung nghiên cứu chính): ", False, True),
            (LINH_VUC, True, False),
        ],
        size=12, space_after=3,
    )
    them_doan(doc, "Loại dự án: ☐ Khoa học     ☒ Kỹ thuật", size=12, space_after=2)
    them_doan(doc, "Hình thức: ☐ Cá nhân (01 học sinh)     ☒ Tập thể (02 học sinh)", size=12, space_after=4)

    them_doan(doc, "3. Học sinh thực hiện", size=12, bold=True, space_after=3)
    them_bang(
        doc,
        ["TT", "Họ và tên", "Ngày sinh", "Giới tính", "Lớp", "Học tập 2025-2026", "Rèn luyện 2025-2026", "Điện thoại, email"],
        [
            ["1", "Huỳnh Gia An", "[.../.../2010]", "[...]", "[...]", "[Tốt]", "[Tốt]", "[SĐT]\n[Email]"],
            ["2", "Huỳnh Ngọc Khuê", "[.../.../2010]", "[...]", "[...]", "[Tốt]", "[Tốt]", "[SĐT]\n[Email]"],
        ],
        col_widths_cm=[0.8, 3.0, 2.0, 1.4, 1.3, 2.0, 2.0, 3.5],
        font_size=10.0,
        center_cols={0, 2, 3, 4, 5, 6},
    )

    them_doan(doc, "4. Người hướng dẫn nghiên cứu (giáo viên, nhân viên của Trường có chuyên môn phù hợp; ít nhất 01 người)", size=12, bold=True, space_after=3)
    them_bang(
        doc,
        ["TT", "Họ và tên", "Tổ chuyên môn, chức vụ", "Chuyên môn đào tạo", "Điện thoại, email"],
        [
            ["1", "[Họ và tên GVHD]", "Tổ [...]", "[Đại học / Thạc sĩ ...]", "[SĐT]\n[Email]"],
            ["2", "(nếu có)", "", "", ""],
        ],
        col_widths_cm=[0.8, 3.5, 4.0, 3.5, 4.2],
        font_size=10.0,
        center_cols={0},
    )

    them_doan(doc, "5. Thông tin về nghiên cứu", size=12, bold=True, space_after=2)
    them_doan(doc, "- Thời gian thực hiện dự kiến: từ ngày 05/10/2026 đến ngày 10/12/2026.", size=11.5, space_after=2)
    them_doan(doc, "- Kế hoạch nghiên cứu đã được Hiệu trưởng phê duyệt trước ngày 30/9/2026: ☐ Có (ngày phê duyệt: ……/……/……)     ☒ Không", size=11.5, space_after=2)
    them_doan(doc, "- Tính mới và nguồn kế thừa (ghi rõ dự án nền tảng, sản phẩm/phần mềm có sẵn nếu có; nêu phần học sinh phát triển mới):", size=11.5, space_after=2)
    them_doan(
        doc,
        "• Đo vi sai đồng thời bằng lăng kính hai ngăn (A = 40°, góc đáy 90° và 50°): Chụp cùng khung hình cả vạch nước cất (0 ‰) và vạch mẫu đo để triệt phần lớn sai số trôi laser và rung máy.\n"
        "• Định vị dưới-pixel & cảnh báo thông minh: Học sinh tự xây dựng phần mềm Python (khớp Gauss 1D, lọc bão hòa diện rộng vs đốm speckle, mô hình Quan–Fry 1995, bất định GUM) và ứng dụng web PWA dùng ngoại tuyến trên nền tảng thư viện mã nguồn mở (NumPy, SciPy, OpenCV, Starlette).\n"
        "• Kết nối ứng dụng thực địa: Lưu nhật ký biến động và đối chiếu ngưỡng độ mặn cho tôm sú, tôm thẻ chân trắng, lúa, sầu riêng phục vụ học tập STEM và sản xuất.",
        size=11.0, space_after=3, first_line_cm=0.3,
    )
    them_doan(doc, "- Dự kiến có (đánh dấu X): ☐ Thu thập dữ liệu từ con người (khảo sát, phỏng vấn, đo đạc…)   ☐ Làm việc ngoài Trường   ☐ Yếu tố rủi ro (hóa chất, sinh học, điện, cơ khí, bức xạ, thông tin…)   ☒ Sử dụng công nghệ số, AI thuộc nhóm phải khai báo", size=11.5, space_after=3)
    them_doan_mixed(
        doc,
        [("6. Cam đoan. ", True, False), ("Chúng tôi cam đoan các thông tin trên là đúng sự thật; đáp ứng điều kiện dự thi theo Kế hoạch; mỗi học sinh và mỗi người hướng dẫn chỉ tham gia 01 dự án trong lần tổ chức này.", False, False)],
        size=11.5, space_after=4,
    )
    them_doan(doc, "Quy Nhơn, ngày … tháng … năm 2026", size=11.5, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=3)
    _them_bang_khong_vien(
        doc,
        [
            ["Học sinh/Nhóm trưởng", "Học sinh thành viên", "Người hướng dẫn", "Tổ trưởng chuyên môn"],
            ["(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)"],
            ["\nHuỳnh Gia An", "\nHuỳnh Ngọc Khuê", "\n[Họ và tên GVHD]", "\n[Họ và tên Tổ trưởng]"],
        ],
        widths_cm=[6.4, 6.5, 6.5, 6.5],
        size=11.0, bold_rows={0},
    )
    them_doan(doc, "Giáo vụ xác nhận kết quả học tập, rèn luyện năm học 2025-2026 của học sinh: ☐ Đúng, đủ điều kiện     ☐ Chưa đủ điều kiện", size=11.5, space_after=2)
    them_doan(doc, "Người xác nhận (ký, ghi rõ họ tên): ....................................................", size=11.5, space_after=0)

    out = WORD_DIR / "[KHKT 26] Phụ lục I - PHIẾU ĐĂNG KÍ DỰ THI.docx"
    doc.save(out)
    return out


def tao_phu_luc_iva() -> Path:
    doc = tao_tai_lieu_chuan(co_bia_anh=None)
    them_quoc_hieu_header(doc, nhan_phu_luc="Phụ lục IVa")
    them_tieu_de_chinh(
        doc,
        "PHIẾU PHÊ DUYỆT KẾ HOẠCH NGHIÊN CỨU\nVÀ ĐÁNH GIÁ RỦI RO CỦA CƠ SỞ GIÁO DỤC",
        "(Hoàn tất trước khi tiếp tục thí nghiệm, thu thập dữ liệu mới)",
    )
    them_doan(doc, "1. Thông tin dự án", size=12, bold=True, space_after=2)
    them_doan_mixed(doc, [("- Tên dự án: ", True, False), (f"“{TEN_DE_TAI}”", True, False)], size=11.5, space_after=2)
    them_doan_mixed(doc, [("- Lĩnh vực: ", True, False), (LINH_VUC, False, False), ("     Loại dự án: ☐ Khoa học   ☒ Kỹ thuật", False, False)], size=11.5, space_after=2)
    them_doan(doc, "- Học sinh/nhóm trưởng: Huỳnh Gia An          Lớp: [...]          Số ĐDCN: [...]", size=11.5, space_after=2)
    them_doan(doc, "- Học sinh thành viên: Huỳnh Ngọc Khuê          Lớp: [...]          Số ĐDCN: [...]", size=11.5, space_after=2)
    them_doan(doc, "- Người hướng dẫn: [Họ và tên GVHD]               Điện thoại: [...]", size=11.5, space_after=4)

    them_doan(doc, "2. Kế hoạch nghiên cứu (đính kèm; nêu rõ câu hỏi nghiên cứu hoặc vấn đề kỹ thuật, mục tiêu, đối tượng, phương pháp, điều kiện thực hiện, rủi ro)", size=12, bold=True, space_after=2)
    them_doan(doc, "- Thời gian thí nghiệm/thu thập số liệu: từ ngày 05/10/2026 đến ngày 10/12/2026.", size=11.5, space_after=2)
    them_doan(doc, "- Địa điểm thực hiện (đánh dấu X tất cả nơi phù hợp): ☒ Trường học   ☒ Tại nhà   ☐ Thực địa   ☐ Cơ quan nghiên cứu ngoài Trường   ☐ Nơi khác: ………………", size=11.5, space_after=2)
    them_doan(doc, "- Đơn vị làm việc ngoài Trường (mỗi đơn vị có 01 Phiếu IVc): Không     Địa chỉ: ...................   Điện thoại: ...................", size=11.5, space_after=4)

    them_doan(doc, "3. Phân loại an toàn (Tổ chuyên môn thẩm định sơ bộ; Hiệu trưởng quyết định)", size=12, bold=True, space_after=2)
    them_doan(doc, "☐ (a) Thuộc diện bị cấm: nguy cơ nghiêm trọng về an toàn sinh học, hóa chất, bức xạ, thông tin; hoạt động trái pháp luật hoặc vượt điều kiện giám sát; đối tượng, mẫu vật có quy định quản lý chuyên ngành khi chưa được cơ quan có thẩm quyền cho phép. Không được thực hiện và không được dự thi.", size=11.0, space_after=2)
    them_doan(doc, "☐ (b) Có yếu tố rủi ro: phải thẩm định trước khi triển khai phần có rủi ro. Yếu tố rủi ro: ☐ sinh học, vi sinh, mẫu vật   ☐ hóa chất   ☐ điện, cơ khí, nhiệt, bức xạ (lưu ý: nhóm sử dụng Raybox Laser Class 2 điện áp thấp)   ☐ người tham gia   ☐ an toàn thông tin, dữ liệu cá nhân   ☐ hoạt động ngoài Trường   ☐ khác: …………………", size=11.0, space_after=2)
    them_doan(doc, "☐ (c) Mức an toàn thông thường: phê duyệt theo quy trình chung.", size=11.0, space_after=4)

    them_doan(doc, "4. Đánh giá độc lập (chỉ với dự án mức (b); hoàn thành trước khi tiến hành phần nghiên cứu có rủi ro)", size=12, bold=True, space_after=2)
    them_doan(doc, "- Người có chuyên môn độc lập với người hướng dẫn: ..................................  Đơn vị công tác: ..................................", size=11.0, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=2)
    them_doan(doc, "- Ý kiến bằng văn bản (đính kèm biên bản): ☐ Đồng ý   ☐ Đồng ý có điều kiện   ☐ Không đồng ý.   Giấy phép chuyên ngành (nếu có): ☐ Có   ☐ Không", size=11.0, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)
    them_doan(doc, "5. Ý kiến của Tổ chuyên môn: ........................................................................................................................", size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)

    them_doan(doc, "6. Phê duyệt của Hiệu trưởng", size=12, bold=True, space_after=2)
    them_doan(doc, "Nhà trường xác nhận đã kiểm tra, xác thực kế hoạch thực hiện dự án, tính chính xác của thông tin trong hồ sơ đăng ký và việc tuân thủ quy định của Cuộc thi. Kết quả: ☐ Phê duyệt (mức ☐ b   ☐ c)   ☐ Không phê duyệt. Dự án có yếu tố rủi ro: ☐ Có   ☐ Không. Nếu Có, học sinh kê khai đầy đủ trong Nhật ký nghiên cứu và minh chứng dữ liệu (Phụ lục V); lưu biên bản đánh giá, tài liệu về biện pháp phòng ngừa và giấy phép chuyên ngành (nếu có).", size=11.0, space_after=2)
    them_doan(doc, "Điều kiện kèm theo (nếu có): ........................................................................................................................", size=11.0, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)
    them_doan(doc, "Quy Nhơn, ngày … tháng … năm 2026", size=11.5, italic=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=3)
    _them_bang_khong_vien(
        doc,
        [
            ["Học sinh/Nhóm trưởng", "Người hướng dẫn", "Tổ trưởng chuyên môn", "HIỆU TRƯỞNG"],
            ["(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)", "(Ký, ghi rõ họ tên)"],
            ["\nHuỳnh Gia An", "\n[Họ và tên GVHD]", "\n[Họ và tên Tổ trưởng]", "\n"],
        ],
        widths_cm=[6.4, 6.5, 6.5, 6.5],
        size=11.0, bold_rows={0},
    )

    out = WORD_DIR / "[KHKT 26] Phụ lục IVa - PHIẾU PHÊ DUYỆT KẾ HOẠCH NGHIÊN CỨU.docx"
    doc.save(out)
    return out


def _them_mot_ban_cam_ket(doc, ho_ten_hs: str) -> None:
    them_quoc_hieu_header(doc, nhan_phu_luc="Phụ lục IVb")
    them_doan(doc, "CAM KẾT CỦA HỌC SINH, CHA MẸ/NGƯỜI GIÁM HỘ\nVÀ NGƯỜI HƯỚNG DẪN NGHIÊN CỨU", size=12.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1)
    them_doan(doc, "(Ký trước khi tiến hành nghiên cứu. Dự án tập thể: mỗi học sinh ký 01 cam kết)", size=10.0, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    them_doan_mixed(doc, [("Tên dự án: ", True, False), (f"“{TEN_DE_TAI}”", True, False)], size=10.0, space_after=2)

    them_doan(doc, "1. Học sinh", size=10.5, bold=True, space_after=0.5)
    them_doan(doc, "- Tôi hiểu những rủi ro, nguy hiểm có thể có trong dự án đề xuất; đã đọc quy chế cuộc thi và kế hoạch của trường THPT Quốc Học Quy Nhơn, sẽ tuân thủ mọi quy định trong quá trình nghiên cứu.", size=9.8, space_after=0.5)
    them_doan(doc, "- Tôi tự thực hiện nội dung nghiên cứu cốt lõi; ghi nhật ký trung thực, lưu giữ dữ liệu gốc; khai báo đầy đủ việc sử dụng công nghệ số, trí tuệ nhân tạo; ghi rõ nguồn tài liệu và phần kế thừa.", size=9.8, space_after=0.5)
    them_doan(doc, "- Tôi đã đọc và tuân thủ tuyên ngôn đạo đức: Gian lận khoa học và hành vi sai trái không được cho phép ở mọi nghiên cứu hay cuộc thi. Những hành vi đó gồm đạo văn, giả mạo, sử dụng hoặc trình bày công trình của người khác như của mình, bịa đặt số liệu. Dự án gian lận sẽ bị loại khỏi Cuộc thi.", size=9.8, space_after=1)
    them_doan(doc, f"Họ và tên học sinh: {ho_ten_hs}     Lớp: [...]", size=10.0, bold=True, space_after=0.5)
    them_doan(doc, f"Quy Nhơn, ngày … tháng … năm 2026 — Học sinh (Ký, ghi rõ họ tên)\n{ho_ten_hs}", size=9.8, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=2)

    them_doan(doc, "2. Cha, mẹ/người giám hộ", size=10.5, bold=True, space_after=0.5)
    them_doan(doc, "Tôi đã đọc và hiểu những rủi ro, nguy hiểm có thể có trong dự án; đồng ý cho con tôi tham gia và phối hợp bảo đảm an toàn cho con, nhất là khi nghiên cứu ngoài nhà trường hoặc tham dự vòng thi cấp tỉnh.", size=9.8, space_after=0.5)
    them_doan(doc, "Họ và tên: [Họ tên Cha/Mẹ/Người giám hộ]     Quan hệ với học sinh: [...]", size=9.8, space_after=0.5)
    them_doan(doc, "Quy Nhơn, ngày … tháng … năm 2026 — Cha, mẹ/Người giám hộ (Ký, ghi rõ họ tên)\n[Họ tên Cha/Mẹ/Người giám hộ]", size=9.8, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=2)

    them_doan(doc, "3. Người hướng dẫn nghiên cứu", size=10.5, bold=True, space_after=0.5)
    them_doan(doc, "- Tôi hiểu những rủi ro, nguy hiểm có thể xảy ra trong dự án của học sinh; đã đọc Quy chế Cuộc thi và cam kết tuân thủ mọi quy định trong quá trình hướng dẫn.", size=9.8, space_after=0.5)
    them_doan(doc, "- Tôi cam kết không làm thay học sinh nội dung nghiên cứu cốt lõi; xác nhận nhật ký nghiên cứu ít nhất 01 lần mỗi tháng; kiểm tra khả năng giải thích kết quả và việc sử dụng công nghệ số, AI của học sinh; yêu cầu học sinh tuân thủ tuyên ngôn đạo đức nêu trên và chịu trách nhiệm về liêm chính khoa học theo Quy chế.", size=9.8, space_after=0.5)
    them_doan(doc, "Họ và tên người hướng dẫn: [Họ và tên GVHD]", size=10.0, bold=True, space_after=0.5)
    them_doan(doc, "Quy Nhơn, ngày … tháng … năm 2026 — Người hướng dẫn (Ký, ghi rõ họ tên): [Họ và tên GVHD]", size=9.8, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=0)


def tao_phu_luc_ivb() -> Path:
    doc = tao_tai_lieu_chuan(co_bia_anh=None)
    _them_mot_ban_cam_ket(doc, "Huỳnh Gia An")
    doc.add_page_break()
    _them_mot_ban_cam_ket(doc, "Huỳnh Ngọc Khuê")
    out = WORD_DIR / "[KHKT 26] Phụ lục IVb - CAM KẾT.docx"
    doc.save(out)
    return out


if __name__ == "__main__":
    for fn in [
        tao_ke_hoach_nghien_cuu,
        tao_nhat_ky_phu_luc_v,
        tao_phu_luc_i,
        tao_phu_luc_iva,
        tao_phu_luc_ivb,
    ]:
        p = fn()
        print("Created", p.name)
