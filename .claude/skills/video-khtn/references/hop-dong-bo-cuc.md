# Hợp đồng bố cục

Mọi cảnh trong bộ video tuân theo đúng bản này. Đây là chỗ ngăn được nhiều lỗi
nhất mà không tốn vòng render nào.

Khung Manim mặc định: x từ −7,11 đến 7,11; y từ −4,0 đến 4,0.

```
  y=4.0 ┌──────────────────────────────────────────────┐
        │ [nhãn cảnh]                    [cột số đo]   │
  y=3.2 │                                ┌───────────┐ │
        │                                │ i = 60,0° │ │
        │            VÙNG HÌNH           │ r = 40,6° │ │
        │                                └───────────┘ │
        │                                              │
 y=-2.55├──────────────────────────────────────────────┤
        │          DẢI ĐÁY (để trống)                  │
  y=-4.0└──────────────────────────────────────────────┘
        x=-7.11        x=2.4                      x=7.11
```

## 1. Vùng dành riêng — hình không được lấn vào

| Vùng | Toạ độ | Dùng cho |
|---|---|---|
| Nhãn cảnh | góc trái trên, cách mép 0,40 | `"03 · Vì sao đổi hướng"` |
| Dải đáy | y từ −4,0 đến −2,55 (cao 1,45, sát đáy) | để trống; xem mục *Dời hình ở bản đăng* |
| Cột số đo | x từ 2,6 đến 7,0 | số đo góc, chiết suất, mọi con số cập nhật |

**Cảnh nào có số đo cập nhật thì hình không được vượt quá x = 2,4.** Khoảng
2,4–2,6 là lề trống.

Cảnh không có số đo thì hình được dùng cả bề ngang, nhưng dải đáy và nhãn
cảnh vẫn là vùng cấm.

Toạ độ trong hợp đồng này là toạ độ lúc dựng. Video đăng không có phụ đề trên hình
(phụ đề là `.srt` của YouTube); dải đáy là chỗ dải phụ đề cũ, giờ để trống.

### Dời hình ở bản đăng

Dải đáy để trống thì vùng hình lệch lên trên và khung trông nặng đầu. **Phải cân
lại khung hình**: ở bản đăng, hình, nhãn và cột số đo dời xuống 0,6 cho cân giữa
phần khung còn lại; nhãn cảnh giữ nguyên ở góc. Mọi vật đều phải dời cùng một
khoảng đó, kể cả vật dựng riêng từng bước (tia vẽ dần, lớp làm đậm); sót một vật
thì nó lệch khỏi hình 0,6. Không dời camera thêm: hai cách cộng dồn thì hình quá
thấp. Sau khi dời, hình thấp nhất ở y = −3,15; phần −4,0 đến −3,15 để trống, phụ đề
YouTube hiện đè lên phần này khi người xem bật.
Quầng tím của nền đặt đúng giữa khung (tâm y = 0). Khung tĩnh bước 4 là hình đã dời.

## 2. Quy tắc nhãn

1. **Số đo góc không bao giờ đặt cạnh cung góc.** Đặt vào cột phải, dùng màu
   trùng với màu cung để nối. Đặt theo đường phân giác của góc thì nhãn rơi
   đúng lên cung hoặc lên tia — với góc 45° và nhãn rộng 1,5 đơn vị thì không
   có bán kính nào thoát được.
2. **Mọi nhãn nằm trên vùng có hình đều phải có nền đen mờ** (0,5–0,6).
3. **Không đặt khối chữ gần mép vào một toạ độ đoán.** Căn nó theo mép trái/phải
   với lề ≥ 0,30 rồi dời theo trục đứng. Khối chữ tiếng
   Việt rộng hơn ước lượng theo số ký tự — ước bằng mắt là tràn khung.
4. **Nhãn xa thì dùng đường chỉ dẫn**, đừng kéo nhãn lại gần cho vừa.
5. **Một cột chữ không được chạm dải đáy.** Quá 6–7 dòng thì chia hai nhịp:
   hiện khối một, chờ, làm mờ khối một, hiện khối hai. Đừng thu nhỏ chữ cho
   vừa — xuống dưới sàn 28 là hỏng.
6. **Câu nhịp nói nội dung bài, không nói thao tác dựng hình.** "Vẽ lại con mắt",
   "Bỏ cốc nước đi" là chỉ dẫn dàn dựng, không phải nội dung học.
7. Hai nhãn không được chồng nhau.

## 3. Thứ tự lớp và che khuất

Nhóm lỗi hay gặp nhất. Vẽ theo đúng thứ tự này:

```
môi trường (nền màu) → mặt phân cách → vật → tia sáng → pháp tuyến → nhãn
```

- **Nhãn luôn vẽ sau cùng.** Thêm một hoạ tiết phủ toàn khung (mặt sóng, lưới)
  thì phải đưa nhãn cảnh lên lớp trên cùng lại, nếu không nó bị gạch ngang.
- **Vùng tô phải cắt theo vật chứa nó.** Nước không được vẽ quá mép cốc, không
  được vẽ quá mặt nước.
- **Vật không được vượt khỏi vùng chứa nó.** Ống hút phải nằm trong lòng cốc.
- **Vật màu nhạt trên nền nhạt thì biến mất.** Đổi màu hoặc đổi thứ tự lớp,
  đừng để người xem tự đoán.
- Vẽ sau không có nghĩa là quan trọng hơn. Nếu một vật mới che mất vật đang là
  trọng tâm thì đặt nó ra sau, hoặc dời nó đi.

## 4. Hai cảnh vẽ cùng một vật

Phải lấy toạ độ từ **cùng một module**, không cảnh nào tự tính lại. Nếu cảnh 6
vẽ lại cái cốc của cảnh 1 thì cả hai lấy toạ độ cốc từ cùng một module.

Nếu hai cảnh buộc phải vẽ cùng một vật ở hai trạng thái khác nhau (ví dụ ống
hút vẽ chạm đáy ở cảnh mở đầu, nhưng vẽ đúng vị trí ảnh ở cảnh dựng hình tia
sáng) thì **ghi vào NOTES.md**, và cho người xem thấy nó đổi — làm một
chuyển động biến đổi có chủ ý, đừng để nó lặng lẽ khác đi giữa hai cảnh.
