# LB.VID.OKELA: gõ OKELA, có video hạ tầng đã đăng

Skill cho **Claude Code**. Chỉ cần gõ `OKELA`, Claude tự làm hết từ A tới Z:

1. **Soát máy**: thiếu ffmpeg, Whisper, giọng đọc hay nhạc thì tự cài hoặc chỉ đúng lệnh cài.
2. **Săn tin hạ tầng hot** (metro, cầu, vành đai, cao tốc, quy hoạch, khởi công, thông xe). Hà Nội chiếm 70%, TP.HCM 20%, Hải Phòng 10%. Số liệu kiểm chứng bằng ít nhất 2 nguồn báo và không lặp chủ đề đã làm.
3. **Viết kịch bản MỞ – THÂN – KẾT**:
   - MỞ: hook bằng con số sốc, câu hỏi hoặc mâu thuẫn để người xem dừng lướt.
   - THÂN: số liệu, hệ quả với người xem và vòng mở để giữ chân.
   - KẾT: kêu gọi hành động theo mục tiêu xoay vòng: tăng follow, tăng tương tác hoặc hút data (inbox, số điện thoại).
4. **Dựng video dọc 9:16**: lồng tiếng Việt, ảnh thật giấy phép mở (Wikimedia Commons, Openverse), phụ đề karaoke, key text động, nhạc thật CC, ảnh bìa có hook, tự chấm 5 vòng.
5. **Tự đăng** lên Facebook (trang cá nhân hoặc Page), YouTube Shorts, TikTok qua tiện ích Claude in Chrome. Mỗi nơi có caption, hashtag và ảnh bìa khác nhau.
6. **Báo link** từng bài và gợi ý 3 việc làm tiếp.

## Cài đặt (một lần)
```bash
git clone https://github.com/buivanluat6879-max/lb-vid-okela.git
bash lb-vid-okela/cai_dat.sh
```
- macOS cần [Homebrew](https://brew.sh). Ubuntu/Debian cần sudo. Windows dùng WSL (Ubuntu).
- Lệnh cài tự kéo theo nền tảng dựng [LB.VID03. EDIT VIDEO](https://github.com/buivanluat6879-max/lb-vid03-edit-video).
- Để tự đăng bài: cài tiện ích **Claude in Chrome** (https://claude.ai/chrome), rồi đăng nhập Facebook, YouTube, TikTok trong Chrome. Claude không bao giờ tự gõ mật khẩu.

## Dùng
| Gõ | Việc |
|---|---|
| `OKELA` | làm 1 video và đăng |
| `OKELA Hà Nội` / `OKELA HCM` / `OKELA Hải Phòng` | ép chọn thành phố |
| `OKELA data` / `OKELA follow` / `OKELA tương tác` | ép mục tiêu phần kết |
| `OKELA 3` | làm 3 video liên tiếp |
| `OKELA ĐĂNG` | chỉ đăng video đã dựng |

Lần đầu Claude sẽ hỏi bạn muốn đăng ở đâu và lưu lại. Từ lần sau Claude tự đăng.

## Tuỳ chỉnh: `~/.lbvid03/okela.json`
```bash
python3 ~/.claude/skills/lb-vid-okela/scripts/okela_cau_hinh.py                                  # xem
python3 ~/.claude/skills/lb-vid-okela/scripts/okela_cau_hinh.py dat ti_le_thanh_pho '{"Hà Nội":0.6,"TP.HCM":0.3,"Hải Phòng":0.1}'
python3 ~/.claude/skills/lb-vid-okela/scripts/okela_cau_hinh.py dat lien_he '"Anh A · 09xx xxx xxx"'
python3 ~/.claude/skills/lb-vid-okela/scripts/okela_cau_hinh.py dat anh_nguoi_dan '"/duong/dan/anh-tach-nen.png"'
python3 ~/.claude/skills/lb-vid-okela/scripts/okela_cau_hinh.py dat noi_dang '[{"nen_tang":"facebook","loai":"page","ten":"Tên Page"},{"nen_tang":"youtube","ten":"@kenh"}]'
```
Muốn dùng giọng riêng (giọng nhân bản, VieNeu…) thì đặt `tts_lenh` trong `~/.lbvid03/cau_hinh.json`. Để trống thì dùng giọng Microsoft NamMinh.

## Cấu trúc
```
SKILL.md                          quy trình 7 bước Claude làm theo
cai_dat.sh                        cài đặt
scripts/kiem_tra_may.py           soát máy, in lệnh cài cái còn thiếu
scripts/chon_chu_de.py            bốc thành phố (70/20/10) + mục tiêu xoay vòng + lịch sử chống lặp
scripts/tao_du_an.py              tạo thư mục dự án
scripts/tao_nguon.py              lồng tiếng + ghép hình khớp lời + ra kế hoạch dựng (LB.VID03)
scripts/xuat_ban_dang.py          bản đăng < 10 MB
scripts/tao_bia.py                ảnh bìa khác nhau cho từng nơi đăng
scripts/okela_cau_hinh.py         cấu hình riêng (không lên GitHub)
references/san_tin.md             nguồn tin, kiểm chứng, chấm điểm chủ đề
references/cau_truc_kich_ban.md   công thức MỞ – THÂN – KẾT + CTA theo mục tiêu
references/kich_ban_mau.json      mẫu kịch bản
references/ch_bv_mau.md           mẫu caption + bình luận đầu
references/dang_bai.md            đăng Facebook/YouTube/TikTok qua Claude in Chrome
```

## Lưu ý pháp lý
Chỉ dùng ảnh và nhạc có giấy phép mở (có ghi credit) hoặc của chính bạn. Số liệu quy hoạch luôn ghi rõ "đề xuất", "dự kiến" nếu chưa phê duyệt. Video có giọng AI được gắn nhãn nội dung AI khi đăng. Skill không hứa lợi nhuận đầu tư.

Giấy phép: MIT.

## Tự chạy theo lịch (ví dụ 11:00 và 20:00 mỗi ngày)
Trong Claude desktop (tab Code) nói: *"Đặt lịch chạy OKELA lúc 11h trưa và 20h tối mỗi ngày"*. Claude sẽ tạo một tác vụ định kỳ (cron `0 11,20 * * *`) gọi skill này. Mỗi lần chạy làm số video = số nơi đăng trong `~/.lbvid03/okela.json` (mỗi video một chủ đề, đăng đúng một kênh).
- Máy phải bật, app Claude đang mở, Chrome đã đăng nhập mạng xã hội và kết nối Claude in Chrome.
- Lần đầu nên bấm **Run now** trong trang tác vụ để duyệt trước các quyền (Chrome, chạy lệnh), các lần sau không bị dừng giữa chừng.
- Muốn 1 video đăng nhiều kênh: `python3 scripts/okela_cau_hinh.py dat mot_video_mot_kenh false`.
