---
name: lb-vid-okela
description: LB.VID.OKELA — gõ "OKELA" là tự làm TRỌN GÓI một video dọc 9:16 về HẠ TẦNG (metro, cầu, đường vành đai, cao tốc, quy hoạch, khởi công/thông xe) ở Hà Nội (70%), TP.HCM, Hải Phòng — tự soát máy và cài thiếu, tự săn tin hot đã kiểm chứng, viết kịch bản MỞ (hook gây tò mò) – THÂN (giữ chân bằng số liệu + vòng mở) – KẾT (kêu gọi theo mục tiêu xoay vòng: tăng follow / tăng tương tác / hút data), lồng tiếng tiếng Việt, ghép ảnh thật CC, phụ đề, key text, nhạc, ảnh bìa, rồi tự đăng lên Facebook (trang cá nhân/Page), YouTube Shorts, TikTok qua Claude in Chrome — mặc định mỗi kênh một video riêng, nội dung khác nhau — và báo link + 3 gợi ý việc tiếp theo. Dùng khi người dùng gõ "OKELA", "okela", "OKELA làm video", "OKELA Hà Nội/HCM/Hải Phòng", "OKELA 3 video", "OKELA ĐĂNG", lịch tự chạy OKELA, hoặc gọi mã "LB.VID.OKELA", kể cả khi chỉ gõ đúng một chữ OKELA.
---

# LB.VID.OKELA: gõ OKELA, ra video hạ tầng đã đăng

```
K=~/.claude/skills/lb-vid-okela/scripts
SK3=~/.claude/skills/lb-vid03-edit-video/scripts
```
Người dùng gõ **OKELA** là chạy hết 7 bước dưới đây, không hỏi lại. Chỉ dừng khi: thiếu thứ phải cài mà Claude không tự cài được, cần đăng nhập mạng xã hội, hoặc lần đầu chưa biết đăng ở đâu.
**Mặc định mỗi video chỉ đăng 1 kênh** (`mot_video_mot_kenh: true` trong `~/.lbvid03/okela.json`): một lần OKELA làm **số video = số nơi đăng**, mỗi video một chủ đề khác (không trùng nhau, không trùng 30 ngày), rồi đăng mỗi video lên đúng một kênh. Lặp bước 2–7 cho từng video.
Biến thể: `OKELA Hà Nội` (ép thành phố) · `OKELA data` (ép mục tiêu) · `OKELA 3` (làm 3 video liên tiếp, mỗi video một chủ đề) · `OKELA ĐĂNG` (chỉ đăng video đã dựng).

## 1. Soát máy (≈10 giây)
```
python3 $K/kiem_tra_may.py
```
- Có dòng ❌: chạy `bash ~/.claude/skills/lb-vid-okela/cai_dat.sh` (cài ffmpeg, whisper, Python riêng, giọng edge-tts, nhạc, LB.VID03), rồi soát lại. Cần Homebrew hoặc sudo mà máy chưa có thì in đúng lệnh để người dùng tự chạy, rồi dừng.
- Giọng đọc: mặc định edge-tts (giọng Microsoft NamMinh). Máy có giọng riêng thì đặt `tts_lenh` trong `~/.lbvid03/cau_hinh.json`.
- Đọc sổ bài học: `python3 $SK3/bai_hoc.py doc`.

## 2. Chọn thành phố và mục tiêu
```
python3 $K/chon_chu_de.py chon        # -> thanh_pho, muc_tieu (follow|tuong_tac|data), cau_tim[], da_lam_30_ngay[]
```

## 3. Săn tin: làm theo `references/san_tin.md`
WebSearch các `cau_tim` trong cùng một lượt, rồi đọc bài gốc. Chấm điểm và chọn chủ đề ≥ 7/10, không trùng `da_lam_30_ngay`. Mỗi con số cần ít nhất 2 nguồn. Ghi `lam/chu_de.md`.
Tạo thư mục dự án: `D=$(python3 $K/tao_du_an.py "<ten ngan>")`, sau đó `cd "$D/lam"`.

## 4. Kịch bản: làm theo `references/cau_truc_kich_ban.md`
Viết `kich_ban.json` theo mẫu `references/kich_ban_mau.json`: 5–8 phần, MỞ → THÂN → KẾT đúng mục tiêu, tổng 120–190 chữ. Tự chấm 10 tiêu chí, đạt dưới 8 thì viết lại.
Hình: `python3 $SK3/tim_broll.py "<VN>|<EN>" broll/<ten> --nguon commons,openverse --n 10`, XEM `bang.jpg`, chỉ lấy ảnh đẹp nhất.

## 5. Dựng và kiểm tra
```
python3 $K/tao_nguon.py kich_ban.json --nhap --dung      # nháp 540p: xem lưới khung, sửa nếu thẻ chữ chồng nhau
python3 $K/tao_nguon.py kich_ban.json --dung             # 1080p + chấm 5 vòng
python3 $K/xuat_ban_dang.py ../ra/<ten>.mp4              # ../ra/dang/<ten>_10mb.mp4 (< 10 MB để tải qua Chrome)
```
Kiểm tra còn ❌ thì sửa rồi dựng lại. Lỗi "ít thay đổi thị giác" chỉ được bỏ qua khi bản thân hình đã chuyển động liên tục. Trước khi đăng phải XEM BẰNG MẮT: ảnh bìa, 8–10 khung trích, khung cuối (thanh CTA không tràn mép).

## 6. Đăng: làm theo `references/dang_bai.md`
- Soát kết nối Claude in Chrome. Thiếu thì hướng dẫn cài và kết nối. Chưa đăng nhập thì nhờ người dùng đăng nhập; tuyệt đối không tự gõ mật khẩu.
- `noi_dang` rỗng thì hỏi 1 lần đăng ở đâu và lưu lại. Từ lần sau tự đăng, không hỏi.
- Mỗi video gắn với một nơi đăng; viết caption, hashtag, ảnh bìa (`tao_bia.py`), bình luận đầu riêng cho nơi đó. Chỉ khi `mot_video_mot_kenh: false` mới đăng 1 video nhiều nơi, và khi đó **mỗi nơi phải đổi caption, hashtag, ảnh bìa, bình luận đầu.** Mẫu ở `references/ch_bv_mau.md`. Ghi tất cả vào `ra/dang/CH_BV.txt`.
- Bật nhãn nội dung AI (giọng đọc là AI).

## 7. Ghi sổ và báo cáo
```
python3 $K/chon_chu_de.py ghi "<tiêu đề>" --thanh-pho "<tp>" --muc-tieu <mt> --nguon <link báo> --link <link bài đã đăng>
```
Trả lời người dùng ngắn gọn: chủ đề và lý do chọn, link từng bài đã đăng, số liệu nào còn "dự kiến/đề xuất", đã đổi gì giữa các nơi đăng. Gửi kèm file video và ảnh bìa (SendUserFile). Kết thúc bằng **3 gợi ý việc làm tiếp** (ví dụ: làm phần 2, đăng thêm nơi khác, chạy quảng cáo tin nhắn, trả lời bình luận, cắt bản 15 giây).

## Luật cứng
- Không bịa số. Không hứa lợi nhuận hay "chắc chắn tăng giá". Hạn chót đã qua thì không kêu gọi làm việc đó.
- Chỉ dùng ảnh và nhạc CC, PD hoặc của người dùng, và ghi credit. Không dùng mặt, giọng hay logo của người hoặc kênh khác.
- Không tự nhập mật khẩu, mã OTP hay thông tin thanh toán. Không bấm chạy quảng cáo tốn tiền khi người dùng chưa nói rõ số tiền.
- Người dùng góp ý (giọng, nhạc, chữ, cách đăng): sửa ngay, rồi ghi luật vào `python3 $SK3/bai_hoc.py ghi "<luật>" --nhom <nhom>`. Luật riêng của máy (tên kênh, người liên hệ) ghi vào `~/.lbvid03/luat_rieng.md`.
