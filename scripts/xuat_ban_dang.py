#!/usr/bin/env python3
"""Xuất bản để đăng < 10 MB (giới hạn tải lên qua Chrome) vào ra/dang/, 2 lượt x264 tính đúng bitrate theo thời lượng.

  python3 xuat_ban_dang.py <ra/ten.mp4> [--mb 9.5]
Video ≤ 70s giữ 1080x1920; dài hơn hạ 720x1280 cho nét hơn ở cùng dung lượng.
"""
import subprocess, sys, tempfile
from pathlib import Path

def main():
    src = Path(sys.argv[1]); mb = float(sys.argv[sys.argv.index("--mb") + 1]) if "--mb" in sys.argv else 9.5
    T = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout)
    a_k = 96
    v_k = int(mb * 8192 / T - a_k - 20)
    scale = [] if T <= 70 else ["-vf", "scale=720:1280"]
    out = src.parent / "dang" / f"{src.stem}_10mb.mp4"; out.parent.mkdir(exist_ok=True)
    log = Path(tempfile.mkdtemp()) / "p"
    base = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(src)] + scale + ["-c:v", "libx264", "-b:v", f"{v_k}k", "-preset", "slow", "-passlogfile", str(log)]
    subprocess.run(base + ["-pass", "1", "-an", "-f", "mp4", "/dev/null"], check=True)
    subprocess.run(base + ["-pass", "2", "-c:a", "aac", "-b:a", f"{a_k}k", "-movflags", "+faststart", str(out)], check=True)
    print(f"✔ {out}  {out.stat().st_size/1048576:.1f} MB  ({v_k} kbps)")

if __name__ == "__main__":
    main()
