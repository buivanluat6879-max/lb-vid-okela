#!/usr/bin/env python3
"""Làm ẢNH BÌA (1080x1920) từ 1 khung của video + tiêu đề to — mỗi tài khoản đăng một ảnh bìa KHÁC nhau.

  python3 tao_bia.py <video.mp4> <out.jpg> --t 12.5 --tren "METRO HÀ NỘI|18 GA LÀM TRƯỚC" --duoi "NHÀ BẠN|GẦN GA NÀO?"
        [--nguoi nguoi.png]   # PNG tách nền người dẫn, đặt góc dưới phải (mặc định lấy anh_nguoi_dan trong okela.json)
        [--khong-nguoi]
Dòng 1 của mỗi nhóm màu trắng, dòng 2 màu vàng. Dải tối trên/dưới để chữ luôn đọc được.
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from okela_cau_hinh import O  # noqa: E402

FONT = Path.home() / ".claude/skills/lb-vid03-edit-video/assets/fonts/Anton-Regular.ttf"
W, H = 1080, 1920


def font(sz):
    for f in (FONT, Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"), Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")):
        if f.exists():
            return ImageFont.truetype(str(f), sz)
    return ImageFont.load_default()


def khoi_chu(d, dong, y, mau, can_giua=True, x0=50, toi_da=None):
    for i, t in enumerate(dong):
        sz = 120
        f = font(sz)
        while d.textlength(t, font=f) > (toi_da or W - 100) and sz > 60:
            sz -= 6; f = font(sz)
        x = (W - d.textlength(t, font=f)) / 2 if can_giua else x0
        d.text((x, y), t, font=f, fill=mau[min(i, len(mau) - 1)], stroke_width=7, stroke_fill=(0, 0, 0))
        y += int(sz * 1.18)
    return y


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video"); p.add_argument("out"); p.add_argument("--t", type=float, default=3.0)
    p.add_argument("--tren", default=""); p.add_argument("--duoi", default="")
    p.add_argument("--nguoi", default=O.get("anh_nguoi_dan", "")); p.add_argument("--khong-nguoi", action="store_true")
    a = p.parse_args()
    fr = Path(tempfile.mkdtemp()) / "f.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.t), "-i", a.video, "-frames:v", "1",
                    "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", str(fr)], check=True)
    im = Image.open(fr).convert("RGB")
    # dải tối trên + dưới
    g = Image.new("L", (1, H))
    for y in range(H):
        top = 220 if y < 420 else max(0, 220 - (y - 420) * 1.1)
        g.putpixel((0, y), int(min(225, max(top, (y - 1250) * 0.75))))
    im = Image.composite(Image.new("RGB", (W, H), (8, 10, 12)), im, g.resize((W, H)))
    co_nguoi = a.nguoi and not a.khong_nguoi and Path(a.nguoi).expanduser().exists()
    if co_nguoi:
        n = Image.open(Path(a.nguoi).expanduser()).convert("RGBA")
        n = n.resize((680, int(680 * n.height / n.width)))
        im.paste(n, (W - 620, H - n.height + 180), n)
    d = ImageDraw.Draw(im)
    vang, trang = (255, 200, 0), (255, 255, 255)
    if a.tren:
        khoi_chu(d, a.tren.split("|"), 90, [trang, vang])
    if a.duoi:
        dong = a.duoi.split("|")
        khoi_chu(d, dong, H - 160 - 140 * len(dong), [trang, vang], can_giua=not co_nguoi, toi_da=(560 if co_nguoi else None))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    im.save(a.out, quality=92)
    print("✔", a.out)


if __name__ == "__main__":
    main()
