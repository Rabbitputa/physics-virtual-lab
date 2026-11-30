"""Sinh loi-doc.md tu loi-doc.json va kiem tra nhip doc.

loi-doc.json la loi doc kieu giao vien: dai hon phu de, phu ca nhung doan
video khong co phu de. Moi doan co moc vao rieng ("bat_dau"), khong buoc
trung voi luc phu de hien.

Cac truong trong loi-doc.json:
  ma        ma doan, cung la ten file thu (tieng/01.m4a)
  bat_dau   giay, luc tieng cua doan bat dau
  man_hinh  tren hinh dang co gi (chi de nguoi doc nhin theo)
  chu       loi doc; "…" la cho nghi ngan (tinh 0,4 s)
Truong "toi_da" do script nay tinh lai: tu bat_dau doan nay toi bat_dau doan sau
(doan cuoi: toi het video + keo_dai). Dau file co the co "keo_dai" (giay giu
khung cuoi them de doc het cau cuoi).

Video goc lay tu video/<bai>/output/ nhu ghep_tieng.py (ham tim_video).

Cach chay (tu goc repo):
  python3 scripts/loi_doc.py video/<bai>/thu-am/<ten video>
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from ghep_tieng import tim_video

NHIP = 3.0   # am tiet / giay: giong giang bai, cham, ro (do bang giong Linh cua macOS)
NGHI = 0.4   # giay cho moi dau "…"


def thoi_luong(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", str(path)], stdin=subprocess.DEVNULL)
    return float(out.decode().strip())


def am_tiet(chu):
    return len(re.findall(r"[\wÀ-ỹ]+", chu))


def gio(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


def main():
    bai = Path(sys.argv[1])
    video = tim_video(bai)
    nguon = json.loads((bai / "loi-doc.json").read_text())
    dong = nguon["doan"]
    het = thoi_luong(video) + nguon.get("keo_dai", 0)

    canh_bao = []
    for k, r in enumerate(dong):
        sau = dong[k + 1]["bat_dau"] if k + 1 < len(dong) else het
        r["toi_da"] = round(sau - r["bat_dau"], 2)
        r["uoc_tinh"] = round(am_tiet(r["chu"]) / NHIP + r["chu"].count("…") * NGHI, 1)
        if r["uoc_tinh"] > r["toi_da"] - 0.3:
            canh_bao.append(f"{r['ma']}: uoc {r['uoc_tinh']} s / toi da {r['toi_da']} s")
    (bai / "loi-doc.json").write_text(json.dumps(nguon, ensure_ascii=False, indent=1) + "\n")

    md = [f"# Lời đọc — `{video.name}`", "",
          "Lời đọc kiểu giảng bài, dài hơn phụ đề, phủ cả những đoạn video không có phụ đề.",
          "Thu mỗi đoạn thành một file đặt tên theo cột **Mã** (`tieng/01.m4a`, ...).", "",
          "- **Vào lúc**: tiếng của đoạn bắt đầu đúng lúc này (không nhất thiết trùng lúc phụ đề hiện).",
          "- **Tối đa**: thời gian tới đoạn sau. **Ước tính**: đọc chậm rõ, khoảng 3 tiếng một giây.",
          "- `…` là chỗ ngừng một nhịp — thường sau câu hỏi, để học sinh kịp nghĩ.",
          ""]
    if nguon.get("keo_dai"):
        md += [f"Khung cuối được giữ thêm {nguon['keo_dai']} s khi ghép, để đọc hết câu cuối.", ""]
    md += ["| Mã | Vào lúc | Tối đa (s) | Ước tính (s) | Trên hình | Lời đọc |",
           "|---|---|---:|---:|---|---|"]
    for r in dong:
        md.append(f"| {r['ma']} | {gio(r['bat_dau'])} | {r['toi_da']} | {r['uoc_tinh']} "
                  f"| {r['man_hinh']} | {r['chu']} |")
    (bai / "loi-doc.md").write_text("\n".join(md) + "\n")

    print(f"{len(dong)} doan, video {het:.1f} s.")
    for c in canh_bao:
        print("  !!", c)


if __name__ == "__main__":
    main()
