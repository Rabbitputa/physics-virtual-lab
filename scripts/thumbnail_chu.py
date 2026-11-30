"""Them chu lon vao thumbnail YouTube.

Lay anh <ten>-thumbnail-youtube.jpg (thumbnail dang dung tren YouTube, tai tu
https://i.ytimg.com/vi/<ma>/maxresdefault.jpg; nguoi dung co the da doi khung trong Studio,
nen khong dung <ten>-thumbnail.png do script goi y), xoa nhan canh o goc tren trai, phu mot dai toi
mo dan o mot phia, roi ve hai dong chu: tu khoa (in hoa, mau vang) va cau hoi ngan (mau trang).
Co chu tu chinh de khoi chu chiem khoang 1/6 dien tich anh (TI_LE).
ffmpeg o may nay khong co drawtext, nen chu duoc ve bang Pillow.

Truoc khi chay: them video vao cac bang DS, KIEU (va VAT / MUI_TEN neu dung kieu do) ngay duoi.

Cach chay (tu goc repo, can Pillow trong .venv):
  .venv/bin/python scripts/thumbnail_chu.py              # tat ca video trong DS
  .venv/bin/python scripts/thumbnail_chu.py <ten video>  # mot video
  .venv/bin/python scripts/thumbnail_chu.py <ten video> --nguon video/<bai>/output/<ten>-thumbnail.png

Ket qua: video/<bai>/output/<ten>-thumbnail-chu.png (1280x720). Khong ghi de anh goc.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

GOC = Path(__file__).resolve().parent.parent   # goc repo
VIDEO = GOC / "video"                            # thu muc cac bai: video/<bai>/output/
FONT = GOC / "fonts" / "BeVietnamPro-Bold.ttf"
NEN = (11, 16, 32)         # mau nen toi cua cac video
VANG = (255, 204, 77)
TRANG = (242, 245, 250)
BONG = {VANG: (214, 104, 24), TRANG: (74, 110, 168)}   # mau bong do cua tung mau chu
# mau tu khoa thay cho vang (--mau): (mau chu, mau bong do)
MAU = {
    "vang": (VANG, (214, 104, 24)),
    "cam": ((255, 150, 64), (178, 58, 22)),
    "xanh-la": ((120, 232, 150), (28, 128, 74)),
    "xanh": ((96, 206, 255), (30, 96, 186)),
    "hong": ((255, 120, 160), (168, 36, 92)),
}
# kieu chi doi cach ve chu (khong them vong khoanh, mui ten, dau hoi)
KIEU_CHU = ["bang", "vien", "khoi", "to"]
TI_LE = 1 / 6              # dien tich khoi chu / dien tich anh
NHAN = (0, 34, 470, 110)   # vung nhan canh "01 · Câu hỏi" o goc tren trai (duoi watermark)

# ten: (thu muc bai, tu khoa, cau hoi, phia dat chu, rong vung chu)
# [, so px dich hinh sang trai de lay cho cho chu (chi dung cho nen toi deu)]
# phia: "phai" (giua theo chieu doc), "tren", "duoi", "tren-trai" (khong phu dai toi, cho nen sang)
# Vi du mot dong (bo dau # roi sua):
#   "khuc-xa-1-dinh-luat": ("bai05-khuc-xa", "KHÚC XẠ", "Đồng xu\ntự hiện ra?", "phai", 520, 170),
DS = {
}
# kieu cua tung video: moi video mot kieu de danh sach video khong don dieu
# vi du: "khuc-xa-1-dinh-luat": "khoanh",
KIEU = {
}
# mui ten cho kieu "mui-ten": (x dau, y dau, x mui, y mui, do cong) tren anh da dich
# vi du: "ten-video": (230, 280, 450, 335, 70),
MUI_TEN = {
}
# vat chinh cho kieu "khoanh": (x, y, ban kinh) tren anh da dich
# vi du: "khuc-xa-1-dinh-luat": (416, 391, 62),
VAT = {
}


def xoa_nhan(anh):
    """Che nhan canh bang dai pixel ngay ben phai no, cung hang (giu nen bau troi, nen toi)."""
    x0, y0, x1, y1 = NHAN
    w = x1 - x0
    anh.paste(anh.crop((x1, y0, x1 + w, y1)), (x0, y0))


def dai_toi(anh, phia, rong):
    """Lop toi mo dan tu mep 'phia' vao trong, rong 'rong' + 160 px mo."""
    W, H = anh.size
    mo = 160
    mat = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mat)
    dai = rong + 60
    for i in range(dai + mo):
        a = 240 if i < dai else int(240 * (1 - (i - dai) / mo))
        if phia == "phai":
            d.line([(W - 1 - i, 0), (W - 1 - i, H)], fill=a)
        elif phia == "duoi":
            d.line([(0, H - 1 - i), (W, H - 1 - i)], fill=a)
        else:  # tren
            d.line([(0, i), (W, i)], fill=a)
    return Image.composite(Image.new("RGB", (W, H), NEN), anh, mat)


def bo_cuc(co, tu_khoa, cau_hoi, ti_cau=0.6):
    """Tra ve (cac dong [(chu, font, mau)], rong, cao) voi co chu tu khoa 'co'."""
    f1 = ImageFont.truetype(str(FONT), co)
    f2 = ImageFont.truetype(str(FONT), int(co * ti_cau))
    dong = [(c, f1, VANG) for c in tu_khoa.split("\n")] + [(c, f2, TRANG) for c in cau_hoi.split("\n")]
    rong = max(f.getbbox(c)[2] for c, f, _ in dong)
    cao = sum(int(f.size * 1.18) for _, f, _ in dong)
    return dong, rong, cao


def ve(ten, kieu="3d", ra=None, nguon=None, mau="vang"):
    bai, tu_khoa, cau_hoi, phia, rong_vung, *dich = DS[ten]
    out = VIDEO / bai / "output"
    nguon = nguon or out / f"{ten}-thumbnail-youtube.jpg"
    if not nguon.exists():
        print(f"!! thieu {nguon}, bo qua")
        return
    anh = Image.open(nguon).convert("RGB")
    W, H = anh.size
    watermark = anh.crop((W - 700, 0, W, NHAN[1]))
    nen_wm = anh.crop((W - 700, NHAN[1], W, 2 * NHAN[1]))   # dai nen sach ngay duoi watermark
    anh.paste(anh.crop((W - 700, NHAN[1], W, 2 * NHAN[1])), (W - 700, 0))   # xoa, dan lai o cuoi
    xoa_nhan(anh)
    if dich:
        moi = Image.new("RGB", (W, H), anh.getpixel((W - 5, H // 2)))
        moi.paste(anh.crop((dich[0], 0, W, H)), (0, 0))
        anh = moi

    # co chu lon nhat ma khoi chu <= TI_LE dien tich va vua vung chu
    # kieu "to": tu khoa rat to, cau hoi nho, khoi chu duoc chiem nhieu cho hon
    ti_cau, muc = (0.4, W * H / 4.5) if kieu == "to" else (0.6, W * H * TI_LE)
    rong_toi_da = rong_vung + (60 if kieu == "to" else 0)
    co = 40
    while True:
        _, r, c = bo_cuc(co + 2, tu_khoa, cau_hoi, ti_cau)
        if r * c > muc or r > rong_toi_da or (phia in ("duoi", "tren-trai") and c > H * 0.45):
            break
        co += 2
    dong, rong, cao = bo_cuc(co, tu_khoa, cau_hoi, ti_cau)
    if mau != "vang":
        dong = [(c, f, MAU[mau][0] if m == VANG else m) for c, f, m in dong]

    if phia != "tren-trai":
        anh = dai_toi(anh, phia, rong if phia == "phai" else cao)
    if phia == "tren-trai":
        x, y = 50, 50
    elif phia == "phai":
        x, y = W - 50 - rong, (H - cao) // 2
    elif phia == "duoi":
        x, y = (W - rong) // 2, H - 40 - cao
    else:
        x, y = (W - rong) // 2, 40

    if kieu == "khoanh" and ten in VAT:
        anh = khoanh(anh, *VAT[ten])
    if kieu == "dau-hoi":
        anh = dau_hoi(anh, x + rong * 3 // 4, H // 2)
    anh = ve_chu(anh, dong, x, y, rong, phia, kieu, MAU[mau])
    if kieu == "mui-ten" and ten in MUI_TEN:
        anh = mui_ten(anh, *MUI_TEN[ten])
    # chi dan lai net chu watermark (khac mau nen: chu sang tren nen toi, chu toi tren nen sang),
    # de dai tren cung khong lech mau voi nen da lam toi hoac da co quang sang cua chu
    khac = ImageChops.difference(watermark, nen_wm).convert("L")
    anh.paste(watermark, (W - 700, 0), khac.point(lambda v: max(0, min(255, (v - 12) * 4))))

    hau_to = kieu if mau == "vang" else f"{kieu}-{mau}"
    dich = (ra or out) / (f"{ten}-thumbnail-chu.png" if ra is None else f"{ten}-{hau_to}.png")
    anh.save(dich)
    print(f"{dich}  co {co}px, khoi chu {rong}x{cao} = {rong * cao / (W * H):.0%} anh")


def ve_chu(anh, dong, x, y, rong, phia, kieu, mau_tk=MAU["vang"]):
    """Ve cac dong chu theo kieu: bong (bong do nhe), hop (tu khoa tren hop vang, nghieng),
    bang (tu khoa tren dai bang chay ra mep anh), vien (tu khoa rong ruot, chi co vien),
    khoi (ca khoi chu tren tam nen toi, vach mau o canh), to (tu khoa rat to, to mau chuyen),
    3d / khoanh / mui-ten / dau-hoi (vien day, bong cung nhieu lop, quang sang sau tu khoa).
    mau_tk = (mau tu khoa, mau bong do cua no)."""
    W, H = anh.size
    tk, tk_bong = mau_tk
    bong_cua = {tk: tk_bong, TRANG: BONG[TRANG]}
    if kieu in KIEU_CHU:
        return ve_chu_moi(anh, dong, x, y, rong, phia, kieu, tk, tk_bong)
    bong = Image.new("L", (W, H), 0)          # bong mo den, cho noi tren nen sang
    db = ImageDraw.Draw(bong)
    sau = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # lop sau chu: bong do, hop, quang
    ds = ImageDraw.Draw(sau)
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lop)
    quang = Image.new("L", (W, H), 0)
    dq = ImageDraw.Draw(quang)
    yy = y
    for chu, f, mau in dong:
        xx = x if phia in ("phai", "tren-trai") else x + (rong - f.getbbox(chu)[2]) // 2
        tu_khoa = mau == tk
        if kieu == "bong":
            vien, lech = max(3, f.size // 18), max(3, f.size // 16)
            db.text((xx + 4, yy + 5), chu, font=f, fill=200, stroke_width=vien)
            ds.text((xx + lech, yy + lech), chu, font=f, fill=bong_cua[mau] + (220,), stroke_width=vien,
                    stroke_fill=bong_cua[mau] + (220,))
            dl.text((xx, yy), chu, font=f, fill=mau + (255,), stroke_width=vien, stroke_fill=NEN + (255,))
        elif kieu == "hop" and tu_khoa:
            l, t, r, b = f.getbbox(chu)
            dem = f.size // 7
            ds.rounded_rectangle((xx + l - dem + 8, yy + t - dem + 10, xx + r + dem + 8, yy + b + dem + 10),
                                 radius=dem, fill=tk_bong + (255,))
            ds.rounded_rectangle((xx + l - dem, yy + t - dem, xx + r + dem, yy + b + dem), radius=dem,
                                 fill=tk + (255,))
            dl.text((xx, yy), chu, font=f, fill=NEN + (255,))
            yy += f.size // 6
        elif kieu == "hop":
            vien = max(4, f.size // 14)
            db.text((xx + 4, yy + 6), chu, font=f, fill=230, stroke_width=vien)
            dl.text((xx, yy), chu, font=f, fill=TRANG + (255,), stroke_width=vien, stroke_fill=NEN + (255,))
        else:  # 3d, khoanh, mui-ten, dau-hoi
            vien = max(4, f.size // (10 if tu_khoa else 14))
            lop_day = max(4, f.size // (9 if tu_khoa else 14))
            db.text((xx + lop_day, yy + lop_day + 6), chu, font=f, fill=230, stroke_width=vien)
            for k in range(lop_day, 0, -1):
                ds.text((xx + k, yy + k), chu, font=f, fill=bong_cua[mau] + (255,), stroke_width=vien,
                        stroke_fill=(5, 8, 18, 255))
            if tu_khoa:
                dq.text((xx, yy), chu, font=f, fill=150, stroke_width=vien * 3)
            dl.text((xx, yy), chu, font=f, fill=mau + (255,), stroke_width=vien, stroke_fill=NEN + (255,))
        yy += int(f.size * 1.18)
    anh.paste(Image.new("RGB", (W, H), (0, 0, 0)), mask=bong.filter(ImageFilter.GaussianBlur(8)))
    anh.paste(Image.new("RGB", (W, H), tk), mask=quang.filter(ImageFilter.GaussianBlur(28)))
    if kieu == "bong":
        sau = sau.filter(ImageFilter.GaussianBlur(2))
    sau.alpha_composite(lop)
    if kieu == "hop":
        tam = (x + rong // 2, (y + yy) // 2)
        sau = sau.rotate(4, center=tam, resample=Image.BICUBIC)
    anh.paste(sau, mask=sau)
    return anh


def ve_chu_moi(anh, dong, x, y, rong, phia, kieu, tk, tk_bong):
    """Bon kieu chu moi: bang, vien, khoi, to."""
    W, H = anh.size
    rgba = anh.convert("RGBA")
    sau = Image.new("RGBA", (W, H), (0, 0, 0, 0))    # dai bang, tam nen
    ds = ImageDraw.Draw(sau)
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))    # chu
    dl = ImageDraw.Draw(lop)
    bong = Image.new("L", (W, H), 0)                 # bong mo den sau chu
    db = ImageDraw.Draw(bong)
    trai = phia in ("phai", "tren-trai")

    def x_dong(chu, f):
        return x if trai else x + (rong - f.getbbox(chu)[2]) // 2

    tk_dong = [(c, f) for c, f, m in dong if m == tk]
    cao_tk = sum(int(f.size * 1.18) for _, f in tk_dong)
    cao = sum(int(f.size * 1.18) for _, f, _ in dong)

    if kieu == "bang":
        # dai bang hinh binh hanh sau tu khoa, chay tu chu ra mep anh gan nhat
        dem = tk_dong[0][1].size // 5
        y0, y1 = y - dem // 2, y + cao_tk - dem // 3
        lech = (y1 - y0) // 3
        if phia == "tren-trai":
            x0, x1 = -40, x + rong + dem * 2
            hinh = [(x0, y0), (x1 + lech, y0), (x1, y1), (x0, y1)]
        else:
            x0, x1 = x - dem * 3 - lech, W + 40
            hinh = [(x0 + lech, y0), (x1, y0), (x1, y1), (x0, y1)]
        ds.polygon([(a + 8, b + 10) for a, b in hinh], fill=tk_bong + (255,))
        ds.polygon(hinh, fill=tk + (255,))
    elif kieu == "khoi":
        dem = dong[0][1].size // 4
        ds.rounded_rectangle((x - dem * 2, y - dem, x + rong + dem, y + cao), radius=dem // 2,
                             fill=(5, 8, 18, 215))
        ds.rectangle((x - dem * 2, y - dem, x - dem * 2 + max(10, dem // 2), y + cao), fill=tk + (255,))

    yy = y
    for chu, f, mau in dong:
        xx = x_dong(chu, f)
        tu_khoa = mau == tk
        if kieu == "bang" and tu_khoa:
            dl.text((xx, yy), chu, font=f, fill=NEN + (255,))
        elif kieu == "vien" and tu_khoa:
            vien = max(5, f.size // 12)
            db.text((xx + 6, yy + 8), chu, font=f, fill=230, stroke_width=vien)
            dl.text((xx, yy), chu, font=f, fill=NEN + (150,), stroke_width=vien, stroke_fill=tk + (255,))
        elif kieu == "khoi":
            dl.text((xx, yy), chu, font=f, fill=mau + (255,))
        elif kieu == "to" and tu_khoa:
            # to mau chuyen tu mau tu khoa (tren) sang mau bong (duoi), bong cung lech xuong
            vien = max(4, f.size // 14)
            l, t, r, b = f.getbbox(chu)
            db.text((xx + 10, yy + 14), chu, font=f, fill=230, stroke_width=vien)
            ds.text((xx + 7, yy + 9), chu, font=f, fill=(5, 8, 18, 255), stroke_width=vien)
            mat = Image.new("L", (W, H), 0)
            ImageDraw.Draw(mat).text((xx, yy), chu, font=f, fill=255)
            dai = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dd = ImageDraw.Draw(dai)
            for k in range(t, b + 1):
                a = (k - t) / max(1, b - t)
                c = tuple(int(tk[i] * (1 - a) + tk_bong[i] * a * 1.15) for i in range(3))
                dd.line([(0, yy + k), (W, yy + k)], fill=tuple(min(255, v) for v in c) + (255,))
            dl.text((xx, yy), chu, font=f, fill=(5, 8, 18, 255), stroke_width=vien)
            lop.paste(dai, mask=mat)
        else:  # cau hoi: chu trang, vien toi mong, bong mo
            vien = max(3, f.size // 16)
            db.text((xx + 4, yy + 6), chu, font=f, fill=230, stroke_width=vien)
            dl.text((xx, yy), chu, font=f, fill=TRANG + (255,), stroke_width=vien, stroke_fill=NEN + (255,))
        yy += int(f.size * 1.18)
        if kieu == "bang" and tu_khoa and (chu, f) == tk_dong[-1]:
            yy += f.size // 5

    rgba.paste(Image.new("RGBA", (W, H), (0, 0, 0, 255)), mask=bong.filter(ImageFilter.GaussianBlur(9)))
    sau.alpha_composite(lop)
    if kieu == "bang":
        sau = sau.rotate(-3 if phia == "tren-trai" else 3, center=(x + rong // 2, y + cao // 2),
                         resample=Image.BICUBIC)
    rgba.alpha_composite(sau)
    return rgba.convert("RGB")


def dau_hoi(anh, cx, cy):
    """Dau hoi rat lon, vang mo, nghieng, nam sau khoi chu."""
    W, H = anh.size
    f = ImageFont.truetype(str(FONT), int(H * 0.95))
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lop).text((cx, cy), "?", font=f, fill=VANG + (85,), anchor="mm")
    lop = lop.rotate(-14, center=(cx, cy), resample=Image.BICUBIC)
    anh.paste(lop, mask=lop)
    return anh


def mui_ten(anh, x0, y0, x1, y1, cong):
    """Mui ten cong (Bezier bac hai) tu chu chi vao vat, net vang vien toi, dau tam giac."""
    W, H = anh.size
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    dai = (dx * dx + dy * dy) ** 0.5
    kx, ky = mx - dy / dai * cong, my + dx / dai * cong     # diem dieu khien lech vuong goc
    diem = []
    for i in range(41):
        t = i / 40
        diem.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * kx + t * t * x1,
                     (1 - t) ** 2 * y0 + 2 * (1 - t) * t * ky + t * t * y1))
    # huong o dau mui
    hx, hy = x1 - diem[-4][0], y1 - diem[-4][1]
    n = (hx * hx + hy * hy) ** 0.5
    hx, hy = hx / n, hy / n
    dau = [(x1 + hx * 10, y1 + hy * 10), (x1 - hx * 34 - hy * 24, y1 - hy * 34 + hx * 24),
           (x1 - hx * 34 + hy * 24, y1 - hy * 34 - hx * 24)]
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    d.line(diem[:-3], fill=NEN + (255,), width=20, joint="curve")
    d.polygon(dau, fill=NEN + (255,), outline=NEN + (255,), width=8)
    d.line(diem[:-3], fill=VANG + (255,), width=11, joint="curve")
    d.polygon(dau, fill=VANG + (255,))
    anh.paste(lop, mask=lop)
    return anh


def khoanh(anh, cx, cy, r):
    """Lam toi nen ngoai vat chinh (tam cx, cy) va ve vong vang quanh vat."""
    W, H = anh.size
    mat = Image.new("L", (W, H), 110)
    ImageDraw.Draw(mat).ellipse((cx - 3 * r, cy - 3 * r, cx + 3 * r, cy + 3 * r), fill=0)
    anh = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), anh, mat.filter(ImageFilter.GaussianBlur(r)))
    vong = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dv = ImageDraw.Draw(vong)
    dv.ellipse((cx - r + 5, cy - r + 7, cx + r + 5, cy + r + 7), outline=BONG[VANG] + (255,), width=12)
    dv.ellipse((cx - r, cy - r, cx + r, cy + r), outline=VANG + (255,), width=12)
    anh.paste(vong, mask=vong)
    return anh


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ten", nargs="*", help="ten video trong DS; bo trong = tat ca")
    ap.add_argument("--kieu", choices=["bong", "hop", "3d", "khoanh", "mui-ten", "dau-hoi"] + KIEU_CHU,
                    help="ep mot kieu cho moi video; bo trong = kieu trong KIEU")
    ap.add_argument("--ra", type=Path, help="thu muc ghi ban xem thu <ten>-<kieu>.png (khong ghi vao output/)")
    ap.add_argument("--nguon", type=Path, help="anh nguon thay cho <ten>-thumbnail-youtube.jpg "
                    "(video chua dang: dung <ten>-thumbnail.png); chi dung voi mot video")
    ap.add_argument("--mau", choices=list(MAU), default="vang", help="mau tu khoa (mac dinh vang)")
    a = ap.parse_args()
    if not DS:
        ap.error("bang DS trong scripts/thumbnail_chu.py dang trong: them dong cho video cua ban truoc")
    for ten in a.ten:
        if ten not in DS:
            ap.error(f"{ten} chua co trong bang DS cua scripts/thumbnail_chu.py")
    for ten in a.ten or DS:
        ve(ten, a.kieu or KIEU.get(ten, "3d"), a.ra, a.nguon, a.mau)
