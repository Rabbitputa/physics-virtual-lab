# Giao diện simulator

Mọi simulator dựng trên `mau/khung.html`. File này nói khung cố định những gì,
bài tự làm những gì, và các quy tắc mà khung không tự bảo đảm được. Khi phân
vân, mở simulator mẫu `vi-du/phan-xa-toan-phan-bai06.html` (gốc repo) ra xem.

## 1. Khung cố định, bài không sửa

Simulator chủ yếu cho **màn ngang** (máy chiếu, laptop). Màn hẹp hơn 1100 px
xếp một cột. Điện thoại dọc (≤ 760 px, từ khung v7): khung bọc `.so-do` và `#sk`
vào `.hinh`, khối này dính ở đầu màn khi cuộn xuống điều khiển; ví dụ có sẵn
thành một hàng cuộn ngang. Cỡ này xem bằng mắt: mở 375×812 trong trình duyệt
tích hợp.

Bố cục của khung:

```
┌─ .man-dau: cao đúng một màn ───────────────────────────────────────┐
│ header: nhãn bài · h1        (một hàng)                            │
│ câu hỏi dẫn sang                                                    │
│ .thanh-vi-du: Ví dụ có sẵn: [preset] [preset] …           [Đặt lại] │
├─ .hang-tren ─────────────────────────────────┬─────────────────────┤
│ .the.san-khau                                │ .the.dieu-khien     │
│   .so-do (số đọc nhanh)                      │   nhóm chọn         │
│   #sk  (co theo chỗ còn lại, giữ tỉ lệ)       │   thanh trượt       │
│   .goi-y-keo, .ghi-chu                       │   .du-doan          │
│   .tuy-chon-hinh (nếu có)                    │   (cuộn riêng khi   │
│                                              │    đang dự đoán)    │
└──────────────────────────────────────────────┴─────────────────────┘
  màn thứ hai: .hang-duoi (công thức · bảng SGK · bảng số liệu · đồ thị),
  phiếu hoạt động, chân trang
```

Dấu bản quyền (từ khung v3): khung tự chèn chữ mờ "© Tên của bạn" ở góc
dưới phải của `#sk`, và "© Tên của bạn" trên một
dải ngang cố định ở đáy màn hình (từ khung v5; trang chừa sẵn chỗ nên dải không đè nội
dung). Ảnh chụp hay video quay màn hình đều có nguồn. Bài không thêm gì; khi vẽ hình nên chừa góc dưới phải của `#sk` (khoảng 180 × 30 px), không đặt
nhãn ở đó. Đổi chữ: sửa `BAN_QUYEN`, `BAN_QUYEN_NGAN` trong `mau/khung.html`.

Nút "← Về bài học" (từ khung v5, tuỳ chọn): khung chèn vào đầu header, trỏ tới địa chỉ
trong `<meta name="trang-bai" content="...">` của bài, là trang bài học trên web của bạn.
Trong `khung.html` dòng meta này đang nằm trong chú thích; không có trang bài thì để nguyên.
Chỉ hiện khi trang mở qua http(s), tức trên web; mở thẳng file trên máy lớp học thì
không có nút.

Chân trang chung (từ khung v6): khung chèn vào cuối `.khung`, sau `<footer>` giả định của bài,
một dòng: "Giáo viên thực hiện: Tên của bạn" bên trái, "© năm Tên trang của bạn.
Video và thí nghiệm ảo môn KHTN 9 (CTGDPT 2018)." bên phải. Đổi chữ: sửa `TAC_GIA`, `TEN_TRANG`,
`DONG_CHAN` trong `mau/khung.html`; có web riêng thì sửa cùng lúc chân trang của web cho khớp.

Chế độ sáng/tối (từ khung v4): khung tự chèn công tắc (nút kép, núm trượt giữa
icon mặt trời và mặt trăng, không có chữ) vào header, ngay sau `h1`. Mặc định tối
như video; lựa chọn lưu trong `localStorage` (khoá `khtn-che-do`) nên áp cho mọi
simulator. Đổi chế độ không tải lại trang: khung đặt `data-theme` trên `<html>`,
xoá bộ nhớ của `K.mau`, rồi gọi các hàm bài đã đăng ký bằng `K.cheDo(fn)`.

- Màn đầu là phần giáo viên dùng khi chiếu: thí nghiệm, điều khiển, ví dụ có
  sẵn, không phải cuộn trang. Phần giải thích ở màn thứ hai.
- Cỡ chữ tính bằng `rem`; `rem` lớn dần theo bề ngang màn (17,6 px ở 1280 px,
  khoảng 21 px ở 1920 px), để máy chiếu lớn vẫn đọc được từ cuối lớp.

Hai đoạn nằm giữa `/* ===== KHUNG vN bắt đầu ===== */` và
`/* ===== KHUNG vN kết thúc ===== */`:

- **CSS**: màu giao diện (`--mat`, `--ke`, `--nut`…) cho cả hai chế độ, font, cỡ chữ, bố cục
  trên, thẻ `.the`, thanh trượt `.hang-truot`, nhóm chọn `.chon`, nút, hàng
  ví dụ, khối dự đoán `.du-doan`, hàng tuỳ chọn `.tuy-chon-hinh`, dòng công
  thức `.dong`, bảng, phiếu, chân trang, `prefers-reduced-motion`.
- **JS** (`<script id="khung-js">`, đối tượng `K`):

  | Hàm | Việc |
  |---|---|
  | `K.so(x, c)`, `K.sg(x, c)`, `K.dau(x, c)` | Viết số kiểu Việt; số gọn; dấu `=` hay `≈` |
  | `K.bs("n", 2)` | Ký hiệu nghiêng, có chỉ số dưới |
  | `K.mau("--tia")` | Màu khai báo trên `:root`, theo chế độ đang bật |
  | `K.cheDo(fn)` | Gọi `fn` sau khi đổi sáng/tối: `fn` đọc lại màu bằng `K.mau` rồi vẽ lại |
  | `K.svgChu`, `K.svgDuong`, `K.svgTia` | Chữ, đường, tia sáng một nét liền trong SVG |
  | `K.keo(svg, {bat, di, tha})` | Kéo trên hình bằng pointer events |
  | `K.truot(id, {chu, doi, tha})` | Thanh trượt nối với `<output id="ra-…">` |
  | `K.chon(name, doi)` | Nhóm radio hiện như nút |
  | `K.BangTichLuy(n)` | Bảng số liệu tích luỹ theo khoá, dòng mới lên đầu |
  | `K.DuDoan({...})` | Trạng thái dự đoán → kiểm chứng → đặt lại, ẩn hiện các nút |
  | `K.yDoan(...)` | Một ý đoán, đánh ✓ hoặc ✗ |
  | `K.mauSan(bang, ap)` | Nút preset `data-ms` trong `#mau-san` |
  | `K.soatChu()` | Báo lỗi console nếu màn có `NaN`, `Infinity`, `undefined`, `-0` |

Sửa khung: sửa `mau/khung.html`, tăng số phiên bản (`v3` thành `v4`) ở cả bốn dòng đánh dấu,
chép hai đoạn mới vào mọi simulator, chạy lại bước 4 cho từng file.

Khối KHUNG trong `vi-du/` là bản chép cũ của khung, có thể khác `mau/khung.html` một chút.
Simulator mới chép từ `mau/khung.html`.

## 2. Bài tự làm

Mọi chỗ trong `khung.html` có chữ `BÀI:`:

- `<title>`, header (nhãn bài, `h1`, câu hỏi dẫn sang chép nguyên văn từ video);
- khối `:root` thứ hai: màu đại lượng (mục 4) và `--gt` (màu số liệu nổi bật),
  kèm khối `:root[data-theme="light"]` cùng các biến ở chế độ sáng;
- đọc màu trong một hàm (ví dụ `docMau()`: `MAU[k] = K.mau("--" + k)`) và đăng ký
  `K.cheDo(function () { docMau(); capNhat(); })`; SVG không ghi mã màu cố định
  (nền `#sk` dùng `style="fill: var(--nen)"`);
- CSS riêng nếu cần: chỉ thêm class mới, không đè class của khung;
- nút preset trong `#mau-san`: nhãn ngắn (dưới khoảng 28 ký tự), để cả hàng
  vừa một dòng ở 1366 px;
- sân khấu `#sk`, dòng số đọc nhanh `.so-do`, gợi ý kéo, ghi chú;
- **cột điều khiển chỉ chứa thông số chính và khối dự đoán.** Tuỳ chọn gắn với
  hình (bật màn hứng ảnh, tô hình phụ, thanh trượt của vật phụ) đặt ở hàng
  `.tuy-chon-hinh` dưới sân khấu: hình tự co lại nhường chỗ, cột điều khiển
  không dài thêm;
- công thức sống, bảng SGK (nếu có, `table.sgk`), bảng số liệu, đồ thị `#dt`;
- phiếu hoạt động, chân trang giả định;
- khối `vat-ly`, khối giao diện.

Không bỏ phần tử nào của khung: phải có đủ `#sk`, `#ghi-chu`,
`#nut-doan`, `#nut-kiem`, `#khu-doan`, `#ket-qua-doan`, `#mau-san`,
`#nut-dat-lai`, `#cong-thuc`, `#than-bang`, `#nut-xoa`, `details.phieu`,
`footer`, và các khối `.man-dau`, `.thanh-vi-du`, `.the.san-khau`.

## 3. Sân khấu

- **Vẽ lại đúng hình của video**: cùng vật, cùng góc nhìn, cùng nhãn, cùng tỉ
  lệ. Lấy kích thước từ module vật lý (ví dụ `khuc_xa.R_BAN_TRU`) và nhân với
  một hệ số đổi đơn vị, không đo lại bằng mắt.
- Hình ra ngoài khung vẽ thì cắt bằng `clipPath`, kèm ghi chú "ảnh nằm ngoài
  khung", không để tràn.
- Kéo trực tiếp trên sân khấu dùng `K.keo`, kèm một dòng `.goi-y-keo`
  "Kéo … để …".

## 4. Màu

- Màu đại lượng chép từ `quy-uoc/chung/bang-mau.md` và `quy-uoc/<chương>/bang-mau.md` vào khối `:root` của bài, mỗi
  biến ghi chú hằng:

  ```css
  --tia: #FFD166;          /* MAU_TIA */
  ```

  Ghi chú `MAU_*` để đối chiếu từng dòng với bảng màu.
- Màu chưa có trong bảng thì thêm vào bảng trước (phạm vi là `quy-uoc/<chương>/`).
- Hai chế độ: tối (mặc định, đúng màu video) và sáng. Mỗi biến màu đại lượng
  có thêm một dòng trong khối `:root[data-theme="light"]`, ghi chú hằng
  `MAU_X_SANG` (bản đậm hơn cho nền sáng; tia sáng đổi sang xanh tím):

  ```css
  :root[data-theme="light"] {
    --tia: #4B3BD6;          /* MAU_TIA_SANG */
  }
  ```

  Đại lượng chưa có `_SANG` trong bảng thì thêm vào mục "chế độ sáng" của bảng trước.
- Đúng/sai trong dự đoán hiện bằng ✓ và ✗, không bằng màu: xanh và đỏ đều đã
  là màu của đại lượng.

## 5. Chữ

| Chỗ | Tối thiểu | Ai bảo đảm |
|---|---|---|
| Chữ HTML | 16 px ở mọi cỡ màn (thân 1rem ≥ 17,6 px, chữ phụ 0,92rem) | Khung; kiểm ở bước 4 |
| Chữ SVG | 16 px sau khi co giãn, ở mọi cỡ màn | Bài chọn cỡ trong `viewBox`; kiểm ở bước 4 |

Màn khó nhất là 1280×720: sân khấu thấp nhất. Cỡ đã qua kiểm: `viewBox`
1000×540 cần chữ từ 26 đơn vị, 600×600 từ 28, đồ thị rộng 460 từ 20.

Ký hiệu viết theo mục *Viết trong HTML* của `quy-uoc/chung/ky-hieu.md`: `K.bs()`
trong HTML, `<tspan class="bs">` trong SVG. Tiêu đề thẻ viết hoa toàn bộ nhưng
ký hiệu trong đó giữ nguyên hoa/thường (khung đã lo).

Số luôn qua `K.so` / `K.sg`: dấu phẩy thập phân, số nguyên không viết phần
thập phân, không có `-0`. Kết quả đã làm tròn viết `≈` (`K.dau`).

## 6. Giá trị biên trên màn hình

- Mỗi chỗ công thức suy biến có một câu chữ giải thích (danh sách ở `dac-ta.md`
  mục 7). Hàm trong `vat-ly` trả `null` cho đại lượng không xác định, giao diện
  in "—" hoặc câu giải thích.
- So sánh số thực bằng sai số (`Math.abs(a - b) < 1e-9`), không bằng `===`.

## 7. Khối vật lý

```html
<script id="vat-ly">
// Viết lại từ video/<bai>/scripts/<module>.py. Chỉ có hàm tính, không đụng DOM.
function tinh(tk, f, d, h) { ... return { coAnh: true, that: true, dp: 20, hp: 4 }; }
</script>
```

- Khai báo bằng `function` và `var` ở mức trên cùng (không bọc IIFE), để
  bước đối chiếu số liệu gọi được và khối giao diện gọi được.
- Mỗi hàm ghi chú hàm Python tương ứng. Tên trường trả về cố định;
  `doi-chieu.json` so theo tên trường.
- Công thức phải là công thức của module Python, viết lại bằng JS. Không thêm
  hiệu chỉnh riêng cho simulator. Hàm simulator cần mà module chưa có (ví dụ
  hàm vẽ vết sáng trên màn) thì bảng đối chiếu ở bước 2 tính lại bằng một cách
  độc lập từ hàm của module, để hai bên kiểm nhau.
