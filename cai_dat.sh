#!/usr/bin/env bash
# LB.VID.OKELA — cài một lần (macOS / Ubuntu / Windows qua WSL). Chạy lại nhiều lần không sao.
#   git clone https://github.com/buivanluat6879-max/lb-vid-okela.git && bash lb-vid-okela/cai_dat.sh
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
LBV="${LBV_HOME:-$HOME/.lbvid03}"
SK="$HOME/.claude/skills"
xanh() { printf "\033[32m%s\033[0m\n" "$*"; }
vang() { printf "\033[33m%s\033[0m\n" "$*"; }

xanh "[1/5] Nền tảng dựng video LB.VID03 (ffmpeg, Whisper, Python riêng, edge-tts, model)"
if [ ! -f "$SK/lb-vid03-edit-video/scripts/dung_video.py" ] || [ ! -f "$LBV/cau_hinh.json" ]; then
  T="$(mktemp -d)"
  git clone --depth 1 https://github.com/buivanluat6879-max/lb-vid03-edit-video.git "$T/lb-vid03-edit-video"
  bash "$T/lb-vid03-edit-video/cai_dat.sh"
else
  echo "  đã có — bỏ qua"
fi

xanh "[2/5] Chép skill vào Claude Code: $SK/lb-vid-okela"
mkdir -p "$SK/lb-vid-okela"
if [ "$HERE" != "$SK/lb-vid-okela" ]; then
  (cd "$HERE" && tar --exclude .git -cf - .) | (cd "$SK/lb-vid-okela" && tar -xf -)
fi
chmod +x "$SK/lb-vid-okela/scripts/"*.py "$SK/lb-vid-okela/cai_dat.sh"

xanh "[3/5] Giọng đọc + thư viện ảnh"
PY="$(python3 "$SK/lb-vid03-edit-video/scripts/cau_hinh.py" python)"
"$PY" -m pip install -q --upgrade edge-tts pillow
python3 -c "import PIL" 2>/dev/null || python3 -m pip install -q --user pillow 2>/dev/null || python3 -m pip install -q --user --break-system-packages pillow

xanh "[4/5] Nhạc nền mặc định: The Epic 2 – Rafael Krux (CC BY 4.0)"
N="$LBV/nhac/the-epic-2_rafael-krux_cc-by.ogg"
mkdir -p "$LBV/nhac"
[ -s "$N" ] || curl -L --retry 5 -A "lb-vid-okela/1.0" -o "$N" \
  "https://upload.wikimedia.org/wikipedia/commons/4/4a/Rafael_Krux_-_The_Epic_2.ogg"
python3 - "$LBV/cau_hinh.json" "$N" <<'PYEOF'
import json, sys
p, n = sys.argv[1], sys.argv[2]
c = json.load(open(p))
if not c.get("nhac_mac_dinh"):
    c["nhac_mac_dinh"] = n
    json.dump(c, open(p, "w"), ensure_ascii=False, indent=1)
PYEOF

xanh "[5/5] Cấu hình OKELA: $LBV/okela.json"
if [ ! -f "$LBV/okela.json" ]; then
  python3 - <<'PYEOF'
import sys, os
sys.path.insert(0, os.path.expanduser("~/.claude/skills/lb-vid-okela/scripts"))
from okela_cau_hinh import doc, ghi
ghi(doc()); print("  đã tạo okela.json mặc định (Hà Nội 70% · TP.HCM 20% · Hải Phòng 10%)")
PYEOF
else
  echo "  giữ okela.json đang có"
fi

echo
python3 "$SK/lb-vid-okela/scripts/kiem_tra_may.py" || true
echo
xanh "XONG. Mở Claude Code và gõ:  OKELA"
echo "Để TỰ ĐĂNG: cài tiện ích Claude in Chrome (https://claude.ai/chrome), đăng nhập Facebook/YouTube/TikTok trong Chrome."
echo "Tuỳ chỉnh (tỉ lệ thành phố, nơi đăng, người liên hệ, ảnh người dẫn): python3 $SK/lb-vid-okela/scripts/okela_cau_hinh.py"
