# Đăng bài tự động: Facebook, YouTube Shorts, TikTok

Đăng qua **Claude in Chrome** (tiện ích Chrome của Claude, dùng chính tài khoản đã đăng nhập trong Chrome của người dùng). Đọc skill `anthropic-skills:chrome-browser` trước nếu có. Nạp các công cụ một lần bằng ToolSearch:
`select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find,mcp__claude-in-chrome__file_upload,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__tabs_close_mcp`

## 0. Soát kết nối (mỗi lần OKELA)
1. Không có công cụ `mcp__claude-in-chrome__*` hoặc gọi lỗi "not connected": dừng phần đăng và nhắn người dùng:
   > Cần cài tiện ích **Claude in Chrome** (https://claude.ai/chrome), đăng nhập cùng tài khoản Claude, bật kết nối với Claude Code, rồi gõ OKELA ĐĂNG.
   Video vẫn giữ nguyên trong `ra/dang/`.
2. Mở facebook.com, youtube.com/upload hoặc tiktok.com/upload. Gặp trang đăng nhập thì nhắn: "Bạn đăng nhập <nền tảng> trong Chrome giúp mình, xong gõ OK." KHÔNG BAO GIỜ tự gõ mật khẩu hay mã xác minh.
3. Lần đầu (`noi_dang` rỗng): mở danh sách Trang (facebook.com/pages/?category=your_pages), hỏi người dùng đăng ở đâu (trang cá nhân, Page nào, có YouTube hay TikTok không), rồi lưu lại:
   `python3 scripts/okela_cau_hinh.py dat noi_dang '[{"nen_tang":"facebook","loai":"page","ten":"Tên Page"}, …]'`
   Từ lần sau tự đăng, không hỏi nữa (nếu `tu_dong_dang` là true).

## 1. Mặc định: mỗi video chỉ 1 kênh
`mot_video_mot_kenh: true` → video 1 đăng nơi đăng thứ 1, video 2 đăng nơi thứ 2… (nội dung các video khác nhau). Không đăng lại cùng video lên kênh khác.
Nếu `false` (1 video đăng nhiều nơi) thì mỗi nơi phải có:
- **Caption viết lại**: câu mở khác (góc khác: người mua ở thực / nhà đầu tư / người đi làm), thứ tự ý khác.
- **Bộ hashtag khác**: 12–15 thẻ, trùng tối đa 3 thẻ với nơi khác (60% thẻ ngách, 25% thẻ chủ đề rộng, cuối cùng là 2 thẻ xu hướng).
- **Ảnh bìa khác**: `python3 scripts/tao_bia.py ra/<ten>.mp4 ra/dang/bia_<noi>.jpg --t <giây> --tren "…|…" --duoi "…|…"`, mỗi nơi một khung hình và một tiêu đề.
- **Bình luận ghim khác.**
Lưu tất cả vào `ra/dang/CH_BV.txt`, chia mục theo từng nơi đăng.

## 2. Facebook Reels
- **TRƯỚC KHI TẢI VIDEO: bấm avatar góc phải xem đang đứng tên ai.** Chrome nhớ lần chuyển Page trước, nên rất dễ đăng nhầm. Muốn về trang cá nhân thì chọn tên cá nhân trong menu đó. Dấu hiệu nhanh: ô "<Tên> ơi, bạn đang nghĩ gì thế?" chỉ có ở trang cá nhân.
- Hai giao diện khác nhau: Page hiện hộp thoại "Tạo thước phim" (bìa: nút "Chỉnh sửa" trên hình thu nhỏ). Trang cá nhân hiện trang tạo toàn màn hình: ô mô tả ở bước Chỉnh sửa, bìa ở nút "Chọn ảnh bìa" → file-input trong hộp "Chọn hình thu nhỏ", nhãn AI ở bước Cài đặt.
- **Trang cá nhân**: vào facebook.com/reels/create/.
- **Page**: mở trang của Page, bấm "Chuyển ngay" ở dải "Chuyển sang Trang của … để bắt đầu quản lý" (đóng khung Messenger nếu nó che nút), rồi vào facebook.com/reels/create/.
- Bước Tải video: `find` ô file-input ẩn, `file_upload` file `ra/dang/<ten>_10mb.mp4` (bắt buộc < 10 MB, đường dẫn phải nằm trong thư mục dự án; file trong `~/.claude/skills` thì chép ra trước). Bấm Tiếp.
- Bước Chỉnh sửa: bấm Tiếp.
- Bước Cài đặt:
  - Bấm vào ô mô tả, `cmd+a`, Delete, rồi gõ caption (xuống dòng bằng Enter là được).
  - Ảnh bìa: bấm nút "Chỉnh sửa" trên hình thu nhỏ, `file_upload` vào file-input "Tải hình thu nhỏ tùy chỉnh lên", rồi bấm Lưu.
  - Bật "Thêm nhãn AI" (giọng đọc là AI). Đối tượng: Công khai.
  - Bấm **Đăng**.
- Chờ khoảng 20–40 giây, mở mục Reels của trang hoặc Page, bấm vào video mới để lấy link `facebook.com/reel/<id>`.
- Bình luận: bấm ô "Bình luận dưới tên …", gõ từng dòng (xuống dòng bằng **shift+Enter**), cuối cùng Enter để gửi. Reels không có nút ghim bình luận, nên đăng bình luận ngay khi video lên để nó đứng đầu.

## 3. YouTube Shorts (nếu có trong `noi_dang`)
studio.youtube.com, bấm Create rồi Upload videos, `file_upload` video (< 10 MB). Tiêu đề ≤ 100 ký tự, có từ khoá, năm và #shorts. Mô tả chuẩn SEO, 10–12 hashtag. Chọn "No, it's not made for kids". Phần Altered content: Yes (giọng AI). Visibility: Public. KHÔNG bấm Escape trong hộp tải lên (sẽ đóng hộp và lưu nháp).

## 4. TikTok (nếu có trong `noi_dang`)
tiktok.com/tiktokstudio/upload, `file_upload` video, viết caption và hashtag (≤ 2200 ký tự), đổi ảnh bìa bằng "Edit cover" (chọn khung hoặc tải ảnh), bật "AI-generated content", rồi Post.

## 5. Sau khi đăng
- Ghi link vào lịch sử: `python3 scripts/chon_chu_de.py ghi "<tiêu đề>" --thanh-pho … --muc-tieu … --nguon <link báo> --link <link bài 1>,<link bài 2>`.
- Đóng các tab đã mở.
- Báo người dùng: link từng bài, đã đổi gì ở mỗi nơi, số liệu nào chưa kiểm chứng, rồi **gợi ý 3 việc có thể làm tiếp**.
