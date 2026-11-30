# Đặc tả simulator — các mục bắt buộc

File `video/baiNN-<ten>/simulator/dac-ta.md`. Viết xong đưa người dùng duyệt
(bước 1).

## 1. Vì sao có simulator này

- **Câu hỏi dẫn sang:** câu hỏi ở cảnh cuối video, chép nguyên văn.
- **Quan niệm sai cần phá:** một câu, kèm số liệu cho thấy nó sai ở đâu.
  Ví dụ bài 5: "góc khúc xạ tỉ lệ với góc tới". Ở $i$ nhỏ $i/r$ gần bằng
  $\sin i/\sin r$ nên quan niệm sai vẫn đứng được; ở $i$ lớn nó vỡ. Simulator
  hiện **cả hai cột cạnh nhau** để học sinh thấy cột nào đứng yên.
- **Một khái niệm chính.** Simulator chỉ phục vụ khái niệm của video. Thứ thuộc
  bài sau (ví dụ phản xạ toàn phần khi đang ở bài 5) thì hiện một dòng báo
  "học ở Bài 6", không dạy luôn.

## 2. Thông số điều chỉnh

| Thông số | Khoảng | Bước | Đơn vị | Nguồn |
|---|---|---|---|---|
| Góc tới $i$ | 0 – 89 | 1 | độ | — |
| Môi trường 2 | Thuỷ tinh (1,50), Nước (1,33), Kim cương (2,42) | — | — | SGK, *Em có biết* |

- Khoảng phải hợp với thực tế và với thí nghiệm trên lớp (thấu kính bài 8:
  $f$ 5–20 cm, $d$ 1–30 cm, đúng cỡ dụng cụ ở trường).
- Đơn vị SI, hoặc đơn vị SGK dùng cho bài đó (cm cho quang hình).
- Số liệu vật liệu lấy từ SGK, ghi rõ bảng nào.

## 3. Công thức sống

Viết ra đúng các dòng sẽ hiện, với một bộ số mẫu:

```
sin i / sin r  =  sin 60° / sin 35,3°  =  0,8660 / 0,5774  =  1,500
n₂ / n₁        =  1,500 / 1,000        =  1,500
```

- Mỗi dòng thay số rồi mới ra kết quả, không chỉ in kết quả.
- Dòng nào đem so với dòng nào. Hai dòng bằng nhau thì hiện dấu ✓.
- Kết quả đã làm tròn thì viết "≈", đúng tròn thì viết "=".
- Nếu SGK giải bằng cách khác công thức (bài 8 dùng tam giác đồng dạng, không
  dùng công thức thấu kính) thì công thức sống trình bày theo cách của SGK;
  công thức gốc chỉ nằm trong code.

## 4. Bảng số liệu và đồ thị

- **Bảng tích luỹ:** thêm một dòng mỗi lần học sinh thả thanh trượt, dòng mới
  nhất lên đầu, có nút xoá bảng. Có thể nạp sẵn vài dòng bằng đúng các giá trị
  video đã chiếu.
- **Đồ thị:** chọn hai trục sao cho quy luật thành **đường thẳng** hoặc hình
  học sinh đọc được. Bài 5 vẽ $\sin i$ theo $\sin r$ (đường thẳng qua gốc, hệ
  số góc $n$) thay vì $r$ theo $i$. Ghi lý do chọn trong đặc tả.
- Bảng của SGK (Bảng 5.1, Bảng 8.1) nếu có thì hiện lại, tô dòng đang xét.

## 5. Dự đoán trước, kiểm chứng sau

- Bấm **Dự đoán trước** → phần kết quả ẩn đi (tia khúc xạ, ảnh, số liệu).
- Học sinh đoán bằng một thao tác cụ thể: kéo một tia đứt nét tới chỗ mình
  đoán (bài 5), hoặc chọn tính chất ảnh thật/ảo, cùng/ngược chiều, lớn/nhỏ
  (bài 8).
- Bấm **Kiểm chứng** → kết quả thật hiện ra kèm độ lệch hoặc từng ý đúng/sai.
- Không chấm điểm, không báo "sai" bằng chữ to. Chỉ cho thấy khác nhau ở đâu.

## 6. Preset khớp video

| Nút | Thiết lập | Kết quả |
|---|---|---|
| Ví dụ trong video | Không khí → Thuỷ tinh, $i = 60°$ | (từ `doi-chieu.json`) |
| Đi ngược lại | Thuỷ tinh → Không khí, $i = 30°$ | (từ `doi-chieu.json`) |

- Có một nút cho **mỗi ví dụ số trong video** và mỗi câu bài tập SGV mà
  simulator giải được (bài 8: Câu 3, Câu 4).
- Ít nhất một nút trả lời câu hỏi dẫn sang ở mục 1.
- Có nút **Đặt lại** về trạng thái mặc định.
- Cột kết quả điền từ `doi-chieu.json` ở bước 2, không tính tay.

## 7. Giá trị biên

Liệt kê từng chỗ công thức suy biến và chữ hiện ra ở đó. Ví dụ bài 5:

- $i = 0°$: công thức thành $0/0$. Hiện "$i = 0$: tia truyền thẳng, không khúc
  xạ", không in `NaN`.
- Chiều "Ra" với $i$ lớn: $\sin r > 1$, không có tia khúc xạ. Hiện "Không còn
  tia khúc xạ — hiện tượng này học ở Bài 6", vẽ tia phản xạ.
- $i = 89°$: tia gần là là mặt phân cách, vẫn vẽ được.

Bài 8: $d = f$ (không có ảnh, hai tia ló song song), $d$ rất nhỏ (ảnh ảo rất
gần thấu kính), ảnh vượt khỏi khung vẽ.

Mỗi giá trị biên phải có trong `doi-chieu.json` (bước 2).

## 8. Phiếu hoạt động

Hai hoặc ba câu giáo viên dùng ngay trên lớp, mỗi câu là một thao tác trên
simulator kèm một con số phải ghi lại. Câu cuối nên chạm vào quan niệm sai ở
mục 1. Phiếu hiện trong simulator dưới dạng khối thu gọn (`<details>`).

## 9. Giả định đơn giản hoá

Ghi thành một đoạn ở chân trang simulator: ánh sáng đơn sắc, thấu kính mỏng,
tia gần trục, bỏ qua tia phản xạ một phần... Lấy theo giả định của plan video.

## 10. Ký hiệu và màu mới

Liệt kê ký hiệu, tên gọi, màu mà simulator dùng nhưng video chưa có (ví dụ màu
kim cương ở Bài 5). Thêm vào `ky-hieu.md` và `bang-mau.md` của `quy-uoc/<chương>/`
trước khi viết HTML, đánh dấu `cần xác nhận` nếu chưa chắc.
