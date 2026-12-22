#!/usr/bin/env python3
"""Cấu hình riêng của LB.VID.OKELA: ~/.lbvid03/okela.json (cai_dat.sh tự tạo, KHÔNG đưa lên GitHub).

  python3 okela_cau_hinh.py                 # in cấu hình đang dùng
  python3 okela_cau_hinh.py dat <khoa> <gia_tri_json>
      vd: dat noi_dang '[{"nen_tang":"facebook","loai":"page","ten":"Trang ABC"}]'
          dat lien_he '"Anh A · 09xx xxx xxx"'
"""
import json, os, sys
from pathlib import Path

GOC = Path(os.environ.get("LBV_HOME", Path.home() / ".lbvid03"))
FILE = GOC / "okela.json"

MAC_DINH = {
    # tỉ lệ chọn thành phố mỗi lần OKELA (tổng = 1)
    "ti_le_thanh_pho": {"Hà Nội": 0.7, "TP.HCM": 0.2, "Hải Phòng": 0.1},
    # mục tiêu phần KẾT xoay vòng: follow = tăng theo dõi, tuong_tac = kéo bình luận/chia sẻ, data = hút inbox/số điện thoại
    "muc_tieu_xoay": ["follow", "tuong_tac", "data"],
    "giong": "bac-nam",          # bac-nam | bac-nu (edge-tts) hoặc tên giọng của tts_lenh riêng
    "toc_do": "1.08",
    "do_dai_giay": [45, 75],     # độ dài mục tiêu của video
    "noi_dang": [],              # [] = hỏi 1 lần ở lần chạy đầu rồi lưu. Mục: {"nen_tang":"facebook|youtube|tiktok","loai":"canhan|page","ten":"..."}
    "mot_video_mot_kenh": True,  # True = mỗi video chỉ đăng 1 nơi; OKELA làm số video = số nơi đăng, mỗi video 1 chủ đề khác. False = 1 video đăng mọi nơi (mỗi nơi đổi caption/hashtag/bìa)
    "tu_dong_dang": True,        # True = dựng xong tự đăng, không hỏi lại
    "lien_he": "",               # dùng cho mục tiêu data: "Tên · số điện thoại" (trống = chỉ kêu gọi inbox)
    "anh_nguoi_dan": "",         # PNG tách nền của người dẫn (tuỳ chọn) — đặt lên ảnh bìa
    "nhac_vol": 0.13,
}


def doc():
    c = json.loads(json.dumps(MAC_DINH))
    if FILE.exists():
        try:
            c.update(json.loads(FILE.read_text()))
        except Exception as e:
            print(f"(okela.json lỗi: {e} — dùng mặc định)", file=sys.stderr)
    return c


def ghi(c):
    GOC.mkdir(parents=True, exist_ok=True)
    FILE.write_text(json.dumps(c, ensure_ascii=False, indent=1))


O = doc()

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["dat"] and len(a) == 3:
        c = doc(); c[a[1]] = json.loads(a[2]); ghi(c); print(f"✔ {a[1]} = {c[a[1]]}")
    else:
        print(f"# {FILE}{'' if FILE.exists() else ' (chưa có — đang dùng mặc định)'}")
        print(json.dumps(O, ensure_ascii=False, indent=1))
