# Lời đọc và lồng tiếng

Mặc định của bộ: video đăng YouTube có **giọng máy Gemini + nhạc nền, không phụ đề trên
hình**; phụ đề đi riêng thành file `.srt` (skill `youtube-khtn`), YouTube hiện nó khi
người xem bật phụ đề. Khung tĩnh bước 4, nháp bước 5, bản ghép bước 6 và bản 1080p đều là
bản không phụ đề. Thay giọng máy bằng giọng người thu: mục *Thu giọng người*.

Lồng tiếng thêm một mốc dừng: **duyệt lời đọc trước khi gọi API đọc**.

Các mức chỉnh giọng khi ghép (`--vua --chinh-am --nhanh 1.2`) là mặc định của
`ghep_tieng.py` với giọng máy, không phải gõ lại.

Mọi lệnh dưới đây chạy từ gốc dự án.

## 1. Chế độ không phụ đề (mặc định)

- Code cảnh không vẽ chữ phụ đề lên hình. Mỗi chỗ ứng với một dòng phụ đề chỉ đánh dấu
  một **nhịp**, mã `c<cảnh>-<thứ tự>` (`c1-1`, `c1-2`, …). Hình, nhãn và cột số
  đo dời xuống cho cân giữa khung (`references/hop-dong-bo-cuc.md`).
- Câu gắn với mỗi nhịp (**câu nhịp**) vẫn viết đủ theo `references/ke-chuyen.md` mục
  *Câu nhịp*: nó là mốc nhịp khi đọc code, là chỗ tìm cảnh khi sửa, và là bản nháp cho
  chữ `.srt` (trường `hien`).
- Khi có `nhip-giong.json` (mục 4), nhịp nào chưa đủ số giây trong file thì chờ cho hết
  lời. Giữa hai nhịp trong cảnh chỉ lặng ngắn (0,25 s); lặng dài chỉ ở cuối cảnh.
- Mỗi lần render, cảnh ghi lúc bắt đầu mỗi nhịp vào log, để đặt lại mốc lời đọc.
- Giao diện code cảnh phải theo (`scripts/nhip_giong.py` dùng):
  - biến môi trường `NHIP_GIONG`: đường dẫn tới `nhip-giong.json`; cảnh đọc file này;
  - biến môi trường `GHI_NHIP`: đường dẫn file log cảnh ghi ra; mỗi nhịp một dòng
    `<Canh> <ma nhip> <giay>`, giây tính từ đầu cảnh tới lúc nhịp bắt đầu.

Ghép các cảnh ra `output/<ten>-khong-phu-de-480p60.mp4` và NOTES.md. Đuôi `-khong-phu-de`
trong tên file và thư mục thu âm giữ nguyên: `loi_doc.py`, `ghep_tieng.py` tìm video theo
tên đó.

## 2. Viết lời đọc, rồi DỪNG

Thư mục thu âm: `thu-am/<ten>-khong-phu-de/`, tên đúng bằng tên video bỏ đuôi chất lượng
(`ghep_tieng.py`, `loi_doc.py` tìm video theo tên đó). Lời đọc ở `loi-doc.json`:

```json
{"keo_dai": 0, "doan": [
  {"ma": "01", "bat_dau": 0.0, "canh": "1", "nhip": "c1-1",
   "man_hinh": "Bộ máy đồng hồ; kính lúp hiện ra bên trái",
   "chu": "Các em nhìn nhé. Đây là bộ máy bên trong một chiếc đồng hồ."}
]}
```

| Trường | Nghĩa |
|---|---|
| `ma` | mã đoạn, cũng là tên file giọng (`01.wav`) |
| `bat_dau` | giây, lúc tiếng của đoạn bắt đầu; mục 4 đặt lại từ log |
| `canh` | đọc chung một request với các đoạn cùng cảnh |
| `nhip` | nhịp hình của đoạn; nhiều đoạn có thể chung một nhịp |
| `man_hinh` | trên hình đang có gì, để người đọc nhìn theo |
| `chu` | lời máy đọc; `…` là chỗ ngừng ngắn |
| `hien` | (skill `youtube-khtn`) chữ hiện trên phụ đề `.srt` khi khác `chu` |

Cách viết lời đọc:

- Lời đọc không phải câu nhịp hay phụ đề `.srt`. Hai thứ đó cho mắt: rút gọn, ký hiệu
  (`sin i / sin r = n`, `1,33`). Lời đọc cho tai: câu đầy đủ, ngắn, số và ký hiệu viết bằng
  chữ ("sin i chia sin r bằng n", "một phẩy ba ba"). Viết lại từ đầu, không chép câu nhịp.
- Giọng giảng cho học sinh lớp 9: có câu hỏi, có ngạc nhiên, không đọc như định nghĩa.
- Cách đọc số, đơn vị, ký hiệu lấy từ `quy-uoc/chung/ky-hieu.md` (số, đơn vị) và
  `quy-uoc/<chương>/ky-hieu.md` (ký hiệu). Ký hiệu chưa có thì
  thêm vào sổ trước.
- Phủ cả những đoạn hình chạy không có câu nhịp, để tiếng không đứt quãng.

Sinh `loi-doc.md` (bảng để đọc, có cột Tối đa / Ước tính) và báo đoạn dài quá:

```
.venv/bin/python scripts/loi_doc.py video/<bài>/thu-am/<ten>-khong-phu-de
```

Đưa `loi-doc.md` cho người dùng và **đợi duyệt** trước khi gọi API.

## 3. Đọc bằng Gemini

Gọi API tốn tiền: hỏi trước, báo ước tính theo bảng giá hiện hành của Gemini.
Cần biến môi trường `GEMINI_API_KEY` (khoá API của chính người dùng).

```
.venv/bin/python scripts/doc_loi_gemini.py video/<bài>/thu-am/<ten>-khong-phu-de \
    --giong <giong> [--model <model>]
```

- Đọc theo cảnh: một request cho mỗi cảnh, rồi tự cắt ở khoảng lặng thành từng đoạn,
  ra `giong-gemini/<giong>/<ma>.wav`. Đoạn đã có file thì bỏ qua, nên chạy lại sau khi hết
  quota sẽ đọc tiếp phần thiếu.
- Phong cách đọc là mặc định của script; đổi bằng `--phong-cach`. Tên giọng chỉ khoá
  chất giọng, không khoá vùng miền: phong cách phải nêu rõ giọng vùng nào.
- Giọng chưa dùng ở bài nào gần đây: đọc cảnh 1, cho người dùng nghe, rồi mới đọc cả bài.
- Không trộn hai model trong một video: chất giọng lệch giữa các đoạn.
- Đọc lại vài đoạn để so: `--doan 01 02 --ten <thư mục mới>`.

**Kiểm cắt đoạn.** Tốc độ mỗi đoạn sau cắt lặng bình thường 3–4 tiếng/giây (câu ngắn tới
~5). Đoạn lệch xa là cắt sai, hay gặp ở chỗ ngừng sau dấu phẩy, dấu hai chấm, hoặc đoạn
ngắn. Sửa: chạy `silencedetect=noise=-40dB:d=0.15` trên file cả cảnh
(`giong-gemini/<giong>/canh/`), cắt tay bằng ffmpeg ở giữa khoảng lặng gần mốc dự kiến.

Sau khi đọc, nhờ người dùng nghe; đoạn sai giọng, sai dấu, đọc số sai thì đọc lại riêng
đoạn đó. Đừng tự sửa lời cho máy dễ đọc mà không nói.

## 4. Nhịp hình theo giọng

```
.venv/bin/python scripts/nhip_giong.py tinh video/<bài>/thu-am/<ten>-khong-phu-de \
    --tieng video/<bài>/thu-am/<ten>-khong-phu-de/giong-gemini/<giong>
```

Ra `nhip-giong.json`: mỗi nhịp dài bằng giọng của nó sau khi cắt lặng và đọc nhanh như lúc
ghép, cộng 0,25 s. Ghép với `--nhanh` khác 1.2 thì truyền cùng `--nhanh` ở đây.

Render lại các cảnh theo nhịp đó, mỗi cảnh ghi log nhịp vào
`log/khong-phu-de/<Canh>.txt`, rồi ghép. Xoá file log cũ của cảnh trước khi render lại
(log ghi nối). Rồi đặt mốc `bat_dau` của lời đọc theo log (script tự chạy lại
`loi_doc.py`):

```
.venv/bin/python scripts/nhip_giong.py dat-moc video/<bài>/thu-am/<ten>-khong-phu-de \
    --log video/<bài>/log/khong-phu-de \
    --canh <mp4 cảnh 1> <mp4 cảnh 2> ...
```

`--canh` là file mp4 từng cảnh vừa render, đúng thứ tự trong video.

## 5. Ghép tiếng và nhạc

```
.venv/bin/python scripts/ghep_tieng.py video/<bài>/thu-am/<ten>-khong-phu-de \
    --tieng video/<bài>/thu-am/<ten>-khong-phu-de/giong-gemini/<giong> --cao 480 \
    --nhac <nhạc 1>.m4a <nhạc 2>.m4a <nhạc 3>.m4a
```

Thêm `--kiem` để chỉ báo đoạn dài quá, không xuất. Ra
`output/<ten>-khong-phu-de-co-tieng-<giong>-nhanh20-nhac-480p.mp4`. Gửi người dùng nghe.
**Ghi lại tuỳ chọn ghép và thứ tự bài nhạc** vào `NOTES-soat.md`: skill `youtube-khtn`
cần đúng các tuỳ chọn này để làm phụ đề và credit nhạc. Nhạc nền do người dùng tự chọn,
có giấy phép phù hợp; nhạc CC BY thì phải ghi tên tác giả trong mô tả.

Sửa hình sau khi đã ghép thì làm lại từ bước 4 cho các cảnh đã sửa: nhịp, log, mốc lời đọc
phải khớp bản render mới nhất.

Hết lỗi thì chốt video: bước 7 của `SKILL.md`.

## Thu giọng người

Bộ có sẵn đường cho người thu giọng thật (mỗi câu một file trong `tieng/`), hướng dẫn cho
người thu ở `scripts/HUONG-DAN-thu-am.md`. Ghép bằng `ghep_tieng.py` không có
`--tieng`; khi đó các mặc định của giọng máy tắt.
