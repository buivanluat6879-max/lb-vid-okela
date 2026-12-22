# Cấu trúc kịch bản OKELA: MỞ, THÂN, KẾT

Video dọc 45–75 giây, 5–8 phần. Mỗi phần là 1 ý, có 1–3 câu lời và 1–3 hình. Giọng người trong nghề: nói thẳng, có con số, xưng "mình", gọi người xem là "bạn".

## 1. MỞ (0–5 giây): kéo người xem dừng lướt
Chọn 1 trong 6 công thức, câu đầu ≤ 14 chữ:
| Công thức | Ví dụ |
|---|---|
| Con số sốc | "28 nhà ga metro vừa được Hà Nội chọn làm trước." |
| Câu hỏi về chính người xem | "Nhà bạn có nằm trong bán kính 1 km của ga metro này không?" |
| Mâu thuẫn | "Cầu chưa khởi công, giá đất hai đầu cầu đã chạy trước." |
| Mốc thời gian gấp | "Chỉ còn 9 ngày nữa là thông xe đoạn này." |
| Tiết lộ | "Có một chi tiết trong hồ sơ quy hoạch ít ai để ý." |
| So sánh | "Đi từ đây vào trung tâm sẽ chỉ còn 15 phút, thay vì 50." |

Câu thứ 2 hứa trước phần thưởng nếu xem tiếp: "…và xem đến cuối để biết ga nào làm trước." Hook trên ảnh bìa (kicker + 2 dòng) phải khớp đúng câu đầu.

## 2. THÂN (giữ chân): 3–5 ý, mỗi ý 6–12 giây
- Mỗi ý gồm sự thật, một con số và hệ quả với người xem (đi lại, giá nhà, việc làm).
- Cài vòng mở: "nhưng điều thứ ba mới đáng chú ý", "chỗ này nhiều người hiểu nhầm".
- Cứ 5 giây phải có 1 thay đổi trên hình: đổi ảnh, thẻ số chạy (`dem_so`), chữ đập (`dap`), chữ xếp tầng (`xep_chu`).
- Số liệu lấy từ ít nhất 2 nguồn báo chính thống. Số nào chưa chắc thì nói "dự kiến", "theo đề xuất".
- Không hứa lợi nhuận, không nói "chắc chắn tăng giá". Được nói "khu vực thường được thị trường chú ý sớm".

## 3. KẾT (5–10 giây): kêu gọi hành động theo MỤC TIÊU của lần này
`chon_chu_de.py` xoay vòng mục tiêu: follow → tuong_tac → data.
| Mục tiêu | Câu kết lời | Thanh CTA (≤ 28 ký tự) | Bình luận ghim |
|---|---|---|---|
| **follow** | "Theo dõi kênh để không bỏ lỡ tuyến tiếp theo, phần 2 mình soi kỹ ga gần nhà bạn." | THEO DÕI ĐỂ XEM PHẦN 2 | Nhắc phần 2 + câu hỏi |
| **tuong_tac** | "Bạn chọn A hay B? Bình luận một chữ thôi: A hoặc B." | BÌNH LUẬN A HAY B? | Câu hỏi tranh luận + bình luận mồi |
| **data** | "Bình luận chữ 'GA' hoặc nhắn tin, mình gửi bản đồ chi tiết miễn phí." (có `lien_he` thì đọc tên, số 2 lần) | INBOX NHẬN BẢN ĐỒ | Tài liệu tặng + "nhắn tin ngay" |

Câu cuối luôn có chữ "bạn" và một động từ (theo dõi, bình luận, nhắn).

## 4. Ghi vào `lam/kich_ban.json`
Xem mẫu `kich_ban_mau.json`. Hình mỗi phần là ảnh thật trong `lam/broll/...` (`{"anh": "...", "chuyen_dong": "vao|ra|trai|phai"}`). Nếu có video CC đẹp thì dùng `{"file": "...", "t0":.., "t1":..}`.
- `doc`: số và từ tiếng nước ngoài viết theo âm đọc ("hai mươi tám", "Ô sân Pắc", "Mê trô").
- `chu`: chữ hiển thị (số viết bằng chữ số).
- `ke_hoach.hook`: kicker ≤ 22 ký tự, mỗi dòng ≤ 16 ký tự, không dùng "~".
- `ke_hoach.chu_dong`: 5–8 thẻ, neo `khi_noi` bằng đúng 2–4 chữ có trong `chu`.
- `ke_hoach.cta.text`: theo bảng trên. `logo`: false, trừ khi máy có logo riêng.

## 5. Tự chấm trước khi dựng (đạt ≥ 8/10 mới dựng)
1. Câu đầu có số, câu hỏi hoặc mâu thuẫn. 2. Hook bìa khớp câu đầu. 3. Có ≥ 3 con số cụ thể. 4. Có ≥ 1 vòng mở. 5. Mỗi ý có hệ quả với người xem. 6. Có ≥ 2 nguồn. 7. Không hứa lợi nhuận. 8. Kết đúng mục tiêu. 9. Tổng lời 120–190 chữ (khoảng 45–75 giây). 10. Có câu hỏi để người xem bình luận.
