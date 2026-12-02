# Skill dựng video và simulator KHTN cho Claude Code

Bộ skill cho [Claude Code](https://claude.com/claude-code) để giáo viên tự dựng:

- **video animation** giải thích một bài Khoa học tự nhiên THCS (chương trình GDPT 2018),
  dựng bằng [Manim Community](https://www.manim.community/), có lời đọc;
- **video ngắn dạng dọc** (YouTube Shorts, TikTok, Reels) cho một ý của bài;
- **simulator HTML** (thí nghiệm ảo): học sinh kéo thanh trượt, đoán trước rồi kiểm chứng;
- **bộ upload YouTube**: tiêu đề, mô tả, phụ đề `.srt`, thumbnail.

Quy trình được viết cho KHTN 9 phân môn Vật lí và đã dùng để làm các video chương Ánh
sáng, Điện, Điện từ. Bộ skill áp dụng được cho bài khác theo cùng cách.

Tác giả: ThS. Bùi Thị Phương Thảo.

## Cách làm việc

Bạn nói với Claude Code bài nào cần làm. Skill dẫn Claude đi qua từng bước và **dừng lại
chờ bạn duyệt** ở các mốc quan trọng: kịch bản, khung hình tĩnh, lời đọc. Mọi con số trên
hình do code tính, không gõ tay. Cách làm và lý do của từng bước được giải thích trong hai
trang hướng dẫn, xem trực tuyến được:

- [Quy trình làm video](https://rabbitputa.github.io/physics-virtual-lab/huong-dan/quy-trinh-lam-video.html)
- [Quy trình làm simulator](https://rabbitputa.github.io/physics-virtual-lab/huong-dan/quy-trinh-lam-simulator.html)
- [Simulator mẫu: Phản xạ toàn phần (Bài 6)](https://rabbitputa.github.io/physics-virtual-lab/vi-du/phan-xa-toan-phan-bai06.html),
  một simulator hoàn chỉnh làm theo quy trình này

Các trang này cũng nằm trong repo (`huong-dan/`, `vi-du/`). Sau khi clone, mở file bằng
trình duyệt là xem được, không cần mạng.

## Repo có gì

```
.claude/skills/
  video-khtn/          Video bài giảng: checklist từ sách, plan, khung tĩnh,
                       animation, lời đọc, chốt video
  short-video-khtn/    Video dọc dưới 60 giây
  simulator-khtn/      Simulator HTML, dựng trên khung chung references/mau/khung.html
  youtube-khtn/        Bộ upload YouTube
quy-uoc/               Quy ước hình vẽ dùng chung: màu, ký hiệu, cách cho vật chuyển động
  chung/               Áp dụng cho mọi chương
  anh-sang/            Quy ước riêng của chương Ánh sáng, làm mẫu cho chương khác
scripts/               Lời đọc, giọng Gemini, ghép tiếng và nhạc, watermark,
                       thumbnail, chuẩn bị YouTube
fonts/                 Font tiếng Việt dùng trong video (SIL OFL 1.1)
huong-dan/             Hai trang giải thích quy trình
vi-du/                 Một simulator đã hoàn chỉnh
```

Ảnh trong `huong-dan/` là ảnh chụp video và simulator của tác giả, nên mang watermark
của tác giả.

**Repo không có:** sách giáo khoa và sách giáo viên, code các cảnh của những video đã
làm, file video, giọng đọc và nhạc. Code cảnh của mỗi bài do Claude Code viết khi bạn làm
bài đó, theo quy trình trong skill. Video bạn dựng ra sẽ khác video gốc, tùy bài và tùy
những gì bạn duyệt ở từng mốc.

## Cài đặt

Đã dùng trên macOS. Linux cũng chạy được nếu cài đủ các gói tương ứng. Các lệnh dưới đây
gõ trong Terminal.

1. Cài [Homebrew](https://brew.sh) nếu máy chưa có, rồi cài Python 3.10, các gói hệ thống
   cho Manim và ffmpeg:

   ```bash
   brew install python@3.10 cairo pango pkg-config ffmpeg
   ```

2. Cài [Claude Code](https://claude.com/claude-code) và đăng nhập theo hướng dẫn ở trang đó.
3. Clone repo về máy và đi vào thư mục repo:

   ```bash
   git clone https://github.com/Rabbitputa/physics-virtual-lab.git
   cd physics-virtual-lab
   ```

4. Tạo môi trường Python ở gốc repo:

   ```bash
   python3.10 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

5. Nếu dùng giọng đọc Gemini: lấy API key riêng của bạn ở Google AI Studio, rồi thêm vào
   `~/.zshrc` (mở Terminal mới sau khi thêm):

   ```bash
   export GEMINI_API_KEY="key-của-bạn"
   ```

   Không ghi key vào file nào trong repo.

6. Không bắt buộc, để kiểm simulator tự động:

   ```bash
   .venv/bin/pip install playwright
   .venv/bin/playwright install chromium
   ```

## Mở Claude Code

Luôn mở Claude Code ở **gốc repo** (thư mục `physics-virtual-lab`). Claude Code chỉ nhận
bốn skill trong `.claude/skills/` khi mở đúng thư mục này.

```bash
cd physics-virtual-lab
claude
```

Kiểm tra skill đã được nhận: gõ `/` trong Claude Code, danh sách lệnh phải có
`video-khtn`, `short-video-khtn`, `simulator-khtn`, `youtube-khtn`.

## Bắt đầu một bài

1. Chuẩn bị sách giáo khoa và sách giáo viên của bài, bản bạn có quyền dùng, đặt vào thư
   mục `nguon/` ở gốc repo (tự tạo). Không commit sách vào repo (`.gitignore` đã chặn file
   `.pdf` và thư mục `nguon/`).
2. Trong Claude Code, nói việc cần làm, ví dụ:
   - "Làm video bài 5 Khúc xạ ánh sáng, bản đầy đủ có công thức."
   - "Làm simulator cho video bài 5 vừa duyệt."
   - "Chuẩn bị bộ upload YouTube cho video bài 5."

   Hoặc gọi thẳng skill: `/video-khtn làm video bài 5 Khúc xạ ánh sáng`.
3. Claude Code tự chọn skill phù hợp. Đọc kỹ và trả lời ở các mốc dừng: đây là chỗ bạn
   quyết định nội dung đúng hay sai.

Mỗi bài nằm trong một thư mục `video/baiNN-<tên>/`. Skill `video-khtn` mô tả các file
trong đó.

### Giọng đọc

- **Tự thu:** xem `scripts/HUONG-DAN-thu-am.md`.
- **Giọng Gemini:** cần `GEMINI_API_KEY` (bước 5 của phần Cài đặt). Gọi API có tính
  phí theo bảng giá của Google; skill hỏi trước khi gọi.

### Nhạc nền

Repo không chứa nhạc. Dùng nhạc bạn có quyền dùng, ví dụ YouTube Audio Library hoặc nhạc
CC BY (phải ghi nguồn trong mô tả video).

## Trước khi đăng sản phẩm

Khung simulator và script watermark in tên lên sản phẩm ("© Tên của bạn", "Tên trang của
bạn"). Thay bằng tên của bạn:

- `BAN_QUYEN`, `BAN_QUYEN_NGAN`, `TAC_GIA`, `TEN_TRANG` trong
  `.claude/skills/simulator-khtn/references/mau/khung.html`
- `CHU` trong `scripts/them_watermark.py`

## Giấy phép

Phát hành theo
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.vi)
(CC BY-NC-SA 4.0). Chi tiết ở file [LICENSE](LICENSE).

**Được làm, không cần xin phép:**

- Dùng skill để dựng video, simulator, tài liệu dạy học miễn phí: trong lớp học, trường
  học, kênh không bật kiếm tiền.
- Sửa skill, dịch, mở rộng sang môn hoặc chương khác, với điều kiện ghi tên tác giả, dẫn
  link về repo, không dùng vào mục đích thương mại, và phát hành bản sửa theo cùng giấy
  phép CC BY-NC-SA 4.0.

**Phải xin phép bằng văn bản trước:**

- Bán, hoặc đưa vào sản phẩm có thu tiền, bất kỳ phần nào của repo: khóa học, tài liệu,
  phần mềm, gói dịch vụ.
- Dùng repo để dựng video, simulator hay tài liệu rồi bán, hoặc đăng lên kênh hay nền tảng
  có kiếm tiền.

Xin phép: mở issue trong repo này.

**Tên tác giả trên sản phẩm của bạn:** sản phẩm của bạn mang tên bạn. Chỉ ghi nguồn ở phần
mô tả hoặc ghi công, theo mẫu "Dựa trên bộ skill của ThS. Bùi Thị Phương Thảo", kèm link
về repo. Không ngụ ý rằng tác giả đã làm, đã duyệt hay bảo trợ sản phẩm của bạn.

**Ngoại lệ:** font trong `fonts/` theo SIL Open Font License 1.1 (xem `fonts/OFL-*.txt`).
Tên sách, tên bài, số bảng, số hình được nhắc tới chỉ để chỉ chỗ tham khảo. Đây là dự án
cá nhân, bám chương trình KHTN 9 bộ "Kết nối tri thức với cuộc sống", không liên kết với
và không được Nhà xuất bản Giáo dục Việt Nam hay Bộ Giáo dục và Đào tạo xác nhận.
