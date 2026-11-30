"""Ghep tieng da thu vao video cua mot bai.

Thu muc thu am cua mot video: video/<bai>/thu-am/<ten video>/ (loi-doc.json, loi-doc.md, tieng/).
Thu muc cu chi co kich-ban.json (dinh dang cu, truoc loi-doc.json) van doc duoc.
Video goc lay tu video/<bai>/output/<ten video>-<chat luong>.mp4, uu tien chat luong cao nhat.

Hai cach thu duoc ho tro:
  1. Moi doan mot file: tieng/<ma>.m4a, ma lay tu cot "Ma" cua loi-doc.md.
     Moi doan duoc cat khoang lang dau/cuoi, roi dat bat dau dung moc "bat_dau" cua doan.
  2. Mot file ca bai: tieng/toan-bai.m4a, thu lien mach theo video. Ghep thang.

Cach chay (tu goc repo):
  python3 scripts/ghep_tieng.py video/<bai>/thu-am/<ten video> --kiem
  python3 scripts/ghep_tieng.py video/<bai>/thu-am/<ten video>

--kiem: chi kiem tra, khong xuat video.
Giong may (doc_loi_gemini.py), xuat 480p:
  .venv/bin/python scripts/ghep_tieng.py video/<bai>/thu-am/<ten>-khong-phu-de \
      --tieng video/<bai>/thu-am/<ten>-khong-phu-de/giong-gemini/<giong> --cao 480 \
      --nhac <nhac>/1.m4a <nhac>/2.m4a <nhac>/3.m4a
  (<nhac>: thu muc nhac nen cua ban, vi du nhac tai tu YouTube Audio Library)
Giong may (--tieng nam trong giong-gemini/) thi mac dinh --vua --chinh-am --nhanh 1.2;
tat bang --no-vua, --no-chinh-am, doi bang --nhanh 1.15.
Ket qua: video/<bai>/output/<ten video>-co-tieng.mp4. Can ffmpeg va ffprobe.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

DUOI = (".m4a", ".wav", ".mp3", ".aac", ".caf", ".aif", ".aiff", ".flac")
TRE = 0.15      # dat tieng sau luc phu de bat dau hien mot chut (phu de mo dan 0,5 s)
DU_CHONG = 0.2  # cau dai hon khoang cho phep qua muc nay thi bao
VUA_NHANH = 1.12  # --vua: doc nhanh toi da chung nay
VUA_NGHI = 0.25   # --vua: nghi it nhat chung nay giua hai cau
# --chinh-am: am tram am hon, bot duc 400 Hz, ro chu 3,5 kHz, bu am cao (giong Gemini chi co 24 kHz), nen nhe
CHINH_AM = ("highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=400:t=q:w=1.2:g=-1.5,"
            "equalizer=f=3500:t=q:w=1:g=2.5,aexciter=amount=1.5:drive=6:freq=6000,"
            "acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150:makeup=2")
NHANH_MAY = 1.2  # giong may: doc nhanh 20%
NHAC_DB = -12    # --nhac: nhac chuan hoa ve -16 LUFS roi ha chung nay
NHAC_CHEO = 3.0  # --nhac: giay chuyen cheo giua hai bai


def chay(cmd):
    subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)


def thoi_luong(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", str(path)], stdin=subprocess.DEVNULL)
    return float(out.decode().strip())


def tim_file(thu_muc, ten):
    for d in DUOI:
        p = thu_muc / f"{ten}{d}"
        if p.exists():
            return p
    return None


def tim_video(bai):
    """Video goc cua thu muc thu am `bai`: output/<ten>-<so>p[<fps>].mp4, lay ban phan giai cao nhat."""
    ra = bai.resolve().parents[1] / "output"
    ds = [p for p in ra.glob(f"{bai.name}-*.mp4") if re.fullmatch(r"\d+p\d*", p.stem[len(bai.name) + 1:])]
    if not ds:
        sys.exit(f"Khong thay video {bai.name}-<chat luong>.mp4 trong {ra}.")
    return max(ds, key=lambda p: int(re.match(r"\d+", p.stem[len(bai.name) + 1:]).group()))


def cat_lang(src, dst, rut_lang=False, chinh_am=False):
    """Cat khoang lang dau va cuoi, doi ve 48 kHz stereo.
    rut_lang: rut moi khoang lang giua cau con toi da 0,3 s (giong may hay ngung lau).
    chinh_am: them CHINH_AM sau khi doi ve 48 kHz."""
    lang = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05"
    giua = ",silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-40dB:stop_silence=0.3" if rut_lang else ""
    chay(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
          f"{lang},areverse,{lang},areverse{giua},aresample=48000" + (f",{CHINH_AM}" if chinh_am else ""),
          "-ac", "2", str(dst)])


def doc_nhanh(src, dst, k):
    """Doc nhanh len k lan, giu cao do."""
    chay(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", f"atempo={k:.4f}", str(dst)])


def them_tuy_chon_giong(ap):
    """--vua, --nhanh, --chinh-am: dung chung voi chuan_bi_youtube.py (phai tinh moc giong het)."""
    ap.add_argument("--vua", action=argparse.BooleanOptionalAction, default=None,
                    help="cau dai qua: rut khoang lang, doc nhanh toi da x1,12, roi lui cau sau cho khoi chong "
                         "(mac dinh bat voi giong may)")
    ap.add_argument("--nhanh", type=float, help="doc nhanh ca bai len chung nay lan (mac dinh 1.2 voi giong may, "
                    "1.0 voi tieng nguoi thu)")
    ap.add_argument("--chinh-am", action=argparse.BooleanOptionalAction, default=None,
                    help="chinh am (CHINH_AM; mac dinh bat voi giong may)")


def mac_dinh_giong_may(a):
    """Giong may (--tieng nam trong giong-gemini/): tuy chon nao khong truyen thi lay muc mac dinh."""
    may = a.tieng is not None and "giong-gemini" in Path(a.tieng).parts
    a.vua = may if a.vua is None else a.vua
    a.chinh_am = may if a.chinh_am is None else a.chinh_am
    a.nhanh = (NHANH_MAY if may else 1.0) if a.nhanh is None else a.nhanh
    if may:
        print(f"Giong may: --vua {a.vua}, --chinh-am {a.chinh_am}, --nhanh {a.nhanh}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bai", type=Path, help="thu muc thu am, vi du video/<bai>/thu-am/<ten video>")
    ap.add_argument("--kiem", action="store_true", help="chi kiem tra, khong xuat video")
    ap.add_argument("--tieng", type=Path, help="thu muc tieng khac tieng/, vi du giong-gemini/<giong>")
    them_tuy_chon_giong(ap)
    ap.add_argument("--cao", type=int, help="xuat o chieu cao nay (vi du 480); phai ma hoa lai hinh")
    ap.add_argument("--nhac", type=Path, nargs="+",
                    help="nhac nen; nhieu bai thi chia deu thoi luong, chuyen cheo giua cac bai")
    a = ap.parse_args()
    mac_dinh_giong_may(a)

    bai = a.bai
    video = tim_video(bai)
    print(f"Video goc: {video}")
    tieng = a.tieng or bai / "tieng"
    ten = (bai.name + "-co-tieng" + (f"-{tieng.name}" if a.tieng else "")
           + (f"-nhanh{round(a.nhanh * 100 - 100)}" if a.nhanh > 1 else "")
           + ("-nhac" if a.nhac else "") + (f"-{a.cao}p" if a.cao else ""))
    ra = video.parent / f"{ten}.mp4"
    dai_video = thoi_luong(video)

    toan_bai = tim_file(tieng, "toan-bai")
    if toan_bai:
        d = thoi_luong(toan_bai)
        print(f"Mot file ca bai: {toan_bai.name}, {d:.1f} s (video {dai_video:.1f} s).")
        if d > dai_video + 0.5:
            print("  Tieng dai hon video; phan thua se bi cat.")
        if a.kiem:
            return
        chay(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(toan_bai),
              "-filter_complex", "[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11[a]",
              "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
              "-t", f"{dai_video:.3f}", "-movflags", "+faststart", str(ra)])
        print(f"Xong: {ra}")
        return

    keo_dai = 0.0
    if (bai / "loi-doc.json").exists():
        # loi doc kieu giao vien (loi_doc.py): moc vao rieng, co the giu khung cuoi them
        nguon = json.loads((bai / "loi-doc.json").read_text())
        dong, keo_dai = nguon["doan"], nguon.get("keo_dai", 0.0)
        print("Dung loi-doc.json.")
    else:
        # dinh dang cu (truoc loi-doc.json), van doc duoc
        dong = json.loads((bai / "kich-ban.json").read_text())
    thieu, qua_dai, co = [], [], []
    het = 0.0  # luc cau truoc doc xong, dung cho --vua
    with tempfile.TemporaryDirectory() as tmp:
        for r in dong:
            src = tim_file(tieng, r["ma"])
            if not src:
                thieu.append(r["ma"])
                continue
            dst = Path(tmp) / f"{r['ma']}.wav"
            cat_lang(src, dst, a.vua, a.chinh_am)
            d = thoi_luong(dst)
            cho_phep = r["toi_da"] - TRE
            bat_dau = r["bat_dau"] + TRE
            ghi = ""
            k = a.nhanh
            if a.vua:
                k = max(k, min(max(VUA_NHANH, a.nhanh), d / cho_phep))
            if k > 1.01:
                nhanh = Path(tmp) / f"{r['ma']}-nhanh.wav"
                doc_nhanh(dst, nhanh, k)
                dst, d = nhanh, thoi_luong(nhanh)
                ghi += f"  x{k:.2f}"
            if a.vua:
                bat_dau = max(bat_dau, het + VUA_NGHI)
                if bat_dau - r["bat_dau"] - TRE > 0.05:
                    ghi += f"  tre {bat_dau - r['bat_dau'] - TRE:.1f} s"
                het = bat_dau + d
            dau = "  "
            if d > cho_phep + DU_CHONG and not a.vua:
                qua_dai.append((r["ma"], d, cho_phep))
                dau = "!!"
            print(f"{dau} {r['ma']}: {d:4.1f} s / toi da {cho_phep:4.1f} s{ghi}  {r['chu'][:60]}")
            co.append((r, dst, bat_dau))
        if a.vua and het > dai_video + keo_dai - 0.5:
            keo_dai = het - dai_video + 0.5
            print(f"Tieng dai hon video; giu khung cuoi them {keo_dai:.1f} s.")

        print()
        if thieu:
            print(f"Chua co file cho {len(thieu)} cau: {', '.join(thieu)} (cac cau nay se im).")
        if qua_dai:
            print(f"{len(qua_dai)} cau dai hon khoang cho phep, se chong len cau sau:")
            for ma, d, cp in qua_dai:
                print(f"   {ma}: {d:.1f} s, thua {d - cp:.1f} s")
            print("   Doc lai nhanh/gon hon, hoac nho Claude dung lai canh theo do dai tieng.")
        if not co:
            sys.exit("Khong co file tieng nao trong tieng/.")
        if a.kiem:
            return

        vao = ["-i", str(video)]
        loc = []
        for k, (r, dst, bat_dau) in enumerate(co, start=1):
            vao += ["-i", str(dst)]
            ms = int(round(bat_dau * 1000))
            loc.append(f"[{k}:a]adelay={ms}|{ms}[a{k}]")
        tong = dai_video + keo_dai
        tron = "".join(f"[a{k}]" for k in range(1, len(co) + 1))
        loc.append(f"{tron}amix=inputs={len(co)}:normalize=0,"
                   f"apad,atrim=0:{tong:.3f},loudnorm=I=-16:TP=-1.5:LRA=11" + ("[g]" if a.nhac else "[a]"))
        if a.nhac:
            # moi bai mot khuc bang nhau, chuyen cheo NHAC_CHEO giay; nhac nho xuong khi co giong
            n, dai = len(a.nhac), tong / len(a.nhac)
            for i, f in enumerate(a.nhac):
                vao += ["-stream_loop", "-1", "-i", str(f)]
                khuc = dai + (NHAC_CHEO if i < n - 1 else 0)
                loc.append(f"[{len(co) + 1 + i}:a]aresample=48000,aformat=channel_layouts=stereo,"
                           f"atrim=0:{khuc:.3f},loudnorm=I=-16:TP=-1.5,volume={NHAC_DB}dB[n{i}]")
            truoc = "n0"
            for i in range(1, n):
                loc.append(f"[{truoc}][n{i}]acrossfade=d={NHAC_CHEO}[c{i}]")
                truoc = f"c{i}"
            loc.append(f"[{truoc}]afade=t=in:d=1,afade=t=out:st={tong - 2:.3f}:d=2[nen]")
            loc.append("[g]asplit[g1][g2]")
            loc.append("[nen][g1]sidechaincompress=threshold=0.05:ratio=3:attack=80:release=600[ne]")
            loc.append("[g2][ne]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]")
        if keo_dai or a.cao:
            # giu khung cuoi them keo_dai giay, doi chieu cao; phai ma hoa lai hinh
            vf = [f"tpad=stop_mode=clone:stop_duration={keo_dai:.3f}"] if keo_dai else []
            if a.cao:
                vf.append(f"scale=-2:{a.cao}:flags=lanczos")
            loc.append(f"[0:v]{','.join(vf)}[v]")
            hinh = ["-map", "[v]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p"]
        else:
            hinh = ["-map", "0:v", "-c:v", "copy"]
        chay(["ffmpeg", "-v", "error", "-y", *vao, "-filter_complex", ";".join(loc),
              *hinh, "-map", "[a]", "-c:a", "aac", "-b:a", "192k",
              "-movflags", "+faststart", str(ra)])
    print(f"Xong: {ra}")


if __name__ == "__main__":
    main()
