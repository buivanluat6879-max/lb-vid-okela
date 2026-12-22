#!/usr/bin/env python3
"""Soát máy trước mỗi lần OKELA: thiếu gì thì in đúng lệnh cài.

  python3 kiem_tra_may.py          # bảng ✅/❌ + cách sửa; mã thoát 1 nếu thiếu thứ BẮT BUỘC
Không kiểm được kết nối trình duyệt/mạng xã hội (việc đó Claude soát bằng công cụ Claude in Chrome — xem references/dang_bai.md).
"""
import importlib.util, json, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = Path.home() / ".claude/skills"
SK3 = SK / "lb-vid03-edit-video/scripts"
CAI = f"bash {HERE.parent}/cai_dat.sh"
rows, thieu = [], False


def row(ok, ten, sua="", bat_buoc=True):
    global thieu
    rows.append((("✅" if ok else ("❌" if bat_buoc else "⚠️")), ten, "" if ok else sua))
    if not ok and bat_buoc:
        thieu = True


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except Exception:
        return None


row(bool(shutil.which("ffmpeg")), "ffmpeg", "macOS: brew install ffmpeg · Ubuntu: sudo apt install ffmpeg — hoặc " + CAI)
r = run(["ffmpeg", "-hide_banner", "-filters"]) if shutil.which("ffmpeg") else None
row(bool(r and " ass " in r.stdout), "ffmpeg có libass (vẽ phụ đề)", "macOS: brew reinstall ffmpeg")
row(bool(shutil.which("whisper-cli")), "whisper-cli (nghe lại giọng để canh phụ đề)", CAI)
row((SK3 / "dung_video.py").exists(), "Nền tảng LB.VID03. EDIT VIDEO", CAI)

C = {}
if (SK3 / "cau_hinh.py").exists():
    sys.path.insert(0, str(SK3))
    try:
        from cau_hinh import C  # noqa
    except Exception as e:
        row(False, f"đọc cấu hình LB.VID03 ({e})", CAI)
py = C.get("python", "")
row(bool(py) and Path(py).exists(), f"Python riêng có OpenCV/Torch ({py or 'chưa có'})", CAI)
wm = C.get("whisper_model", "")
row(bool(wm) and Path(wm).exists(), "Model Whisper", CAI)

# giọng đọc
if C.get("tts_lenh"):
    row(True, f"Giọng đọc riêng (tts_lenh): {C['tts_lenh']}")
else:
    ok = bool(shutil.which("edge-tts")) or bool(py and Path(py).exists() and run([py, "-c", "import edge_tts"]) and run([py, "-c", "import edge_tts"]).returncode == 0)
    row(ok, "Giọng đọc edge-tts (Microsoft NamMinh/HoaiMy, cần mạng)", f"{py or 'python3'} -m pip install edge-tts")

nhac = C.get("nhac_mac_dinh", "")
row(bool(nhac) and Path(nhac).expanduser().exists(), "Nhạc nền CC (The Epic 2)", CAI, bat_buoc=False)
row(bool(importlib.util.find_spec("PIL")), "Pillow (python3 hệ thống — làm ảnh bìa)", "python3 -m pip install --user pillow")

sys.path.insert(0, str(HERE))
from okela_cau_hinh import O, FILE  # noqa: E402
row(FILE.exists(), f"Cấu hình OKELA ({FILE})", CAI, bat_buoc=False)
nd = O.get("noi_dang") or []
row(bool(nd), "Nơi đăng bài đã chọn: " + (", ".join(f"{d.get('nen_tang')}:{d.get('ten', '')}" for d in nd) or "chưa"),
    "Lần đầu: Claude hỏi đăng ở đâu rồi lưu bằng okela_cau_hinh.py dat noi_dang '[...]'", bat_buoc=False)
r = run(["curl", "-sI", "--max-time", "8", "https://vnexpress.net"])
row(bool(r and r.returncode == 0), "Mạng Internet (săn tin, giọng đọc, ảnh)", "Kiểm tra kết nối mạng")

w = max(len(t) for _, t, _ in rows)
for s, t, f in rows:
    print(f"{s} {t.ljust(w)}  {('→ ' + f) if f else ''}")
print("\nKẾT LUẬN:", "THIẾU — cài theo dòng ❌ rồi chạy lại" if thieu else "MÁY SẴN SÀNG")
sys.exit(1 if thieu else 0)
