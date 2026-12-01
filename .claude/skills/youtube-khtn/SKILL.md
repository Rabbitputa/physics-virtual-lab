---
name: youtube-khtn
description: "Chuẩn bị bộ upload YouTube cho một video KHTN đã chốt (đã có giọng đọc, nhạc nền, bản 1080p) — tiêu đề, mô tả có mục lục, link simulator trên web của người dùng và link nhạc nền, thẻ, phụ đề .srt khớp giọng đọc, ảnh thumbnail và bảng các mục phải chọn trong YouTube Studio. Không tự upload: người dùng upload tay theo trang hướng dẫn. Dùng khi người dùng muốn đăng, upload, đưa video lên YouTube, cần tiêu đề, mô tả, phụ đề, thumbnail cho video, hoặc muốn thêm chữ vào thumbnail đã đăng."
---

# Chuẩn bị upload YouTube

Skill này chỉ **chuẩn bị**. Người dùng tự upload trong YouTube Studio (không dùng
API, không tự động hoá trình duyệt). Không đăng nhập,
không mở YouTube Studio thay người dùng.

Kết quả của một video:

| File | Ở đâu | Sinh bằng |
|---|---|---|
| `youtube-<ten>.md` — trang upload | `video/baiNN-<ten>/` | script dựng khung, mình viết phần chữ |
| `<ten>.vi.srt` — phụ đề tiếng Việt | `video/baiNN-<ten>/output/` | script |
| `<ten>-thumbnail.png` — 1280×720 | `video/baiNN-<ten>/output/` | script cắt khung, hoặc dựng riêng |
| `<ten>-thumbnail-chu.png` — thumbnail có chữ, **ảnh để upload** | `video/baiNN-<ten>/output/` | `thumbnail_chu.py` (Bước 4) |

`<ten>` là tên ngắn của bản cuối bỏ đuôi chất lượng: `output/khuc-xa-1-dinh-luat-1080p.mp4`
→ `khuc-xa-1-dinh-luat`.

## Điều kiện bắt đầu

- Video đã chốt theo bước 7 của skill `video-khtn`: có `output/<ten>-1080p.mp4` và bản
  watermark `output/watermark/<ten>-1080p.mp4`. Chưa có thì nói với người dùng, không làm
  tiếp.
- Biết **đúng các tuỳ chọn của lần ghép cuối**: thư mục giọng (`--tieng`), `--nhanh` nếu
  khác 1.2, và **các bài nhạc theo đúng thứ tự** đã đưa vào `--nhac`. Tên file video không
  ghi nhạc nào. Tìm trong `NOTES-soat.md` của bài (bước 7 ghi vào đó), rồi trong hội thoại;
  không tìm ra thì hỏi người dùng. Không đoán: credit sai bài nhạc là sai bản quyền.

## Quy trình

### Bước 1 — Phụ đề viết chữ số

Lời đọc trong `thu-am/<ten video>/loi-doc.json` viết số bằng chữ cho máy đọc đúng
("một phẩy năm", "sáu mươi độ"). Phụ đề phải viết như sách: chữ số, ký hiệu.
Với mỗi đoạn có số, ký hiệu hoặc công thức, thêm trường `"hien"` vào đoạn đó:

```json
{"ma": "15", "chu": "... luôn bằng một phẩy năm.", "hien": "... luôn bằng 1,5."}
```

Viết số, đơn vị, ký hiệu theo `quy-uoc/chung/ky-hieu.md` và `quy-uoc/<chương>/ky-hieu.md` (dấu phẩy thập phân,
`60°`, `sin i / sin r`). Không đổi `chu` — đó là thứ máy đã đọc.

### Bước 2 — Chạy script

Từ gốc dự án, cùng tuỳ chọn với lần ghép cuối:

```
.venv/bin/python scripts/chuan_bi_youtube.py video/<bai>/thu-am/<ten video> \
    --video video/<bai>/output/<ten>-1080p.mp4 \
    --tieng video/<bai>/thu-am/<ten video>/giong-gemini/<giong> \
    --nhac <nhac>/<a>.m4a <nhac>/<b>.m4a ... --nguon-nhac <nhac>/NGUON.txt \
    --simulator https://<web của bạn>/<file>.html --trang-bai https://<web của bạn>/<trang bài> \
    --thumbnail <giay>
```

Với giọng máy, `--vua --chinh-am --nhanh 1.2` là mặc định giống `ghep_tieng.py`; lần ghép
cuối dùng mức khác (ví dụ `--nhanh 1.15`) thì truyền đúng mức đó.

Script tính lại mốc từng câu đúng như `ghep_tieng.py` (cắt lặng, đọc nhanh, lùi câu
cho khỏi chồng), ghi `.srt`, cắt thumbnail, in mục lục theo cảnh và ghi khung
`youtube-<ten>.md` với các chỗ `VIẾT:` cần điền. `--simulator` và `--trang-bai` là
tuỳ chọn: link simulator và trang bài trên web của người dùng; không có thì mô tả
không có link web. `--nguon-nhac` là file credit nhạc, mỗi dòng
`<tên file>.m4a: <Tác giả - Tên bài (giấy phép)>, <link>`. File `.md` đã có thì không
ghi đè (thêm `--ghi-de`).

Trước khi đưa link simulator vào mô tả, kiểm link sống
(`curl -s -o /dev/null -w '%{http_code}\n' <link>` ra `200`) và bản trên web là bản
mới nhất trong `video/<bai>/simulator/`. Chưa đúng thì nói với người dùng đưa bản mới
lên web trước khi đăng video.

Script báo `!!` khi câu cuối dài quá video (tuỳ chọn khác lần ghép) hoặc khi ít
hơn 3 chương (YouTube không chia chương; bỏ mục lục).

Chọn giây làm thumbnail: khung có vật chính của hiện tượng, rõ, không có cột chữ
dày, còn chỗ trống ở một phía để đặt chữ. Cắt vài khung xem trước
(`ffmpeg -ss <t> -i <video> -frames:v 1`). Khung này chỉ là nền: ảnh đưa người dùng
upload là bản có chữ ở Bước 4.

### Bước 3 — Viết phần chữ

Điền mọi chỗ `VIẾT:` trong `youtube-<ten>.md`. Chữ này người dùng đăng dưới tên
kênh của họ: **không ngôi thứ nhất** (tôi, chúng tôi, mình), **không gọi người
đọc** (bạn, các em). Nêu thẳng nội dung.

- **Tiêu đề** ≤ 100 ký tự (đếm bằng Python). Mở bằng hiện tượng hoặc câu hỏi
  của video, rồi `| KHTN 9 – Bài N`. Đưa thêm một phương án khác.
- **Mô tả:** đoạn mở đầu 2–3 câu nêu câu hỏi của video; tên bài đúng SGK
  (Khoa học tự nhiên 9, Kết nối tri thức với cuộc sống); các ý chính lấy từ
  checklist / plan của bài; mục lục; link simulator và trang bài trên web (script
đã điền, ngay sau mục lục — đây là chỗ học sinh tự làm thí nghiệm ảo sau khi xem
video); video trước / sau nếu có; credit nhạc
  (script đã điền tên và link từ file `--nguon-nhac`; bài CC BY thì viết
  dòng ghi công đủ tác giả, tên bài, giấy phép); 3–5 hashtag. Cả mô tả ≤ 5000 ký tự.
  **Không dùng `<`, `>`** trong tiêu đề và mô tả: YouTube báo lỗi và không lưu. Viết bằng
  chữ ("d lớn hơn 2f", "d nằm giữa f và 2f"). Phụ đề `.srt` vẫn giữ ký hiệu.
- **Tên chương:** ngắn, theo nội dung cảnh (lấy từ tên cảnh trong plan), chương
  đầu là câu hỏi mở đầu. Giữ nguyên mốc giờ script in ra.
- **Thẻ:** 10–15 thẻ, tổng ≤ 500 ký tự: tên bài, tên hiện tượng, ký hiệu chính,
  "KHTN 9", "khoa học tự nhiên 9", "vật lý 9", "kết nối tri thức".
- **Danh sách phát, màn hình kết thúc:** theo các video của bài đã đăng; chưa
  có video tiếp theo thì ghi "để trống, thêm sau khi đăng video N".

### Bước 4 — Thumbnail có chữ

**Luôn làm ở bước chuẩn bị, trước khi người dùng upload.** Ảnh chỉ có hình thì khó
gây chú ý khi người xem lướt qua, và người dùng upload đúng ảnh được đưa. Không đưa
`<ten>-thumbnail.png` (chưa có chữ) làm ảnh để upload.

Nền là khung đã cắt ở Bước 2 (`<ten>-thumbnail.png`), truyền bằng `--nguon`. Cách
thêm video vào bảng, chọn kiểu, chạy thử, quy ước: xem mục **Thumbnail có chữ** ngay
sau phần Quy trình. Kết quả: `<ten>-thumbnail-chu.png`.

### Bước 5 — Kiểm rồi đưa cho người dùng

- Mở `.srt` xem vài câu đầu, cuối: mốc tăng dần, chữ số đúng.
- Đếm lại độ dài tiêu đề, mô tả, thẻ.
- Đưa link `youtube-<ten>.md` và ảnh **`<ten>-thumbnail-chu.png`** (bản có chữ) để
  upload trong Studio (Chi tiết → Hình thu nhỏ → Tải tệp lên). Ghi tên file này vào
  bảng các mục chọn trong `youtube-<ten>.md`.

### Bước 6 — Đăng xong

Người dùng gửi link video vừa đăng: ghi `Đã đăng: <link>` vào đầu `youtube-<ten>.md`.
Có trang web riêng thì người dùng tự thêm link YouTube vào đó.

## Thumbnail có chữ

Thêm chữ: ít, lớn, nêu chủ đề. Nền ảnh:

- **Video chưa đăng (bình thường, Bước 4):** khung cắt ở Bước 2,
  `--nguon video/<bai>/output/<ten>-thumbnail.png`.
- **Video đã đăng, người dùng muốn thêm hoặc đổi chữ:** lấy thumbnail đang dùng trên
  YouTube, vì người dùng có thể đã chọn khung khác trong Studio. Mã video lấy từ
  dòng `Đã đăng:` của `youtube-<ten>.md`; thiếu thì hỏi:
  ```
  curl -s -o video/<bai>/output/<ten>-thumbnail-youtube.jpg https://i.ytimg.com/vi/<ma>/maxresdefault.jpg
  ```
  Kiểm ảnh 1280×720 (`ffprobe`); video mới đăng có khi chưa có `maxresdefault`.
  Nếu ảnh đã có chữ (bản có chữ đã upload) thì không dùng làm nền: dùng
  `<ten>-thumbnail.png` hoặc cắt lại đúng khung đó từ video.

Các bước:

1. Chọn nền như trên.
2. Thêm video vào các bảng trong `scripts/thumbnail_chu.py`:
   - `DS`: thư mục bài, **từ khoá** (in hoa, 1–2 dòng, tên hiện tượng), **câu hỏi ngắn**
     (≤ 5 chữ mỗi dòng, lấy từ câu hỏi mở đầu của video), phía đặt chữ, bề rộng vùng
     chữ, và số px dịch hình sang trái nếu hình nằm giữa và cần chỗ cho chữ (chỉ dùng
     cho nền tối đều).
   - `KIEU`: kiểu của video (hai bảng dưới).
   - `VAT` (kiểu `khoanh`) hoặc `MUI_TEN` (kiểu `mui-ten`): toạ độ vật chính trên ảnh
     đã dịch.
3. Chạy thử vào scratchpad, xem ảnh, chỉnh toạ độ đến khi chữ không đè lên vật chính:
   ```
   .venv/bin/python scripts/thumbnail_chu.py <ten> --nguon <nen> --ra <scratchpad>
   ```
   Thử vài kiểu: `--kieu <kieu>` ép một kiểu, `--mau <mau>` đổi màu từ khoá; bản thử
   ghi thành `<ten>-<kieu>[-<mau>].png`. Ghép các bản thử thành một ảnh so sánh, đặt
   cạnh thumbnail của các video kề nó trong danh sách phát, rồi đưa người dùng chọn.
   Chạy không có `--ra` để ghi bản chốt `<ten>-thumbnail-chu.png`.
4. Đưa ảnh cho người dùng. Video chưa đăng: upload cùng video. Video đã đăng: họ tự
   thay trong Studio (Chi tiết → Hình thu nhỏ → Tải tệp lên).

Quy ước:

- Khối chữ chiếm khoảng **1/6 diện tích ảnh**; script tự chọn cỡ chữ và in tỉ lệ ra.
  Dưới ~12% thì cho thêm chỗ (dịch hình, nới vùng chữ).
- Font Be Vietnam Pro Bold, từ khoá màu vàng, câu hỏi màu trắng, giữ chung cho cả
  kênh. Watermark © giữ nguyên; nhãn cảnh "01 · Câu hỏi" bị xoá.
- **Mỗi video một kiểu**, để danh sách video không đơn điệu; hai video cạnh nhau
  trong danh sách phát không trùng kiểu.
- **Hai video cạnh nhau phải khác nhau ở phần chữ**, không chỉ ở hình thêm vào.
  Bốn kiểu `3d`, `khoanh`, `mui-ten`, `dau-hoi` vẽ chữ giống hệt nhau (chữ vàng viền
  dày, bóng nhiều lớp). Khi ảnh nhỏ trong danh sách, phần chữ dễ thấy hơn vòng khoanh,
  mũi tên hay dấu "?", nên bốn video kề nhau gán bốn kiểu này vẫn trông như một.
  Video kề nhau mà phần hình giống nhau (cùng là sơ đồ tia
  sáng) thì chọn từ hai nhóm khác nhau trong bảng dưới, hoặc đổi `--mau`.

Kiểu có thêm hình, phần chữ vẽ như `3d`:

| Kiểu | Cách gây chú ý | Hợp với |
|---|---|---|
| `khoanh` | vòng vàng quanh vật chính, nền xung quanh tối đi | có một vật nhỏ là trọng tâm (đồng xu) |
| `mui-ten` | mũi tên cong từ chữ chỉ vào vật | câu hỏi về một vật trong ảnh (vũng nước) |
| `dau-hoi` | dấu "?" rất lớn, vàng mờ, sau chữ | câu hỏi bí ẩn, nền tối còn trống |
| `3d` | viền dày, bóng cứng nhiều lớp, quầng sáng | mặc định |

Kiểu đổi cách vẽ chữ (không thêm hình):

| Kiểu | Phần chữ | Hợp với |
|---|---|---|
| `hop` | từ khoá chữ tối trên hộp vàng, cả khối nghiêng nhẹ | câu hỏi định nghĩa ("… là gì?") |
| `bang` | từ khoá chữ tối trên dải vàng nghiêng chạy ra mép ảnh | khác bản `3d` rõ nhất; hợp với chữ ở mép ảnh |
| `khoi` | cả khối chữ trên tấm nền tối, vạch màu ở cạnh trái | nền nhiều chi tiết sau chỗ đặt chữ |
| `to` | từ khoá to hơn khoảng 40%, tô màu chuyển vàng sang cam; câu hỏi nhỏ | từ khoá ngắn; cần thêm chỗ, dễ đè nhãn trên hình (xem kỹ bản thử) |
| `vien` | từ khoá rỗng ruột, chỉ có viền | khi nhỏ trông gần như `3d`, ít dùng |
| `bong` | bóng đổ nhẹ, ít nổi nhất | ảnh đã nhiều chi tiết |

Màu từ khoá (`--mau`): `vang` (mặc định), `cam`, `xanh-la`, `xanh`, `hong`. Đổi màu
làm các ảnh khác nhau rõ nhất khi xem nhỏ, nhưng bỏ quy ước "từ khoá vàng cho cả
kênh": chỉ dùng khi người dùng đồng ý. Màu đã chọn ghi chú cạnh dòng của video trong bảng `KIEU`.

Kiểu đã gán cho từng video nằm trong bảng `KIEU` của `thumbnail_chu.py` (màu khác vàng
thì ghi chú cạnh dòng đó).

## Những chỗ người dùng hay vướng trong YouTube Studio

Ghi sẵn trong bảng *Các mục trong YouTube Studio* của trang upload; nhắc lại khi
người dùng hỏi:

- **Nút thêm phụ đề bị mờ:** chưa đặt *Ngôn ngữ của video* (Chi tiết → Hiện thêm →
  Ngôn ngữ và phụ đề → Tiếng Việt). Đăng xong vẫn thêm được ở Studio → Phụ đề.
  Tải tệp lên chọn **"Có thời gian"**.
- **Dành cho trẻ em:** chọn *Không*. Học sinh THCS 12–15 tuổi, video không phải
  nội dung thiếu nhi; chọn *Có* thì mất bình luận, màn hình kết thúc, thẻ.
- **Nội dung đã qua chỉnh sửa (AI):** ở bước Chi tiết, có khi trong *Hiện thêm*,
  có tài khoản không có mục này. Video hoạt hoạ với giọng máy không giả giọng
  người thật thì không bắt buộc khai báo; chọn *Không*.
- **Màn hình kết thúc** che phần cuối video 5–20 giây: chỉ thêm khi có video để
  trỏ tới, đặt ô vào chỗ khung cuối đang trống.
