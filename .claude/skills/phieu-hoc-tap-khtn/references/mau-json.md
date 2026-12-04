# Cấu trúc file JSON của phiếu

`scripts/tao_phieu.py` đọc một file JSON và ghi file Word A4, chữ Times New Roman 12 pt.

## Khung ngoài

| Khoá | Bắt buộc | Nghĩa |
|---|---|---|
| `tieu_de` | không | Tiêu đề trang giới thiệu (chỉ hiện khi có `gioi_thieu`) |
| `chan_trang` | không | Dòng chữ nhỏ ở chân mọi trang |
| `le_cm`, `le_tren_cm` | không | Lề trái/phải và trên/dưới (mặc định 1,8 và 1,5 cm) |
| `chung.dong_tren` | không | Dòng nhỏ trên tên phiếu; script tự nối " · BÀI <số>" |
| `chung.quy_tac` | không | Câu quy tắc in nghiêng dưới câu hỏi của bài |
| `gioi_thieu` | không | Mảng khối cho trang đầu; thêm loại `muc` (tiêu đề mục) |
| `phieu` | có | Mảng phiếu, mỗi phiếu sang trang mới |
| `tieu_de_dap_an`, `dap_an` | không | Phần đáp án cuối file: mảng `{bai, ten, dong: [chuỗi]}` |

## Một phiếu

| Khoá | Nghĩa |
|---|---|
| `bai`, `ten`, `thoi_luong` | Số bài, tên in hoa, thời lượng |
| `lab`, `video` | Địa chỉ ngắn của Lab và video |
| `cau_hoi` | Câu hỏi của bài (chép đúng câu hỏi mở đầu của video) |
| `buoc` | Mảng 5 bước: `{so: 1–5, phut, ghi_chu, khoi: [...]}`; tên bước tự điền theo số |
| `tu_danh_gia` | `false` để bỏ dòng tự đánh giá |

## Các loại khối

| `loai` | Khoá | Hiện ra |
|---|---|---|
| `doan` | `chu` | Một đoạn. `**chữ**` là chữ đậm. Chỗ trống viết bằng `…………` |
| `dong` | `dau`, `so` | `so` dòng chấm chạy tới lề phải; `dau` là chữ đứng đầu dòng thứ nhất |
| `chon` | `chu`, `lua_chon` | Một dòng ô ☐ để tích |
| `bang` | `cot`, `hang`, `rong` (cm), `cao` (cm), `giua_cot_dau`, `can_trai` | Bảng; ô rỗng `""` để học sinh điền. Tổng `rong` không quá 17,4 cm |
| `luoi` | `cot`, `hang`, `o_cm`, `truc_hang`, `chu_thich` | Lưới ô để vẽ; `truc_hang` là hàng có viền dưới đậm làm trục chính |

Lưới 32 × 10 ô 0,5 cm cao 5 cm, vừa một trang cùng các bước khác. Ghi rõ trong chú thích "mỗi
ô ứng với 1 cm trên Lab".

## Ví dụ đầy đủ: phiếu Bài 5

```json
{
 "tieu_de": "PHIẾU HỌC TẬP BÀI 5 · LỚP 9A",
 "chan_trang": "Tên giáo viên · Tên trường",
 "chung": {
  "dong_tren": "KHTN 9 · Kết nối tri thức",
  "quy_tac": "Quy tắc: làm Bước ② bằng bút mực trước khi đo, không sửa lại. Đoán sai không bị trừ điểm."
 },
 "phieu": [
  {
   "bai": 5,
   "ten": "KHÚC XẠ ÁNH SÁNG",
   "thoi_luong": "45 phút",
   "lab": "…/sim/khuc-xa-bai05.html",
   "video": "youtu.be/M56ZEFJA-zY",
   "cau_hoi": "Góc tới tăng gấp 4 lần thì góc khúc xạ có tăng gấp 4 lần không?",
   "buoc": [
    {
     "so": 1,
     "phut": 5,
     "khoi": [
      {
       "loai": "doan",
       "chu": "Xem video “Định luật khúc xạ ánh sáng”, điền theo ký hiệu SGK:"
      },
      {
       "loai": "doan",
       "chu": "Góc tới **i** là góc giữa tia tới và ………………… ; góc khúc xạ **r** là góc giữa tia khúc xạ và ………………… ."
      }
     ]
    },
    {
     "so": 2,
     "phut": 5,
     "ghi_chu": "bấm “Dự đoán trước”",
     "khoi": [
      {
       "loai": "doan",
       "chu": "Không khí → thuỷ tinh (n = 1,5). Góc tới tăng gấp 4 lần: 20° → 80°. Góc khúc xạ sẽ:"
      },
      {
       "loai": "chon",
       "lua_chon": [
        "cũng tăng gấp 4 lần",
        "tăng, nhưng không gấp 4 lần",
        "không tăng"
       ]
      },
      {
       "loai": "doan",
       "chu": "Trên Lab, đặt i = 80°, kéo tia khúc xạ tới chỗ em đoán. Em đoán r ≈ ……… °"
      }
     ]
    },
    {
     "so": 3,
     "phut": 12,
     "khoi": [
      {
       "loai": "doan",
       "chu": "Không khí → thuỷ tinh. Kéo góc tới đúng các giá trị, đọc r. Hai cột cuối làm tròn 2 chữ số thập phân."
      },
      {
       "loai": "bang",
       "cot": [
        "Góc tới i",
        "Góc khúc xạ r",
        "i / r",
        "sin i / sin r"
       ],
       "rong": [
        3.6,
        4.6,
        4.6,
        4.6
       ],
       "giua_cot_dau": true,
       "hang": [
        [
         "20°",
         "",
         "",
         ""
        ],
        [
         "40°",
         "",
         "",
         ""
        ],
        [
         "60°",
         "",
         "",
         ""
        ],
        [
         "80°",
         "",
         "",
         ""
        ]
       ]
      },
      {
       "loai": "doan",
       "chu": "Giữ i = 60°, đổi chất:   Nước r = ……… °    Thuỷ tinh r = ……… °    Kim cương r = ……… °"
      }
     ]
    },
    {
     "so": 4,
     "phut": 10,
     "khoi": [
      {
       "loai": "chon",
       "chu": "a) Cột nào giữ nguyên một giá trị?",
       "lua_chon": [
        "i / r",
        "sin i / sin r"
       ]
      },
      {
       "loai": "dong",
       "dau": "b) Định luật khúc xạ (lời và biểu thức):",
       "so": 1,
       "do_dai": 55
      },
      {
       "loai": "dong",
       "so": 1
      },
      {
       "loai": "dong",
       "dau": "c) Dự đoán ở Bước ② của em đúng hay sai? Lúc đầu em đã nghĩ:",
       "so": 1,
       "do_dai": 35
      },
      {
       "loai": "dong",
       "dau": "d) Chất có chiết suất càng lớn thì tia khúc xạ lệch càng gần hay xa pháp tuyến?",
       "so": 1,
       "do_dai": 20
      }
     ]
    },
    {
     "so": 5,
     "phut": 8,
     "khoi": [
      {
       "loai": "doan",
       "chu": "Một bạn hỏi chatbot và được trả lời: **“Tỉ số giữa góc tới và góc khúc xạ luôn không đổi và bằng chiết suất của môi trường.”**"
      },
      {
       "loai": "chon",
       "chu": "Câu trả lời này:",
       "lua_chon": [
        "đúng",
        "sai"
       ]
      },
      {
       "loai": "dong",
       "dau": "Bằng chứng từ bảng ③ của em (ghi 2 dòng có số):",
       "so": 1,
       "do_dai": 45
      },
      {
       "loai": "dong",
       "dau": "Sửa lại cho đúng:",
       "so": 1,
       "do_dai": 75
      }
     ]
    }
   ]
  }
 ],
 "dap_an": [
  {
   "bai": 5,
   "ten": "Khúc xạ ánh sáng",
   "dong": [
    "② Đúng: “tăng, nhưng không gấp 4 lần”. Ở i = 80°, r ≈ 41°.",
    "③ i = 20° → r ≈ 13,2°, i/r ≈ 1,52; 40° → 25,4°, 1,58; 60° → 35,3°, 1,70; 80° → 41,0°, 1,95. Cột sin i / sin r luôn = 1,50.",
    "③ i = 60°: nước r ≈ 40,6°; thuỷ tinh 35,3°; kim cương 21,0°. ④d: chiết suất càng lớn, tia khúc xạ càng gần pháp tuyến.",
    "④b: Tia khúc xạ nằm trong mặt phẳng tới, ở bên kia pháp tuyến; sin i / sin r = n (hằng số với hai môi trường đã cho).",
    "⑤ Sai. Mức 2 khi dẫn được hai giá trị i/r khác nhau, ví dụ 1,52 (i = 20°) và 1,95 (i = 80°); câu đúng: sin i / sin r không đổi."
   ]
  }
 ]
}
```
