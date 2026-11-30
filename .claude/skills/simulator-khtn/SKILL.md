---
name: simulator-khtn
description: Dựng simulator HTML cho một bài Khoa học tự nhiên THCS (GDPT 2018) đã có video — học sinh kéo thanh trượt, thấy công thức thay số ngay, đoán trước rồi kiểm chứng. Bám video của bài (cùng hình, màu, ký hiệu, ví dụ), dựng trên khung HTML chung của bộ, số liệu đối chiếu với module vật lý của video, dừng lại cho người duyệt ở hai mốc. Dùng khi người dùng muốn làm simulator, mô phỏng, trang thí nghiệm ảo hoặc bài thực hành tương tác cho một bài trong chương trình.
---

# Dựng simulator KHTN

Mô hình giảng dạy của bộ này: **video lý thuyết → simulator kiểm chứng**. Video
(skill `video-khtn`) dựng hiện tượng và rút ra công thức; simulator để học sinh
tự chỉnh thông số và thấy công thức đúng ở mọi giá trị, kể cả giá trị video
không chiếu.

Simulator không dựng từ đầu. Nó lấy từ video hình sân khấu, ví dụ số và module
vật lý; lấy từ bộ quy ước chung màu và ký hiệu; lấy từ khung HTML chung bố cục,
cỡ chữ và mọi thành phần điều khiển. Phần một bài tự viết chỉ còn: hình sân
khấu, khối vật lý, công thức sống, bảng, đồ thị và cách học sinh dự đoán.

- **Điều kiện bắt đầu:** video của bài đã qua bước 4 của `video-khtn` (bố cục
  đã duyệt) và đã có module vật lý trong `video/baiNN-<ten>/scripts/`. Chưa có
  thì nói với người dùng và làm video trước.
- Simulator nằm trong thư mục của bài: `video/baiNN-<ten>/simulator/`.
- **Màn ngang là chính**: giáo viên chiếu trên lớp hoặc mở trên laptop. Cỡ màn
  phải chạy tốt: 1280×720, 1366×768, 1920×1080. Điện thoại dọc (từ khung v7)
  do khung lo: một cột, hình dính ở đầu màn khi cuộn xuống điều khiển; bài
  không viết CSS riêng cho điện thoại.

## Ba nguồn dùng chung

| Nguồn | Chứa gì | Ai sửa |
|---|---|---|
| `quy-uoc/chung/ky-hieu.md`, `quy-uoc/<chương>/ky-hieu.md` (gốc dự án) | Chung: cách viết số, mục *Viết trong HTML*. Chương: ký hiệu, tên gọi, đơn vị | Thêm dòng vào file chương khi bài có ký hiệu mới |
| `quy-uoc/chung/bang-mau.md`, `quy-uoc/<chương>/bang-mau.md` (gốc dự án) | Chung: nền, chữ, màu giao diện simulator. Chương: màu của từng đại lượng | Thêm dòng vào file chương khi bài có màu mới |
| `references/mau/khung.html` (skill này) | Bố cục, CSS, các thành phần điều khiển, JS dùng chung (`K.*`) | Chỉ sửa ở đây, rồi chép lại vào mọi bài |

Không đặt ký hiệu, màu hay kiểu nút riêng cho một bài. Thiếu thì thêm vào nguồn
chung trước.

`<chương>` là thư mục chương của bài (ví dụ `anh-sang`; bảng ở
`quy-uoc/chuong.md`). Làm một bài chỉ đọc `quy-uoc/chung/` và thư mục chương của
bài đó, không đọc chương khác.

## Quy trình

Sáu bước. Bước 1 và bước 5 **dừng lại chờ người duyệt**. Bước 6 đưa simulator lên web của bạn.

### Bước 1 — Viết đặc tả, rồi DỪNG

Viết `simulator/dac-ta.md` theo `references/dac-ta-simulator.md`. Đặc tả phải có
đủ:

- Câu hỏi cuối video mà simulator trả lời, và quan niệm sai simulator phá bỏ.
  Không nêu được quan niệm sai nào thì hỏi người dùng simulator này để làm gì.
- Bảng thông số điều chỉnh: khoảng, bước, đơn vị, nguồn số liệu trong SGK.
- Công thức sống: dòng nào thay số, dòng nào so sánh.
- Bảng số liệu và đồ thị: trục nào theo trục nào, và vì sao chọn cách vẽ đó.
- Chế độ dự đoán: học sinh đoán cái gì, bằng thao tác gì.
- Bảng preset khớp ví dụ trong video. Cột kết quả **để trống**, bước 2 điền.
- Danh sách giá trị biên và chữ hiển thị ở mỗi giá trị.
- Phiếu hoạt động hai, ba câu cho giáo viên dùng trên lớp.
- Ký hiệu và màu mới (nếu có), đã thêm vào `quy-uoc/`.

Đưa đặc tả cho người dùng và **đợi duyệt**. Không viết HTML trước khi có duyệt.

### Bước 2 — Sinh bảng đối chiếu từ module vật lý

Dùng chính module vật lý Python của video để tính kết quả cho mọi preset, mọi
giá trị biên và một lưới giá trị đều trên toàn khoảng thông số, ghi ra
`simulator/doi-chieu.json`.

Điền cột kết quả của bảng preset trong `dac-ta.md` từ file này, không tính tay.
Mục đích: số trên simulator và số trong video cùng một nguồn, nên không lệch nhau.

### Bước 3 — Viết HTML trên khung

Chép `references/mau/khung.html` thành `simulator/<ten>-baiNN.html`, rồi điền
các chỗ đánh dấu `BÀI:`. Quy tắc chi tiết ở `references/giao-dien.md`. Bốn điều
bắt buộc:

1. **Không sửa hai đoạn `KHUNG vN bắt đầu … kết thúc`** (một trong `<style>`,
   một trong `<script id="khung-js">`). Thấy khung thiếu gì thì sửa
   `khung.html`, tăng số phiên bản, chép lại vào mọi simulator.
2. **Vật lý viết trong `<script id="vat-ly">`**: chỉ có hàm tính, viết lại từ
   module Python của video, không đụng DOM.
3. **Màu đại lượng khai báo một lần** trong khối `:root` của bài, chép từ
   `quy-uoc/chung/bang-mau.md` và `quy-uoc/<chương>/bang-mau.md`, mỗi biến ghi chú hằng `MAU_*`, kèm khối
   `:root[data-theme="light"]` với hằng `MAU_*_SANG`. JS lấy màu bằng
   `K.mau("--ten")`, không chép mã màu vào JS, và đăng ký `K.cheDo(...)` để đọc
   lại màu, vẽ lại khi đổi sáng/tối.
4. **Cuối hàm vẽ lại gọi `K.soatChu()`**: in lỗi ra console nếu trên màn có
   `NaN`, `Infinity`, `undefined`, `-0`.

### Bước 4 — Kiểm bằng máy

Kiểm tự động, đạt hết rồi mới sang bước 5. Repo không kèm script kiểm: Claude Code viết
script cho bài (ví dụ Python + Playwright với Chromium chạy ngầm), hoặc người dùng kiểm
bằng tay. Các điều phải kiểm:

- hai đoạn KHUNG trùng bản mẫu, đủ phần tử bắt buộc, không tải gì từ mạng;
- màu trong `:root` khớp `bang-mau.md` của phần chung và của chương; màu giao
  diện không trùng màu đại lượng;
- khối `vat-ly` cho cùng kết quả với module Python ở mọi trường hợp của
  `doi-chieu.json`;
- ở 1280×720, 1366×768, 1920×1080: bấm mọi lựa chọn, kéo mọi thanh trượt qua
  toàn khoảng, bấm mọi preset, chạy một vòng dự đoán; không có chữ hỏng, lỗi
  console, thanh cuộn ngang, chữ dưới 16 px; màn đầu vừa khít (sân khấu, thanh
  trượt, nút ví dụ, nút Đặt lại, nút Dự đoán thấy được mà không cuộn trang);
  chụp ảnh vào `simulator/anh/`.

Không đạt thì sửa simulator. Không sửa `doi-chieu.json` bằng tay, không sửa
đoạn KHUNG cho qua kiểm.

### Bước 5 — Xem ảnh chụp, rồi DỪNG

Bước 4 đã bắt các lỗi máy thấy được. Mắt người còn xem:

- hình sân khấu có đúng hình của video không (cùng vật, cùng góc nhìn, cùng nhãn);
- bấm từng preset, số trên màn có khớp bảng preset trong đặc tả không;
- ở mỗi giá trị biên trong đặc tả, chữ giải thích có đúng không;
- nhãn trên hình có đè lên nhau hoặc đè lên tia không.

Gửi người dùng ảnh trong `simulator/anh/`: ít nhất cỡ 1366×768 và 1920×1080, ở
trạng thái mặc định và ở preset đầu tiên. **Đợi duyệt.**

### Bước 6 — Đưa lên web

Simulator là một file HTML đứng riêng, không tải gì từ mạng. Đưa file
`simulator/<ten>-baiNN.html` lên trang web của bạn (hoặc chép vào máy lớp học
và mở thẳng bằng trình duyệt). Bản trong thư mục bài là bản gốc; sửa simulator
thì sửa ở đó rồi đưa lên lại.

Có trang bài học trên web thì bỏ chú thích dòng `<meta name="trang-bai">` và
điền địa chỉ trang đó, để simulator có nút "← Về bài học".

Skill `youtube-khtn` đưa link simulator vào mô tả video, nên simulator nên lên
web trước khi đăng video của bài.

## Liên kết với video

- Cảnh cuối video là câu hỏi mà simulator trả lời được. Preset của simulator
  phải có ít nhất một nút trả lời đúng câu hỏi đó.
- Quyết định đã chốt ở plan video thì simulator theo, không chọn lại (ví dụ
  video không dùng `n₂₁` thì simulator viết `n₂ / n₁`).
- Một simulator có thể phục vụ nhiều video của cùng bài (ví dụ bài khúc xạ:
  định luật và chiết suất). Thêm dòng vào vùng số liệu thay vì làm simulator thứ hai.

## Tài liệu tham chiếu

| File | Nội dung | Đọc khi nào |
|---|---|---|
| `references/dac-ta-simulator.md` | Các mục của đặc tả | Bước 1 |
| `references/giao-dien.md` | Khung cố định gì, bài tự làm gì, quy tắc chữ, màu, giá trị biên | Bước 3 |
| `references/mau/khung.html` | Khung HTML chung, có chỗ trống `BÀI:` | Bước 3 |

## Ví dụ

`vi-du/phan-xa-toan-phan-bai06.html` (gốc repo): simulator phản xạ toàn phần,
dựng trên khung, mở thẳng bằng trình duyệt được.
