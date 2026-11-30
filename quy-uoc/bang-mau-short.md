# Bảng màu của video ngắn (Shorts)

Bảng màu riêng cho các short dựng bằng skill `short-video-khtn`, tách khỏi
`bang-mau.md` của `chung/` và của từng chương (bảng của video dài `video-khtn` và simulator).
Short không dùng chung bảng màu với video dài.

Code của mỗi short chép màu từ bảng này.

## Luật

1. Short theo phong cách riêng: cảnh ban ngày nhiều màu, nét mềm, gradient, chữ
   đậm viền xanh than mỏng và bóng đổ. Không theo quy ước nền tối của `video-khtn`.
2. **Màu của một đại lượng là duy nhất trong mọi short.** Tia, góc tới i, góc khúc
   xạ r, góc tới hạn giữ cùng giá trị với bộ video dài (mục *Màu đại lượng*), để học
   sinh xem short rồi xem video dài vẫn nhận ra. Các màu này ghi lại ở đây, không
   tra sang `anh-sang/bang-mau.md`.
3. Màu dùng ở hai short trở lên ghi phạm vi `chung`. Màu chỉ một short dùng ghi tên
   thư mục short đó.
4. Một tên hằng chỉ có một màu. Thêm màu mới: thêm dòng vào bảng trước, rồi mới
   dùng trong code.
5. Màu nhấn chữ tối đa hai màu trong một short (skill `short-video-khtn` mục 5).

## Màu đại lượng (giữ như bộ video dài)

| Hằng | Màu | Dùng cho | Phạm vi |
|---|---|---|---|
| `MAU_TIA` | `#FFD166` | tia sáng | chung |
| `MAU_GOC_I` | `#F4A261` | góc tới i, huy hiệu số đo i | chung |
| `MAU_GOC_R` | `#2EC4B6` | góc khúc xạ r, huy hiệu số đo r | chung |
| `MAU_GOC_TOI_HAN` | `#9AA5B8` | vạch góc tới hạn, nét đứt | chung |
| `MAU_MAT_TROI` | `#FFD166` | mặt trời, cùng màu tia | chung |

## Màu cảnh

| Hằng | Màu | Dùng cho | Phạm vi |
|---|---|---|---|
| `MAU_NEN` | `#0B1020` | nền phía sau mọi lớp; bóng đổ | chung |
| `MAU_TROI_TREN` | `#2F80ED` | trời ban ngày, phía trên (gradient) | chung |
| `MAU_TROI_DUOI` | `#A8DBFF` | trời sát chân trời (gradient) | chung |
| `MAU_NUOC_NONG` | `#2BB3E0` | nước sát mặt (gradient) | chung |
| `MAU_NUOC_SAU` | `#0A2F5C` | nước sâu (gradient) | chung |
| `MAU_CAT_DAY_HO` | `#E3C27D` | cát đáy hồ | chung |
| `MAU_SOI` | `#8A8F98`, `#B5A48B`, `#6F7C6A` | sỏi (ba sắc, chọn ngẫu nhiên) | chung |
| `MAU_RONG` | `#2FBF71` | rong; lá sáng/tối pha từ màu này | chung |
| `MAU_CAY` | `#1F7A4D` | cây, bờ cỏ | chung |
| `MAU_GUONG_NUOC` | `#1E5A85` | vùng phản xạ toàn phần ở góc nhìn của cá | bai06-short-cua-so-snell |
| `MAU_MAT_GUONG` | `#DDE6F0` | đoạn mặt nước phản xạ toàn phần ở mặt cắt | bai06-short-cua-so-snell |

## Nhân vật

| Hằng | Màu | Dùng cho | Phạm vi |
|---|---|---|---|
| `MAU_CA` | `#FF7AA2` | thân cá nhân vật (hồng san hô; không dùng cam vì trùng `MAU_GOC_I`) | bai06-short-cua-so-snell |
| `MAU_BUNG_CA` | `#FFE3EC` | bụng cá | bai06-short-cua-so-snell |

## Chữ và nhận diện series

| Hằng | Màu | Dùng cho | Phạm vi |
|---|---|---|---|
| `MAU_CHU_TRANG` | `#FFFFFF` | chữ hook, phụ đề, nhãn | chung |
| `MAU_NHAN_VANG` | `#FFE14D` | màu nhấn từ khoá; cửa sổ trời trên mặt nước | chung |
| `MAU_NHAN_SERIES` | `#FF5D8F` | thẻ tên series | chung |
| `MAU_VIEN_CHU` | `#0E2240` | viền chữ (xanh than, không đen tuyền) | chung |
