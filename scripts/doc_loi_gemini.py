"""Doc ca bo loi doc (loi-doc.json) cua mot thu muc thu am bang mot giong Gemini.

Moi doan mot file: <thu muc thu am>/giong-gemini/<giong>/<ma>.wav. Khong ghi vao tieng/
(cho do de danh cho tieng nguoi thu). Doan nao da co file thi bo qua, nen chay lai sau khi
het quota se lam tiep phan con thieu.

Doc theo canh: cac doan cung truong "canh" trong loi-doc.json (va chua co file) gui chung
mot request, moi doan mot doan van, roi cat file canh o N-1 khoang lang dai nhat thanh N
file. Mot video 7 canh ton 7 request thay vi 30-40, va giong dong deu trong mot canh.
File ca canh giu o giong-gemini/<giong>/canh/<canh>-<ma dau>-<ma cuoi>.wav. Cat khong du so
doan thi bao loi: nghe file canh, xoa no roi chay lai de doc lai. Doan khong co "canh" thi doc rieng. Ghep vao video bang:
  .venv/bin/python scripts/ghep_tieng.py <thu muc thu am> --tieng <thu muc giong> --cao 480

Can bien moi truong GEMINI_API_KEY va goi google-genai (pip install google-genai).

Cach chay (tu goc repo):
  .venv/bin/python scripts/doc_loi_gemini.py video/<bai>/thu-am/<ten video> --giong <giong>
  # doc lai mot canh (nhom theo truong "canh"): xoa file cac doan cua canh do roi chay lai
  # doc lai vai doan vao thu muc khac, de nghe so voi lan truoc
  .venv/bin/python scripts/doc_loi_gemini.py <thu muc thu am> --giong <giong> \
      --doan 01 02 03 --ten <giong>-lan2
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from itertools import groupby
from pathlib import Path

MODEL = "gemini-3.8-flash-tts"
# Ten giong chi khoa chat giong, khong khoa vung mien; ghi vung mien trong phong cach.
PHONG_CACH = ("a calm, precise science teacher from Hanoi explaining to grade 9 students, "
              "speaking with a standard Northern Vietnamese (Hanoi) accent, slowly and clearly, "
              "neutral and informative")
LANG = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05"  # cat lang dau file

CHO = 30  # giay cho khi bi 429 truoc khi thu lai mot lan
NGHI_DOAN = " Pause for about two seconds between paragraphs."  # them vao phong cach khi doc ca canh
LANG_CAT = "silencedetect=noise=-40dB:d=0.3"  # tim khoang lang de cat file canh
LANG_DAI = 2.0  # cat_canh: 1 s lang dai hon bu cho 2 s lech khoi moc du kien


def tao_client():
    """Client tat tu thu lai. Khi het quota, SDK doc header retry-after (co the toi vai gio)
    roi ngu im lang; tat di de loi 429 hien ra ngay."""
    try:
        from google import genai
    except ImportError:
        sys.exit("Thieu goi google-genai: .venv/bin/pip install google-genai")
    client = genai.Client()
    client.interactions.sdk_configuration.retry_config = None
    return client


def het_quota_ngay(e):
    """Loi 429 vi het so request trong ngay cua model TTS."""
    return getattr(e, "status_code", None) == 429 and "per day" in str(e)


def doc(client, chu, giong, phong_cach, model, timeout=90):
    """timeout (giay): co lan server dong ket noi ma request khong bao loi, cho mai khong ve."""
    kq = client.interactions.create(
        timeout=timeout,
        model=model,
        input=[{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": chu,
                "annotations": [{"type": "speech_metadata", "style": phong_cach}],
            }],
        }],
        response_format={"type": "audio"},
        generation_config={"speech_config": [{"voice": giong}]},
    )
    return base64.b64decode(kq.output_audio.data)


def do_dai_cat_lang(path):
    """Do dai file sau khi cat lang dau va cuoi."""
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "x.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-af",
                        f"{LANG},areverse,{LANG},areverse", str(dst)],
                       check=True, stdin=subprocess.DEVNULL)
        out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                       "-of", "csv=p=0", str(dst)], stdin=subprocess.DEVNULL)
    return float(out.decode().strip())


def goi(client, chu, a, ten):
    """Mot request, thu lai mot lan; het quota trong ngay thi dung han."""
    phong_cach = a.phong_cach + (NGHI_DOAN if "\n\n" in chu else "")
    for lan in (1, 2):
        try:
            return doc(client, chu, a.giong, phong_cach, a.model)
        except Exception as e:  # het quota, treo qua timeout, loi mang, ...
            if het_quota_ngay(e):
                sys.exit(f"Het quota trong ngay o {ten}; chay lai lenh sau.\n  {e}")
            if lan == 1:
                print(f"[{ten}] loi, thu lai sau {CHO} s: {e}")
                time.sleep(CHO)
                continue
            sys.exit(f"[{ten}] van loi: {e}")


def chon_lang(lang, du_kien):
    """Chon len(du_kien) khoang lang theo thu tu, moi khoang gan moc du kien cua no va dai.
    Diem = lech so voi moc du kien - LANG_DAI * do dai khoang lang; quy hoach dong cho tong nho nhat."""
    n, m = len(du_kien), len(lang)
    vo_cung = float("inf")
    f = [[vo_cung] * (m + 1) for _ in range(n + 1)]  # f[k][j]: k moc dau dung j khoang lang dau
    f[0] = [0.0] * (m + 1)
    for k in range(1, n + 1):
        for j in range(k, m + 1):
            a, b = lang[j - 1]
            f[k][j] = min(f[k][j - 1], f[k - 1][j - 1] + abs((a + b) / 2 - du_kien[k - 1]) - LANG_DAI * (b - a))
    cat, j = [], m
    for k in range(n, 0, -1):
        while f[k][j] == f[k][j - 1]:
            j -= 1
        cat.append(sum(lang[j - 1]) / 2)
        j -= 1
    return cat[::-1]


def cat_canh(src, dich, chu):
    """Cat file canh thanh len(dich) file o len(dich)-1 khoang lang.
    Khong lay khoang lang dai nhat: model lite khong ngung lau giua doan, cho "…" trong cau
    cung ngung ngang vay. Moc du kien chia thoi luong theo so chu cua tung doan (`chu`)."""
    log = subprocess.run(["ffmpeg", "-v", "info", "-i", str(src), "-af", LANG_CAT, "-f", "null", "-"],
                         capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr
    lang = [(float(a), float(b)) for a, b in re.findall(
        r"silence_start: ([\d.]+).*?silence_end: ([\d.]+)", log, re.S)]
    n = len(dich) - 1
    if len(lang) < n:
        return False
    gio, phut, giay = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).groups()
    dai = 3600 * int(gio) + 60 * int(phut) + float(giay)
    dau = lang[0][1] if lang[0][0] < 0.05 else 0.0  # bo khoang lang dau file
    cuoi = lang[-1][0] if lang[-1][1] > dai - 0.05 else dai
    lang = [x for x in lang if dau < (x[0] + x[1]) / 2 < cuoi]
    if len(lang) < n:
        return False
    so_chu = [len(c) for c in chu]
    du_kien = [dau + (cuoi - dau) * sum(so_chu[:k + 1]) / sum(so_chu) for k in range(n)]
    moc = [0.0] + chon_lang(lang, du_kien) + [None]
    for k, dst in enumerate(dich):
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ss", f"{moc[k]:.3f}"]
        if moc[k + 1] is not None:
            cmd += ["-to", f"{moc[k + 1]:.3f}"]
        subprocess.run(cmd + [str(dst)], check=True, stdin=subprocess.DEVNULL)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bai", type=Path)
    ap.add_argument("--giong", required=True, help="ten giong Gemini TTS")
    ap.add_argument("--phong-cach", default=PHONG_CACH)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--doan", nargs="+", help="chi doc cac doan nay (mac dinh: ca bo)")
    ap.add_argument("--ten", help="ten thu muc ra trong giong-gemini/ (mac dinh: ten giong)")
    a = ap.parse_args()

    if not os.environ.get("GEMINI_API_KEY"):
        sys.exit("Chua co GEMINI_API_KEY. Lay key o Google AI Studio roi export GEMINI_API_KEY=...")

    dong = json.loads((a.bai / "loi-doc.json").read_text())["doan"]
    if a.doan:
        dong = [r for r in dong if r["ma"] in a.doan]
    ra = a.bai / "giong-gemini" / (a.ten or a.giong)
    ra.mkdir(parents=True, exist_ok=True)
    client = tao_client()

    thieu = [r for r in dong if not (ra / f"{r['ma']}.wav").exists()]
    for canh, nhom in groupby(thieu, key=lambda r: r.get("canh") or r["ma"]):
        nhom = list(nhom)
        if len(nhom) == 1:
            (ra / f"{nhom[0]['ma']}.wav").write_bytes(goi(client, nhom[0]["chu"], a, nhom[0]["ma"]))
            print(f"[{nhom[0]['ma']}] xong")
            continue
        ma = [r["ma"] for r in nhom]
        (ra / "canh").mkdir(exist_ok=True)
        f_canh = ra / "canh" / f"{canh}-{ma[0]}-{ma[-1]}.wav"
        if not f_canh.exists():
            f_canh.write_bytes(goi(client, "\n\n".join(r["chu"] for r in nhom), a, f"canh {canh}"))
        if cat_canh(f_canh, [ra / f"{m}.wav" for m in ma], [r["chu"] for r in nhom]):
            print(f"[canh {canh}] xong: {' '.join(ma)}")
        else:
            print(f"[canh {canh}] !! khong cat du {len(ma)} doan; nghe {f_canh}, "
                  f"xoa file do roi chay lai de doc lai ca canh")
            dong = [r for r in dong if r not in nhom]

    print(f"\n{'ma':4s} {'do dai':>7s} {'toi da':>7s}")
    for r in dong:
        s = do_dai_cat_lang(ra / f"{r['ma']}.wav")
        dau = "  !! dai qua" if s > r["toi_da"] else ""
        print(f"{r['ma']:4s} {s:6.1f}s {r['toi_da']:6.1f}s{dau}")
    print(f"\nFile o {ra}")


if __name__ == "__main__":
    main()
