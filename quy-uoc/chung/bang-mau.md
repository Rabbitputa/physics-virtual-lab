# Bảng màu — phần chung

Bảng màu của video và simulator gồm file này và một file cho mỗi chương:
`quy-uoc/<chương>/bang-mau.md`. File này giữ màu không phụ thuộc nội dung bài: nền,
chữ, vật trung tính, và màu giao diện của simulator. Màu của đại lượng, môi
trường và dụng cụ nằm ở file chương. Bài nào thuộc chương nào: `quy-uoc/chuong.md`.

Code của mỗi bài và khối `:root` của mỗi simulator chép màu từ file này và
file của chương.

## Luật

1. **Màu của một đại lượng là duy nhất trong cả chương.** Góc tới cam ở Bài 5 thì
   Bài 6, Bài 7 cũng cam. Không mượn màu của đại lượng này cho đại lượng khác.
2. Làm một bài chỉ cần đọc file này và file của chương đó. Hai chương khác nhau
   được dùng cùng một mã màu cho hai đại lượng khác nhau.
3. Một tên hằng chỉ có một màu trong phạm vi *phần chung + một chương*. Hằng đã có
   ở file này thì file chương không khai báo lại. Trong một chương, hai bài lỡ đặt
   cùng tên cho hai màu khác nhau thì có hai dòng, mỗi dòng ghi đúng bài của nó,
   và phải đổi tên một bên.
4. Cột *Phạm vi*: ở file này luôn là `chung`. Ở file chương, màu dùng ở hai bài
   trở lên ghi `chương`, màu chỉ một bài dùng ghi tên thư mục bài đó.
5. Thêm màu mới: thêm dòng vào bảng trước, rồi mới dùng trong code của bài hoặc
   simulator.
6. Màu giao diện của simulator (mục cuối) không được trùng màu của một đại
   lượng ở bất kỳ chương nào.

## Màu của hình

| Hằng | Màu | Dùng cho | Phạm vi |
|---|---|---|---|
| `MAU_NEN` | `#0B1020` | nền | chung |
| `MAU_NEN_TIM` | `#1A1038` | quầng tím rất nhạt ở giữa trên nền | chung |
| `MAU_CHU` | `#F2F5FA` | chữ | chung |
| `MAU_CHU_MO` | `#9AA5B8` | chữ phụ | chung |
| `MAU_CHU_TRANG` | `#FFFFFF` | chữ nhãn cảnh, chú thích, cột chữ (không dùng chữ xám cho các vai trò này) | chung |
| `MAU_VAT` | `#E8E8EC` | vật trung tính: vật AB, đèn, khe, tấm chắn | chung |
| `MAU_NGUOI` | `#E8E8EC` | người quan sát (vật trung tính) | chung |

## Màu của hình ở chế độ sáng (simulator)

Simulator có chế độ sáng. Video mặc định nền tối; video nào người dùng chọn nền sáng thì dùng
đúng các hằng `_SANG` dưới đây. Mỗi hằng `MAU_X_SANG` là bản
đậm hơn của `MAU_X` để đủ tương phản trên nền `#F6F7FA`. Simulator khai báo các
màu này trong khối `:root[data-theme="light"]`.

| Hằng | Màu | Dùng cho | Phạm vi |
|---|---|---|---|
| `MAU_NEN_SANG` | `#F6F7FA` | nền (sáng của `MAU_NEN`) | chung |
| `MAU_CHU_SANG` | `#141A2A` | chữ (sáng của `MAU_CHU`) | chung |
| `MAU_CHU_MO_SANG` | `#566175` | chữ phụ (sáng của `MAU_CHU_MO`) | chung |
| `MAU_VAT_SANG` | `#3B4252` | vật trung tính (sáng của `MAU_VAT`) | chung |

## Màu giao diện simulator

Chỉ dùng cho phần khung của simulator: nền thẻ, viền, nút. Khai báo trong
`references/mau/khung.html` của skill `simulator-khtn`, không đổi trong từng bài.

| Biến CSS | Màu | Dùng cho |
|---|---|---|
| `--mat` | `#141B30` | nền thẻ |
| `--mat-2` | `#1C2440` | nền dòng công thức, nút chọn chưa chọn |
| `--ke` | `#2C3656` | viền thẻ, kẻ bảng |
| `--luoi` | `#24304D` | lưới đồ thị |
| `--nut` | `#DDE3EE` | viền và chữ nút, nền nút chính |
| `--nut-nhat` | `#2A3558` | nền nút chọn đang chọn |
| `--nhan` | `#3A3220` | nền dòng được nhấn (= `MAU_NEN_CONG_THUC`) |

### Chế độ sáng

Khai báo trong khối `:root[data-theme="light"]` của khung.

| Biến CSS | Màu | Dùng cho |
|---|---|---|
| `--mat` | `#FFFFFF` | nền thẻ |
| `--mat-2` | `#EEF1F6` | nền dòng công thức, nút chọn chưa chọn |
| `--ke` | `#CDD3DF` | viền thẻ, kẻ bảng |
| `--luoi` | `#E3E7EF` | lưới đồ thị |
| `--nut` | `#1F3A7A` | viền và chữ nút, nền nút chính |
| `--nut-nhat` | `#DCE4F5` | nền nút chọn đang chọn |
| `--nhan` | `#FBEFC8` | nền dòng được nhấn |

Đúng và sai trong phần dự đoán không có màu riêng: hiện bằng dấu ✓ và ✗, vì
xanh và đỏ đều đã là màu của đại lượng (tam giác đồng dạng, ảnh).
