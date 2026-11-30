# Quy ước hình — màu, chữ, nhịp

Bố cục nằm ở file riêng: `hop-dong-bo-cuc.md`.
Cách làm cho vật chuyển động nằm ở `quy-uoc/chung/mo-hinh.md` và
`quy-uoc/<chương>/mo-hinh.md` (gốc dự án).

Đổi quy ước thì sửa ở một file cấu hình chung của bài, không sửa rải rác trong các cảnh.

## 1. Màu

Bảng màu nằm ở `quy-uoc/chung/bang-mau.md` (nền, chữ, vật trung tính) và
`quy-uoc/<chương>/bang-mau.md` (đại lượng của chương), dùng chung với simulator.
Code của bài chép màu từ hai file đó; thêm màu mới thì thêm dòng vào bảng trước.

Màu của một đại lượng là **duy nhất trong cả chương**. Góc tới cam ở bài 5
thì bài 6, bài 7 cũng cam. Đừng mượn màu của đại lượng này cho đại lượng khác
trong một cảnh lẻ.

Quy tắc màu và cách vẽ riêng của một chương (ví dụ ánh sáng trắng và tán sắc) nằm ở
`quy-uoc/<chương>/mo-hinh.md`.

Nền tối hợp với thứ không sờ được — tia sáng, sóng, trường. Nếu bài xoay quanh
thí nghiệm học sinh tự làm trên lớp thì nêu lại quyết định này ở plan, vì nền
tối làm bộ dụng cụ quen thuộc trông xa lạ.

## 2. Chữ

| Vai trò | Font | Cỡ @1080p |
|---|---|---|
| Tiêu đề | Noto Serif, in nghiêng | 54 |
| Phụ đề | Be Vietnam Pro | 38 |
| Nội dung, công thức nhấn | Be Vietnam Pro | 34 |
| Nhãn trên hình | Be Vietnam Pro | 28 |
| Nhãn cảnh góc trái trên | Be Vietnam Pro | 24 |

**Nhãn cảnh và chú thích dùng màu trắng `#FFFFFF`** (`MAU_CHU_TRANG`), không
dùng chữ xám (`MAU_CHU_MO` `#9AA5B8`). Áp dụng cho nhãn cảnh ở góc, nhãn có nền,
đường chỉ dẫn, dòng chữ trong cột số đo. Chữ mang màu của một đại lượng (góc tới
cam, kính lọc đỏ...) vẫn giữ màu đó. `MAU_CHU_MO` chỉ còn dùng cho nét vẽ (viền,
đường đứt), không cho chữ.

**28 là sàn cho mọi chữ học sinh phải đọc.** Ngoại lệ duy nhất là nhãn cảnh ở
góc — nó để định vị, không mang nội dung.

Không dùng LaTeX cho tiếng Việt. Công thức cũng viết bằng chữ thường với cùng
font: `sin i / sin r = n`.

Số viết theo kiểu Việt: dấu phẩy thập phân, dấu cách phân nhóm nghìn —
`1,33` và `300 000`. Viết một hàm định dạng số dùng chung, đừng format rải rác.

Trước khi dựng bài mới, render một khung thử `ạ ặ ữ ỡ ỷ Ư Ơ` và **nhìn** nó.

## 3. Nhịp

- Mỗi phụ đề ở lại ít nhất 3 giây.
- `smooth` (ease in/out) cho mọi chuyển động do người dựng điều khiển.
- `linear` chỉ dùng cho chuyển động đều có ý nghĩa vật lý: đoàn người đi đều,
  mặt sóng chạy đều, tia quét đều. Dùng `linear` ở chỗ khác thì trông như máy.
- Không nhấp nháy, không chuyển cảnh gắt.
- Nháp để duyệt nhịp phải render ở **60 hình/giây**. 15 fps đủ soi bố cục,
  không đủ thấy chuyển động giật hay chuyển cảnh gượng.
