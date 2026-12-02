"""Chuan bi bo upload YouTube cho mot video da chot (co giong may + nhac, khong phu de).

Sinh vao video/<bai>/output/:
  <ten>.vi.srt            phu de tieng Viet, moc dung nhu luc ghep_tieng.py dat giong
  <ten>-thumbnail.png     khung 1280x720 tai giay --thumbnail (neu co); chi la nen,
                          anh upload la <ten>-thumbnail-chu.png (thumbnail_chu.py --nguon)
va video/<bai>/youtube-<ten>.md: khung trang upload, phan may tinh duoc (muc luc, credit nhac,
file, cai dat Studio) da dien, phan van (tieu de, mo ta, the, ten chuong) de "VIET:" cho nguoi
soan dien. File .md da co thi khong ghi de (dung --ghi-de).

Phu de hien truong "hien" cua doan trong loi-doc.json neu co, khong thi "chu". Loi doc viet so
bang chu cho may doc dung ("mot phay nam"); them "hien": "... 1,5 ..." de phu de viet chu so.

Moc phu de tinh lai dung nhu ghep_tieng.py: cat lang (--vua thi rut lang giua cau), doc nhanh
--nhanh, --vua thi lui cau sau cho khoi chong. Phai chay cung tuy chon voi lan ghep cuoi.

Credit nhac (--nhac) doc tu file --nguon-nhac, moi dong mot bai:
  <ten file>.m4a: <Tac gia - Ten bai (giay phep)>, <link>
Link simulator va trang bai tren web cua ban (tuy chon): --simulator <link> (lap lai duoc),
--trang-bai <link>. Khong truyen thi mo ta khong co link web.

Cach chay (tu goc repo):
  .venv/bin/python scripts/chuan_bi_youtube.py video/<bai>/thu-am/<ten video> \\
      --video video/<bai>/output/<ten>-1080p.mp4 \\
      --tieng video/<bai>/thu-am/<ten video>/giong-gemini/<giong> \\
      --nhac <nhac>/1.m4a <nhac>/2.m4a --nguon-nhac <nhac>/NGUON.txt \\
      --simulator https://<web cua ban>/<file>.html \\
      --thumbnail 15
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

from ghep_tieng import (TRE, VUA_NGHI, VUA_NHANH, cat_lang, doc_nhanh, mac_dinh_giong_may, them_tuy_chon_giong,
                        thoi_luong, tim_file)

CHUONG_TOI_THIEU = 10.0   # YouTube: moi chuong dai it nhat 10 s, it nhat 3 chuong, bat dau 0:00
GIU_PHU_DE = 1.5          # giu phu de them sau khi doc xong (toi da), tat truoc cau sau


def gio_srt(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def gio_yt(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def moc_giong(dong, tieng, a):
    """(bat dau, het) cua tung doan, tinh nhu ghep_tieng.py."""
    ra, het = [], 0.0
    with tempfile.TemporaryDirectory() as tmp:
        for r in dong:
            src = tim_file(tieng, r["ma"])
            if not src:
                print(f"  thieu giong doan {r['ma']}: bo khoi phu de")
                continue
            dst = Path(tmp) / f"{r['ma']}.wav"
            cat_lang(src, dst, a.vua, a.chinh_am)
            d = thoi_luong(dst)
            cho_phep = r["toi_da"] - TRE
            k = a.nhanh
            if a.vua:
                k = max(k, min(max(VUA_NHANH, a.nhanh), d / cho_phep))
            if k > 1.01:
                nhanh = Path(tmp) / f"{r['ma']}-nhanh.wav"
                doc_nhanh(dst, nhanh, k)
                d = thoi_luong(nhanh)
            bat_dau = r["bat_dau"] + TRE
            if a.vua:
                bat_dau = max(bat_dau, het + VUA_NGHI)
                het = bat_dau + d
            ra.append((r, bat_dau, bat_dau + d))
    return ra


def viet_srt(cau, ra):
    khoi = []
    for k, (r, a, b) in enumerate(cau):
        sau = cau[k + 1][1] if k + 1 < len(cau) else b + GIU_PHU_DE
        b = min(max(b, a + 1.0) + GIU_PHU_DE, sau - 0.05)
        khoi.append(f"{k + 1}\n{gio_srt(a)} --> {gio_srt(b)}\n{r.get('hien', r['chu'])}\n")
    ra.write_text("\n".join(khoi), encoding="utf-8")


def muc_luc(cau):
    """Moi canh mot chuong, bat dau o cau dau cua canh; chuong ngan qua gop vao chuong truoc."""
    chuong = []
    for r, a, _ in cau:
        if not chuong or r.get("canh") != chuong[-1]["canh"]:
            chuong.append({"canh": r.get("canh"), "luc": a - TRE, "cau": r.get("hien", r["chu"])})
    chuong[0]["luc"] = 0.0
    het = cau[-1][2] + GIU_PHU_DE
    gon = []
    for k, c in enumerate(chuong):
        sau = chuong[k + 1]["luc"] if k + 1 < len(chuong) else het
        if gon and sau - c["luc"] < CHUONG_TOI_THIEU:
            gon[-1]["gop"].append(c["canh"])
            continue
        gon.append({**c, "gop": []})
    return gon


def credit_nhac(nhac, file_nguon):
    if not nhac:
        return []
    if not file_nguon or not file_nguon.exists():
        raise SystemExit("--nhac can --nguon-nhac <file>: moi dong '<ten file>.m4a: <ten bai>, <link>'")
    nguon = {}
    for dong in file_nguon.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\S+\.m4a): (.+), (https?://\S+)$", dong)
        if m:
            nguon[m.group(1)] = (m.group(2), m.group(3))
    ra = []
    for f in nhac:
        if Path(f).name not in nguon:
            raise SystemExit(f"{file_nguon} khong co dong cho {Path(f).name}")
        ten, link = nguon[Path(f).name]
        ra.append((ten, link))
    return ra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bai", type=Path, help="thu muc thu am cua video (co loi-doc.json)")
    ap.add_argument("--video", type=Path, required=True, help="ban cuoi, ten ngan: output/<ten>-1080p.mp4")
    ap.add_argument("--tieng", type=Path, required=True, help="thu muc giong da ghep")
    them_tuy_chon_giong(ap)
    ap.add_argument("--nhac", nargs="+", default=[], help="dung cac bai da ghep, dung thu tu")
    ap.add_argument("--nguon-nhac", type=Path, help="file credit nhac: moi dong '<ten file>.m4a: <ten bai>, <link>'")
    ap.add_argument("--simulator", action="append", default=[], help="link simulator tren web cua ban (tuy chon)")
    ap.add_argument("--trang-bai", help="link trang bai tren web cua ban (tuy chon)")
    ap.add_argument("--thumbnail", type=float, help="giay lay khung lam thumbnail")
    ap.add_argument("--ghi-de", action="store_true", help="ghi de youtube-<ten>.md da co")
    a = ap.parse_args()
    mac_dinh_giong_may(a)

    ten = re.sub(r"-\d+p\d*$", "", a.video.stem)
    out = a.video.parent
    du_an = a.bai.resolve().parents[1]
    dong = json.loads((a.bai / "loi-doc.json").read_text(encoding="utf-8"))["doan"]
    dai = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", str(a.video)]).decode())

    cau = moc_giong(dong, a.tieng, a)
    srt = out / f"{ten}.vi.srt"
    viet_srt(cau, srt)
    print(f"{srt} ({len(cau)} cau)")
    if cau[-1][2] > dai:
        print(f"  !! cau cuoi het luc {cau[-1][2]:.1f} s, video dai {dai:.1f} s: kiem lai tuy chon ghep")

    anh = None
    if a.thumbnail is not None:
        anh = out / f"{ten}-thumbnail.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.thumbnail), "-i", str(a.video),
                        "-frames:v", "1", "-vf", "scale=1280:720", str(anh)], check=True)
        print(anh)

    chuong = muc_luc(cau)
    nhac = credit_nhac(a.nhac, a.nguon_nhac)
    trang_bai, sim = a.trang_bai, a.simulator
    if not trang_bai and not sim:
        print("  (khong co --simulator / --trang-bai: mo ta khong co link web)")
    for c in chuong:
        print(f"  {gio_yt(c['luc'])}  canh {c['canh']}" + (f" (gop canh {', '.join(c['gop'])})" if c["gop"] else "")
              + f"  {c['cau'][:60]}")
    if len(chuong) < 3:
        print("  !! it hon 3 chuong: YouTube khong chia chuong, bo muc luc khoi mo ta")

    md = du_an / f"youtube-{ten}.md"
    if md.exists() and not a.ghi_de:
        print(f"{md} da co, khong ghi de (--ghi-de de ghi lai)")
        return
    rel = lambda p: p.resolve().relative_to(du_an)  # noqa: E731
    d = [f"# YouTube — VIẾT: tên video", "",
         f"File video: `{rel(a.video)}` ({gio_yt(dai)})",
         f"Phụ đề: `{rel(srt)}`"]
    if anh:
        d.append(f"Ảnh thumbnail để upload: `{rel(anh.with_name(f'{ten}-thumbnail-chu.png'))}` "
                 f"(có chữ, làm bằng thumbnail_chu.py; nền là `{anh.name}`, khung {gio_yt(a.thumbnail)})")
    d += ["", "## Tiêu đề (≤ 100 ký tự)", "", "```", "VIẾT: tiêu đề", "```", "",
          "## Mô tả", "", "```", "VIẾT: một đoạn mở đầu nêu câu hỏi / hiện tượng của video.", "",
          "VIẾT: tên bài theo SGK và các ý chính (gạch đầu dòng •).", ""]
    if len(chuong) >= 3:
        d.append("Mục lục:")
        d += [f"{gio_yt(c['luc'])} VIẾT: tên chương (cảnh {c['canh']}: {c['cau'][:50]})" for c in chuong]
        d.append("")
    for link in sim:
        d += ["▶ Thí nghiệm ảo: VIẾT: tên simulator", link, ""]
    if trang_bai:
        d += ["▶ Trọn bài trên web (video + thí nghiệm ảo)", trang_bai, ""]
    if nhac:
        d.append("Nhạc nền:")   # ten bai, tac gia, giay phep, link: lay tu file --nguon-nhac
        d += [f"• {t.split(' (')[0].replace(' - ', ' – ')}: {link}" for t, link in nhac]
        if any("CC BY" in t for t, _ in nhac):
            d.append(f"VIẾT: dòng ghi công CC BY theo đúng yêu cầu của tác giả (xem {a.nguon_nhac.name})")
        d.append("")
    d += ["VIẾT: hashtag (3–5 cái)", "```", "", "## Thẻ (tags)", "", "```", "VIẾT: thẻ, cách nhau bằng dấu phẩy",
          "```", "", "## Các mục trong YouTube Studio", "",
          "| Mục | Chọn |", "|---|---|",
          "| Ngôn ngữ của video | **Tiếng Việt** — Chi tiết → Hiện thêm → Ngôn ngữ và phụ đề. Đặt trước, "
          "chưa đặt thì nút thêm phụ đề bị mờ |",
          f"| Phụ đề | Các thành phần của video → Phụ đề → Thêm → Tải tệp lên → \"Có thời gian\" → `{srt.name}` |",
          "| Hình thu nhỏ | Chi tiết → Tải hình thu nhỏ lên" + (f" → `{ten}-thumbnail-chu.png` (bản có chữ)" if anh else "") + " |",
          "| Danh sách phát | VIẾT: playlist của bài / chương |",
          "| Đối tượng người xem | Không, video này không dành cho trẻ em |",
          "| Giới hạn độ tuổi | Không |",
          "| Nội dung đã qua chỉnh sửa | Không (hoạt hoạ, giọng máy không giả giọng người thật); "
          "mục này ở bước Chi tiết, có khi nằm trong Hiện thêm |",
          "| Danh mục | Giáo dục |",
          "| Giấy phép | Giấy phép YouTube chuẩn |",
          "| Màn hình kết thúc, thẻ | VIẾT: video tiếp theo khi đã đăng; để trống nếu chưa có |", "",
          "## Sau khi đăng", "",
          "Ghi `Đã đăng: <link YouTube>` vào đầu file này.", ""]
    md.write_text("\n".join(d), encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
