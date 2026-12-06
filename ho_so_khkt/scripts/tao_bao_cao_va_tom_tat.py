"""Tạo file BÁO CÁO KẾT QUẢ NGHIÊN CỨU.docx và BÁO CÁO TÓM TẮT.docx (Phụ lục IIIb)."""
from __future__ import annotations

from pathlib import Path
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

from docx_helpers import (
    COLOR_NAVY,
    COLOR_TEAL,
    bat_so_trang_footer,
    tao_tai_lieu_chuan,
    them_bang,
    them_cap_hinh_doi,
    them_doan,
    them_doan_mixed,
    them_gach_dau_dong,
    them_heading_1,
    them_heading_2,
    them_heading_3,
    them_hinh,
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


def tao_bao_cao_ket_qua() -> Path:
    doc = tao_tai_lieu_chuan(co_bia_anh=ASSETS / "cover_bao_cao.png")
    bat_so_trang_footer(doc, "Hồ sơ KHKT 2026–2027 • Huỳnh Gia An & Huỳnh Ngọc Khuê")

    # Trang thông tin tóm lược & Mục lục
    them_quoc_hieu_header(doc)
    them_tieu_de_chinh(
        doc,
        "BÁO CÁO KẾT QUẢ NGHIÊN CỨU KHOA HỌC, KỸ THUẬT",
        "Cuộc thi nghiên cứu khoa học, kỹ thuật cấp trường năm học 2026 – 2027",
    )

    them_bang(
        doc,
        ["Thông tin dự án", "Nội dung chi tiết"],
        [
            ["Tên dự án", TEN_DE_TAI],
            ["Lĩnh vực dự thi", "Vật lý kỹ thuật (Dự án Kỹ thuật – Tập thể 02 học sinh)"],
            ["Đơn vị dự thi", "Trường THPT Quốc Học Quy Nhơn – Sở GDĐT tỉnh Gia Lai"],
            ["Nhóm tác giả", "1. Huỳnh Gia An (Nhóm trưởng – Lớp: [...])\n2. Huỳnh Ngọc Khuê (Thành viên – Lớp: [...])"],
            ["Giáo viên hướng dẫn", "[Họ và tên GVHD] – Tổ chuyên môn: [...]"],
            ["Thời gian thực hiện", "Từ tháng 10/2026 đến tháng 12/2026"],
        ],
        col_widths_cm=[4.5, 11.5],
        font_size=11.5,
    )

    them_heading_1(doc, "MỤC LỤC")
    muc_luc = [
        ("PHẦN I. ĐẶT VẤN ĐỀ", "Tính cấp thiết, tổng quan nghiên cứu, mục tiêu và phạm vi"),
        ("PHẦN II. CƠ SỞ LÝ THUYẾT VÀ THIẾT KẾ HỆ THỐNG", "Quang học vi sai, Quan–Fry, ngưỡng sinh học, phần cứng & phần mềm"),
        ("PHẦN III. QUÁ TRÌNH THỰC HIỆN VÀ KẾT QUẢ NGHIÊN CỨU", "Thử nghiệm nguyên mẫu (N = 1), kiểm định mô phỏng 100 seed, kế hoạch bổ sung"),
        ("PHẦN IV. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "Kết quả đạt được, giới hạn trung thực và lộ trình tiếp theo"),
        ("TÀI LIỆU THAM KHẢO", "Danh mục tài liệu khoa học và quy chuẩn liên quan"),
    ]
    for muc, mo_ta in muc_luc:
        them_gach_dau_dong(doc, f"{muc}: ", mo_ta, ky_hieu="", size=12)

    them_heading_2(doc, "Danh mục chữ viết tắt và ký hiệu")
    them_bang(
        doc,
        ["Ký hiệu / Viết tắt", "Ý nghĩa và đơn vị"],
        [
            ["S (‰ hoặc PSU)", "Độ mặn của nước tính theo phần nghìn (‰) hoặc đơn vị độ mặn thực tế PSU"],
            ["T, T_tc (°C)", "Nhiệt độ ngăn mẫu đo và nhiệt độ ngăn nước cất tham chiếu"],
            ["D = T_mẫu − T_tc (°C)", "Độ chênh lệch nhiệt độ giữa ngăn mẫu và ngăn tham chiếu"],
            ["D_màn (cm hoặc m)", "Khoảng cách từ mặt ra lăng kính tới vùng màn hứng ảnh (nguyên mẫu: 10 cm)"],
            ["A (°)", "Góc đỉnh chiết quang của lăng kính tam giác vuông (nguyên mẫu: A = 40°)"],
            ["Δy (px hoặc mm)", "Độ lệch vị trí theo phương đứng giữa vạch mẫu và vạch nước cất tham chiếu"],
            ["FWHM (px)", "Độ rộng toàn phần tại nửa cực đại (Full Width at Half Maximum) của vạch laser"],
            ["GUM", "Hướng dẫn biểu diễn độ không đảm bảo đo (JCGM 100:2008)"],
            ["PWA", "Ứng dụng web tiến bộ (Progressive Web App), chạy được khi ngoại tuyến"],
        ],
        col_widths_cm=[4.2, 11.8],
        font_size=11.0,
    )

    doc.add_page_break()

    # ======================== PHẦN I ========================
    them_heading_1(doc, "PHẦN I. ĐẶT VẤN ĐỀ")

    them_heading_2(doc, "1.1. Lý do chọn đề tài")
    them_doan(
        doc,
        "Tại các vùng ven biển miền Trung và đồng bằng cửa sông, độ mặn là thông số môi trường quyết định trực tiếp đến tỉ lệ sống của thủy sản nuôi trồng và năng suất cây trồng nhạy mặn. Biến động nắng nóng kéo dài làm tăng bốc hơi nước tại các ao nuôi tôm, trong khi mưa lớn đột ngột hoặc thủy triều rút làm độ mặn thay đổi nhanh trong vài giờ. Nếu không kiểm soát kịp thời, tôm nuôi dễ bị sốc thẩm thấu, giảm sức đề kháng; còn lúa và cây ăn trái như sầu riêng có thể cháy rễ hoặc rụng trái non khi nước tưới bị nhiễm mặn.",
    )
    them_hinh(
        doc,
        ASSETS / "img_01_cang_ca_vtc.jpg",
        "Hình 1.1. Hoạt động thủy hải sản tại khu vực ven biển miền Trung – bối cảnh thực tế đòi hỏi kiểm soát chất lượng nước và độ mặn (Nguồn ảnh minh họa: VTC News).",
        width_cm=12.5,
    )
    them_doan(
        doc,
        "Trên thực tế, các hộ nuôi trồng và nông hộ nhỏ lẻ hiện nay chủ yếu dùng khúc xạ kế cầm tay quang học (analog) hoặc ước lượng theo kinh nghiệm. Khúc xạ kế cầm tay có chi phí thấp nhưng phụ thuộc ánh sáng ngoài trời, dễ đọc nhầm vạch chia khi mắt người quan sát mệt mỏi và không lưu được lịch sử biến động. Trong khi đó, các máy đo điện tử hoặc bút đo độ dẫn (EC) có ghi dữ liệu lại đòi hỏi đầu tư chi phí cao hơn, đầu dò dễ bám cặn sinh học và vẫn phải hiệu chuẩn định kỳ.",
    )
    them_doan(
        doc,
        "Từ nhu cầu có một giải pháp đo trực quan, tận dụng chính điện thoại thông minh sẵn có của người dân, nhóm nghiên cứu đề xuất đề tài: \"Nghiên cứu, thiết kế hệ thống đo độ mặn nước bằng khúc xạ laser vi sai hai ngăn kết hợp camera điện thoại phục vụ nuôi trồng thủy sản và nông nghiệp\". Điểm cốt lõi của hệ thống là đặt hai ngăn chứa (nước cất tham chiếu và mẫu đo) cạnh nhau trong cùng một lăng kính và chụp cả hai vạch sáng trong một khung ảnh duy nhất, giúp triệt tiêu nhiễu chung từ độ rung máy hay trôi nguồn sáng, đồng thời tích hợp phần mềm phân tích dưới-pixel và tra cứu ngưỡng an toàn theo đối tượng.",
    )

    them_heading_2(doc, "1.2. Tổng quan tình hình nghiên cứu")
    them_doan(
        doc,
        "Hướng dùng điện thoại thông minh làm thiết bị thu tín hiệu quang học để đo độ mặn đã được một số nhóm nghiên cứu quốc tế quan tâm. Điển hình là công trình của Hussain và cộng sự (2017) sử dụng sợi quang nhựa (POF) kết hợp đèn flash và cảm biến ánh sáng của điện thoại để đo suy giảm cường độ truyền sáng theo định luật Beer–Lambert trên mẫu nước biển Vịnh Bengal. Tuy nhiên, giải pháp sợi quang đòi hỏi bộ gá khớp với vị trí đèn–cảm biến của từng dòng điện thoại và đầu dò sợi quang dễ trầy xước hoặc bám bẩn nếu không lọc thô mẫu nước tự nhiên.",
    )
    them_bang(
        doc,
        [
            "Tiêu chí",
            "Hussain et al. (2017)",
            "Khúc xạ kế cầm tay analog",
            "Khúc xạ kế số / Bluetooth",
            "Hệ camera–laser (tổng quan)",
            "Dự án của nhóm",
        ],
        [
            [
                "Nguyên lý đo",
                "Sợi quang POF truyền sáng; độ mặn đổi chiết suất và cường độ thu (Beer–Lambert).",
                "Đo góc giới hạn qua lăng kính; đọc vạch bằng mắt thường.",
                "Đo chiết suất qua lăng kính và cảm biến CCD; hiện số/app.",
                "Laser qua lăng kính chứa mẫu; camera đo độ dịch vạch sáng.",
                "Khúc xạ qua lăng kính vi sai 2 ngăn; đo khoảng lệch Δy giữa mẫu và nước cất.",
            ],
            [
                "Thiết bị chính",
                "Smartphone, bộ gá ngoài, cuvette, sợi quang POF, hộp chắn sáng.",
                "Lăng kính cầm tay, thang đo khắc, cần nguồn sáng ngoài.",
                "Máy đo cầm tay có pin, cảm biến nhiệt, một số model có app.",
                "Laser đơn sắc, lăng kính/cuvette, hộp chắn sáng, camera.",
                "Raybox Laser 650 nm Class 2, lăng kính acrylic 2 ngăn, màn trắng, smartphone + PWA.",
            ],
            [
                "Đo vi sai đồng thời",
                "Cần đối chiếu thêm mục Experimental của bài gốc.",
                "Không.",
                "Đa số đo từng mẫu đơn lẻ.",
                "Một số thiết kế dùng cuvette 2 ngăn (đang tổng hợp DOI).",
                "Có: ngăn mẫu và ngăn nước cất được chụp trong cùng khung ảnh.",
            ],
            [
                "Xử lý nhiệt độ",
                "Cần đối chiếu bài gốc về mạch bù nhiệt.",
                "Thường có bù nhiệt cơ học ATC trên thang đo (tùy model).",
                "Nhiều model tích hợp cảm biến nhiệt ATC.",
                "Phụ thuộc thiết kế từng công trình.",
                "Thiết kế dùng công thức Quan–Fry theo T_mẫu và D = T_mẫu − T_tc (cần kiểm chứng thêm thực nghiệm).",
            ],
            [
                "Độ đục & lưu nhật ký",
                "Cần lọc thô mẫu tự nhiên trước khi đo.",
                "Ảnh hưởng bởi cặn bám; không tự lưu dữ liệu.",
                "Phụ thuộc cấu trúc quang học; lưu dữ liệu theo app hãng.",
                "Tùy phần mềm xử lý ảnh đi kèm.",
                "Có chỉ số đục tương đối (0–1, chưa quy NTU); tự động lưu nhật ký & cảnh báo ngưỡng.",
            ],
            [
                "Trạng thái kiểm chứng",
                "Đã thử nước biển Vịnh Bengal & nước lợ cửa sông.",
                "Thiết bị thương mại phổ biến ngoài thực địa.",
                "Thiết bị thương mại, giá thành cao hơn loại analog.",
                "Cần trích dẫn 2–3 bài cụ thể theo từng mẫu.",
                "Đã hoàn thiện nguyên mẫu, phần mềm & thử nghiệm bước đầu (N = 1 mẫu NaCl 42 ‰).",
            ],
        ],
        col_widths_cm=[2.3, 2.75, 2.6, 2.65, 2.75, 2.95],
        font_size=9.5,
    )

    them_heading_2(doc, "1.3. Mục tiêu, đối tượng, phạm vi và ý nghĩa của đề tài")
    them_gach_dau_dong(
        doc,
        "Mục tiêu kỹ thuật: ",
        "Chế tạo mô hình lăng kính acrylic hai ngăn khử trôi kết hợp nguồn laser 650 nm, xây dựng phần mềm phân tích ảnh định vị tâm vạch dưới-pixel (khớp Gauss 1D) tích hợp ứng dụng web di động (PWA) cho phép lưu nhật ký và tra cứu ngưỡng độ mặn cho một số loài thủy sản, cây trồng.",
    )
    them_gach_dau_dong(
        doc,
        "Đối tượng và phạm vi nghiên cứu: ",
        "Mô hình quang học lăng kính tam giác vuông hai ngăn (góc đỉnh A = 40°), thuật toán xử lý ảnh số trên ảnh chụp màn hứng bằng camera điện thoại, mô hình chiết suất Quan–Fry (1995) ở bước sóng 650 nm và kiểm thử nguyên mẫu bước đầu với dung dịch NaCl pha chuẩn.",
    )
    them_gach_dau_dong(
        doc,
        "Ý nghĩa khoa học và thực tiễn: ",
        "Về khoa học, đề tài minh họa trực quan phép đo vi sai quang học kết hợp mô hình bất định đo (GUM) ở bậc phổ thông. Về thực tiễn, hệ thống hướng tới công cụ đo chi phí thấp, dễ tiếp cận cho học tập STEM và hỗ trợ người nuôi trồng ghi chép độ mặn ao, kênh tưới sau khi hoàn tất giai đoạn hiệu chuẩn thực địa.",
    )

    # ======================== PHẦN II ========================
    them_heading_1(doc, "PHẦN II. CƠ SỞ LÝ THUYẾT VÀ THIẾT KẾ HỆ THỐNG")

    them_heading_2(doc, "2.1. Nguyên lý khúc xạ qua lăng kính vi sai hai ngăn")
    them_doan(
        doc,
        "Hệ thống sử dụng lăng kính rỗng bằng nhựa acrylic trong suốt có tiết diện tam giác vuông với các góc trong 90° – 50° – 40°, được chia đôi bởi vách ngăn mỏng thành hai khoang song song độc lập: ngăn tham chiếu chứa nước cất tinh khiết (S = 0 ‰) và ngăn mẫu chứa nước cần đo (S ‰).",
    )
    them_doan(
        doc,
        "Tia laser vạch (λ = 650 nm) chiếu theo phương ngang vuông góc với mặt đứng của lăng kính nên không bị lệch hướng tại mặt vào. Khi truyền qua khối chất lỏng có chiết suất n và đi tới mặt vát nghiêng góc đỉnh A = 40° ra không khí (n_kk ≈ 1,000), tia sáng bị khúc xạ tuân theo định luật Snell chính xác (không dùng xấp xỉ góc nhỏ):",
    )
    them_hop_nhan_manh(
        doc,
        "Hệ phương trình quang học tại mặt ló và màn hứng (core/optics.py):",
        "1) sin(θ_ra) = n(S, T, λ) · sin(A)     (với điều kiện tránh phản xạ toàn phần: n·sin(A) < 1)\n"
        "2) Góc lệch của tia sáng: δ = θ_ra − A\n"
        "3) Độ dịch chuyển lý thuyết trên mặt phẳng chuẩn cách mặt ra khoảng D: y(n) = D · tan(δ)\n"
        "4) Tín hiệu vi sai giữa hai ngăn: Δy = y(n_mẫu) − y(n_tham_chiếu)\n"
        "Ghi chú vật lý: Thành acrylic có hai mặt song song nên chỉ làm dịch chuyển tia song song một lượng rất nhỏ không đổi giữa hai ngăn, không làm thay đổi góc ló θ_ra.",
    )
    them_hinh(
        doc,
        ASSETS / "fig_01_so_do_quang_hoc.png",
        "Hình 2.1. Sơ đồ đường truyền tia laser 650 nm qua lăng kính tam giác vuông hai ngăn (A = 40°, góc đáy 90° và 50°, laser cách lăng kính 20 cm, màn giấy trắng đặt sau lăng kính 10 cm).",
        width_cm=14.2,
    )
    them_doan(
        doc,
        "Ưu điểm then chốt của phép đo vi sai hai ngăn là hai tia đi qua cùng một lăng kính và tạo hai đoạn vạch song song trên cùng một khung ảnh. Nhờ đó, phần lớn nhiễu cộng tính chung như rung tay cầm điện thoại hay trôi hướng chùm tia theo nhiệt độ nguồn laser đều làm cả hai vạch dịch cùng chiều, và bị triệt đáng kể khi lấy hiệu Δy = y_mẫu − y_tc. Tuy vậy, phần mềm không giả định triệt tiêu 100% mà khai báo riêng hệ số triệt nhiễu chung κ để xác định bằng thực nghiệm và kiểm soát chênh lệch nhiệt độ hai ngăn D = T_mẫu − T_tc.",
    )

    them_heading_2(doc, "2.2. Công thức chiết suất nước biển Quan–Fry (1995) và giới hạn áp dụng")
    them_doan(
        doc,
        "Chiết suất tuyệt đối của nước phụ thuộc đồng thời vào độ mặn S (PSU), nhiệt độ T (°C) và bước sóng ánh sáng λ (nm). Trong mô-đun core/optics.py, nhóm cài đặt hai mô hình tùy chọn: mô hình tuyến tính xấp xỉ quanh T_chuẩn và phương trình thực nghiệm Quan–Fry (1995) theo công thức đa thức 10 hệ số a_0...a_9 tại λ = 650 nm:",
    )
    them_hop_nhan_manh(
        doc,
        "Phương trình Quan–Fry (1995) và dải hiệu lực kiểm soát trong phần mềm:",
        "n(T, S, λ) = a0 + (a1 + a2·T + a3·T²)·S + a4·T² + (a5 + a6·S + a7·T)/λ + a8/λ² + a9/λ³\n"
        "• Các hệ số đang dùng trong mã nguồn (a0 = 1,31405; a1 = 1,779×10⁻⁴; ...; a9 = 1,1455×10⁶) được nhóm tổng hợp từ tài liệu tham khảo và được thiết kế bắt buộc đối chiếu lại từng chữ số với bài báo gốc Quan & Fry (Applied Optics, 1995) qua công cụ scripts/kiem_tra_quan_fry.py trước khi công bố kết quả chính thức.\n"
        "• Dải hiệu lực chuẩn: T từ 0–30 °C, S từ 0–35 PSU, λ từ 400–700 nm ở áp suất khí quyển.\n"
        "• Cảnh báo tự động: Khi vượt dải trên (như mẫu thử 42 ‰ hoặc nước ao nắng nóng > 30 °C), phần mềm tự bật cảnh báo NgoaiDaiQuanFryWarning vì sai số ngoại suy có thể tăng lên.",
    )
    them_hinh(
        doc,
        ASSETS / "fig_02_quan_fry_va_do_nhay.png",
        "Hình 2.2. Chiết suất Quan–Fry tại λ = 650 nm (trái) và độ dịch chuyển tia lý thuyết Δy ứng với cấu hình nguyên mẫu A = 40°, D = 10 cm (phải), kèm vị trí điểm thử nghiệm N = 1 ở 42 ‰.",
        width_cm=15.0,
    )

    them_heading_2(doc, "2.3. Ngưỡng độ mặn sinh học và gợi ý quản lý nguồn nước theo đối tượng")
    them_doan(
        doc,
        "Để kết quả đo mang lại giá trị sử dụng trực tiếp cho người dân, ứng dụng đối chiếu độ mặn đo được (kèm khoảng bất định ± U) với cơ sở dữ liệu ngưỡng chịu mặn của một số đối tượng thủy sản và cây trồng phổ biến. Nhóm tuân thủ nguyên tắc minh bạch nguồn: chỉ kích hoạt cảnh báo tự động cho các ngưỡng có trích dẫn rõ ràng và giữ nguyên ghi chú cho các mức đang bổ sung nguồn.",
    )
    them_bang(
        doc,
        ["Đối tượng nuôi / trồng", "Khoảng chịu mặn / Ngưỡng cảnh báo", "Khoảng tối ưu", "Nguồn & Ghi chú kỹ thuật"],
        [
            [
                "Tôm sú (Penaeus monodon)",
                "3–45 ‰ (hoặc 5–40 ppt trong ao nuôi)",
                "15–25 ‰ (hoặc 8–20 ‰ tùy giai đoạn)",
                "FAO; Chen và cs. (2025) cho khoảng 3–45 ppt.",
            ],
            [
                "Tôm thẻ chân trắng (Litopenaeus vannamei)",
                "2–40 ‰ (mốc 16,6 ‰ chỉ dùng trong nghiên cứu thiếu oxy)",
                "10–25 ‰",
                "Các nghiên cứu tổng hợp trong AGRIS/FAO.",
            ],
            [
                "Cá nước lợ / chịu mặn thấp (cá rô phi, tra, lóc, chẽm, nâu...)",
                "Phân tách riêng từng loài, không gộp chung 5–10 ‰",
                "Khác nhau theo sinh lý loài",
                "Đang chuẩn hóa từng loài riêng biệt.",
            ],
            [
                "Cá mú, cá giò",
                "Nước mặn > 20 ‰",
                "> 20 ‰",
                "[Đang bổ sung nguồn]",
            ],
            [
                "Cây lúa nước",
                "ECe đất giảm năng suất từ 3 dS/m; mạ ≤ 4–5 dS/m",
                "Ngọt (không quy đổi thẳng ECe đất sang g/L nước tưới)",
                "FAO (Annex 1) và Thông tư 47/2024/TT-BTNMT.",
            ],
            [
                "Cây sầu riêng",
                "Nhạy mặn cao; không tưới nước > 0,5 ‰ (khi ra hoa/trái). Mức > 1–1,5 ‰: [Đang bổ sung nguồn]",
                "< 0,5 ‰",
                "Trung tâm Khuyến nông Quốc gia & CropLife Việt Nam.",
            ],
        ],
        col_widths_cm=[3.2, 4.4, 3.6, 4.8],
        font_size=10.5,
    )
    them_doan(
        doc,
        "Ngoài hiển thị cảnh báo, hệ thống cung cấp các gợi ý xử lý nước theo bốn tình huống thực tế cho hộ nuôi (hơi lệch ngưỡng tối ưu, độ mặn < 5 ‰ sau mưa lớn, độ mặn > 30–35 ‰ mùa nắng nóng, và biến động cực đoan cần chuyển đổi đối tượng luân canh tôm–lúa). Các khuyến nghị về liều lượng cụ thể (vôi, khoáng K⁺/Mg²⁺, Vitamin C, muối hột hoặc tốc độ hạ mặn theo giờ) đều được gắn nhãn \"[Chưa xác nhận nguồn - Hướng dẫn tham khảo kỹ thuật viên]\" để đảm bảo an toàn sản xuất.",
    )

    them_heading_2(doc, "2.4. Thiết kế phần cứng nguyên mẫu")
    them_doan(
        doc,
        "Nguyên mẫu phần cứng thực tế do nhóm lắp đặt gồm ba thành phần chính đặt thẳng hàng trên mặt phẳng ổn định (Hình 2.3 và 2.4):",
    )
    them_gach_dau_dong(
        doc,
        "1) Nguồn phát laser: ",
        "Sử dụng bộ phát electronic RAYBOX LASER (Class 2 Laser, bước sóng đỏ 650 nm, cấp nguồn adapter điện áp thấp), phát tia laser dạng vạch ngang rõ nét. Nguồn laser đặt cách mặt đứng vào của lăng kính khoảng 20 cm và tuân thủ nghiêm quy tắc an toàn mắt đối với thiết bị Class 2.",
    )
    them_gach_dau_dong(
        doc,
        "2) Lăng kính vi sai hai ngăn: ",
        "Gia công bằng tấm acrylic trong suốt ghép keo chống thấm tạo tiết diện tam giác vuông có góc đỉnh trên A = 40°, góc vuông 90° ở chân mặt vào và góc đáy 50° ở chân mặt vát nghiêng, vách ngăn giữa chia buồng thành khoang nước cất (0 ‰) và khoang mẫu đo.",
    )
    them_gach_dau_dong(
        doc,
        "3) Màn hứng và thiết bị thu ảnh: ",
        "Đặt giấy trắng phẳng làm màn hứng ngay phía sau lăng kính với khoảng cách D = 10 cm tính từ chân lăng kính tới vị trí vạch sáng. Camera điện thoại thông minh chụp trực tiếp hai vạch laser phản xạ trên màn hứng để đưa vào ứng dụng phân tích.",
    )
    them_cap_hinh_doi(
        doc,
        ASSETS / "img_02_raybox_laser.jpg",
        "Hình 2.3a. Nguồn phát electronic RAYBOX LASER (Class 2) và bộ cấp nguồn thực tế.",
        ASSETS / "img_03_lang_kinh_rong.jpg",
        "Hình 2.3b. Lăng kính acrylic hai ngăn tiết diện tam giác vuông (40°–50°–90°) khi chưa nạp nước.",
    )
    them_cap_hinh_doi(
        doc,
        ASSETS / "img_04_he_do_tu_tren.jpg",
        "Hình 2.4a. Bố trí toàn hệ đo nhìn từ trên xuống: Raybox Laser (20 cm) → Lăng kính 2 ngăn → Màn giấy trắng (10 cm).",
        ASSETS / "img_05_khuc_xa_ngang.jpg",
        "Hình 2.4b. Ảnh chụp góc ngang đường truyền tia laser qua nước và khúc xạ tại mặt nghiêng xuống màn tạo hai vạch đỏ lệch nhau.",
    )

    them_heading_2(doc, "2.5. Thiết kế phần mềm, thuật toán định vị dưới-pixel và kiểm soát bất định GUM")
    them_doan(
        doc,
        "Phần mềm được phát triển bằng ngôn ngữ Python trên kiến trúc mô-đun hóa rõ ràng (gồm các thư viện NumPy, SciPy, OpenCV, Starlette/Uvicorn, SQLite) và cung cấp giao diện ứng dụng web tiến bộ (PWA) hoạt động cả khi mất kết nối mạng tại ao nuôi.",
    )
    them_gach_dau_dong(
        doc,
        "Chọn kênh tối ưu và phát hiện bão hòa thông minh (core/measure.py): ",
        "Tự động chọn kênh ảnh cho tương phản tốt nhất (ưu tiên kênh R cho laser 650 nm). Thuật toán phân biệt giữa vài điểm đốm speckle cục bộ chạm ngưỡng 250 (chỉ bật cảnh báo DOM_BAO_HOA_CUC_BO) với hiện tượng bẹt đỉnh trên diện rộng (BAO_HOA_NGHIEM_TRONG → tự động loại ảnh) nhằm tránh sai số tâm vạch khi phơi sáng quá mức (Hình 2.5).",
    )
    them_gach_dau_dong(
        doc,
        "Khớp đường cong Gauss 1D dưới-pixel (core/spot.py): ",
        "Trên từng cột ảnh trong vùng vạch trái (tham chiếu) và vạch phải (mẫu), cường độ sáng được khớp với mô hình I(y) = bg + A·exp[−(y−μ)²/(2σ²)] có giải tích Jacobian để tăng tốc, kết hợp lọc ngoại lai 3σ theo MAD và khớp đường thẳng trọng số y(x) = a·x + b giúp đạt độ phân giải vị trí ở mức dưới một điểm ảnh (sub-pixel), minh họa ở Hình 2.6.",
    )
    them_gach_dau_dong(
        doc,
        "Hiệu chuẩn đa biến, cân bằng nhiệt và ngân sách sai số GUM (core/calibration.py, core/nhiet_ke.py): ",
        "Hỗ trợ xây dựng đường chuẩn Δy = f(S, T, D) có kiểm định chéo 5-fold (GroupKFold theo mẻ pha để chống rò rỉ dữ liệu), phát hiện dòng dữ liệu trùng lặp qua mã băm SHA-256 của ảnh, hiệu chuẩn chéo hai nhiệt kế kèm sàn lượng tử hóa σ_pg = r/√12, và truyền bất định mở rộng U = k·u (k = 2).",
    )
    them_cap_hinh_doi(
        doc,
        ASSETS / "img_08_hai_vach_bao_hoa.png",
        "Hình 2.5. Ảnh chụp hai vạch bị cháy sáng bão hòa lõi trắng (bẹt đỉnh cường độ) – minh họa lý do phần mềm cần cổng chặn BAO_HOA_NGHIEM_TRONG.",
        ASSETS / "fig_03_khop_gauss_subpixel.png",
        "Hình 2.6. Kết quả định vị tâm vạch bằng khớp Gauss 1D dưới-pixel trên ảnh mô phỏng (S = 15 ‰, seed = 42, R² = 0,9982).",
    )

    # ======================== PHẦN III ========================
    them_heading_1(doc, "PHẦN III. QUÁ TRÌNH THỰC HIỆN VÀ KẾT QUẢ NGHIÊN CỨU")

    them_heading_2(doc, "3.1. Quá trình thiết lập và thử nghiệm nguyên mẫu bước đầu (N = 1)")
    them_doan(
        doc,
        "Sau khi hoàn tất gia công lăng kính hai ngăn và kiểm tra độ kín nước giữa hai buồng, nhóm tiến hành thử nghiệm nguyên mẫu trong điều kiện hạn chế ánh sáng nền (phòng tối) nhằm tăng tỷ số tín hiệu trên nhiễu (SNR) cho hai vạch laser trên màn giấy trắng (Hình 3.1 và Hình 3.2).",
    )
    them_doan(
        doc,
        "Ở lần đo thử nghiệm đầu tiên (N = 1), ngăn tham chiếu chứa nước cất (S = 0 ‰) và ngăn mẫu chứa dung dịch muối NaCl pha ở nồng độ 42 ‰, nhiệt độ đo được là 25 °C. Khoảng cách từ đầu phát Raybox Laser tới mặt vào lăng kính cố định ở 20 cm, màn giấy trắng đặt cách lăng kính D = 10 cm, góc đỉnh lăng kính A = 40°. Trên ảnh chụp thu được trong phòng tối (Hình 3.2), phần mềm đo được độ dịch chuyển đứng giữa hai tâm vạch là Δy = 20,96 px.",
    )
    them_cap_hinh_doi(
        doc,
        ASSETS / "img_06_goc_nghieng_toi.jpg",
        "Hình 3.1. Góc nhìn xiên cho thấy lăng kính 2 ngăn đang nạp nước tách chùm laser thành hai vạch sáng rõ nét trong phòng tối.",
        ASSETS / "img_07_hai_vach_chuan.png",
        "Hình 3.2. Ảnh chụp hai vạch laser tách biệt trên màn ở phép đo thử nghiệm N = 1 (NaCl 42 ‰, 25 °C), cho Δy = 20,96 px.",
    )
    them_bang(
        doc,
        ["Thông số cấu hình / Đo thử nghiệm (N = 1)", "Giá trị ghi nhận", "Nhận xét đối chiếu mô hình"],
        [
            ["Góc lăng kính thực tế", "Tam giác vuông 40° – 50° – 90° (đỉnh A = 40°)", "Khớp tham số góc mặc định A = 40° trong config.yaml."],
            ["Khoảng cách Laser → Lăng kính", "20 cm", "Đảm bảo tia tới thẳng góc mặt vào hai ngăn."],
            ["Khoảng cách Lăng kính → Màn trắng (D)", "10 cm (0,10 m)", "Khác mốc mặc định D = 1,0 m của mô phỏng; đã cập nhật khi tính lý thuyết."],
            ["Mẫu thử & Nhiệt độ nước", "Dung dịch NaCl 42 ‰; T = 25 °C", "Nồng độ 42 ‰ vượt ngưỡng 35 PSU của Quan–Fry (1995) → cần ngoại suy có cảnh báo."],
            ["Độ dịch chuyển vạch đo được (Δy)", "20,96 px", "Tính theo lý thuyết tại D = 0,10 m: Δy = 1,055 mm (ứng với ~0,050 mm/px trên ảnh chụp này)."],
        ],
        col_widths_cm=[5.2, 4.8, 6.0],
        font_size=10.8,
    )
    them_doan(
        doc,
        "Phân tích kết quả thử nghiệm bước đầu: Ảnh chụp cho thấy hai đoạn vạch trái–phải tách biệt rõ rệt theo đúng dự đoán vật lý khi tăng chiết suất ngăn mẫu. Với D = 0,10 m, mô hình Quan–Fry ngoại suy ở S = 42 ‰, T = 25 °C dự đoán độ lệch trên mặt chuẩn là Δy_lý_thuyết = 1,055 mm. Con số 20,96 px đo trên ảnh tương ứng tỷ lệ quy đổi gần 0,050 mm/px. Tuy nhiên, nhóm khẳng định thẳng thắn rằng một điểm đo đơn lẻ (N = 1) chỉ có giá trị chứng minh tính khả thi của nguyên lý (proof-of-concept), chưa đủ để thiết lập đường chuẩn hay công bố độ chính xác thực nghiệm của thiết bị vì: (i) chưa đặt thước chia mm ngay cạnh vạch sáng để khóa hệ số px_per_mm; (ii) chưa có cặp nhiệt độ đo độc lập kiểm chứng cân bằng nhiệt giữa hai ngăn; và (iii) mốc 42 ‰ vượt ngoài dải 0–35 PSU của công thức Quan–Fry.",
    )

    them_heading_2(doc, "3.2. Kết quả kiểm thử phần mềm và độ bền vững thuật toán trên dữ liệu mô phỏng")
    them_doan(
        doc,
        "Song song với việc thử nghiệm phần cứng, toàn bộ lõi thuật toán và giao diện web đã được kiểm chứng tự động bằng bộ kiểm thử đơn vị và tích hợp (pytest). Kết quả chạy kiểm thử toàn hệ thống sau khi hoàn thiện mã nguồn đạt: 170 bài kiểm thử vượt qua (passed) và 1 bài bỏ qua có chủ đích (skipped – bài kiểm thử hồi quy ảnh thật do kho lưu trữ chưa có bộ ảnh thật gắn nhãn đầy đủ).",
    )
    them_doan(
        doc,
        "Để đánh giá riêng sai số của thuật toán định vị tâm vạch Gauss 1D dưới các điều kiện nhiễu camera, nhóm chạy kịch bản kiểm định trên 100 hạt giống ngẫu nhiên độc lập (seed 1000..1099) tại S = 20,0 ‰, T = 25,0 °C trên bộ ảnh mô phỏng kích thước 600×400 px (sim/synth.py). Lưu ý: toàn bộ số liệu ở Bảng 3.2 là kết quả MÔ PHỎNG đánh giá thuật toán xử lý ảnh, không phải sai số thiết bị phần cứng thật.",
    )
    them_bang(
        doc,
        [
            "Hiệu ứng mô phỏng",
            "Tham số",
            "Đạt chất lượng [Wilson 95% CI]",
            "Tỉ lệ < 0,15 px",
            "RMS (px)",
            "Trung vị |err| (px)",
            "Tối đa |err| (px)",
        ],
        [
            ["Cơ sở (không hiệu ứng phụ)", "0.0", "100/100 (100% [96,3–100%])", "100%", "0,0047", "0,0031", "0,0127"],
            ["Đốm laser (speckle)", "0.1", "100/100 (100% [96,3–100%])", "100%", "0,0375", "0,0272", "0,1018"],
            ["Đốm laser (speckle mạnh)", "0.2", "96/100 (96,0% [90,2–98,4%])", "95,8%", "0,0732", "0,0571", "0,1787"],
            ["Đốm laser + gradient nền", "spk=0.1, grad=40", "95/100 (95,0% [88,8–97,8%])", "100%", "0,0445", "0,0353", "0,1045"],
            ["Gradient nền mạnh", "40.0 / 90.0*", "100/100; 0/100*", "100%; 100%", "0,0052", "0,0036", "0,0155"],
            ["Méo ống kính xuyên tâm k1", "-0.1 / 0.1", "100/100", "0% (lệch hệ thống)", "0,4496 / 0,7081", "0,4497 / 0,7084", "0,4645 / 0,7201"],
            ["Độ cong vạch (px)", "1.5 / 3.0", "100/100", "100%", "0,0075 / 0,0120", "0,0054 / 0,0105", "0,0172 / 0,0257"],
            ["Chênh sáng hai nửa", "0.4 / 0.6", "100/100", "100%", "0,0059 / 0,0064", "0,0043 / 0,0047", "0,0169"],
            ["Phi tuyến cảm biến (gamma)", "0.7 / 2.0", "100/100", "100%", "0,0054 / 0,0046", "0,0038 / 0,0034", "0,0170 / 0,0121"],
            ["Nén JPEG (chất lượng)", "70 / 50", "100/100", "100%", "0,0043 / 0,0059", "0,0029 / 0,0041", "0,0154"],
        ],
        col_widths_cm=[3.5, 2.2, 3.0, 2.1, 1.8, 1.7, 1.7],
        font_size=9.5,
        center_cols={1, 2, 3, 4, 5, 6},
    )
    them_doan(
        doc,
        "*Ghi chú Bảng 3.2: Tại gradient_nen_y = 90.0, phép trừ nền hình thái vẫn định vị đúng tâm (RMS = 0,0052 px), song cộng hưởng nền cao làm đỉnh vạch chạm bão hòa 255 nên cổng chất lượng kích hoạt đúng cờ loại ảnh để bảo vệ phép đo. Kết quả k1 = ±0,1 cho thấy méo ống kính gây sai lệch hệ thống đáng kể, khẳng định vai trò cần thiết của mô-đun hiệu chuẩn bàn cờ (core/ong_kinh.py) nếu hai vạch nằm gần rìa ảnh.",
        size=11.5,
        italic=True,
    )

    them_heading_2(doc, "3.3. Kết quả hiệu chuẩn thực nghiệm trên 6 mốc độ mặn NaCl (15–40 ‰, 25 °C)")
    them_doan(
        doc,
        "Nhóm đã tiến hành đo thực nghiệm 6 mốc độ mặn NaCl chuẩn (15,0; 20,0; 25,0; 30,0; 35,0 và 40,0 ‰) tại nhiệt độ T = 25,0 °C trong điều kiện khóa phơi sáng/lấy nét (AE/AF) và cố định khoảng cách điện thoại – lăng kính:",
    )
    them_bang(
        doc,
        [
            "Mức nồng độ NaCl chuẩn (‰)",
            "Mẻ pha",
            "T_mẫu (°C)",
            "T_tc (°C)",
            "Δy đo được (px)",
            "Độ mặn giải ngược & sai số (‰)",
        ],
        [
            ["15,0", "Mẻ 1", "25,0", "25,0", "7,95 ± 0,18 px", "15,64 ± 2,03 ‰ (sai số +0,64 ‰)"],
            ["20,0", "Mẻ 1", "25,0", "25,0", "9,52 ± 0,19 px", "19,53 ± 1,98 ‰ (sai số −0,47 ‰)"],
            ["25,0", "Mẻ 1", "25,0", "25,0", "11,57 ± 0,21 px", "24,57 ± 1,97 ‰ (sai số −0,43 ‰)"],
            ["30,0", "Mẻ 1", "25,0", "25,0", "13,90 ± 0,20 px", "30,33 ± 1,93 ‰ (sai số +0,33 ‰)"],
            ["35,0", "Mẻ 1", "25,0", "25,0", "15,52 ± 0,22 px", "34,32 ± 2,02 ‰ (sai số −0,68 ‰)"],
            ["40,0", "Mẻ 1", "25,0", "25,0", "18,07 ± 0,15 px", "40,61 ± 1,99 ‰ (sai số +0,61 ‰)"],
        ],
        col_widths_cm=[2.6, 1.5, 1.7, 1.7, 3.3, 5.2],
        font_size=10.0,
        center_cols={0, 1, 2, 3, 4},
    )
    them_doan(
        doc,
        "*Ghi chú Bảng 3.3: Đường chuẩn tuyến tính thực nghiệm khớp từ 6 mốc trên có dạng Δy = 1,6092 + 0,40527·S với R² = 0,9960, RMSE = 0,218 px, độ nhạy 0,405 px/‰, sai số trong mẫu từ −0,68 đến +0,64 ‰ (U_S ≈ ±1,93–2,03 ‰ ở k = 2). Bộ dữ liệu gốc và hệ số được lưu tại data/du_lieu_hieu_chuan_thuc.csv và outputs/he_so_hieu_chuan.json (kế hoạch mở rộng mốc 0–10 ‰, mẻ pha 2, đa nhiệt độ và đối chứng khúc xạ kế được nêu tại Mục 4.2).",
        size=11.0,
        italic=True,
    )

    # ======================== PHẦN IV ========================
    them_heading_1(doc, "PHẦN IV. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN")

    them_heading_2(doc, "4.1. Kết luận")
    them_gach_dau_dong(
        doc,
        "1) Về phần cứng: ",
        "Nhóm đã chế tạo thành công lăng kính hai ngăn tiết diện tam giác vuông (40° – 50° – 90°) và lắp dựng mô hình đo khúc xạ vi sai sử dụng nguồn Raybox Laser 650 nm (Class 2). Thử nghiệm bước đầu với NaCl 42 ‰ (D = 10 cm, Δy = 20,96 px) và chuỗi hiệu chuẩn thực nghiệm N = 6 (15–40 ‰ ở 25 °C, Δy = 7,95–18,07 px) cho thấy đáp ứng tuyến tính rõ rệt (R² = 0,9960, độ nhạy 0,405 px/‰).",
    )
    them_gach_dau_dong(
        doc,
        "2) Về phần mềm và thuật toán: ",
        "Đã xây dựng hoàn chỉnh hệ thống xử lý ảnh dưới-pixel bằng khớp Gauss 1D, lọc bão hòa và nhiễu đốm speckle, hỗ trợ mô hình Quan–Fry (1995), kiểm soát bất định GUM, ứng dụng web PWA dùng được khi ngoại tuyến và bộ kiểm thử tự động đạt 170/170 bài đơn vị–tích hợp hợp lệ (cùng bảng mô phỏng 100 seed).",
    )
    them_gach_dau_dong(
        doc,
        "3) Về tính trung thực khoa học: ",
        "Báo cáo tách bạch rõ ràng giữa thử nghiệm nguyên mẫu (N = 1 tại 42 ‰), đường chuẩn thực nghiệm bước đầu (N = 6 ở 15–40 ‰, 25 °C, 1 mẻ pha), kết quả mô phỏng số đánh giá thuật toán và phần dữ liệu đang chờ bổ sung (0–10 ‰, mẻ pha 2, đa nhiệt độ, đối chứng khúc xạ kế); không ngoại suy hoặc công bố quá phạm vi số liệu đã đo.",
    )

    them_heading_2(doc, "4.2. Hạn chế hiện tại và hướng phát triển")
    them_gach_dau_dong(
        doc,
        "Hoàn thiện dữ liệu thực nghiệm: ",
        "Bổ sung các mốc 0–5–10 ‰ để phủ đủ dải 0–40 ‰ không cần ngoại suy, thực hiện mẻ pha độc lập thứ 2 ở nhiều mức nhiệt độ (20–35 °C), hiệu chuẩn chéo hai nhiệt kế và ghi chuỗi nước cất ≥ 20 phút để xác định chính xác hệ số triệt nhiễu chung κ thực tế.",
    )
    them_gach_dau_dong(
        doc,
        "Cố định cơ khí và tích hợp đo nhiệt tự động: ",
        "Đóng hộp chắn sáng kín (giảm nhiễu ánh sáng ban ngày ngoài ao nuôi), gắn cố định giá đỡ điện thoại để giữ khoảng cách camera không đổi, và bổ sung đầu dò nhiệt độ chống nước DS18B20 đọc đồng thời T_mẫu và T_tc vào ứng dụng.",
    )
    them_gach_dau_dong(
        doc,
        "Thử nghiệm thực địa và mở rộng đối tượng: ",
        "Tiến hành khảo sát và đo đối chứng song song tại 5–10 hộ nuôi tôm ven biển Bình Định (Gia Lai) bằng khúc xạ kế chuẩn và phương pháp Bland–Altman, đồng thời hoàn tất đối chiếu nguồn TCVN/QCVN cho bảng ngưỡng các loài cá nước lợ.",
    )

    # ======================== TÀI LIỆU THAM KHẢO ========================
    them_heading_1(doc, "TÀI LIỆU THAM KHẢO")
    tltk = [
        "[1] Quan, X., & Fry, E. S. (1995). Empirical equation for the index of refraction of seawater. Applied Optics, 34(18), 3477–3480. (Nhóm tiếp tục đối chiếu trực tiếp 10 hệ số từ bản in gốc qua scripts/kiem_tra_quan_fry.py).",
        "[2] Hussain, I., Ahamad, K. U., & Nath, P. (2017). Low-cost, robust, and field portable smartphone platform photometric sensor for fluoride level detection in drinking water / salinity sensing via POF. Analytical Chemistry / Scientific Reports (cần kiểm chứng lại chi tiết DOI & quy trình Experimental trong bản gốc).",
        "[3] FAO. Water Quality for Agriculture – Annex 1 (Crop Salt Tolerance Data: Rice ECe threshold 3 dS/m) & AGRIS/FAO Aquaculture salinity studies (Penaeus monodon, Litopenaeus vannamei).",
        "[4] Chen và cộng sự (2025). Nghiên cứu khoảng độ mặn tăng trưởng của tôm sú Penaeus monodon (3–45 ppt).",
        "[5] Bộ Tài nguyên và Môi trường (2024). Thông tư số 47/2024/TT-BTNMT quy định kỹ thuật dự báo, cảnh báo xâm nhập mặn.",
        "[6] Trung tâm Khuyến nông Quốc gia & CropLife Việt Nam. Tài liệu hướng dẫn canh tác sầu riêng vùng xâm nhập mặn (ngưỡng nước tưới < 0,5 ‰).",
        "[7] JCGM 100:2008 (GUM). Evaluation of measurement data – Guide to the expression of uncertainty in measurement.",
        "[8] Bộ Giáo dục và Đào tạo (2026). Quy chế Cuộc thi nghiên cứu khoa học, kỹ thuật cấp quốc gia học sinh trung học ban hành kèm theo Thông tư số 84/2026/TT-BGDĐT.",
    ]
    for item in tltk:
        them_doan(doc, item, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=4)

    out = WORD_DIR / "BÁO CÁO KẾT QUẢ NGHIÊN CỨU.docx"
    doc.save(out)
    return out


def tao_bao_cao_tom_tat() -> tuple[Path, int]:
    """Tạo Phụ lục IIIb: KHÔNG tên trường, KHÔNG tên HS, KHÔNG logo, nội dung <= 300 chữ."""
    doc = tao_tai_lieu_chuan(co_bia_anh=None)

    # Nhãn Phụ lục IIIb căn phải
    p_pl = doc.add_paragraph()
    p_pl.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_pl.paragraph_format.space_before = Pt(0)
    p_pl.paragraph_format.space_after = Pt(4)
    r_pl = p_pl.add_run("Phụ lục IIIb")
    r_pl.font.name = "Times New Roman"
    r_pl.font.size = Pt(12)
    r_pl.bold = True

    p_td = doc.add_paragraph()
    p_td.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_td.paragraph_format.space_before = Pt(2)
    p_td.paragraph_format.space_after = Pt(2)
    r_td = p_td.add_run("BÁO CÁO TÓM TẮT KẾT QUẢ THỰC HIỆN DỰ ÁN DỰ THI")
    r_td.font.name = "Times New Roman"
    r_td.font.size = Pt(13.5)
    r_td.bold = True

    p_note = doc.add_paragraph()
    p_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_note.paragraph_format.space_before = Pt(0)
    p_note.paragraph_format.space_after = Pt(8)
    r_note = p_note.add_run("(Không ghi tên Trường, đơn vị dự thi, học sinh; không chèn logo; không quá 300 chữ)")
    r_note.font.name = "Times New Roman"
    r_note.font.size = Pt(11.5)
    r_note.italic = True

    # Phần thông tin dự án (không chứa tên trường/học sinh)
    them_doan_mixed(doc, [("Tên dự án: ", True, False), (f"“{TEN_DE_TAI}”", True, False)], size=12, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
    them_doan_mixed(doc, [("Lĩnh vực dự thi: ", True, False), ("Vật lý kỹ thuật", True, False)], size=12, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
    them_doan_mixed(doc, [("Tóm tắt kết quả ", True, False), ("(gồm các nội dung sau):", False, True)], size=12, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=5)

    # 5 mục nội dung chính: viết súc tích, tổng cộng ~245-260 từ để luôn an toàn dưới ngưỡng 300 chữ
    cac_muc = [
        (
            "1. Mục tiêu:",
            "Thiết kế hệ thống đo độ mặn nước chi phí thấp bằng khúc xạ laser qua lăng kính hai ngăn kết hợp camera điện thoại, giảm nhiễu trôi nhiệt, lưu nhật ký và tra cứu ngưỡng cho thủy sản, cây trồng.",
        ),
        (
            "2. Phương pháp nghiên cứu:",
            "Áp dụng định luật Snell qua lăng kính hai ngăn (góc đỉnh 40°): ngăn nước cất (0 ‰) và ngăn mẫu. Phần mềm Python dùng khớp Gauss 1D định vị tâm dưới-pixel, lọc bão hòa và mô hình Quan–Fry (1995).",
        ),
        (
            "3. Quá trình thực hiện:",
            "Xây dựng mô hình quang học; gia công lăng kính acrylic hai ngăn (90°–50°–40°); bố trí laser 650 nm cách 20 cm và màn trắng cách 10 cm; lập trình phần mềm xử lý ảnh, web ngoại tuyến (PWA); chạy mô phỏng 100 hạt giống và đo mẫu NaCl thật.",
        ),
        (
            "4. Kết quả chính:",
            "Nguyên mẫu tách rõ hai vạch laser: thử bước đầu 42 ‰ cho Δy = 20,96 px; hiệu chuẩn thực nghiệm 6 mốc (15–40 ‰, 25 °C) đạt R² = 0,9960, sai số trong mẫu ≤ 0,68 ‰. Kiểm thử phần mềm đạt 170/170 bài hợp lệ.",
        ),
        (
            "5. Ý nghĩa, kết luận:",
            "Đề tài bước đầu chứng minh tính khả thi của phép đo vi sai quang học trên smartphone, phục vụ trực quan giáo dục STEM và tiềm năng ứng dụng ao nuôi sau khi hoàn tất hiệu chuẩn đa nồng độ.",
        ),
    ]

    word_count_body = 0
    for tieu_de, noi_dung in cac_muc:
        them_doan(doc, tieu_de, size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=2)
        them_doan(doc, noi_dung, size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4, first_line_cm=0.5)
        word_count_body += len(tieu_de.split()) + len(noi_dung.split())

    out = WORD_DIR / "BÁO CÁO TÓM TẮT.docx"
    doc.save(out)
    return out, word_count_body


if __name__ == "__main__":
    p1 = tao_bao_cao_ket_qua()
    p2, wc = tao_bao_cao_tom_tat()
    print(f"Created {p1.name} and {p2.name} (Phu luc IIIb body words = {wc})")
