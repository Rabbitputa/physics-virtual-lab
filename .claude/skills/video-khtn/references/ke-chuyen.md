# Kể chuyện

Cách làm cho vật chuyển động nằm ở `quy-uoc/chung/mo-hinh.md` và
`quy-uoc/<chương>/mo-hinh.md` (gốc dự án). File này nói về
thứ tự dẫn dắt.

## Khung chuẩn của một video

| Nhịp | Việc | Ghi chú |
|---|---|---|
| Mở | Một câu hỏi về hiện tượng học sinh đã thấy ngoài đời | Chưa trả lời, chưa nêu thuật ngữ |
| Quan sát | Cho thấy hiện tượng, đặt tên các đại lượng | Theo ba nhịp ở `quy-uoc/chung/mo-hinh.md` mục 4 |
| Vì sao | Cơ chế, có thể qua phép so sánh đời thường | Phải quay về hiện tượng thật |
| Đo | Đại lượng biến thiên, số liệu | Chỗ phá quan niệm sai |
| Công thức | Phát biểu, ví dụ tính | Chỉ có ở phạm vi `day-du` |
| Trả lời | Quay lại đúng câu hỏi mở đầu, trả lời bằng cái vừa học | Bắt buộc |
| Kết | Một câu tóm tắt, một câu hỏi dẫn sang hoạt động sau | |

Nhịp **Trả lời** là nhịp hay bị bỏ nhất và là nhịp đắt nhất. Mở bài bằng ống
hút mà cuối không quay lại ống hút thì câu hỏi mở đầu chỉ là trang trí.

## Quan niệm sai

Sách giáo viên nêu quan niệm sai nào thì phải có **một nhịp hình** xử lý nó,
không chỉ một câu nói phủ định.

Cách xử lý là cho thấy trường hợp làm quan niệm đó vỡ:

- "Vào nước là luôn bị bẻ cong" → quay góc tới về 0°, tia đi thẳng.
- "Góc khúc xạ tỉ lệ góc tới" → bảng hai cột i/r và sin i/sin r cạnh nhau, cột
  này nhảy, cột kia đứng yên.
- "Ống hút gãy thật" → hạ ống hút thẳng vào nước, rồi dựng hình tia sáng.

Nói "điều này là sai" mà không cho thấy chỗ nó vỡ thì học sinh giữ nguyên
quan niệm cũ.

## Câu nhịp

Câu nhịp là câu ngắn gắn với mỗi nhịp hình trong code cảnh. Nó không hiện trên video
đăng. Nó là mốc của một nhịp hình, là chỗ tìm cảnh khi sửa, và là bản nháp cho chữ phụ đề `.srt` (trường `hien`, skill
`youtube-khtn`), nên vẫn viết như một dòng phụ đề:

- Nói nội dung bài. Không nói thao tác dựng hình.
- Tối đa 2 dòng, ở lại ít nhất 3 giây.
- Một câu một ý. Hai ý thì tách thành hai nhịp, đừng nối bằng "và".
- Không lặp lại nguyên văn nhãn đang hiện trên hình.

## Thuật ngữ

Dùng đúng ký hiệu và cách gọi của sách: điểm tới I, pháp tuyến, tia tới, tia
khúc xạ, góc tới i, góc khúc xạ r. Nếu không chắc sách in thế nào thì dùng
cách đang có và **ghi vào NOTES.md để người dùng kiểm**, đừng tự chọn im lặng.
