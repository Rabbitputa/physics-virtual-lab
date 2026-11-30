# Mô hình hiện tượng — chương Ánh sáng (Bài 5–10)

Phần chung (đại lượng biến thiên, đưa vật vào/ra, phép so sánh, từ hiện tượng thật
sang hình sách giáo khoa, chuyển cảnh) nằm ở `quy-uoc/chung/mo-hinh.md`; đọc file
đó trước. File này giữ cách vẽ ánh sáng, sóng và môi trường.

## 1. Ánh sáng

- **Tia sáng luôn chạy, không bao giờ hiện ra cả tia một lúc.** Dùng `Create`
  đi từ nguồn đến đích. Ánh sáng truyền đi, nên nó phải được thấy là truyền đi.
- **Trình tự vẽ là trình tự nhân quả.** Tia tới chạy hết → hiện điểm tới → tia
  khúc xạ mới chạy tiếp. Không cho hai tia chạy cùng lúc.
- **Mũi tên đặt giữa thân tia**, không đặt ở đầu mút. Đầu mút là nơi tia kết
  thúc, không phải thông tin về hướng.
- Tia vẽ thành một nét liền rõ, không có quầng hay lớp mờ bao quanh.
- Nếu có tia phản xạ thì nó xuất hiện **cùng lúc** với tia khúc xạ — một tia
  tới đập vào mặt phân cách sinh ra cả hai, đó là một sự kiện.
- Pháp tuyến hiện **sau** khi đã thấy tia gãy khúc, không hiện trước. Nó là
  công cụ để đo, không phải nguyên nhân.

## 2. Sóng

- Mặt sóng là đường vuông góc với phương truyền. Cả họ mặt sóng tịnh tiến đều,
  `rate_func=linear`.
- Khi qua mặt phân cách, một mặt sóng là **đường gãy khúc**: vuông góc phương
  truyền ở bên này, vuông góc phương truyền mới ở bên kia, nối tại mặt phân cách.
- Khoảng cách giữa các mặt sóng phải **tính**, không vẽ ước: λ₂ = λ₁ / n.
- Cả họ mặt sóng trượt ngang với cùng một vận tốc vệt dọc theo mặt phân cách —
  đó chính là lý do hai khoảng cách khác nhau. Dựng đúng như vậy thì chỉ cần
  một phép tịnh tiến ngang cho toàn bộ họ sóng.
- Muốn học sinh thấy khoảng cách hẹp lại thì phải **đo nó ra**: hai mũi tên hai
  đầu, mỗi bên một cái, neo vào đúng hai mặt sóng liền nhau đang vẽ. Đặt mũi
  tên theo toạ độ tính riêng là sẽ lệch.

## 3. Môi trường và mặt phân cách

- Môi trường hiện bằng `FadeIn`, không `Create` — nó là một vùng, không có
  đường biên để vẽ ra.
- Mặt phân cách là một đường, vẽ bằng `Create` chạy từ trái sang phải.
- Môi trường hiện **trước** vật và trước tia sáng.

## 4. Ánh sáng trắng và tán sắc

- **Ánh sáng trắng vẽ màu trắng hẳn** (`MAU_ANH_SANG_TRANG` = `#FFFFFF`, độ
  đục 1), không vẽ bằng `MAU_TIA` (vàng), không dùng trắng xám (`#F2F5FA`) và
  không giảm `stroke_opacity`/`mo`: trên nền tối, tia trắng làm mờ trông như xám. Áp dụng cho mọi tia mà lời đọc hay hình coi là ánh sáng
  trắng: tia nắng, tia đèn trước lăng kính, tia tới giọt nước, kể cả các tia
  trong khung phóng to. `MAU_TIA` chỉ dùng cho tia một màu hoặc tia sáng chung
  ở bài không nói về màu. Mặt trời vẫn vẽ bằng `MAU_MAT_TROI`; hai màu này khác
  nhau là đúng.
- **Sau khi tán sắc, bảy màu vẽ cách đều nhau**: các tia ló, các điểm trên màn,
  các giọt gửi màu tới mắt, các dải màu của cung cầu vồng. Chiết suất tính từ
  bước sóng đại diện (700, 610, 580… nm) không cách đều, nên vẽ thẳng từ số thật
  thì vàng dính da cam còn lục cách xa. Cách làm: đỏ và tím giữ chiết suất thật
  (số trên màn hình chỉ dùng hai màu này), năm màu giữa lấy chiết suất **để vẽ**
  chia đều giữa đỏ và tím (`N_..._MAU_VE` trong module vật lý). Vị trí suy ra
  qua hàm phi tuyến (ví dụ `tan`) thì chia đều chính vị trí đó. Nếu lời đọc hay
  cột số có nêu số của màu giữa thì số đó vẫn tính từ chiết suất thật và ghi lại
  ở NOTES.md là hình vẽ cách đều.
- Khoảng cách giữa hai màu kề nhau lệch nhau không quá 5%, ở từng hình có tán sắc.
