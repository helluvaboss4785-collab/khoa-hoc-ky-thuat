"""Xuất 7 file .docx trong ho_so_khkt/word/ sang ho_so_khkt/pdf/ bằng HTML+CSS & Edge headless."""
from __future__ import annotations

import base64
import html
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[2]
WORD_DIR = ROOT / "ho_so_khkt" / "word"
PDF_DIR = ROOT / "ho_so_khkt" / "pdf"
PDF_DIR.mkdir(parents=True, exist_ok=True)

EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
CHROME_EXE = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

CSS = """
@page {
  size: A4;
  margin: 20mm 20mm 20mm 30mm;
}
@page coverpage {
  size: A4;
  margin: 0;
}
@page landscape_page {
  size: A4 landscape;
  margin: 18mm 18mm 18mm 20mm;
}
* { box-sizing: border-box; }
body {
  font-family: "Times New Roman", Times, serif;
  font-size: 13pt;
  line-height: 1.24;
  color: #1E293B;
  margin: 0;
  padding: 0;
}
.cover-section {
  page: coverpage;
  page-break-after: always;
  width: 210mm;
  height: 296.5mm;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}
.cover-section img {
  width: 210mm;
  height: 296.5mm;
  object-fit: contain;
  display: block;
}
.content-section {
  width: 100%;
}
.content-section.landscape {
  page: landscape_page;
}
p {
  margin: 0 0 5pt 0;
}
.page-break {
  page-break-before: always;
  height: 0;
  margin: 0;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 6pt 0 8pt 0;
}
td {
  vertical-align: top;
}
td p:last-child {
  margin-bottom: 0;
}
img.inline-img {
  max-width: 100%;
  height: auto;
  display: inline-block;
}
.h1-border {
  border-bottom: 1.2pt solid #0F766E;
  padding-bottom: 3pt;
  margin-top: 12pt;
  margin-bottom: 6pt;
  page-break-after: avoid;
}
"""


def _embed_image_map(doc: Document) -> dict[str, str]:
    """Ánh xạ rId hình ảnh sang data URI base64."""
    img_map: dict[str, str] = {}
    for rel_id, rel in doc.part.rels.items():
        if "image" in rel.reltype:
            blob = rel.target_part.blob
            ctype = rel.target_part.content_type
            b64 = base64.b64encode(blob).decode("ascii")
            img_map[rel_id] = f"data:{ctype};base64,{b64}"
    return img_map


def _align_css(val: str | None) -> str:
    return {
        "center": "center",
        "right": "right",
        "both": "justify",
        "left": "left",
    }.get(val or "", "left")


def _render_paragraph(p_el, img_map: dict[str, str], is_cover: bool = False) -> tuple[str, bool]:
    """Chuyển một <w:p> thành HTML; trả (html, has_page_break)."""
    pPr = p_el.find(qn("w:pPr"))
    align = "left"
    space_before = 0.0
    space_after = 4.0
    left_indent_cm = 0.0
    first_line_cm = 0.0
    has_bottom_border = False
    has_sect_break = False
    has_page_break = False

    if pPr is not None:
        jc = pPr.find(qn("w:jc"))
        if jc is not None:
            align = _align_css(jc.get(qn("w:val")))
        sp = pPr.find(qn("w:spacing"))
        if sp is not None:
            sb = sp.get(qn("w:before"))
            sa = sp.get(qn("w:after"))
            if sb is not None:
                space_before = int(sb) / 20.0
            if sa is not None:
                space_after = int(sa) / 20.0
        ind = pPr.find(qn("w:ind"))
        if ind is not None:
            lf = ind.get(qn("w:left"))
            fl = ind.get(qn("w:firstLine"))
            hg = ind.get(qn("w:hanging"))
            if lf is not None:
                left_indent_cm = int(lf) / 567.0
            if fl is not None:
                first_line_cm = int(fl) / 567.0
            if hg is not None:
                first_line_cm = -int(hg) / 567.0
        pBdr = pPr.find(qn("w:pBdr"))
        if pBdr is not None and pBdr.find(qn("w:bottom")) is not None:
            has_bottom_border = True
        if pPr.find(qn("w:sectPr")) is not None:
            has_sect_break = True

    parts: list[str] = []
    has_img = False
    for child in p_el:
        if child.tag == qn("w:r"):
            rPr = child.find(qn("w:rPr"))
            bold = False
            italic = False
            size_pt = None
            color_hex = None
            font_name = None
            if rPr is not None:
                if rPr.find(qn("w:b")) is not None:
                    bold = True
                if rPr.find(qn("w:i")) is not None:
                    italic = True
                sz = rPr.find(qn("w:sz"))
                if sz is not None and sz.get(qn("w:val")):
                    size_pt = int(sz.get(qn("w:val"))) / 2.0
                col = rPr.find(qn("w:color"))
                if col is not None and col.get(qn("w:val")) not in (None, "auto"):
                    color_hex = "#" + col.get(qn("w:val"))
                rf = rPr.find(qn("w:rFonts"))
                if rf is not None and rf.get(qn("w:ascii")) == "Consolas":
                    font_name = "Consolas, monospace"

            style_bits: list[str] = []
            if bold:
                style_bits.append("font-weight:bold")
            if italic:
                style_bits.append("font-style:italic")
            if size_pt:
                style_bits.append(f"font-size:{size_pt:.1f}pt")
            if color_hex:
                style_bits.append(f"color:{color_hex}")
            if font_name:
                style_bits.append(f"font-family:{font_name}; white-space:pre-wrap")

            span_open = f'<span style="{";".join(style_bits)}">' if style_bits else ""
            span_close = "</span>" if style_bits else ""

            for sub in child:
                if sub.tag == qn("w:t"):
                    txt = html.escape(sub.text or "")
                    parts.append(f"{span_open}{txt}{span_close}")
                elif sub.tag == qn("w:br"):
                    if sub.get(qn("w:type")) == "page":
                        has_page_break = True
                    else:
                        parts.append("<br/>")
                elif sub.tag == qn("w:drawing"):
                    blip = sub.find(f".//{{{ 'http://schemas.openxmlformats.org/drawingml/2006/main' }}}blip")
                    extent = sub.find(f".//{{{ 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing' }}}extent")
                    if blip is not None:
                        rid = blip.get(qn("r:embed"))
                        uri = img_map.get(rid, "")
                        if uri:
                            has_img = True
                            if is_cover:
                                parts.append(f'<img src="{uri}" />')
                            else:
                                w_style = ""
                                if extent is not None and extent.get("cx"):
                                    w_mm = int(extent.get("cx")) / 36000.0
                                    w_style = f'style="width:{w_mm:.1f}mm;max-width:100%"'
                                parts.append(f'<img class="inline-img" src="{uri}" {w_style} />')

    if has_page_break and not parts:
        return '<div class="page-break"></div>', True

    if is_cover and has_img:
        return "".join(parts), has_sect_break

    inner = "".join(parts) if parts else "&nbsp;"
    p_styles = [
        f"text-align:{align}",
        f"margin-top:{space_before:.1f}pt",
        f"margin-bottom:{space_after:.1f}pt",
    ]
    if abs(left_indent_cm) > 0.01:
        p_styles.append(f"padding-left:{left_indent_cm:.2f}cm")
    if abs(first_line_cm) > 0.01:
        p_styles.append(f"text-indent:{first_line_cm:.2f}cm")
    cls = ' class="h1-border"' if has_bottom_border else ""
    out = f'<p{cls} style="{";".join(p_styles)}">{inner}</p>'
    if has_page_break:
        out = '<div class="page-break"></div>' + out
    return out, has_sect_break


def _render_table(tbl_el, img_map: dict[str, str]) -> str:
    tblPr = tbl_el.find(qn("w:tblPr"))
    has_borders = True
    if tblPr is not None:
        tb = tblPr.find(qn("w:tblBorders"))
        if tb is not None:
            top = tb.find(qn("w:top"))
            if top is not None and top.get(qn("w:val")) == "none":
                has_borders = False

    rows_html: list[str] = []
    for tr in tbl_el.findall(qn("w:tr")):
        cells_html: list[str] = []
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.find(qn("w:tcPr"))
            cell_styles: list[str] = []
            w_mm = None
            if tcPr is not None:
                tcW = tcPr.find(qn("w:tcW"))
                if tcW is not None and tcW.get(qn("w:w")) and tcW.get(qn("w:type")) == "dxa":
                    w_mm = int(tcW.get(qn("w:w"))) / 56.7
                    cell_styles.append(f"width:{w_mm:.1f}mm")
                shd = tcPr.find(qn("w:shd"))
                if shd is not None and shd.get(qn("w:fill")) not in (None, "auto"):
                    cell_styles.append(f'background-color:#{shd.get(qn("w:fill"))}')
                bdr = tcPr.find(qn("w:tcBorders"))
                if bdr is not None:
                    left_b = bdr.find(qn("w:left"))
                    if left_b is not None and left_b.get(qn("w:sz")) == "24" and left_b.get(qn("w:color")):
                        cell_styles.append(f'border-left:4pt solid #{left_b.get(qn("w:color"))}')
                        cell_styles.append("border-top:0.5pt solid #CBD5E1;border-right:0.5pt solid #CBD5E1;border-bottom:0.5pt solid #CBD5E1;padding:6pt 8pt")
                    elif bdr.find(qn("w:top")) is not None and bdr.find(qn("w:top")).get(qn("w:val")) == "single":
                        col_b = bdr.find(qn("w:top")).get(qn("w:color")) or "94A3B8"
                        cell_styles.append(f"border:0.8pt solid #{col_b};padding:6pt 8pt")

            if has_borders and not any("border" in s for s in cell_styles):
                cell_styles.append("border:0.5pt solid #CBD5E1;padding:3.5pt 5pt")
            elif not has_borders and not any("border" in s for s in cell_styles):
                cell_styles.append("border:none;padding:2pt 4pt")

            inner_ps = [_render_paragraph(p, img_map)[0] for p in tc.findall(qn("w:p"))]
            cells_html.append(f'<td style="{";".join(cell_styles)}">{"".join(inner_ps)}</td>')
        rows_html.append(f'<tr style="page-break-inside:avoid">{"".join(cells_html)}</tr>')
    return f'<table>{"".join(rows_html)}</table>'


def docx_to_html(docx_path: Path) -> str:
    doc = Document(docx_path)
    img_map = _embed_image_map(doc)
    body = doc.element.body
    has_cover = len(doc.sections) > 1

    cover_html: list[str] = []
    content_html: list[str] = []
    in_cover = has_cover

    for child in body:
        tag = child.tag
        if tag == qn("w:p"):
            h, sect_break = _render_paragraph(child, img_map, is_cover=in_cover)
            if in_cover:
                cover_html.append(h)
                if sect_break:
                    in_cover = False
            else:
                content_html.append(h)
        elif tag == qn("w:tbl"):
            t_html = _render_table(child, img_map)
            (cover_html if in_cover else content_html).append(t_html)

    last_sec = doc.sections[-1]
    is_landscape = bool(last_sec.page_width and last_sec.page_height and last_sec.page_width > last_sec.page_height)
    cls_content = "content-section landscape" if is_landscape else "content-section"

    sections_out = ""
    if cover_html:
        sections_out += f'<div class="cover-section">{"".join(cover_html)}</div>'
    sections_out += f'<div class="{cls_content}">{"".join(content_html)}</div>'

    return (
        "<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'>"
        f"<style>{CSS}</style></head><body>{sections_out}</body></html>"
    )


def export_all() -> None:
    browser = EDGE_EXE if EDGE_EXE.exists() else CHROME_EXE
    if not browser.exists():
        raise FileNotFoundError("Không tìm thấy Microsoft Edge hoặc Google Chrome để xuất PDF.")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        for docx_path in sorted(WORD_DIR.glob("*.docx")):
            html_str = docx_to_html(docx_path)
            html_file = tmp / f"{docx_path.stem}.html"
            html_file.write_text(html_str, encoding="utf-8")
            pdf_out = PDF_DIR / f"{docx_path.stem}.pdf"
            cmd = [
                str(browser),
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_out}",
                html_file.as_uri(),
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"Exported {pdf_out.name} ({pdf_out.stat().st_size} bytes)")


if __name__ == "__main__":
    export_all()
