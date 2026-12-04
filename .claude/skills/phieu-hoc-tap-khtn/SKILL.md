---
name: phieu-hoc-tap-khtn
description: Soạn phiếu học tập 5 bước (Xem → Dự đoán → Đo → Kiểm chứng → Kiểm tra lại AI) cho một bài KHTN THCS đã có simulator hoặc video, khớp đúng số liệu trên Lab, ký hiệu SGK, và điều chỉnh theo học sinh của từng lớp, từng trường; xuất file Word 1 trang A4 kèm đáp án cho giáo viên. Dùng khi người dùng muốn làm, sửa, rút gọn, chuyển giao phiếu học tập, phiếu thực hành, phiếu hoạt động cho một bài, hoặc muốn phiếu phù hợp với một lớp cụ thể (sĩ số, thiết bị, trình độ).
---

# Soạn phiếu học tập 5 bước

Phiếu là một phần của bộ ba **Lab ảo + Video + Phiếu**. Phiếu không dùng chung y nguyên cho mọi
lớp: khung 5 bước cố định, nội dung điều chỉnh theo học sinh của từng lớp, từng trường. Giáo
viên là người duyệt cuối cùng.

## Hỏi trước, một lần, gộp thành một câu hỏi

Chưa biết thì hỏi, không đoán:

1. **Bài nào** (số bài, tên bài). Đã có simulator, video của bài chưa.
2. **Lớp:** sĩ số; thiết bị (mỗi em một máy / một máy cho một nhóm / chỉ máy chiếu);
   thời lượng (mặc định 45 phút); trình độ chung (cần hỗ trợ / trung bình / khá giỏi).
3. **Có cần đo hiệu quả để so giữa các lớp không.** Có thì giữ nguyên phần đo (Bước ② và
   rubric Bước ⑤) giống các lớp khác, chỉ điều chỉnh phần dạy.
4. Tên giáo viên, trường in ở chân phiếu (để trống nếu không muốn).

## Nguồn phải đọc

| Nguồn | Lấy gì |
|---|---|
| SGK, SGV của bài trong `nguon/` | Yêu cầu cần đạt, bảng số liệu SGK, câu hỏi trong bài. Rút ý, không chép nguyên văn |
| `video/<bài>/plan.md` | Câu hỏi mở đầu của video, quan niệm sai video xử lý |
| `video/<bài>/simulator/*.html` | Tên nút, nút ví dụ, thanh trượt, khoảng giá trị, chế độ "Dự đoán trước", "Giấy kẻ ô" |
| `video/<bài>/simulator/dac-ta.md` | Quan niệm sai cần phá, giá trị biên, phiếu hoạt động 3 câu |
| `video/<bài>/simulator/doi-chieu.json` hoặc module vật lý trong `video/<bài>/scripts/` | **Mọi con số của phiếu và đáp án** |
| `quy-uoc/chung/ky-hieu.md`, `quy-uoc/<chương>/ky-hieu.md` | Ký hiệu, đơn vị, cách viết số (dấu phẩy thập phân) |

Bài chưa có simulator: phiếu vẫn theo 5 bước, Bước ③ đo bằng video (dừng hình đọc số) hoặc
thí nghiệm thật; nói rõ điều này với người dùng.

## Khung 5 bước (bắt buộc, đúng thứ tự, đúng tên)

Chi tiết tiêu chí, rubric và bảng điều chỉnh theo lớp: `references/khung-5-buoc.md`.

1. **① XEM** · 3–5 phút: xem video của bài, điền 1–2 chỗ về ký hiệu, khái niệm.
2. **② DỰ ĐOÁN** · 5–6 phút: bấm "Dự đoán trước" trên Lab; đoán bằng **một thao tác** (tích ô,
   kéo vạch). Câu dự đoán phải nhắm vào **đúng một quan niệm sai có tên**. Làm bằng bút mực,
   trước khi đo, không sửa.
3. **③ ĐO** · 12–14 phút: một bảng số liệu 3–5 dòng, giá trị lấy từ nút ví dụ hoặc bảng SGK.
4. **④ KIỂM CHỨNG** · 10–14 phút: so với dự đoán, rút quy luật bằng lời của học sinh; bài quang
   hình có **lưới ô 1 cm** để vẽ rồi đối chiếu "Giấy kẻ ô" trên Lab; bài lắp mạch có **một lần
   thử mắc sai** (nút "Lỗi: …").
5. **⑤ KIỂM TRA LẠI AI** · 7–8 phút: một câu trả lời sai của chatbot. Chỗ sai phải **bác bỏ được
   bằng một dòng của bảng ③**. Học sinh chọn đúng/sai, dẫn số, sửa lại.

Cuối phiếu một dòng tự đánh giá.

## Quy tắc

- **Một trang A4** mỗi phiếu, chữ 12 pt. Quá trang thì cắt chữ, bớt dòng bảng, không thu nhỏ chữ.
- **Không tính số bằng tay.** Mọi số trong đáp án lấy từ `doi-chieu.json` hoặc chạy module vật
  lý; ghi cách làm tròn giống Lab hiển thị.
- Giá trị trong bảng ③ phải đặt được trên Lab (nằm trong khoảng thanh trượt, đúng bước nhảy).
- Câu chatbot sai: sai **một hoặc hai chỗ cụ thể**, nghe hợp lý, đúng kiểu học sinh hay chép.
  Không đưa câu sai về đạo đức, an toàn.
- Ký hiệu, tên bảng ("Bảng 8.1") theo SGK; không chép hình, đoạn văn của SGK.
- Không in tên học sinh, không thu thông tin cá nhân trên phiếu ngoài họ tên, lớp.

## Quy trình

1. Hỏi (mục đầu). Đọc nguồn.
2. Lập **bản nháp ngắn** cho giáo viên duyệt, chưa tạo file: quan niệm sai nhắm tới; câu dự
   đoán; bảng ③ (các dòng); câu chatbot sai và dòng số bác bỏ nó; điều chỉnh theo lớp đã áp
   dụng; đáp án có số. **DỪNG, chờ duyệt.**
3. Viết file JSON theo `references/mau-json.md`, lưu ở `video/<bài>/phieu/phieu-<lop>.json`
   (lớp nào một file; giữ bản chung là `phieu-chung.json`).
4. Tạo file Word, chạy từ gốc dự án:

   ```
   .venv/bin/python .claude/skills/phieu-hoc-tap-khtn/scripts/tao_phieu.py \
       video/<bài>/phieu/phieu-<lop>.json video/<bài>/phieu/phieu-<lop>.docx
   ```

   Cần gói `python-docx` (đã có trong `requirements.txt`).
5. Kiểm **một trang**: có LibreOffice thì xuất PDF và đếm trang; không có thì chụp trang đầu
   (`qlmanage -t -s 1400 -o <thư mục> <file>.docx` trên macOS) và xem dòng "Em tự đánh giá" có
   nằm trong trang không. Quick Look không vẽ dòng chấm và độ rộng bảng như Word: chỉ dùng để
   xem chiều cao.
6. Đưa file cho giáo viên, nói rõ: điều chỉnh nào đã áp dụng cho lớp này, chỗ nào giáo viên
   nên tự xem lại trên Lab trước giờ dạy.

## Gộp nhiều phiếu thành một bộ

Một file JSON có thể chứa nhiều phiếu (mảng `phieu`), một trang giới thiệu khung
(`gioi_thieu`) và phần đáp án cuối (`dap_an`). Mỗi phiếu tự sang trang mới.
