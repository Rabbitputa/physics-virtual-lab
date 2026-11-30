"""Nhip hinh theo giong doc cho ban long tieng (ban khong phu de).

Hai viec, chay lan luot:

  tinh     giong da doc -> nhip-giong.json = {ma nhip: giay}. Moi doan trong loi-doc.json co
           truong "nhip" (c<canh>-<thu tu phu de>); giay cua mot nhip = tong do dai cac doan
           cua nhip do sau khi cat lang va rut lang giua cau nhu ghep_tieng.py --vua --chinh-am,
           chia --nhanh, cong NGHI. Render voi NHIP_GIONG=<file nay> thi moi nhip dai it nhat
           bang chung ay.
  dat-moc  log GHI_NHIP cua lan render do (<thu muc log>/<Canh>.txt, moi dong
           "<Canh> <ma nhip> <giay trong canh>") va file mp4 tung canh (theo thu tu trong video,
           ten file = ten lop Scene) -> dat lai "bat_dau" cua tung doan trong loi-doc.json,
           roi chay loi_doc.py.

Cach chay (tu goc repo):
  .venv/bin/python scripts/nhip_giong.py tinh video/<bai>/thu-am/<ten>-khong-phu-de \\
      --tieng video/<bai>/thu-am/<ten>-khong-phu-de/giong-gemini/<giong>
  # render lai cac canh voi NHIP_GIONG va GHI_NHIP (xem phan "Giao dien voi code canh" o duoi)
  .venv/bin/python scripts/nhip_giong.py dat-moc video/<bai>/thu-am/<ten>-khong-phu-de \\
      --log video/<bai>/log/khong-phu-de --canh <mp4 canh 1> <mp4 canh 2> ...

Giao dien voi code canh (code canh cua nguoi dung phai theo):
  NHIP_GIONG  bien moi truong, duong dan toi nhip-giong.json. Canh doc file nay; nhip nao
              ngan hon so giay trong file thi cho cho du.
  GHI_NHIP    bien moi truong, duong dan file log canh ghi ra. Moi nhip mot dong:
              "<Canh> <ma nhip> <giay>", giay tinh tu dau canh, luc nhip bat dau.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

from ghep_tieng import NHANH_MAY, cat_lang, thoi_luong, tim_file

NGHI = 0.25   # giay lang sau moi nhip trong canh (lang dai hon chi o cuoi canh)


def tinh(a):
    loi = json.loads((a.bai / "loi-doc.json").read_text())["doan"]
    nhip = defaultdict(float)
    with tempfile.TemporaryDirectory() as tmp:
        for d in loi:
            if "nhip" not in d:
                sys.exit(f"Doan {d['ma']} chua co truong \"nhip\" trong loi-doc.json.")
            f = tim_file(a.tieng, d["ma"])
            if not f:
                sys.exit(f"Thieu file giong cua doan {d['ma']} trong {a.tieng}.")
            ra = Path(tmp) / f"{d['ma']}.wav"
            cat_lang(f, ra, rut_lang=True, chinh_am=True)
            nhip[d["nhip"]] += thoi_luong(ra)
    kq = {m: round(g / a.nhanh + NGHI, 2) for m, g in nhip.items()}
    ra = a.bai / "nhip-giong.json"
    ra.write_text(json.dumps(kq, indent=1, ensure_ascii=False) + "\n")
    print(f"{ra}: {len(kq)} nhip, tong {sum(kq.values()):.1f} s")


def dat_moc(a):
    luc = {}   # ma nhip -> giay tinh tu dau video
    t0 = 0.0
    for mp4 in a.canh:
        log = a.log / f"{mp4.stem}.txt"
        if not log.exists():
            sys.exit(f"Thieu {log} (render canh {mp4.stem} voi GHI_NHIP).")
        for dong in log.read_text().split("\n"):
            if dong.strip():
                _, ma, t = dong.split()
                luc[ma] = round(t0 + float(t), 3)
        t0 += thoi_luong(mp4)
    p = a.bai / "loi-doc.json"
    nguon = json.loads(p.read_text())
    da = set()
    for d in nguon["doan"]:
        if d["nhip"] in da:
            continue   # nhieu doan chung mot nhip: chi doan dau lay moc nhip, doan sau giu nguyen
        if d["nhip"] not in luc:
            sys.exit(f"Log khong co nhip {d['nhip']} (doan {d['ma']}).")
        d["bat_dau"] = luc[d["nhip"]]
        da.add(d["nhip"])
    p.write_text(json.dumps(nguon, indent=2, ensure_ascii=False) + "\n")
    print(f"Da dat bat_dau cho {len(da)} doan trong {p}")
    subprocess.run([sys.executable, str(Path(__file__).with_name("loi_doc.py")), str(a.bai)], check=True)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="viec", required=True)
    t = sub.add_parser("tinh")
    t.add_argument("bai", type=Path, help="thu muc thu am ban khong phu de")
    t.add_argument("--tieng", type=Path, required=True, help="giong-gemini/<giong>")
    t.add_argument("--nhanh", type=float, default=NHANH_MAY, help="cung --nhanh se dung khi ghep")
    m = sub.add_parser("dat-moc")
    m.add_argument("bai", type=Path)
    m.add_argument("--log", type=Path, required=True, help="thu muc log GHI_NHIP (<Canh>.txt)")
    m.add_argument("--canh", type=Path, nargs="+", required=True,
                   help="file mp4 tung canh da render, theo thu tu trong video")
    a = ap.parse_args()
    tinh(a) if a.viec == "tinh" else dat_moc(a)


if __name__ == "__main__":
    main()
