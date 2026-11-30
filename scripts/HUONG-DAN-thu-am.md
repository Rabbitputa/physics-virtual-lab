# Thu âm cho các video KHTN 9

Video không có phụ đề trên hình. Lời đọc nằm trong `loi-doc.json` và `loi-doc.md`.

Mỗi video có một thư mục thu âm nằm trong bài của nó: `video/<bài>/thu-am/<tên video>/`
(tên video có đuôi `-khong-phu-de`). Video để xem khi đọc nằm ở `video/<bài>/output/`,
cùng tên, thêm đuôi chất lượng (`-480p60`, `-1080p60`).

Trong mỗi thư mục thu âm:

- `loi-doc.json` — lời đọc, mốc bắt đầu của từng đoạn. `ghep_tieng.py` đọc file này.
- `loi-doc.md` — bảng sinh từ `loi-doc.json` để đọc khi thu: **Mã**, **Vào lúc**,
  **Tối đa (s)**, **Ước tính (s)**, **Trên hình** (lúc đó video đang chiếu gì), **Lời đọc**.
  Không sửa tay.
- `tieng/` — chỗ bỏ file thu âm.

Video gốc chỉ có ở `output/`. Khi có cả bản 1080p và 480p, script dùng bản 1080p.

Sửa lời đọc: sửa trường `chu` trong `loi-doc.json`, rồi chạy
`python3 scripts/loi_doc.py video/<bài>/thu-am/<tên video>` để sinh lại `loi-doc.md` và báo
đoạn nào dài quá.

## Cách thu

### Cách 1 — mỗi đoạn một file (nên dùng)

1. Mở `loi-doc.md`. Mỗi dòng thu thành một file, đặt tên đúng cột **Mã**: `tieng/<mã>.m4a`.
   Định dạng nào cũng được: `.m4a`, `.wav`, `.mp3`, `.aac`, `.caf`, `.aif`, `.flac`.
2. Bỏ các file vào `tieng/` của video đó.
3. Đọc trong thời gian cột **Tối đa (s)** (trừ khoảng 0,2 s). Khoảng lặng đầu và cuối file
   được cắt tự động, nên không cần bấm dừng thật sát.
4. Đoạn nào không thu thì chỗ đó im, video vẫn ghép được.

Ưu điểm: đọc sai đoạn nào thì thu lại đoạn đó; tiếng tự đặt đúng mốc **Vào lúc**.

### Cách 2 — một file cả bài

Mở video, vừa xem vừa đọc theo `loi-doc.md`, thu một mạch thành `tieng/toan-bai.m4a`.
Tiếng được ghép nguyên như thu, nên tự canh nhịp khi đọc.

### Công cụ thu trên Mac

- QuickTime Player → File → New Audio Recording → chọn micro → ghi → File → Save (ra `.m4a`).
- Hoặc ứng dụng Voice Memos, kéo file ra Finder rồi đổi tên.

Nên thu cùng một micro, cùng một phòng, cùng khoảng cách miệng–micro cho cả bài, để
âm lượng và tiếng vang giữa các đoạn không lệch nhau. Âm lượng chung được chuẩn hoá khi ghép.

## Sau khi thu xong

Chạy từ gốc repo. Kiểm tra trước (không xuất gì, chỉ báo đoạn thiếu và đoạn dài quá):

```bash
python3 scripts/ghep_tieng.py video/<bài>/thu-am/<tên video> --kiem
```

Ghép ra video:

```bash
python3 scripts/ghep_tieng.py video/<bài>/thu-am/<tên video>
```

Kết quả: `video/<bài>/output/<tên video>-co-tieng.mp4`. Video giữ nguyên hình (không render
lại), chỉ thêm tiếng AAC 192 kbps, chuẩn hoá về −16 LUFS.

Hoặc nhắn Claude: "ghép tiếng cho video/<bài>/thu-am/<tên video>".

### Khi có đoạn dài hơn khoảng cho phép

Lệnh kiểm tra đánh dấu `!!` ở đoạn đó. Đoạn dài quá sẽ đè lên đoạn sau. Hai cách xử lý:

1. Thu lại đoạn đó nhanh hơn hoặc gọn hơn.
2. Nhờ Claude dựng lại các cảnh liên quan theo độ dài tiếng (render lại, lâu hơn nhưng
   nhịp hình khớp tiếng), rồi đặt lại mốc trong `loi-doc.json`.
