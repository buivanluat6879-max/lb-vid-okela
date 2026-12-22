#!/usr/bin/env python3
"""Bộ dựng của LB.VID.OKELA (dùng chung với LB.VID.SAO CHEP VIDEO) — từ lam/kich_ban.json:
  1. lồng tiếng từng câu (giọng trong cấu hình, mặc định bac-nam = giọng nam miền Bắc), đo độ dài từng PHẦN;
  2. cắt/kéo hình của từng phần cho KHỚP ĐÚNG độ dài lời phần đó (cảnh video lấy đoạn giữa đẹp nhất, ảnh tĩnh đẩy máy chậm);
  3. nối thành lam/nguon_dung.mp4 (1080x1920), phân tích nó, cắt nhạc thật đúng độ dài;
  4. ghi lam/ke_hoach.json cho dung_video.py (LB.VID03).

  cd <du_an>/lam && python3 tao_nguon.py kich_ban.json [--nhap] [--dung]
  --dung : chạy luôn dung_video.py + kiem_tra.py sau khi tạo kế hoạch.

kich_ban.json (xem references/kich_ban_mau.json):
{
 "ten": "ten-file-khong-dau",
 "giong": "bac-nam", "toc_do": "1.08",
 "hinh_mac_dinh": {"file": "../goc/goc_sach.mp4", "vf": "<lọc ffmpeg đưa về 1080x1920>"},
 "phan": [ {"cau": ["câu", {"doc": "đọc", "chu": "hiển thị"}],
            "hinh": [{"t0": 12.0, "t1": 15.5}, {"file": "x.mp4", "t0":..,"t1":..,"vf":".."}, {"anh": "a.jpg", "chuyen_dong": "vao|ra|trai|phai"}]} ],
 "ke_hoach": { hook, bia, phu_de, chu_dong, cta, logo, phong_cach, ... }   # gộp đè lên mặc định
}
Cảnh video: thiếu "file" thì dùng hinh_mac_dinh. Cảnh dài hơn phần lời -> mỗi cảnh lấy phần GIỮA; thiếu -> kéo chậm tối đa 1,5 lần, ảnh tĩnh gánh phần còn lại.
"""
import hashlib, json, shlex, shutil, subprocess, sys
from pathlib import Path
SK3 = Path.home() / ".claude/skills/lb-vid03-edit-video/scripts"
sys.path.insert(0, str(SK3))
from cau_hinh import C  # noqa: E402

GAP, LEAD, FPS = 0.22, 0.25, 30
VF_DOC = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"

def sh(cmd): subprocess.run([str(x) for x in cmd], check=True, capture_output=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)

def tts(tmp, giong, toc, doc):
    """Cùng tên cache với dung_video.py -> dựng không phải đọc lại."""
    h = hashlib.md5(f"{giong}|{float(toc)}|{doc}".encode()).hexdigest()[:12]
    raw = tmp / f"tts_{h}.wav"
    if not raw.exists():
        if C.get("tts_lenh"):
            subprocess.run(shlex.split(C["tts_lenh"]) + [giong, doc, str(raw), str(toc)], check=True, capture_output=True)
        else:
            et = [shutil.which("edge-tts")] if shutil.which("edge-tts") else [C["python"], "-m", "edge_tts"]
            sh(et + ["--voice", {"bac-nu": "vi-VN-HoaiMyNeural"}.get(giong, "vi-VN-NamMinhNeural"), "--text", doc, "--write-media", raw])
    fix = tmp / f"tts_{h}_48.wav"
    sh(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=48000,aformat=channel_layouts=stereo", "-c:a", "pcm_s16le", fix])
    return dur(fix)

def clip_video(src, vf, a, b, L, out):
    f = L / (b - a)
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b-a}", "-i", src, "-an", "-vf", f"{vf},fps={FPS},setpts=PTS*{f:.4f}",
        "-t", f"{L:.3f}", "-r", FPS, "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", out])

def clip_anh(path, mv, L, out):
    n = max(1, int(round(L * FPS)))
    z = {"vao": f"1.0+0.12*on/{n}", "ra": f"1.12-0.12*on/{n}"}.get(mv, "1.10")
    x = {"trai": f"(iw-iw/zoom)*(1-on/{n})", "phai": f"(iw-iw/zoom)*on/{n}"}.get(mv, "(iw-iw/zoom)/2")
    sh(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", path, "-vf",
        f"scale=1350:2400:force_original_aspect_ratio=increase,crop=1350:2400,zoompan=z='{z}':x='{x}':y='(ih-ih/zoom)/2':d={n}:s=1080x1920:fps={FPS},setsar=1",
        "-frames:v", n, "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", out])

def cat_nhac(nguon, T, out):
    """Lấy đoạn nhạc dâng dần dài T+4s (bỏ phần lặng đầu bài), nén nhẹ cho đều, fade vào/ra."""
    L = dur(nguon); st = max(1.5, min(45.0, L - T - 6))
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{st}", "-t", f"{T+4}", "-i", nguon, "-af",
        f"acompressor=threshold=-22dB:ratio=3:attack=50:release=600,dynaudnorm=f=750:g=41:m=6,afade=t=in:d=1.0,afade=t=out:st={T-1.5:.2f}:d=4,aresample=48000",
        "-ac", 2, out])

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    nhap, dung = "--nhap" in sys.argv, "--dung" in sys.argv
    kb = json.loads(Path(args[0] if args else "kich_ban.json").read_text())
    ten = kb["ten"]; giong = kb.get("giong", "bac-nam"); toc = kb.get("toc_do", "1.08")
    md = kb.get("hinh_mac_dinh", {})
    tmp = Path("../ra/tam") / (ten + ("_nhap" if nhap else "")); tmp.mkdir(parents=True, exist_ok=True)
    cl = Path("clip"); cl.mkdir(exist_ok=True)
    for old in cl.glob("c*.mp4"):
        old.unlink()
    cau, parts, k = [], [], 0
    for i, ph in enumerate(kb["phan"]):
        lines = [c if isinstance(c, dict) else {"doc": c, "chu": c} for c in ph["cau"]]
        D = sum(tts(tmp, giong, toc, c["doc"]) + GAP for c in lines) + (LEAD if i == 0 else 0)
        cau += lines
        vids = [h for h in ph["hinh"] if "anh" not in h]; anhs = [h for h in ph["hinh"] if "anh" in h]
        vsum = sum(h["t1"] - h["t0"] for h in vids)
        anh_moi = (D / len(anhs) if not vids else 2.6) if anhs else 0
        f = (D - anh_moi * len(anhs)) / vsum if vsum else 0
        if vids and f > 1.5:
            f = 1.5; anh_moi = (D - vsum * f) / max(1, len(anhs))
        tot = 0
        for h in ph["hinh"]:
            out = cl / f"c{k:03d}.mp4"; k += 1
            if "anh" in h:
                clip_anh(h["anh"], h.get("chuyen_dong", "vao"), anh_moi, out)
            else:
                a, b = h["t0"], h["t1"]
                if f < 1:  # cảnh dư -> lấy phần giữa
                    m, L0 = (a + b) / 2, (b - a) * f
                    a, b = m - L0 / 2, m + L0 / 2
                    L = b - a
                else:
                    L = (b - a) * f
                clip_video(h.get("file", md.get("file")), h.get("vf", md.get("vf", VF_DOC)), a, b, L, out)
            parts.append(out); tot += dur(out)
        print(f"phần {i+1}: lời {D:5.1f}s · hình {tot:5.1f}s")
    (cl / "list.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    src = Path("nguon_dung.mp4").resolve()
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", cl / "list.txt", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
        "-shortest", "-c:v", "copy", "-c:a", "aac", src])
    T = dur(src); print("nguồn hình:", round(T, 1), "s")
    sh([sys.executable, SK3 / "phan_tich.py", src, "nguon"])
    nhac = C.get("nhac_mac_dinh")
    if nhac:
        cat_nhac(str(Path(nhac).expanduser()), T, "nhac.wav")
    plan = {
        "nguon": str(src), "phan_tich": "nguon/phan_tich.json", "ra": "../ra", "ten": ten,
        "phong_cach": "viral", "khung": {"reframe": "giua"}, "cat_lang": None,
        "doan": [{"t0": 0.0, "t1": round(T - 0.05, 2), "zoom": 1.0}],
        "bia": {"t_goc": 1.5},
        "phu_de": {"bat": True, "so_chu": 4},
        "am": {"nhac": "nhac.wav" if nhac else "auto", "nhac_vol": 0.13, "sfx": False, "tat_tieng_goc": True,
               "long_tieng": {"giong": giong, "toc_do": float(toc), "cau": cau}, "giu_tieng_goc": 0},
        "mau": "auto", "logo": False,
    }
    for key, v in kb.get("ke_hoach", {}).items():
        plan[key] = {**plan[key], **v} if isinstance(v, dict) and isinstance(plan.get(key), dict) else v
    Path("ke_hoach.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
    print("✔ ke_hoach.json")
    if dung:
        subprocess.run([sys.executable, SK3 / "dung_video.py", "ke_hoach.json"] + (["--nhap"] if nhap else []), check=True)
        ra = Path("../ra") / f"{ten}{'_nhap' if nhap else ''}.mp4"
        subprocess.run([sys.executable, SK3 / "kiem_tra.py", ra, "--ke-hoach", "ke_hoach.json"])

if __name__ == "__main__":
    main()
