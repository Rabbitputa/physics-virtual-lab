"""Tạo file Word phiếu học tập 5 bước từ một file JSON.

Chạy từ gốc dự án:
    .venv/bin/python .claude/skills/phieu-hoc-tap-khtn/scripts/tao_phieu.py <phieu.json> <ra.docx>

Cấu trúc JSON: xem references/mau-json.md của skill.
Cần gói python-docx (pip install python-docx).
"""
import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
CO_CHU = 12
MAU_BUOC = {1: "DCEBFA", 2: "FDEBD3", 3: "DDF2E3", 4: "EDE3F7", 5: "FBDDE0"}
TEN_BUOC = {1: "XEM", 2: "DỰ ĐOÁN", 3: "ĐO", 4: "KIỂM CHỨNG", 5: "KIỂM TRA LẠI AI"}
SO_TRON = {1: "①", 2: "②", 3: "③", 4: "④", 5: "⑤"}
DONG_CHAM = "…" * 80


def chu(p, text, dam=False, nghieng=False, co=None, mau=None):
    """Thêm chữ vào đoạn; **...** là chữ đậm."""
    for i, phan in enumerate(re.split(r"\*\*", text)):
        if not phan:
            continue
        r = p.add_run(phan)
        r.bold = dam or (i % 2 == 1)
        r.italic = nghieng
        r.font.name = FONT
        r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        r.font.size = Pt(co or CO_CHU)
        if mau:
            r.font.color.rgb = RGBColor.from_string(mau)
    return p


def doan(doc_or_cell, text="", dam=False, nghieng=False, co=None, sau=2, truoc=0, canh=None, mau=None):
    p = doc_or_cell.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(sau)
    pf.space_before = Pt(truoc)
    pf.line_spacing = 1.08
    if canh:
        p.alignment = canh
    if text:
        chu(p, text, dam, nghieng, co, mau)
    return p


def to_nen(el, mau):
    pr = el.get_or_add_pPr() if hasattr(el, "get_or_add_pPr") else el
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), mau)
    pr.append(shd)


def to_nen_o(cell, mau):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), mau)
    tcPr.append(shd)


def vien_bang(table, mau="808080", co=4):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for canh in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{canh}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), str(co))
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), mau)
        borders.append(b)
    tblPr.append(borders)


def le_o(cell, tren=40, duoi=40, trai=80, phai=80):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for k, v in (("top", tren), ("bottom", duoi), ("start", trai), ("end", phai)):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tcPr.append(mar)


def dat_rong(table, rong_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    for cu in tblPr.findall(qn("w:tblW")):
        tblPr.remove(cu)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(sum(rong_cm) * 567)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Cm(rong_cm[i])
    grid = table._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(rong_cm[i] * 567)))


def thanh_buoc(doc, so, ten, phut, ghi_chu=""):
    p = doan(doc, sau=3, truoc=5)
    p.paragraph_format.keep_with_next = True
    to_nen(p._p, MAU_BUOC.get(so, "EEEEEE"))
    chu(p, f"{SO_TRON.get(so, so)} BƯỚC {so} · {ten}", dam=True)
    tail = []
    if phut:
        tail.append(f"{phut} phút")
    if ghi_chu:
        tail.append(ghi_chu)
    if tail:
        chu(p, "   " + " · ".join(tail), nghieng=True, co=CO_CHU - 1)


def khoi(doc, k, rong_trang):
    loai = k["loai"]
    if loai == "doan":
        doan(doc, k["chu"], nghieng=k.get("nghieng", False))
    elif loai == "dong":
        # dòng chấm chạy tới lề phải bằng tab có dấu chấm dẫn, không bao giờ tràn dòng
        for i in range(k.get("so", 1)):
            p = doan(doc, sau=1)
            p.paragraph_format.tab_stops.add_tab_stop(
                Cm(rong_trang - 0.05), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            if i == 0 and k.get("dau"):
                chu(p, k["dau"] + " ")
            p.add_run("\t")
    elif loai == "chon":
        p = doan(doc)
        if k.get("chu"):
            chu(p, k["chu"] + "  ")
        chu(p, "    ".join("☐ " + x for x in k["lua_chon"]))
    elif loai == "bang":
        cot = k["cot"]
        hang = k["hang"]
        rong = k.get("rong") or [rong_trang / len(cot)] * len(cot)
        t = doc.add_table(rows=1 + len(hang), cols=len(cot))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        vien_bang(t)
        dat_rong(t, rong)
        for j, ten in enumerate(cot):
            c = t.rows[0].cells[j]
            to_nen_o(c, "F2F2F2")
            le_o(c)
            c.paragraphs[0].paragraph_format.space_after = Pt(0)
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            chu(c.paragraphs[0], ten, dam=True, co=CO_CHU - 1)
        for i, h in enumerate(hang, start=1):
            t.rows[i].height = Cm(k.get("cao", 0.75))
            t.rows[i].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
            for j, v in enumerate(h):
                c = t.rows[i].cells[j]
                le_o(c)
                par = c.paragraphs[0]
                par.paragraph_format.space_after = Pt(0)
                if k.get("can_trai"):
                    par.alignment = WD_ALIGN_PARAGRAPH.LEFT
                else:
                    par.alignment = WD_ALIGN_PARAGRAPH.CENTER if j > 0 or k.get("giua_cot_dau") else WD_ALIGN_PARAGRAPH.LEFT
                if v == "":
                    continue
                chu(par, str(v), co=CO_CHU - 1)
        doan(doc, sau=2, co=4)
    elif loai == "luoi":
        cot, hang, o = k["cot"], k["hang"], k.get("o_cm", 0.5)
        t = doc.add_table(rows=hang, cols=cot)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        vien_bang(t, mau="BFBFBF", co=2)
        dat_rong(t, [o] * cot)
        truc = k.get("truc_hang")
        for i, row in enumerate(t.rows):
            row.height = Cm(o)
            row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
            for c in row.cells:
                c.paragraphs[0].paragraph_format.space_after = Pt(0)
                tcPr = c._tc.get_or_add_tcPr()
                mar = OxmlElement("w:tcMar")
                for kk in ("top", "bottom", "start", "end"):
                    e = OxmlElement(f"w:{kk}")
                    e.set(qn("w:w"), "0")
                    e.set(qn("w:type"), "dxa")
                    mar.append(e)
                tcPr.append(mar)
                if truc is not None and i == truc - 1:
                    # vẽ trục chính bằng viền dưới đậm của hàng
                    borders = OxmlElement("w:tcBorders")
                    b = OxmlElement("w:bottom")
                    b.set(qn("w:val"), "single")
                    b.set(qn("w:sz"), "12")
                    b.set(qn("w:color"), "404040")
                    borders.append(b)
                    tcPr.append(borders)
        if k.get("chu_thich"):
            doan(doc, k["chu_thich"], nghieng=True, co=CO_CHU - 1, truoc=2)
    else:
        raise ValueError(f"loại khối lạ: {loai}")


def dau_phieu(doc, ph, chung):
    p = doan(doc, sau=0)
    chu(p, chung.get("dong_tren", "") + f" · BÀI {ph['bai']}", co=CO_CHU - 1, mau="595959")
    p = doan(doc, sau=1)
    chu(p, f"PHIẾU HỌC TẬP · {ph['ten']}", dam=True, co=CO_CHU + 3)
    if ph.get("thoi_luong"):
        chu(p, f"   ({ph['thoi_luong']})", co=CO_CHU - 1)
    doan(doc, "Họ và tên: ……………………………………  Lớp: ………  Nhóm/máy: ………  Ngày: …………", sau=1)
    nguon = []
    if ph.get("lab"):
        nguon.append("Lab: " + ph["lab"])
    if ph.get("video"):
        nguon.append("Video: " + ph["video"])
    if nguon:
        doan(doc, " · ".join(nguon), co=CO_CHU - 1, mau="404040", sau=2)
    if ph.get("cau_hoi"):
        p = doan(doc, sau=2, truoc=2)
        chu(p, "Câu hỏi của bài: ", dam=True)
        chu(p, ph["cau_hoi"], nghieng=True)
    if chung.get("quy_tac"):
        doan(doc, chung["quy_tac"], nghieng=True, co=CO_CHU - 1, mau="595959", sau=2)


def tao(spec, ra):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    le = spec.get("le_cm", 1.8)
    sec.left_margin = sec.right_margin = Cm(le)
    sec.top_margin = sec.bottom_margin = Cm(spec.get("le_tren_cm", 1.5))
    rong_trang = 21 - 2 * le
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.font.size = Pt(CO_CHU)

    # chân trang
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    chu(fp, spec.get("chan_trang", ""), co=9, mau="7F7F7F")

    chung = spec.get("chung", {})
    dau = True
    if spec.get("gioi_thieu"):
        doan(doc, spec.get("tieu_de", ""), dam=True, co=CO_CHU + 5, sau=4)
        for k in spec["gioi_thieu"]:
            if k["loai"] == "muc":
                doan(doc, k["chu"], dam=True, co=CO_CHU + 1, truoc=6, sau=3)
            else:
                khoi(doc, k, rong_trang)
        dau = False

    for ph in spec["phieu"]:
        if not dau:
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        dau = False
        dau_phieu(doc, ph, chung)
        for b in ph["buoc"]:
            thanh_buoc(doc, b["so"], b.get("ten") or TEN_BUOC[b["so"]], b.get("phut"), b.get("ghi_chu", ""))
            for k in b["khoi"]:
                khoi(doc, k, rong_trang)
        if ph.get("tu_danh_gia", True):
            p = doan(doc, truoc=4)
            chu(p, "Em tự đánh giá:  ", dam=True)
            chu(p, "☐ Làm tốt    ☐ Làm được    ☐ Cần giúp ở bước: ………")

    if spec.get("dap_an"):
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        doan(doc, spec.get("tieu_de_dap_an", "ĐÁP ÁN · DÀNH CHO GIÁO VIÊN"), dam=True, co=CO_CHU + 3, sau=4)
        for da in spec["dap_an"]:
            doan(doc, f"Bài {da['bai']} · {da['ten']}", dam=True, truoc=5, sau=1)
            for d in da["dong"]:
                doan(doc, "– " + d, co=CO_CHU - 1, sau=1)

    # bỏ đoạn trống đầu tiên mặc định nếu có
    body = doc.element.body
    first = body[0]
    if first.tag == qn("w:p") and not "".join(first.itertext()).strip():
        body.remove(first)
    doc.save(ra)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    tao(spec, sys.argv[2])
    print("Đã ghi", sys.argv[2])
