---
name: video-khtn
description: Dựng video animation giải thích một hiện tượng Khoa học tự nhiên (THCS, GDPT 2018) bằng Manim Community, bám sách giáo viên và dừng lại cho người duyệt ở hai mốc. Dùng khi người dùng muốn làm video bài giảng, video hiện tượng, hoặc video giải thích công thức cho một bài trong chương trình.
---

# Dựng video KHTN

Skill này dựng video animation cho một bài trong chương trình KHTN THCS. Mọi
con số tính bằng code, mọi bố cục theo một hợp đồng cố định, và quy trình dừng
lại hai lần chờ người duyệt.

## Phạm vi — hỏi trước khi làm bất cứ việc gì

Một bài có thể ra hai loại video:

| Phạm vi | Nội dung | Dùng khi nào |
|---|---|---|
| `hien-tuong` | Hiện tượng + giải thích, không có công thức | Liên hệ thực tế **sau** bài học |
| `day-du` | Hiện tượng + giải thích + công thức + ví dụ tính | Video bài giảng chính |

Bản `hien-tuong` là bản `day-du` cắt phần công thức và đổi câu kết — không dựng
lại từ đầu. Nếu người dùng chưa nói rõ, hỏi.

## Cấu trúc thư mục

Mỗi dự án video (một bài, hoặc một video vận dụng sau bài) là một thư mục
`video/baiNN-<ten>/`. `NN` là số bài trong SGK; video vận dụng lấy số của bài nó
đi sau. Một dự án có thể ra nhiều video (`v1`, `v2`).

```
<gốc dự án>/
├── quy-uoc/                dùng chung cho video và simulator
│   ├── chuong.md           bài nào thuộc chương nào, mỗi thư mục có gì
│   ├── chung/              áp dụng cho mọi chương
│   │   ├── mo-hinh.md      cách cho vật chuyển động, chuyển cảnh
│   │   ├── bang-mau.md     nền, chữ, vật trung tính, giao diện simulator
│   │   └── ky-hieu.md      luật ký hiệu, cách viết số, cách đọc
│   └── <chương>/           anh-sang/, ... cùng ba file như chung/:
│                           cách vẽ, màu, ký hiệu và công thức của chương đó
├── fonts/                  font dùng chung
├── scripts/                dùng chung, chạy từ gốc dự án: contact-sheet.sh,
│                           probe-mp4.sh, loi_doc.py, doc_loi_gemini.py,
│                           nhip_giong.py, ghep_tieng.py, them_watermark.py,
│                           chuan_bi_youtube.py, thumbnail_chu.py
└── video/
    └── baiNN-<ten>/
        ├── plan.md         plan bước 2, đã duyệt
        ├── NOTES.md        script sinh khi ghép, không sửa tay
        ├── NOTES-soat.md   phần soát bằng mắt, viết tay, nối vào NOTES.md
        ├── scripts/        MỌI file .py của dự án, không có gì khác
        ├── khung-chinh/    khung tĩnh và contact sheet bước 4
        ├── output/         video đã ghép (bản duy nhất); bản cuối <ten>-1080p.mp4,
        │                   bản đăng YouTube ở output/watermark/
        ├── thu-am/<tên video>-khong-phu-de/  loi-doc, giong-gemini/, nhip-giong.json
        ├── youtube-<ten>.md trang upload (skill youtube-khtn)
        ├── simulator/      simulator HTML của bài (skill simulator-khtn)
        ├── media/, log/    Manim sinh ra; log nhịp giọng
        └── nhap/           ảnh, log thử nghiệm
```

Quy tắc:

- **Script của bài chạy từ thư mục bài** (`video/baiNN-<ten>/`). Manim ghi `media/`
  vào thư mục đang đứng, nên chạy chỗ khác thì file sinh ra lạc chỗ. **Script chung
  trong `scripts/` chạy từ gốc dự án**, bằng `.venv/bin/python`.
- Trong code, đường dẫn tính từ vị trí file, không tính từ thư mục đang đứng.
- Video chỉ để ở `output/`, không chép sang chỗ khác. Thư mục thu âm của một
  video tên đúng bằng tên video bỏ đuôi chất lượng (`thau-kinh-2-tao-anh-khong-phu-de`
  ứng với `output/thau-kinh-2-tao-anh-khong-phu-de-480p60.mp4`); `ghep_tieng.py` và `loi_doc.py` tìm
  video theo tên đó, ưu tiên bản phân giải cao nhất.
- Dự án dùng lại module của dự án khác thì nạp từ
  `video/<du-an-khac>/scripts/`, không chép file sang.

## Quy ước chung và quy ước của chương

Quy ước về cách vẽ, màu và ký hiệu nằm ở `quy-uoc/` (gốc dự án), chia thành
`quy-uoc/chung/` và một thư mục cho mỗi chương (`quy-uoc/anh-sang/`, ...). Bảng
bài nào thuộc chương nào: `quy-uoc/chuong.md`.

- Làm một bài thì đọc `quy-uoc/chung/` và **đúng thư mục chương của bài đó**.
  Không đọc thư mục của chương khác.
- Dưới đây `<chương>` là thư mục chương của bài đang làm.
- Bài đầu tiên của một chương chưa có thư mục: tạo thư mục theo mục *Thêm chương
  mới* của `quy-uoc/chuong.md`, đưa nội dung `mo-hinh.md`, `bang-mau.md`,
  `ky-hieu.md` của chương vào plan bước 2 cho người dùng duyệt. Không sửa
  `quy-uoc/chung/` hay file của chương khác để làm việc này.
- Các file trong `references/` của skill này (bố cục, kể chuyện, quy ước hình,
  checklist, lời đọc) không phụ thuộc chương.

## Quy trình

Bảy bước. Bước 2 và bước 4 **dừng lại chờ người duyệt** — không được tự đi tiếp.
Lồng tiếng (mặc định) có thêm mốc dừng thứ ba: duyệt lời đọc trước khi gọi API đọc
(`references/loi-doc.md`). Bước 7 (1080p) chỉ chạy khi người dùng đồng ý.

### Bước 1 — Rút checklist chương trình

Đọc bài đó trong SGK và sách giáo viên (SGV) mà người dùng có, rút ra checklist
soát được. File SGK, SGV của người dùng đặt trong `nguon/` (đã có trong `.gitignore`). Cách rút: `references/checklist-chuong-trinh.md`.

Chưa dựng hình ở bước này. Chưa xem hình trong sách ở bước này.
Lý do: xem hình trước thì sẽ chép hình, mà chép hình tĩnh thì ra slide chứ
không ra animation.

### Bước 2 — Viết plan, rồi DỪNG

Plan phải có đủ:

- Danh sách cảnh, theo khung chuẩn ở `references/ke-chuyen.md`. Mỗi cảnh ghi
  rõ **đại lượng nào biến thiên, từ giá trị nào đến giá trị nào**. Cảnh nào
  không trả lời được câu này thì nó là một tấm hình, không phải một cảnh —
  gộp vào cảnh khác hoặc bỏ. Cách cho từng loại hiện tượng chuyển động:
  `quy-uoc/chung/mo-hinh.md` và `quy-uoc/<chương>/mo-hinh.md`.
- Thời lượng dự kiến từng cảnh, và tổng.
- Cảnh nào phủ mục nào trong checklist bước 1. Mục nào chưa cảnh nào phủ thì
  nêu ra, đừng giấu.
- Quy ước hình dùng bộ nào (xem phần *Quyết định phải chốt* bên dưới).
- Môi trường / vật liệu / số liệu chính, lấy đúng theo sách.
- **Kết quả rà soát sổ ký hiệu.** Ký hiệu, công thức, đơn vị của bài mới phải lấy
  từ `quy-uoc/chung/ky-hieu.md` và `quy-uoc/<chương>/ky-hieu.md`. Ký hiệu chưa có
  thì thêm vào file của chương. Rà theo bốn loại trùng lặp ở mục *Luật* của
  `quy-uoc/chung/ky-hieu.md`. **Có trùng lặp thì đưa nguyên danh sách vào plan và
  báo người dùng ngay**, không tự chọn cách xử lý. Sổ này lớn dần theo từng bài
  nên phải rà lại mỗi lần lập plan, không rà một lần rồi thôi.

Ghi plan vào `video/baiNN-<ten>/plan.md`, đưa cho người dùng và **đợi họ duyệt**.
Không viết code cảnh nào trước khi có duyệt.

### Bước 3 — Viết module vật lý, kiểm bất biến

Trước khi vẽ bất cứ thứ gì:

1. Viết một module riêng chứa toàn bộ hình học và vật lý của bài: hằng số, hàm
   tính góc, tọa độ các vật. Các cảnh **import** từ đó, không cảnh nào tự tính
   lại. Hai cảnh vẽ cùng một vật thì phải lấy cùng một nguồn tọa độ.
2. Kiểm bằng code các bất biến của bài (hình học, vật lý, bố cục) trên module đó.
   Không đạt thì không render.

Mọi con số tính bằng code. Không ước lượng, không vẽ phỏng, không gõ tay số
vào tài liệu — số trong NOTES.md phải do script sinh ra.

### Bước 4 — Render khung hình tĩnh, rồi DỪNG

Render **ba khung tĩnh mỗi cảnh** ở 1920×1080, ghép tất cả khung của cả video thành
**một** contact sheet, gửi cho người dùng duyệt bố cục.

Ba khung chọn theo: trạng thái đầu, trạng thái giữa (lúc nhiều chữ nhất), trạng
thái cuối. Bố cục phải theo đúng `references/hop-dong-bo-cuc.md`.

Khung tĩnh là đúng hình sẽ đăng: không có dải phụ đề, hình đã dời xuống cho cân
(`references/hop-dong-bo-cuc.md`, mục *Dời hình ở bản đăng*). Video đăng YouTube
không có phụ đề trên hình; phụ đề là file `.srt` (skill `youtube-khtn`).

Duyệt từng cảnh riêng lẻ thì không so sánh được các cảnh với nhau, mà phần lớn
lỗi đồng nhất chỉ lộ ra khi xem cạnh nhau.

Đây là mốc đắt nhất của cả quy trình. Toàn bộ lỗi bố cục — nhãn đè tia, chữ
tràn khung, chú thích lọt ra ngoài mép, nhãn chồng nhau — lộ ra ở đây, mỗi vòng
sửa tốn vài giây thay vì render lại cả cảnh.

**Đợi duyệt.** Sau mốc này không sửa bố cục nữa.

### Bước 5 — Dựng animation

Giờ mới viết các cảnh. Bố cục đã chốt, bước này chỉ còn nhịp và chuyển động.

Nháp để duyệt nhịp phải **60 hình/giây**. 15 fps đủ để soi bố cục, không đủ để
thấy chuyển động giật hay chuyển cảnh gượng.

### Bước 6 — Soát, ghép, xuất

1. Soát lại theo checklist bước 1, ghi mục nào chưa đạt.
2. Soát chéo cảnh — những thứ nhìn một cảnh không thấy được: cùng một vật ở
   hai cảnh có khớp không, ký hiệu có đặt cùng phía không, chuỗi câu nhịp đọc liền
   có thành một bài không, tổng thời lượng so với plan, cảnh trả lời có trả lời
   đúng câu hỏi cảnh mở đầu không.
3. Ghép các cảnh bản không phụ đề thành `output/<ten>-khong-phu-de-<chất lượng>.mp4`
   và sinh NOTES.md theo thời lượng của bản này. Không ghép bản có phụ đề.
   NOTES.md gồm: bảng thời lượng thực tế so với plan, danh sách chỗ hình lệch khỏi
   tính toán kèm lý do, danh sách mục checklist chưa đạt. Số liệu trong file này do
   script sinh, không gõ tay; phần soát bằng mắt viết ở `NOTES-soat.md`.
4. Lồng tiếng: `references/loi-doc.md` — lời đọc (dừng duyệt), đọc
   Gemini hoặc thu giọng người, nhịp theo giọng, ghép tiếng và nhạc, bản 480p cho
   người dùng nghe.

### Bước 7 — Chốt video

Chỉ khi đủ ba điều kiện: mọi khung đã được người dùng kiểm, video đã có giọng đọc, và
người dùng đồng ý render 1080p. Thiếu điều kiện nào thì nói rõ và **hỏi trước**, không
tự render 1080p.

1. Render 1080p60 các cảnh theo cùng nhịp giọng, ghi log nhịp, ghép bản 1080p60.
2. `nhip_giong.py dat-moc` với log và file cảnh 1080p (mốc lời đọc khớp bản cuối).
3. Ghép tiếng và nhạc như lúc nghe thử nhưng bỏ `--cao`, cùng giọng, cùng thứ tự bài
   nhạc.
4. Đổi bản vừa ghép thành **`output/<ten>-1080p.mp4`**. `<ten>` là tên ngắn của video
   (`kinh-lup`, `khuc-xa-1-dinh-luat`), dùng cho mọi file sau: `.vi.srt`, thumbnail,
   `youtube-<ten>.md`.
5. Gắn watermark: `.venv/bin/python scripts/them_watermark.py
   video/<bài>/output/<ten>-1080p.mp4` → `output/watermark/<ten>-1080p.mp4`. Bản có
   watermark là bản đăng YouTube.
6. Xoá các output cũ của chính video đó (bản 480p, các bản ghép thử, file danh sách
   concat). **Giữ** `output/<tên thư mục thu âm>-1080p60.mp4` (bản không phụ đề,
   chưa có tiếng): `ghep_tieng.py` tìm đúng tên này khi cần ghép lại. Liệt kê trước khi
   xoá. Không động tới output của video khác cùng thư mục.
7. Ghi vào `NOTES-soat.md` tuỳ chọn ghép cuối (giọng, `--nhanh`, thứ tự bài nhạc).

Đăng YouTube: skill `youtube-khtn`.

Bài có simulator đi kèm thì làm sau bước 4 (bố cục đã duyệt), theo skill `simulator-khtn`. Cảnh
cuối của video là câu hỏi mà simulator trả lời được.

## Sửa video khi người dùng gửi ảnh khung

Người dùng gửi ảnh khung hình kèm yêu cầu sửa. Tìm cảnh theo nhãn cảnh trên ảnh (hoặc
theo lời đọc ở mốc giây đó), sửa, gửi ảnh trước/sau cho người dùng xem, rồi render lại
riêng cảnh đó và ghép lại. Video đã lồng tiếng thì làm lại nhịp và ghép
(`references/loi-doc.md`, mục 4–5); 1080p theo bước 7.

## Quyết định phải chốt ở bước 2

Chốt trước khi dựng cảnh 1, không chốt sau khi dựng xong bảy cảnh:

1. **Quy ước hình bộ nào.** Mặc định của bộ này là nền tối tia vàng
   (`references/quy-uoc-hinh.md`, màu ở `bang-mau.md` của `quy-uoc/chung/` và `quy-uoc/<chương>/`). Nhưng nền tối hợp với thứ không sờ được —
   tia sáng, sóng, trường. Nếu bài xoay quanh **thí nghiệm học sinh tự làm
   được trên lớp**, nền tối làm hiện tượng trông xa lạ; cân nhắc nền sáng bám
   hình SGK. Đây là quyết định của người dùng, nêu ra ở plan.
2. **Một bài ra mấy video.** Bài có hai đơn vị kiến thức thì tách hay gộp.
3. **Giọng đọc.** Mặc định của bộ: giọng máy Gemini (cần `GEMINI_API_KEY` của người
   dùng); hoặc thu giọng người. Video không có phụ đề trên hình; phụ đề là file `.srt`
   trên YouTube. Nhịp hình suy từ độ dài tiếng, không chọn bằng tay — xem phần cuối
   file.

## Tài liệu tham chiếu

| File | Nội dung | Đọc khi nào |
|---|---|---|
| `references/hop-dong-bo-cuc.md` | Vùng dành riêng, quy tắc nhãn, thứ tự lớp | Trước bước 3, và mỗi lần đặt một nhãn |
| `quy-uoc/chung/mo-hinh.md` (gốc dự án) | Đại lượng biến thiên, đưa vật vào/ra, phép so sánh, chuyển cảnh | Trước bước 2 — nó quyết định cảnh có gì |
| `quy-uoc/<chương>/mo-hinh.md` | Cách vẽ hiện tượng của chương (ánh sáng: tia, sóng, môi trường, tán sắc) | Trước bước 2 |
| `references/quy-uoc-hinh.md` | Font, cỡ chữ, nhịp | Trước bước 3 |
| `quy-uoc/chung/bang-mau.md`, `quy-uoc/<chương>/bang-mau.md` | Màu nền, chữ (chung) và màu của từng đại lượng (chương), dùng cả cho simulator | Trước bước 3, khi thêm màu |
| `references/ke-chuyen.md` | Khung chuẩn một video, xử lý quan niệm sai | Trước bước 2 |
| `references/checklist-chuong-trinh.md` | Cách rút checklist từ sách giáo viên | Bước 1 |
| `quy-uoc/chung/ky-hieu.md`, `quy-uoc/<chương>/ky-hieu.md` | Luật ký hiệu, cách viết số (chung); ký hiệu, công thức, đơn vị, cách đọc (chương); dùng cả cho simulator | **Bước 2, mỗi bài** |
| `references/loi-doc.md` | Chế độ không phụ đề, lời đọc, đọc Gemini, thu giọng người, nhịp theo giọng, ghép tiếng và nhạc | Mục 1 trước bước 3; phần còn lại sau bước 6 |

## Lồng tiếng

Xem `references/loi-doc.md`. Ba điểm không được quên:

- Lời đọc viết lại từ đầu, không chép câu nhịp.
- `loi-doc.md` phải được người dùng duyệt **trước khi** gọi API đọc.
- Nhịp hình suy từ độ dài tiếng (`nhip_giong.py`), không chọn bằng tay. Sửa hình xong
  phải làm lại nhịp, mốc lời đọc và bản ghép.
