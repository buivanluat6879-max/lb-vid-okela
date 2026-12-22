# Săn tin hạ tầng: tìm, kiểm chứng, chấm điểm

## Thành phố
`python3 scripts/chon_chu_de.py chon` bốc thăm theo tỉ lệ trong `~/.lbvid03/okela.json`: mặc định Hà Nội 70%, TP.HCM 20%, Hải Phòng 10%. Lệnh này trả về sẵn danh sách câu tìm và những chủ đề đã làm trong 30 ngày qua (không làm lại).

## Tìm
- Chạy WebSearch cho 4–6 câu tìm trong cùng một lượt, chế độ `standard`. Kết quả mỏng hoặc cũ thì chạy lại 1–2 câu ở chế độ `extended`.
- Ưu tiên tin trong **7 ngày** gần nhất, tối đa 30 ngày.
- Nguồn tin cậy: vnexpress.net, tuoitre.vn, thanhnien.vn, dantri.com.vn, vietnamnet.vn, laodong.vn, baochinhphu.vn, hanoimoi.vn, cổng thông tin UBND thành phố, báo Xây dựng, báo Giao thông. Không lấy tin chỉ có trên mạng xã hội.
- Đọc bài gốc (dùng WebFetch hoặc agent web-fetch) để lấy số liệu: chiều dài, vốn, số ga hoặc làn, mốc khởi công và thông xe, phường xã đi qua.

## Kiểm chứng
- Mỗi con số đưa vào lời phải có ít nhất 2 nguồn, hoặc 1 nguồn chính thống (Chính phủ, UBND, Sở).
- Tin "đề xuất", "lấy ý kiến", "dự kiến" thì lời phải giữ đúng các chữ đó.
- Có hạn chót (lấy ý kiến, đấu giá…) thì so với ngày hôm nay: đã qua hạn thì không kêu gọi làm việc đó nữa.

## Chấm điểm (chọn chủ đề cao điểm nhất, ≥ 7/10)
| Tiêu chí | Điểm |
|---|---|
| Mới (≤ 3 ngày: 2 · ≤ 7 ngày: 1) | 0–2 |
| Gần người xem: đi lại hằng ngày, giá nhà, tên phường xã cụ thể | 0–2 |
| Có con số mạnh (vốn nghìn tỷ, số ga, km, phút tiết kiệm) | 0–2 |
| Có hình đẹp tìm được (ảnh thật CC hoặc phối cảnh công khai) | 0–2 |
| Gây tranh luận hoặc tò mò (đề xuất mới, thay đổi, chậm tiến độ) | 0–2 |

Ghi lựa chọn vào `lam/chu_de.md`: tiêu đề, 3–5 số liệu kèm nguồn (link), góc kể, mục tiêu kết.

## Hình
- `python3 ~/.claude/skills/lb-vid03-edit-video/scripts/tim_broll.py "<tiếng Việt>|<English>" lam/broll/<ten> --nguon commons,openverse --n 10`, rồi XEM `bang.jpg` và chỉ chọn ảnh đẹp nhất (trời xanh, nắng, đêm rực đèn, góc cao). Thiếu ảnh đẹp thì dùng ảnh rộng của thành phố cùng thẻ chữ, không lấp chỗ trống bằng ảnh xấu.
- KHÔNG tải ảnh có bản quyền từ báo về dựng (chỉ dùng CC, PD, ảnh của người dùng). Ghi credit tác giả và giấy phép trong caption.
- Có thể tạo ảnh minh hoạ bằng AI nếu máy có công cụ (Google Flow, Gemini…). Ảnh AI phải ghi "ảnh minh hoạ" và bật nhãn AI khi đăng.
