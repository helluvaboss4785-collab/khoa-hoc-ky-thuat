"""Sinh trang bìa thiết kế riêng và 3 biểu đồ khoa học cho bộ hồ sơ KHKT."""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path as MplPath
import numpy as np

from core.optics import (
    CauHinhQuangHoc,
    chiet_suat_quan_fry,
    delta_y_vi_sai_mm,
    goc_ra,
    pixel_moi_phan_nghin,
)
from core.measure import do_delta_y_tu_anh
from core.spot import ham_gauss_1d, uoc_luong_tam_gauss_cot
from sim.synth import ThamSoMoPhong, sinh_anh_hai_vach_mo_phong

ASSETS_DIR = ROOT / "ho_so_khkt" / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Dùng font hỗ trợ đầy đủ dấu tiếng Việt trên Windows
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

NAVY = "#0B2545"
TEAL = "#0F766E"
CYAN = "#0284C7"
LIGHT_BG = "#F8FAFC"
LASER_RED = "#DC2626"
GOLD = "#B45309"
SLATE = "#334155"


def _ve_minh_hoa_lang_kinh_cover(ax: plt.Axes) -> None:
    """Vẽ đồ họa trung tâm trang bìa: lăng kính 2 ngăn và đường tia laser."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.2)
    ax.axis("off")

    # Sóng nước cách điệu phía dưới
    xs = np.linspace(0, 10, 400)
    w1 = 0.42 + 0.14 * np.sin(1.4 * xs) + 0.05 * np.cos(2.7 * xs)
    w2 = 0.25 + 0.10 * np.sin(1.8 * xs + 1.0)
    ax.fill_between(xs, 0, w1, color="#CCFBF1", alpha=0.85, zorder=1)
    ax.fill_between(xs, 0, w2, color="#99F6E4", alpha=0.65, zorder=1)
    ax.plot(xs, w1, color=TEAL, linewidth=1.2, alpha=0.6, zorder=2)

    # Nguồn Laser Raybox bên trái
    raybox = patches.FancyBboxPatch(
        (0.55, 2.05), 1.45, 0.72,
        boxstyle="round,pad=0.05,rounding_size=0.08",
        facecolor=NAVY, edgecolor="#1E3A8A", linewidth=1.8, zorder=5
    )
    ax.add_patch(raybox)
    ax.text(1.275, 2.41, "RAYBOX\nLASER 650 nm", color="white",
            ha="center", va="center", fontsize=8.5, fontweight="bold", zorder=6)

    # Lăng kính tam giác vuông / hình thang 2 ngăn (tượng trưng phối cảnh)
    # Ngăn sau (tham chiếu) và ngăn trước (mẫu)
    poly_ref = patches.Polygon(
        [(3.8, 1.05), (5.9, 1.05), (4.65, 3.35), (3.8, 3.35)],
        closed=True, facecolor="#E0F2FE", edgecolor=CYAN, linewidth=1.8, alpha=0.75, zorder=3
    )
    poly_smp = patches.Polygon(
        [(4.05, 0.88), (6.2, 0.88), (4.9, 3.15), (4.05, 3.15)],
        closed=True, facecolor="#CCFBF1", edgecolor=TEAL, linewidth=2.0, alpha=0.72, zorder=4
    )
    ax.add_patch(poly_ref)
    ax.add_patch(poly_smp)

    # Ghi chú góc 40°, 90°, 50°
    ax.text(4.82, 2.95, "A = 40°", color=NAVY, fontsize=9, fontweight="bold", zorder=7)
    ax.text(4.22, 1.05, "90°", color=SLATE, fontsize=8.5, zorder=7)
    ax.text(5.82, 1.02, "50°", color=SLATE, fontsize=8.5, zorder=7)

    # Tia tới từ laser vào mặt thẳng đứng
    ax.plot([2.05, 4.05], [2.41, 2.41], color=LASER_RED, linewidth=2.6, zorder=6)
    ax.plot([2.05, 4.05], [2.41, 2.41], color="#FCA5A5", linewidth=5.5, alpha=0.35, zorder=5)

    # Tia truyền ngang bên trong 2 ngăn
    ax.plot([4.05, 5.33], [2.41, 2.41], color=LASER_RED, linewidth=2.1, linestyle="-", zorder=6)

    # Màn hứng trắng bên phải (đặt trên mặt bàn)
    screen = patches.Polygon(
        [(6.85, 0.72), (9.05, 0.72), (9.35, 1.44), (7.15, 1.44)],
        closed=True, facecolor="#FFFFFF", edgecolor=NAVY, linewidth=1.6, zorder=3
    )
    ax.add_patch(screen)
    ax.text(7.95, 0.44, "Màn hứng & Camera điện thoại (D = 10 cm)",
            color=NAVY, fontsize=8.3, ha="center", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.22", fc="#FFFFFF", ec="#CBD5E1", lw=0.8), zorder=9)

    # Hai tia ló khúc xạ xuống màn
    ax.plot([5.33, 7.65], [2.41, 1.18], color="#F87171", linewidth=2.0, linestyle="--", zorder=6)
    ax.plot([5.33, 8.20], [2.41, 0.89], color=LASER_RED, linewidth=2.4, zorder=7)

    # Hai vạch sáng trên màn + mũi tên Δy
    ax.plot([7.40, 7.92], [1.19, 1.19], color="#EF4444", linewidth=3.5, solid_capstyle="round", zorder=8)
    ax.plot([7.95, 8.52], [0.89, 0.89], color=LASER_RED, linewidth=3.8, solid_capstyle="round", zorder=8)
    ax.annotate(
        "", xy=(8.65, 0.87), xytext=(8.65, 1.21),
        arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.7), zorder=9
    )
    ax.text(8.80, 1.04, "Δy", color=NAVY, fontsize=10.5, fontweight="bold", va="center", zorder=9)

    # Nhãn ngăn
    ax.text(4.55, 1.72, "Nước cất (0 ‰)\n& Mẫu đo (S ‰)", color=NAVY,
            fontsize=8.5, ha="center", va="center", fontweight="bold", zorder=7)


def _ve_goc_hoa_van(ax, cx: float, cy: float, sx: float, sy: float) -> None:
    """Vẽ một góc khung viền truyền thống (hồi văn gấp khúc + ô ngọc + nhánh lá xanh)."""
    # Khung ngoài màu cam đất
    ax.plot([cx, cx + sx * 0.185], [cy, cy], color="#EA580C", linewidth=2.2, solid_capstyle="butt")
    ax.plot([cx, cx], [cy, cy + sy * 0.132], color="#EA580C", linewidth=2.2, solid_capstyle="butt")

    # Đường viền đen hồi văn gấp khúc (kiểu chữ công)
    pts_black = [
        (cx + sx * 0.008, cy + sy * 0.132),
        (cx + sx * 0.008, cy + sy * 0.022),
        (cx + sx * 0.028, cy + sy * 0.022),
        (cx + sx * 0.028, cy + sy * 0.006),
        (cx + sx * 0.185, cy + sy * 0.006),
    ]
    ax.plot([p[0] for p in pts_black], [p[1] for p in pts_black], color="#111827", linewidth=2.3)

    pts_inner = [
        (cx + sx * 0.028, cy + sy * 0.112),
        (cx + sx * 0.028, cy + sy * 0.036),
        (cx + sx * 0.050, cy + sy * 0.036),
        (cx + sx * 0.050, cy + sy * 0.020),
        (cx + sx * 0.160, cy + sy * 0.020),
    ]
    ax.plot([p[0] for p in pts_inner], [p[1] for p in pts_inner], color="#111827", linewidth=1.6)

    # Ô vuông ngọc bích tại góc
    sq_x = min(cx + sx * 0.011, cx + sx * 0.025)
    sq_y = min(cy + sy * 0.008, cy + sy * 0.018)
    ax.add_patch(
        patches.Rectangle(
            (sq_x, sq_y),
            0.014,
            0.010,
            facecolor="#14B8A6",
            edgecolor="#111827",
            linewidth=0.9,
        )
    )

    # Nhánh lá xanh trang trí bên trong góc
    ox, oy = cx + sx * 0.042, cy + sy * 0.030
    ax.plot([ox, ox + sx * 0.055], [oy, oy + sy * 0.038], color="#3F6212", linewidth=1.1)
    ax.plot([ox + sx * 0.015, ox + sx * 0.025], [oy + sy * 0.012, oy + sy * 0.048], color="#3F6212", linewidth=0.9)
    ax.plot([ox + sx * 0.022, ox + sx * 0.068], [oy + sy * 0.014, oy + sy * 0.018], color="#3F6212", linewidth=0.9)
    leaves = [
        (0.016, 0.022, 35, 0.018, 0.008, "#4D7C0F"),
        (0.030, 0.034, 55, 0.017, 0.007, "#3F6212"),
        (0.044, 0.025, 18, 0.019, 0.008, "#65A30D"),
        (0.056, 0.036, 40, 0.016, 0.007, "#4D7C0F"),
        (0.026, 0.048, 72, 0.015, 0.007, "#65A30D"),
        (0.048, 0.013, 8, 0.017, 0.007, "#3F6212"),
        (0.068, 0.019, 20, 0.015, 0.006, "#4D7C0F"),
    ]
    for dx, dy, ang, w, h, col in leaves:
        ax.add_patch(
            patches.Ellipse(
                (ox + sx * dx, oy + sy * dy),
                width=w,
                height=h,
                angle=(ang if sx * sy > 0 else -ang),
                facecolor=col,
                edgecolor="#14532D",
                linewidth=0.5,
                alpha=0.92,
            )
        )


def _ve_vien_doc_la(ax, x_c: float, y_bot: float, y_top: float) -> None:
    """Vẽ dải viền dọc họa tiết chevron xanh lá hai bên trang bìa."""
    w = 0.0065
    ax.plot([x_c - w, x_c - w], [y_bot, y_top], color="#14532D", linewidth=1.2)
    ax.plot([x_c + w, x_c + w], [y_bot, y_top], color="#14532D", linewidth=1.2)
    step = 0.013
    y = y_bot + 0.004
    while y + step <= y_top - 0.004:
        poly = patches.Polygon(
            [
                (x_c - w, y),
                (x_c, y + step * 0.62),
                (x_c + w, y),
                (x_c + w, y + step * 0.42),
                (x_c, y + step * 1.02),
                (x_c - w, y + step * 0.42),
            ],
            closed=True,
            facecolor="#15803D",
            edgecolor="none",
        )
        ax.add_patch(poly)
        y += step


def _ve_hoa_van_ngang(ax, y_c: float) -> None:
    """Vẽ thanh hoa văn đối xứng giữa hai góc trên và dưới."""
    ax.plot([0.245, 0.445], [y_c, y_c], color="#334155", linewidth=1.0)
    ax.plot([0.555, 0.755], [y_c, y_c], color="#334155", linewidth=1.0)
    diamond = patches.Polygon(
        [(0.482, y_c), (0.500, y_c + 0.007), (0.518, y_c), (0.500, y_c - 0.007)],
        closed=True,
        facecolor="#1E293B",
        edgecolor="#0F172A",
        linewidth=0.8,
    )
    ax.add_patch(diamond)
    for sx in (-1, 1):
        ax.add_patch(patches.Ellipse((0.500 + sx * 0.032, y_c), 0.020, 0.006, facecolor="#334155"))
        ax.plot([0.500 + sx * 0.044, 0.500 + sx * 0.054], [y_c, y_c], color="#1E293B", linewidth=1.6)


def tao_bia(ten_file: str, loai_tai_lieu: str, phu_de: str | None = None) -> Path:
    """Tạo trang bìa khổ A4 300 DPI theo mẫu khung viền truyền thống KHKT."""
    fig = plt.figure(figsize=(8.27, 11.69), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    ax_bg = fig.add_axes([0, 0, 1, 1])
    ax_bg.set_xlim(0, 1)
    ax_bg.set_ylim(0, 1)
    ax_bg.axis("off")

    # Khung viền 4 góc, 2 dải dọc và 2 thanh hoa văn ngang trên/dưới
    _ve_goc_hoa_van(ax_bg, 0.055, 0.965, 1, -1)
    _ve_goc_hoa_van(ax_bg, 0.945, 0.965, -1, -1)
    _ve_goc_hoa_van(ax_bg, 0.055, 0.035, 1, 1)
    _ve_goc_hoa_van(ax_bg, 0.945, 0.035, -1, 1)
    _ve_vien_doc_la(ax_bg, 0.068, 0.165, 0.835)
    _ve_vien_doc_la(ax_bg, 0.932, 0.165, 0.835)
    _ve_hoa_van_ngang(ax_bg, 0.952)
    _ve_hoa_van_ngang(ax_bg, 0.048)

    font_tnr = "Times New Roman"

    # Phần đầu: Sở GDĐT, Trường (gạch chân), Cuộc thi, Năm học
    ax_bg.text(
        0.5, 0.902, "SỞ GIÁO DỤC VÀ ĐÀO TẠO TỈNH GIA LAI",
        color="#1D4ED8", ha="center", va="center", fontsize=13.5, fontweight="bold", fontname=font_tnr,
    )
    ax_bg.text(
        0.5, 0.870, "TRƯỜNG THPT QUỐC HỌC QUY NHƠN",
        color="#1D4ED8", ha="center", va="center", fontsize=14.8, fontweight="bold", fontname=font_tnr,
    )
    ax_bg.plot([0.315, 0.685], [0.856, 0.856], color="#1D4ED8", linewidth=1.3)

    ax_bg.text(
        0.5, 0.810, "CUỘC THI NGHIÊN CỨU KHOA HỌC, KỸ THUẬT CẤP TRƯỜNG",
        color="#2563EB", ha="center", va="center", fontsize=13.0, fontweight="bold", fontname=font_tnr,
    )
    ax_bg.text(
        0.5, 0.780, "NĂM HỌC 2026 - 2027",
        color="#2563EB", ha="center", va="center", fontsize=13.0, fontweight="bold", fontname=font_tnr,
    )

    # Loại tài liệu (xanh lá đậm)
    if len(loai_tai_lieu) > 28:
        loai_hien_thi = loai_tai_lieu.replace(" VÀ ", "\nVÀ ")
        loai_fs = 15.8
        loai_y = 0.658
    else:
        loai_hien_thi = loai_tai_lieu
        loai_fs = 17.5
        loai_y = 0.652

    ax_bg.text(
        0.5, loai_y, loai_hien_thi,
        color="#15803D", ha="center", va="center", fontsize=loai_fs,
        fontweight="bold", fontname=font_tnr, linespacing=1.35,
    )
    if phu_de:
        ax_bg.text(
            0.5, 0.605, phu_de,
            color="#0F766E", ha="center", va="center", fontsize=12.5,
            fontweight="bold", fontstyle="italic", fontname=font_tnr,
        )

    # Tên đề tài (đỏ đậm, căn giữa)
    ten_de_tai = (
        "NGHIÊN CỨU, THIẾT KẾ HỆ THỐNG ĐO ĐỘ MẶN NƯỚC\n"
        "BẰNG KHÚC XẠ LASER VI SAI HAI NGĂN KẾT HỢP\n"
        "CAMERA ĐIỆN THOẠI PHỤC VỤ NUÔI TRỒNG\n"
        "THỦY SẢN VÀ NÔNG NGHIỆP"
    )
    ax_bg.text(
        0.5, 0.505, ten_de_tai,
        color="#DC2626", ha="center", va="center", fontsize=15.0,
        fontweight="bold", fontname=font_tnr, linespacing=1.55,
    )

    # Lĩnh vực
    ax_bg.text(
        0.5, 0.355, "LĨNH VỰC:",
        color="#111827", ha="center", va="center", fontsize=13.5, fontweight="bold", fontname=font_tnr,
    )
    ax_bg.text(
        0.5, 0.312, "VẬT LÝ KỸ THUẬT",
        color="#15803D", ha="center", va="center", fontsize=15.5, fontweight="bold", fontname=font_tnr,
    )

    # Chân trang
    ax_bg.text(
        0.5, 0.118, "Tháng 12 năm 2026",
        color="#1D4ED8", ha="center", va="center", fontsize=13.2, fontweight="bold", fontname=font_tnr,
    )

    out = ASSETS_DIR / ten_file
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def tao_fig_01_so_do_quang_hoc() -> Path:
    """Hình 1: Sơ đồ nguyên lý hình học lăng kính vi sai hai ngăn thực tế (A = 40°, D = 10 cm)."""
    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(-0.6, 5.0)
    ax.axis("off")

    # Mặt bàn nằm ngang y = 0.6
    ax.plot([-0.2, 11.2], [0.6, 0.6], color="#475569", linewidth=2.0)
    ax.fill_between([-0.2, 11.2], 0.35, 0.6, color="#E2E8F0", alpha=0.6)

    # Nguồn Raybox Laser (cách lăng kính 20 cm theo mô tả)
    ax.add_patch(patches.Rectangle((0.2, 2.05), 1.6, 0.9, facecolor=NAVY, edgecolor="#0F172A", lw=1.5))
    ax.text(1.0, 2.50, "RAYBOX LASER\n650 nm (Class 2)", color="white",
            ha="center", va="center", fontsize=8.5, fontweight="bold")

    # Mũi tên khoảng cách 20 cm
    ax.annotate("", xy=(4.0, 0.95), xytext=(1.8, 0.95),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.4))
    ax.text(2.9, 1.07, "Khoảng cách: 20 cm", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)

    # Lăng kính tam giác vuông 40° (đỉnh), 90° (góc vuông đáy trái), 50° (đáy phải)
    # Góc đỉnh A = 40°, chiều cao h = 3.2 -> đáy = 3.2 * tan(40°) = 2.685
    x0, y0 = 4.0, 0.6
    h_prism = 3.4
    base_w = h_prism * math.tan(math.radians(40.0))
    p_bl = (x0, y0)
    p_br = (x0 + base_w, y0)
    p_top = (x0, y0 + h_prism)

    prism = patches.Polygon([p_bl, p_br, p_top], closed=True,
                            facecolor="#CCFBF1", edgecolor=TEAL, linewidth=2.2, alpha=0.65)
    ax.add_patch(prism)

    # Góc vuông 90° tại (x0, y0)
    ax.add_patch(patches.Rectangle((x0, y0), 0.28, 0.28, fill=False, edgecolor=NAVY, lw=1.3))
    ax.text(x0 + 0.36, y0 + 0.20, "90°", fontsize=8.5, color=NAVY, fontweight="bold")
    ax.text(x0 + 0.14, y0 + h_prism - 0.55, "A = 40°", fontsize=9.5, color=NAVY, fontweight="bold")
    ax.text(x0 + base_w - 0.62, y0 + 0.16, "50°", fontsize=8.5, color=NAVY, fontweight="bold")

    # Đường đi tia laser tại cao độ y_beam = 2.50
    y_beam = 2.50
    x_exit = x0 + (y0 + h_prism - y_beam) * math.tan(math.radians(40.0))
    ax.plot([1.8, x_exit], [y_beam, y_beam], color=LASER_RED, lw=2.3, label="Tia tới & tia trong ngăn")
    ax.plot([x_exit, x_exit + 2.2], [y_beam, y_beam], color="#94A3B8", lw=1.1, ls=":", label="Phương tia không lệch")

    # Pháp tuyến tại mặt nghiêng tại (x_exit, y_beam)
    # Mặt nghiêng đi từ (x0, y0+h) xuống (x0+base_w, y0): góc với trục đứng là 40°
    # Vector pháp tuyến hướng ra ngoài (phải trên): (cos 40°, sin 40°)
    nx, ny = math.cos(math.radians(40.0)), math.sin(math.radians(40.0))
    ax.plot([x_exit - 0.7 * nx, x_exit + 1.0 * nx],
            [y_beam - 0.7 * ny, y_beam + 1.0 * ny],
            color="#64748B", lw=1.1, ls="--")
    ax.text(x_exit + 0.78 * nx, y_beam + 0.78 * ny + 0.1, "Pháp tuyến", fontsize=8, color="#475569")

    # Tia ló tham chiếu (S=0‰) và tia ló mẫu (S>0‰) xuống màn hứng nằm ngang/nghiêng bên phải
    # Với sin(theta_ra) = n * sin(40°), góc lệch δ ≈ 18.8°..19.35° (phóng đại hình minh họa nhẹ góc lệch Δδ để mắt thường nhìn rõ hai tia)
    delta_ref = math.radians(18.8)
    delta_smp = math.radians(22.5)  # phóng đại trực quan góc tách để minh họa nguyên lý
    # Điểm chạm màn ngang y = 0.64 (giấy trắng đặt sau lăng kính)
    t_ref = (y_beam - 0.64) / math.sin(delta_ref)
    x_hit_ref = x_exit + t_ref * math.cos(delta_ref)
    t_smp = (y_beam - 0.64) / math.sin(delta_smp)
    x_hit_smp = x_exit + t_smp * math.cos(delta_smp)

    # Màn giấy trắng trên mặt bàn (từ mép lăng kính ra 10 cm)
    ax.add_patch(patches.Rectangle((x0 + base_w + 0.15, 0.60), 3.6, 0.09,
                                   facecolor="#FFFFFF", edgecolor=NAVY, lw=1.3))
    ax.annotate("", xy=(x0 + base_w + 3.4, 0.22), xytext=(x0 + base_w, 0.22),
                arrowprops=dict(arrowstyle="<->", color=TEAL, lw=1.4))
    ax.text(x0 + base_w + 1.7, 0.05, "Vùng màn giấy trắng đặt sau lăng kính (D = 10 cm)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color=TEAL)

    # Vẽ hai tia ló
    ax.plot([x_exit, x_hit_ref], [y_beam, 0.66], color="#EF4444", lw=1.9, ls="--",
            label="Tia ló ngăn tham chiếu (nước cất, S = 0 ‰)")
    ax.plot([x_exit, x_hit_smp], [y_beam, 0.66], color=LASER_RED, lw=2.4,
            label="Tia ló ngăn mẫu (nước mặn, S > 0 ‰)")

    # Đánh dấu hai điểm sáng & khoảng lệch Δy
    ax.scatter([x_hit_ref, x_hit_smp], [0.66, 0.66], color=LASER_RED, s=42, zorder=8)
    ax.annotate("", xy=(x_hit_smp, 0.85), xytext=(x_hit_ref, 0.85),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.6))
    ax.text((x_hit_ref + x_hit_smp) / 2, 0.94, "Δy", ha="center", va="bottom",
            fontsize=10.5, fontweight="bold", color=NAVY)

    # Chú thích góc lệch δ và θ_ra đặt phía trên phương không lệch để không đè tia đỏ
    ax.text(x_exit + 1.85, y_beam + 0.58,
            r"$\sin(\theta_{ra}) = n(S, T)\cdot\sin(A)$" + "\n" + r"$\delta = \theta_{ra} - A$",
            fontsize=9.2, color=NAVY, fontweight="bold", va="center",
            bbox=dict(boxstyle="round,pad=0.35", fc="#F8FAFC", ec=TEAL, lw=0.9))

    ax.set_title("Sơ đồ đường truyền tia laser qua lăng kính vi sai hai ngăn (A = 40°, góc đáy 90° & 50°)",
                 fontsize=11.5, fontweight="bold", color=NAVY, pad=10)
    ax.legend(loc="upper right", fontsize=8.4, frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")
    plt.tight_layout()

    out = ASSETS_DIR / "fig_01_so_do_quang_hoc.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def tao_fig_02_quan_fry_va_do_nhay() -> Path:
    """Hình 2: Đường chiết suất Quan–Fry (1995) và độ dịch chuyển lý thuyết Δy tại A=40°, D=10 cm."""
    cfg_base = CauHinhQuangHoc.tu_yaml()
    cfg_proto = CauHinhQuangHoc(
        A_do=40.0, D_m=0.10, n_nuoc_ngot=cfg_base.n_nuoc_ngot,
        dn_dS=cfg_base.dn_dS, dn_dT=cfg_base.dn_dT,
        T_tham_chieu_C=25.0, bien_TIR=cfg_base.bien_TIR,
        pixel_mm=cfg_base.pixel_mm, mo_hinh_chiet_suat="quan_fry", buoc_song_nm=650.0,
    )

    S_grid = np.linspace(0.0, 45.0, 91)
    temps = [15.0, 20.0, 25.0, 30.0]
    colors = ["#0284C7", "#0F766E", "#DC2626", "#B45309"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.4), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: n(S, T)
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for T, col in zip(temps, colors):
            ns = [chiet_suat_quan_fry(float(s), T, 650.0) for s in S_grid]
            ax1.plot(S_grid, ns, color=col, lw=2.0, label=f"T = {int(T)} °C")
        n_42 = chiet_suat_quan_fry(42.0, 25.0, 650.0)

    ax1.axvspan(0, 35, color="#CCFBF1", alpha=0.35, label="Vùng hiệu lực (0–35 PSU)")
    ax1.axvline(35, color=NAVY, ls="--", lw=1.2)
    ax1.scatter([42.0], [n_42], color=NAVY, s=55, zorder=6)
    ax1.annotate(f"42 ‰, 25 °C\n(n = {n_42:.5f})", xy=(42.0, n_42), xytext=(27.0, 1.3316),
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.1),
                 fontsize=8.2, fontweight="bold", color=NAVY,
                 bbox=dict(boxstyle="round,pad=0.22", fc="#FFFFFF", ec=NAVY, lw=0.8))
    ax1.set_title("A. Chiết suất nước biển Quan–Fry (λ = 650 nm)", fontsize=10.5, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Độ mặn S (PSU ≈ ‰)", fontsize=9.5)
    ax1.set_ylabel("Chiết suất tuyệt đối n", fontsize=9.5)
    ax1.grid(True, linestyle=":", alpha=0.55)
    ax1.legend(fontsize=8.0, loc="upper left")

    # Panel B: Δy(S) ở D = 10 cm, A = 40°, T_tc = 25 °C
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        dy_25 = [delta_y_vi_sai_mm(float(s), 25.0, 25.0, cfg_proto) for s in S_grid]
        dy_30 = [delta_y_vi_sai_mm(float(s), 30.0, 25.0, cfg_proto) for s in S_grid]
        dy_20 = [delta_y_vi_sai_mm(float(s), 20.0, 25.0, cfg_proto) for s in S_grid]
        dy_42 = delta_y_vi_sai_mm(42.0, 25.0, 25.0, cfg_proto)

    ax2.plot(S_grid, dy_25, color=LASER_RED, lw=2.2, label="T_mẫu = 25 °C (cân bằng nhiệt)")
    ax2.plot(S_grid, dy_20, color=CYAN, lw=1.6, ls="--", label="T_mẫu = 20 °C (chênh -5 °C)")
    ax2.plot(S_grid, dy_30, color=GOLD, lw=1.6, ls="-.", label="T_mẫu = 30 °C (chênh +5 °C)")
    ax2.axvspan(0, 35, color="#CCFBF1", alpha=0.35)
    ax2.axvline(35, color=NAVY, ls="--", lw=1.2)
    ax2.scatter([42.0], [dy_42], color=NAVY, s=55, zorder=6)
    ax2.annotate(f"Mẫu thử: 42 ‰ (ngoài dải 35 PSU)\nLý thuyết: {dy_42:.3f} mm\nẢnh thực: Δy = 20,96 px",
                 xy=(42.0, dy_42), xytext=(17.5, 0.12),
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.1),
                 fontsize=8.0, fontweight="bold", color=NAVY,
                 bbox=dict(boxstyle="round,pad=0.25", fc="#F8FAFC", ec=NAVY, lw=0.8))

    ax2.set_title("B. Độ lệch lý thuyết Δy (A = 40°, D = 10 cm, T_tc = 25 °C)",
                  fontsize=10.5, fontweight="bold", color=NAVY)
    ax2.set_xlabel("Độ mặn S (‰)", fontsize=9.5)
    ax2.set_ylabel("Độ lệch tia trên màn Δy (mm)", fontsize=9.5)
    ax2.grid(True, linestyle=":", alpha=0.55)
    ax2.legend(fontsize=8.0, loc="upper left")

    plt.tight_layout()
    out = ASSETS_DIR / "fig_02_quan_fry_va_do_nhay.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def tao_fig_03_khop_gauss_subpixel() -> Path:
    """Hình 3: Minh họa định vị tâm vạch Gauss 1D dưới-pixel từ sim/synth.py (seed=42)."""
    p = ThamSoMoPhong(S_ppt=15.0, T_C=25.0, T_tham_chieu_C=25.0, seed=42)
    sim = sinh_anh_hai_vach_mo_phong(p)
    kq = do_delta_y_tu_anh(sim.anh, x_ref=200.0, tao_anh_ve=False)

    # Khớp cột mẫu x = 300 (sim.anh là mảng 2D xám) để vẽ mặt cắt 1D
    cot_idx = 300
    cot_cuong_do = sim.anh[:, cot_idx].astype(float) if sim.anh.ndim == 2 else sim.anh[:, cot_idx, 2].astype(float)
    y_coords = np.arange(len(cot_cuong_do), dtype=float)
    y_min = max(0, int(kq.vach_mau.y_tam) - 14)
    y_max = min(len(cot_cuong_do), int(kq.vach_mau.y_tam) + 15)
    y_sub = y_coords[y_min:y_max]
    i_sub = cot_cuong_do[y_min:y_max]
    gauss_res = uoc_luong_tam_gauss_cot(y_sub, i_sub)
    y_dense = np.linspace(y_sub[0], y_sub[-1], 300)
    i_fit = ham_gauss_1d(
        y_dense,
        gauss_res.nen_bg,
        gauss_res.bien_do_A,
        gauss_res.mu,
        gauss_res.sigma,
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3), dpi=300,
                                   gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: Ảnh mô phỏng hai vạch và tâm khớp
    if sim.anh.ndim == 2:
        ax1.imshow(sim.anh, cmap="afmhot", aspect="auto")
    else:
        ax1.imshow(sim.anh[:, :, ::-1], aspect="auto")
    ax1.axvline(200.0, color="#38BDF8", ls=":", lw=1.2, label="Mặt cắt tham chiếu x_ref = 200")
    ax1.scatter([200.0], [kq.vach_tham_chieu.y_tam], color="#22D3EE", s=60, zorder=5,
                label=f"y_tc = {kq.vach_tham_chieu.y_tam:.3f} px")
    ax1.scatter([200.0], [kq.vach_mau.y_tam], color="#FACC15", s=60, zorder=5,
                label=f"y_mẫu = {kq.vach_mau.y_tam:.3f} px")
    ax1.set_title(
        f"A. Ảnh mô phỏng (S = 15 ‰, seed = 42) — Δy đo = {kq.delta_y_px:.3f} px",
        fontsize=10.2, fontweight="bold", color=NAVY
    )
    ax1.set_xlabel("Tọa độ ngang x (pixel)", fontsize=9)
    ax1.set_ylabel("Tọa độ đứng y (pixel)", fontsize=9)
    ax1.legend(fontsize=7.8, loc="lower left", facecolor="#0F172A", labelcolor="white", framealpha=0.85)

    # Panel B: Mặt cắt Gauss 1D tại x = 300
    ax2.scatter(y_sub, i_sub, color=NAVY, s=26, zorder=4, label="Giá trị pixel thô (DỮ LIỆU MÔ PHỎNG)")
    ax2.plot(y_dense, i_fit, color=LASER_RED, lw=2.0, label="Đường cong khớp Gauss 1D")
    y_mu_abs = gauss_res.mu
    ax2.axvline(y_mu_abs, color=TEAL, ls="--", lw=1.5, label=f"Tâm dưới-pixel μ = {y_mu_abs:.3f} px")
    ax2.set_title(f"B. Khớp Gauss 1D tại cột x = {cot_idx} (R² = {gauss_res.r2:.4f})",
                  fontsize=10.2, fontweight="bold", color=NAVY)
    ax2.set_xlabel("Tọa độ đứng y (pixel)", fontsize=9)
    ax2.set_ylabel("Cường độ sáng (0–255)", fontsize=9)
    ax2.set_ylim(0, 290)
    ax2.grid(True, linestyle=":", alpha=0.55)
    ax2.legend(fontsize=7.8, loc="upper right")

    plt.tight_layout()
    out = ASSETS_DIR / "fig_03_khop_gauss_subpixel.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    return out


def main() -> None:
    tao_bia("cover_bao_cao.png", "BÁO CÁO KẾT QUẢ NGHIÊN CỨU")
    tao_bia("cover_ke_hoach.png", "KẾ HOẠCH NGHIÊN CỨU")
    tao_bia("cover_nhat_ky.png", "NHẬT KÝ NGHIÊN CỨU VÀ MINH CHỨNG DỮ LIỆU", "Phụ lục V — Hồ sơ KHKT")
    tao_fig_01_so_do_quang_hoc()
    tao_fig_02_quan_fry_va_do_nhay()
    tao_fig_03_khop_gauss_subpixel()
    print("Generated all cover arts and scientific figures in", ASSETS_DIR)


if __name__ == "__main__":
    main()
