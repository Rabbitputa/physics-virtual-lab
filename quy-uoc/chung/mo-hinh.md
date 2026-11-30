# Mô hình hiện tượng bằng hoạt hình — phần chung

Từ vựng chuyển động dùng cho mọi chương. Cách vẽ riêng của từng chương (tia sáng,
sóng, mạch điện, từ trường…) nằm ở `quy-uoc/<chương>/mo-hinh.md`. Làm một bài thì
đọc file này và file của chương đó; bài nào thuộc chương nào: `quy-uoc/chuong.md`.

Cùng một hiện tượng thì ở bài nào cũng chuyển động như nhau, để học sinh không
phải học lại cách đọc hình.

Nguyên tắc bao trùm: **chuyển động phải là lời giải thích, không phải trang trí.**
Cảnh nào chuyển động không mang thông tin thì cắt chuyển động đó đi.

Ví dụ trong các mục lấy từ chương ánh sáng.

## 1. Mỗi cảnh phải có một đại lượng biến thiên

Khai báo ngay ở plan: *cái gì thay đổi, từ giá trị nào đến giá trị nào.*

- Cảnh nào không trả lời được câu đó thì nó là một tấm hình, không phải một
  cảnh. Gộp vào cảnh khác hoặc bỏ.
- Đại lượng biến thiên điều khiển bằng `ValueTracker` + `always_redraw`, không
  dựng từng trạng thái rời rạc rồi nối lại.
- Số đo hiển thị lấy từ **chính cái tracker đó**, không gõ cứng. Số trên màn
  hình và hình vẽ không bao giờ được lệch nhau.

## 2. Đưa vật vào hoặc lấy vật ra

Phải đi qua đủ ba giai đoạn, nhìn thấy được: **chưa chạm → đang vào → đã ngập.**

Nhảy cóc từ "ngoài" sang "trong" là bỏ mất đúng cái cần thấy. Ống hút hạ từ từ
xuống nước cho thấy nó thẳng trước khi chạm nước, rồi chỗ gãy mới xuất hiện —
đó là bằng chứng ống hút không gãy thật.

Đại lượng biến thiên ở đây là độ sâu, và mọi thứ phụ thuộc vào nó (góc biểu
kiến, vị trí ảnh) phải tính lại ở từng khung hình, không nội suy giữa hai đầu.

## 3. Phép so sánh đời thường

- Analogy phải **chạy bằng chính công thức vật lý**, không vẽ phỏng. Hàng người
  đi từ sân sang cát thì tốc độ phải là v₂ = v₁ / n, không phải "chậm hơn một
  chút cho giống".
- **Giới thiệu bằng chữ trước khi nó chạy.** Người xem cần biết các chấm tròn
  là gì trước khi chúng di chuyển, nếu không họ mất mấy giây đầu để đoán.
- Vẽ cho ra hình người: đầu và thân, không phải chấm tròn trơn.
- Đánh dấu chỗ then chốt ngay lúc nó xảy ra — "bạn chạm cát trước thì đi chậm
  lại" hiện đúng lúc người đầu hàng vượt ranh giới, không hiện trước, không
  hiện sau.
- Chạy xong phải **quay về hiện tượng thật**. Analogy để lơ lửng thì học sinh
  nhớ hàng người mà quên tia sáng.

## 4. Từ hiện tượng thật sang hình sách giáo khoa

Ba nhịp, không được cắt phụp:

```
hiện tượng thật  →  chồng ký hiệu lên  →  bỏ hiện tượng, giữ ký hiệu
```

Cắt thẳng từ cốc nước sang sơ đồ mặt phân cách trừu tượng là bỏ mất chỗ nối.
Học sinh phải thấy pháp tuyến và góc i mọc ra từ chính cái cốc vừa nhìn.

Phần hiện tượng dựng ở **góc nhìn thứ nhất** — nhìn như người đang đứng trước
cốc nước, không nhìn như sơ đồ.

## 5. Chuyển cảnh

- **Mỗi chuyển cảnh chỉ đổi một thứ.** Giữ nguyên hình dáng và kích thước, chỉ
  đổi góc nhìn. Đổi hai thứ cùng lúc thì người xem mất dấu.
- Khối sang hình phẳng: xoay đến khi mặt phẳng đó chiếu thành một đường thẳng,
  **dừng khung lại**, rồi mới làm hiệu ứng nhìn xuyên.
- **Không dùng phép biến hình để che việc hai cảnh không khớp.** Nếu hai hình
  không trùng nhau thì suy bố trí 2D ra từ chính phép chiếu cho chúng trùng
  khít, đừng biến hình cho nó trôi qua.
- **Thủ pháp chuyển cảnh không bao giờ được trở thành một mục của bài.** Không
  dựng cảnh giảng về phép chiếu, về cách xoay hình, về cách video này được làm.
