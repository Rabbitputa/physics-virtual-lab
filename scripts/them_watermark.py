"""In dau ban quyen vao video ban cuoi.

Ve dong chu CHU (mac dinh "© Tên của bạn") ra mot anh PNG trong suot
(font Be Vietnam Pro, mau #F2F5FA, do mo ~0,5; video nen sang thi chu #141A2A), roi dung
ffmpeg overlay len goc tren phai.
ffmpeg o may nay khong co drawtext (thieu libfreetype), nen chu duoc ve bang Pillow.

Vi tri: dai tren cung ben phai (0-5% chieu cao). O moi video cua chuong, nhan canh nam o goc
tren trai, cac readout ben phai bat dau tu ~9% chieu cao tro xuong, phu de o dai duoi cung.
Co chu va le tinh theo chieu cao video, nen ban 480p va 1080p trong giong nhau.

Cach chay (tu goc repo, can Pillow trong .venv):
  .venv/bin/python scripts/them_watermark.py video/<bai>/output/<ten>-1080p60.mp4
  .venv/bin/python scripts/them_watermark.py --tat-ca
  .venv/bin/python scripts/them_watermark.py --anh a.png video/<bai>/output/<ten>.mp4

Ket qua: video/<bai>/output/watermark/<ten>.mp4, cung do phan giai, fps, am thanh (neu co).
Khong ghi de file goc. File da co thi bo qua, tru khi them --ghi-de.
--tat-ca: chon ban cuoi cua moi video trong video/*/output/ (1080p60 neu co, neu khong thi 480p60 / 480p),
bo qua *-nhap-*, thu-am/, partial_movie_files, watermark/.
--anh: chi xuat mot khung hinh co watermark (de duyet), khong xuat video.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

GOC = Path(__file__).resolve().parent.parent   # goc repo
VIDEO = GOC / "video"                            # thu muc cac bai: video/<bai>/output/
FONT = GOC / "fonts" / "BeVietnamPro-Medium.ttf"
# Dung video cua rieng ban tu repo nay: thay dong duoi bang ten cua ban
# (xem muc Giay phep trong README.md va LICENSE).
CHU = "© Tên của bạn"
MAU = (0xF2, 0xF5, 0xFA)
MAU_NEN_SANG = (0x14, 0x1A, 0x2A)   # chu toi cho video nen sang (vi du video mach dien nen sang #F6F7FA)
NGUONG_SANG = 160    # do sang trung binh goc tren phai (0-255) tu muc nay tro len thi coi la nen sang
DO_MO = 0.5          # opacity cua chu
CO_CHU = 0.024       # co chu = 2,4% chieu cao (26 px o 1080p, 12 px o 480p)
LE_TREN = 0.018      # khoang tu mep tren den dinh chu, theo chieu cao
LE_PHAI = 0.025      # khoang tu mep phai, theo chieu cao
BONG = 0.35          # bong mo phia sau chu, de doc duoc tren nen sang (vi du canh sa mac sang)
CHAT_LUONG = ("1080p60", "1080p", "480p60", "480p")  # thu tu uu tien: cao nhat truoc


def thong_so(mp4):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", str(mp4)],
        check=True, capture_output=True, text=True).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    co_tieng = any(s["codec_type"] == "audio" for s in d["streams"])
    return v["width"], v["height"], v["r_frame_rate"], float(d["format"]["duration"]), co_tieng


def nen_sang(mp4, w, h, dur):
    """Do do sang goc tren phai (vung dat chu) o 5 thoi diem; trung vi >= NGUONG_SANG la nen sang."""
    cw, ch = round(w * 0.47), round(h * 0.065)
    do = []
    for i in range(1, 6):
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{dur * i / 6:.2f}", "-i", str(mp4), "-frames:v", "1",
             "-vf", f"crop={cw}:{ch}:{w - cw}:0,format=gray", "-f", "rawvideo", "-"],
            check=True, capture_output=True).stdout
        do.append(sum(raw) / max(1, len(raw)))
    do.sort()
    return do[len(do) // 2] >= NGUONG_SANG


def ve_watermark(w, h, png, sang=False):
    """Ve PNG trong suot co kich thuoc bang khung hinh, chu o goc tren phai.
    sang=True: chu toi MAU_NEN_SANG, bong trang (cho video nen sang)."""
    chu = unicodedata.normalize("NFC", CHU)
    font = ImageFont.truetype(str(FONT), max(10, round(h * CO_CHU)))
    trai, tren, phai, duoi = font.getbbox(chu)
    x = w - round(h * LE_PHAI) - phai
    y = round(h * LE_TREN) - tren
    lop = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bong = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(bong).text((x, y + max(1, h // 540)), chu, font=font,
                              fill=((255, 255, 255) if sang else (0, 0, 0)) + (round(255 * BONG),))
    lop = Image.alpha_composite(lop, bong.filter(ImageFilter.GaussianBlur(max(1, h / 540))))
    chu_lop = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(chu_lop).text((x, y), chu, font=font,
                                fill=(*(MAU_NEN_SANG if sang else MAU), round(255 * DO_MO)))
    Image.alpha_composite(lop, chu_lop).save(png)


def dich(mp4):
    return mp4.parent / "watermark" / mp4.name


def them(mp4, ghi_de=False, anh=None, giay=None):
    w, h, fps, dur, co_tieng = thong_so(mp4)
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "wm.png"
        sang = nen_sang(mp4, w, h, dur)
        if sang:
            print(f"  · nen sang -> chu toi: {mp4}")
        ve_watermark(w, h, png, sang)
        if anh:
            t = dur / 2 if giay is None else giay
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4),
                            "-i", str(png), "-filter_complex", "[0:v][1:v]overlay=0:0",
                            "-frames:v", "1", str(anh)], check=True)
            return Path(anh)
        out = dich(mp4)
        if out.exists() and not ghi_de:
            print(f"  - da co, bo qua: {out}")
            return out
        out.parent.mkdir(exist_ok=True)
        lenh = ["ffmpeg", "-v", "error", "-stats", "-y", "-i", str(mp4), "-i", str(png),
                "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]",
                "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-preset", "slow",
                "-fps_mode", "passthrough", "-movflags", "+faststart"]
        lenh += ["-map", "0:a", "-c:a", "copy"] if co_tieng else ["-an"]
        tam = out.with_suffix(".tmp.mp4")
        subprocess.run(lenh + [str(tam)], check=True)
        tam.replace(out)
        w2, h2, fps2, dur2, tieng2 = thong_so(out)
        ok = (w2, h2, fps2, tieng2) == (w, h, fps, co_tieng) and abs(dur2 - dur) < 0.1
        print(f"  {'✓' if ok else '✗'} {out}  {w2}x{h2} {fps2} {dur2:.2f}s "
              f"(goc {w}x{h} {fps} {dur:.2f}s){' + tieng' if tieng2 else ''}")
        if not ok:
            sys.exit(1)
        return out


def ban_cuoi():
    """Moi video lay mot ban: chat luong cao nhat trong CHAT_LUONG."""
    nhom = {}
    for f in sorted(VIDEO.glob("*/output/*.mp4")):
        m = re.fullmatch(r"(.+)-(%s)\.mp4" % "|".join(CHAT_LUONG), f.name)
        if not m or "-nhap" in m.group(1):
            continue
        k = (f.parent, m.group(1))
        if k not in nhom or CHAT_LUONG.index(m.group(2)) < CHAT_LUONG.index(nhom[k][1]):
            nhom[k] = (f, m.group(2))
    return [f for f, _ in nhom.values()]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mp4", nargs="*", type=Path)
    p.add_argument("--tat-ca", action="store_true")
    p.add_argument("--ghi-de", action="store_true")
    p.add_argument("--anh", type=Path, help="xuat mot khung hinh co watermark ra file nay")
    p.add_argument("--giay", type=float, help="thoi diem lay khung hinh cho --anh")
    a = p.parse_args()
    ds = ban_cuoi() if a.tat_ca else a.mp4
    if not ds:
        p.error("can it nhat mot file mp4, hoac --tat-ca")
    for f in ds:
        if "watermark" in f.parts:
            print(f"  - bo qua file da co watermark: {f}")
            continue
        them(f, a.ghi_de, a.anh, a.giay)


if __name__ == "__main__":
    main()
