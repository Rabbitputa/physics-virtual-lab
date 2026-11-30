---
name: "short-video-khtn"
description: "Dựng video dọc ngắn (YouTube Shorts, TikTok, Reels) dưới 60s cho một bài KHTN THCS bằng Manim, theo cùng quy trình với skill video-khtn: kịch bản bấm giây, khung 9:16, hook, phụ đề, vùng an toàn, vòng lặp, series; dừng lại cho người duyệt ở kịch bản, khung tĩnh và lời đọc. Dùng khi người dùng muốn làm Shorts, TikTok, Reels, video dọc hoặc video ngắn cho một bài trong chương trình."
---

# Video ngắn dạng dọc (Shorts / TikTok / Reels)

Skill này bổ sung cho skill `video-khtn` (video dài dựng bằng Manim). Phần kỹ thuật dựng chuyển động (phong cách, easing, quy ước màu, xuất file) vẫn theo skill `video-khtn`. Riêng các quy tắc về **khung hình, thời lượng, nhịp, chữ và cấu trúc** thì skill này được ưu tiên.

Quy trình bên dưới đi theo đúng các bước của `video-khtn`; chỗ nào khác thì ghi rõ. Quy
tắc của video ngắn ở phần *Quy tắc video ngắn* (mục 1–10), các bước trỏ về đó theo số mục.

## Hỏi trước khi làm bất cứ việc gì

1. **Bài nào, ý nào.** Một short chỉ chứa một ý (mục 3). Người dùng chưa nói ý nào thì
   đề xuất vài ý lấy từ plan của video dài của bài, để người dùng chọn.
2. **Dùng lại video dài hay dựng mới.** Bài đã có video dài thì dùng lại module vật lý và
   code vẽ của bài đó, nhưng dựng lại cảnh ở khung dọc. Không cắt khung 16:9 thành 9:16:
   bố cục 16:9 không nằm được trong vùng an toàn của khung dọc (mục 2).
3. **Series và số tập** (mục 8), nếu short thuộc một series.

## Cấu trúc thư mục

Mỗi short là một dự án riêng, cùng cấp với dự án video dài: `video/baiNN-short-<ten>/`.
`NN` là số bài trong SGK. Bên trong giống hệt dự án của `video-khtn` (`plan.md`,
`NOTES.md`, `NOTES-soat.md`, `scripts/`, `khung-chinh/`, `output/`, `thu-am/`, `media/`,
`log/`, `nhap/`), nên các quy tắc đường dẫn của `video-khtn` dùng nguyên:

- script của short chạy từ thư mục short, script chung chạy từ gốc dự án;
- module vật lý của video dài nạp từ `video/baiNN-<ten>/scripts/`, không chép sang.

Thêm một file: `kich-ban.md` (kịch bản bấm giây, mục 9).

## Quy trình

Bảy bước, như `video-khtn`. Bước 2 và bước 4 **dừng lại chờ người duyệt**, không tự đi
tiếp. Lồng tiếng có mốc dừng thứ ba: duyệt lời đọc trước khi gọi API đọc. Bước 7 (bản
1080×1920 cuối) chỉ chạy khi người dùng đồng ý.

### Bước 1 — Rút checklist cho một ý

Bài đã có video dài thì lấy checklist bước 1 của video đó (trong `plan.md` của bài), chỉ
giữ các mục thuộc ý đã chọn. Chưa có thì rút từ sách giáo viên theo
`video-khtn/references/checklist-chuong-trinh.md`, cũng chỉ cho một ý.

Checklist này là căn cứ cho câu kiến thức ở 35–42s (mục 3) và cho mục 7: câu đó phải
khớp sách, đơn giản hóa được nhưng không sai.

### Bước 2 — Viết kịch bản bấm giây và plan, rồi DỪNG

`kich-ban.md` là bảng theo mục 9: thời điểm, hình ảnh/chuyển động, lời thoại, chữ trên
màn hình, âm thanh. Bảng chia theo khung thời gian của mục 3. Mỗi dòng ghi rõ **đại lượng
nào biến thiên, từ giá trị nào đến giá trị nào**, như cảnh trong `video-khtn`.

`plan.md` có đủ:

- Hook ở 0–2s, câu hỏi "Vì sao?", câu kiến thức duy nhất, câu kết hoặc cách nối vòng lặp
  (mục 3).
- Số từ của lời thoại và thời lượng ước theo mục 4, tổng so với mục 1.
- Dòng nào của kịch bản phủ mục nào của checklist bước 1.
- Cảnh báo an toàn nếu ý đó có thí nghiệm nguy hiểm (mục 7).
- Nhãn bài học ở góc, tên series và số tập, khung bìa dự kiến (mục 7, 8).
- **Kết quả rà soát sổ ký hiệu**, như `video-khtn` bước 2. Có trùng lặp thì đưa nguyên
  danh sách vào plan và báo người dùng, không tự xử lý.
- Các quyết định ở phần *Quyết định phải chốt ở bước 2*.

Ghi `kich-ban.md` và `plan.md` vào thư mục short, đưa cho người dùng và **đợi duyệt**.
Không viết code trước khi có duyệt.

### Bước 3 — Module vật lý, kiểm bất biến

Như `video-khtn` bước 3. Bài đã có module vật lý thì import nó, không tính lại. Kiểm bằng
code các bất biến mà short dùng, thêm một điều kiện: chữ và vật chính nằm trong vùng giữa
của khung dọc (mục 2). Không đạt thì không render.

### Bước 4 — Khung tĩnh 1080×1920, rồi DỪNG

Như `video-khtn` bước 4, nhưng ở khung dọc:

- Khung hình của short đặt 1080×1920.
- Ba khung cho mỗi khoảng thời gian của mục 3, cộng khung bìa đề xuất. Mọi khung của short
  ghép vào **một** contact sheet.
- Trên khung duyệt, vẽ thêm viền vùng bị che (trên 12%, dưới 25%, phải 15%, mục 2) để người
  duyệt thấy chữ có lọt vào đó không. Bản xuất thì không có viền này.

**Đợi duyệt.** Sau mốc này không sửa bố cục nữa.

### Bước 5 — Dựng animation

Như `video-khtn` bước 5: nháp duyệt nhịp ở 60 hình/giây.
Soát nhịp theo mục 3: không có khoảng 3s nào hình đứng yên.

### Bước 6 — Soát, ghép, lồng tiếng

1. Soát theo checklist bước 1 và checklist trước khi xuất ở mục 10. Ghi mục chưa đạt vào
   `NOTES-soat.md`.
2. Ghép và xuất `NOTES.md`, như `video-khtn` bước 6.
3. Lồng tiếng theo `video-khtn/references/loi-doc.md`: viết lời đọc (dừng duyệt), đọc
   Gemini, nhịp hình theo giọng, ghép tiếng và nhạc, bản 480p cho người dùng nghe. Khác
   video dài ở hai chỗ:
   - Lời đọc theo mục 4 (2,5–3 từ/giây, câu đầu là hook). Lời thoại trong kịch bản đã
     duyệt ở bước 2 là bản nháp của lời đọc.
   - Phụ đề **nằm trên hình** (mục 5), không tách ra `.srt` như video dài. Phụ đề theo
     cụm 2–4 từ của lời đọc, đặt nhịp theo `nhip-giong.json` như bản không phụ đề của video dài.
4. Âm thanh theo mục 6: hiệu ứng chuyển cảnh, giọng to hơn nhạc.

### Bước 7 — Chốt short

Chỉ khi đủ ba điều kiện: mọi khung đã được người dùng kiểm, đã có giọng đọc, và người dùng
đồng ý render bản cuối. Thiếu điều kiện nào thì nói rõ và **hỏi trước**.

1. Render bản cuối 1080×1920 ở fps đã chốt (mục 1), ghép tiếng và nhạc như `video-khtn`
   bước 7.
2. Đổi bản vừa ghép thành `output/<ten>-short.mp4`.
3. Watermark: mục 1 yêu cầu bản không có watermark của nền tảng. Gắn watermark kênh bằng
   `scripts/them_watermark.py` hay không thì hỏi người dùng.
4. Xoá output cũ của chính short đó (liệt kê trước khi xoá), như `video-khtn` bước 7.
5. Viết caption 1–2 câu có câu hỏi và 3–5 hashtag (mục 9) vào `NOTES-soat.md`.
6. Kiểm đủ sản phẩm bàn giao ở mục 9.

Skill này không tự đăng. Người dùng đăng tay lên từng nền tảng.

## Sửa short khi người dùng gửi ảnh khung

Theo mục *Sửa video khi người dùng gửi ảnh khung* của `video-khtn`, ở khung 1080×1920.
Short đã lồng tiếng thì làm lại nhịp và ghép.

## Quyết định phải chốt ở bước 2

1. **Quy ước hình.** Mặc định giống video dài của cùng bài học, để short và video dài nhìn
   cùng một bộ (`video-khtn/references/quy-uoc-hinh.md`, `bang-mau.md` của `quy-uoc/chung/` và `quy-uoc/<chương>/`).
2. **Một ý hay hai phần.** Nội dung cần hơn 60s hoặc cần hai khái niệm thì tách phần 1 /
   phần 2 (mục 1, 3, 8).
3. **Fps:** 30, hoặc 60 nếu có chuyển động nhanh (mục 1).
4. **Lồng tiếng.** Mặc định giọng máy Gemini như video dài (cần `GEMINI_API_KEY` của
   người dùng), hoặc thu giọng người.

## Tài liệu tham chiếu

Dùng tài liệu của `video-khtn`:

| File | Đọc khi nào |
|---|---|
| `video-khtn/references/checklist-chuong-trinh.md` | Bước 1, khi bài chưa có video dài |
| `video-khtn/references/ke-chuyen.md`; `quy-uoc/chung/mo-hinh.md`, `quy-uoc/<chương>/mo-hinh.md` (gốc dự án) | Trước bước 2 |
| `ky-hieu.md`, `bang-mau.md` của `quy-uoc/chung/` và `quy-uoc/<chương>/` (gốc dự án; chương của bài tra ở `quy-uoc/chuong.md`); `quy-uoc/bang-mau-short.md` | Bước 2 |
| `video-khtn/references/hop-dong-bo-cuc.md` | Bước 4; vùng an toàn của mục 2 được ưu tiên hơn |
| `video-khtn/references/loi-doc.md` | Bước 6 |

# Quy tắc video ngắn

## 1. Thông số kỹ thuật
- Tỉ lệ **9:16**, độ phân giải 1080×1920, 30fps (dùng 60fps nếu có chuyển động nhanh).
- Thời lượng mục tiêu **20–45s**, tối đa 60s. Nếu nội dung cần hơn 60s thì tách thành phần 1 / phần 2, không kéo dài.
- Xuất **bản sạch, không watermark** cho từng nền tảng. Video có logo TikTok đăng lên YouTube hoặc Reels thường bị giảm tiếp cận.

## 2. Vùng an toàn
Giao diện nền tảng sẽ che một phần màn hình. Số liệu dưới đây là ước lượng và có thể thay đổi theo nền tảng:
- **Trên cùng ~12%**: thanh tìm kiếm, tab.
- **Dưới cùng ~25%**: caption, tên kênh, nhạc.
- **Bên phải ~15%**: nút like, bình luận, chia sẻ.
- Nội dung chính, chữ và đường đi tia hoặc vật chính đặt trong **vùng giữa**. Không đặt chữ quan trọng sát mép.

## 3. Cấu trúc giữ chân người xem (mẫu 45s)
| Thời điểm | Nội dung |
|---|---|
| 0–2s | **Hook**: hiện tượng lạ hoặc kết quả bất ngờ ngay khung đầu, kèm chữ to dạng câu hỏi. Không chào hỏi, không intro, không logo. |
| 2–6s | Câu hỏi "Vì sao?". Có thể dừng 1s cho người xem tự đoán. |
| 6–35s | Giải thích bằng chuyển động. Mỗi 2–3s có một thay đổi hình ảnh (cắt cảnh, zoom, vật chuyển động). |
| 35–42s | Chốt **một câu kiến thức** duy nhất. |
| 42–45s | Câu hỏi kêu gọi bình luận, hoặc cảnh cuối nối khớp với cảnh đầu để tạo **vòng lặp**. |

Nguyên tắc:
- **Một video chỉ chứa một ý.** Thấy phải giải thích hai khái niệm là phải tách video.
- Đưa phần thú vị nhất lên trước, giải thích sau.
- Có thể gây tò mò bằng cách hé lộ dần, nhưng phải trả lời đúng điều hook đã hứa. Không câu view bằng nội dung sai.

## 4. Lời thoại
- Tốc độ khoảng **2,5–3 từ mỗi giây**. Video 45s tương đương khoảng 110–130 từ. Viết xong phải đọc bấm giờ.
- Giọng kể chuyện, câu ngắn, xưng hô thân thiện. Tránh văn sách giáo khoa và thuật ngữ chưa giải thích.
- Câu đầu tiên của lời thoại chính là hook, không mở bằng câu dẫn.

## 5. Chữ trên màn hình và phụ đề
- **Phụ đề luôn có**, vì nhiều người xem không bật tiếng. Video phải hiểu được khi tắt âm thanh.
- Phụ đề xuất hiện theo cụm 2–4 từ, khớp nhịp đọc, chữ đậm, có viền hoặc nền để đọc được trên mọi phông.
- Chữ tiêu đề và hook đủ to để đọc được trên điện thoại (khoảng ≥ 60px ở khung 1080 ngang). Mỗi khung tối đa khoảng 7 từ.
- Từ khóa quan trọng thì đổi màu, không dùng quá 2 màu nhấn.

## 6. Âm thanh
- Có nhạc nền nhẹ và hiệu ứng âm thanh (whoosh, pop) ở các điểm chuyển cảnh để giữ nhịp.
- Chỉ dùng nhạc có bản quyền phù hợp hoặc nhạc miễn phí bản quyền. Nhạc trend nên thêm trực tiếp trong app khi đăng, không gắn sẵn vào file xuất.
- Giọng đọc luôn to hơn nhạc rõ ràng.

## 7. Nội dung giáo dục
- Kiến thức phải chính xác. Có thể đơn giản hóa nhưng không được sai. Nếu đơn giản hóa thì không khẳng định điều sai, ví dụ chỉ nói "gần như" thay vì "hoàn toàn".
- Gắn nhãn bài học nhỏ ở góc trong vùng an toàn, ví dụ "KHTN 9 – Khúc xạ ánh sáng".
- Thí nghiệm có nguy cơ (lửa, hội tụ ánh nắng, điện, hóa chất) thì phải có cảnh báo trên màn hình, không khuyến khích bắt chước.

## 8. Series và nhận diện
- Tên series kèm số tập, ví dụ "Ảo thuật ánh sáng #3". Giữ nhất quán phông chữ, bảng màu, nhạc hiệu ngắn và giọng đọc giữa các tập.
- Chọn sẵn một **khung bìa** (cover frame) có chữ to và hình rõ để làm ảnh đại diện trên lưới video của kênh.
- Phần 1 kết bằng lời hẹn phần 2, phần 2 mở bằng tóm tắt 2 giây.

## 9. Sản phẩm bàn giao cho mỗi clip
1. **Kịch bản bấm giây**: bảng gồm thời điểm, hình ảnh/chuyển động, lời thoại, chữ trên màn hình, âm thanh.
2. Video 9:16 bản sạch, không watermark.
3. File phụ đề .srt (nếu cần).
4. Caption đăng kèm (1–2 câu, có câu hỏi) và 3–5 hashtag.
5. Khung bìa đề xuất.

## 10. Checklist trước khi xuất
- [ ] 2 giây đầu đã có hiện tượng hoặc câu hỏi gây tò mò.
- [ ] Tổng thời lượng ≤ 60s, mục tiêu 20–45s.
- [ ] Không có chữ hay vật quan trọng nằm ngoài vùng an toàn.
- [ ] Tắt tiếng vẫn hiểu được nhờ phụ đề.
- [ ] Không có khoảng 3s nào hình đứng yên.
- [ ] Chỉ một ý kiến thức, và ý đó chính xác.
- [ ] Có câu hỏi kết hoặc vòng lặp.
- [ ] Nhạc hợp lệ, không watermark.