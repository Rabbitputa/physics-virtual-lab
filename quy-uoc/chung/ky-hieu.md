# Ký hiệu, công thức, đơn vị — phần chung

Sổ đăng ký ký hiệu của bộ video và simulator gồm file này và một file cho mỗi
chương: `quy-uoc/<chương>/ky-hieu.md`. File này giữ luật, cách viết số, cách viết
trong HTML, và các ký hiệu dùng ở mọi chương. Bài nào thuộc chương nào:
`quy-uoc/chuong.md`.

Màu nằm ở `bang-mau.md` cùng thư mục và `quy-uoc/<chương>/bang-mau.md`.

## Luật

1. **Ở bước 2 (lập plan), rà soát file này và file của chương đang làm** trước khi
   chọn ký hiệu cho bài mới. Không cần đọc file của chương khác.
2. **Trùng lặp thì báo người dùng ngay**, trong chính plan, không tự xử lý.
   Trùng lặp tính trong phạm vi *phần chung + một chương*, gồm bốn loại:
   - cùng ký hiệu nhưng khác đại lượng;
   - cùng đại lượng nhưng khác ký hiệu giữa hai bài;
   - cùng đại lượng nhưng khác cách gọi trên hình;
   - hai ký hiệu chỉ khác nhau hoa/thường — trên hình học sinh không phân biệt được.
3. **Hai chương khác nhau được dùng cùng một ký hiệu cho hai đại lượng khác nhau**
   (`I` là điểm tới ở chương ánh sáng, là cường độ dòng điện ở chương điện), vì
   sách cũng làm vậy. Một video hay simulator dùng ký hiệu của hai chương cùng lúc
   thì rà cả hai file chương và báo kết quả trong plan.
4. Ký hiệu đã có trong file này thì chương nào cũng dùng đúng nghĩa đó, không
   đăng ký lại trong file chương.
5. Bài mới dùng ký hiệu đã có trong sổ thì **không được đổi**. Muốn đổi phải
   hỏi người dùng và sửa cả các bài cũ.
6. Ký hiệu, tên gọi, đơn vị lấy theo sách của bộ đang dùng. Không chắc sách in
   thế nào thì dùng cách đang có, đánh dấu `cần xác nhận`, và nêu trong plan.

## Đại lượng

Chỉ ghi ở đây ký hiệu dùng với cùng một nghĩa ở từ hai chương trở lên. Ký hiệu của
một chương ghi ở file chương. Thêm dòng mới vào cuối bảng, giữ nguyên số cột.

| Ký hiệu | Đại lượng | Đơn vị | Cách gọi trên hình | Cách đọc | Bài | Ghi chú |
|---|---|---|---|---|---|---|

## Viết số và đơn vị

| Trên hình | Đọc |
|---|---|
| 1,33 | "một phẩy ba ba" |
| 1,5 | "một phẩy năm" |
| 2,42 | "hai phẩy bốn hai" |
| 300 000 km/s | "ba trăm nghìn ki-lô-mét trên giây" |
| 45° | "bốn mươi lăm độ" |
| 42,4° | "bốn mươi hai phẩy bốn độ" |
| 1,331 | "một phẩy ba ba một" |
| ≈ | "xấp xỉ" |
| r < i | "r nhỏ hơn i" |
| 41,8° | "bốn mươi mốt phẩy tám độ" |
| 48,6° | "bốn mươi tám phẩy sáu độ" |
| 4/3 | "bốn phần ba" |
| 1,30 | "một phẩy ba không" |

- Dấu thập phân là **dấu phẩy**. Phân nhóm nghìn bằng **dấu cách**, không dấu chấm.
- **Phần thập phân đọc từng chữ số một**, không gộp thành số có hai chữ số:
  `1,33` là "một phẩy ba ba", không phải "một phẩy ba mươi ba". Chốt ngày
  18/10/2025.
- Đơn vị viết cách số một khoảng: `1,33` không đơn vị, `300 000 km/s` có.
- Mọi chỗ format số dùng một hàm định dạng số chung của bài, không format rải rác.

## Viết trong HTML (simulator)

Cột *Cách gọi trên hình* là dạng chuẩn. Simulator chuyển sang HTML theo bốn
quy tắc, không đặt cách viết riêng:

| Trên hình | HTML |
|---|---|
| ký hiệu một chữ: `i`, `d`, `f` | `<i class="bs">i</i>` |
| có dấu phẩy trên: `d'`, `h'`, `A'B'` | `<i class="bs">d'</i>`, dùng dấu `'` thường; tên điểm (`A'B'`, `F'`, `O`) viết đứng, không bọc `bs` |
| chỉ số dưới: `n₁`, `v₂`, `i_th` | `<i class="bs">n</i><sub>1</sub>`, `<i class="bs">i</i><sub>th</sub>` |
| gạch trên: `f̄` | `<i class="bs ngang">f</i>` |

- Đại lượng (biến số) viết nghiêng bằng class `bs`; tên điểm, tên đường và
  đơn vị viết đứng.
- Trong SVG: `<tspan class="bs">i</tspan>` (khung đã có CSS cho `.bs` trong
  SVG).
- Số theo mục *Viết số và đơn vị*: hàm `K.so()` của khung simulator viết dấu
  phẩy thập phân giống video.
