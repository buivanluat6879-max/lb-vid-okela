#!/usr/bin/env python3
"""Bốc thăm THÀNH PHỐ + MỤC TIÊU cho lần OKELA này, gợi ý câu tìm tin, và ghi lịch sử để không lặp chủ đề.

  python3 chon_chu_de.py chon [--thanh-pho "Hà Nội"] [--muc-tieu data]
        -> JSON {thanh_pho, muc_tieu, cau_tim[], da_lam_30_ngay[]}
  python3 chon_chu_de.py ghi "<tiêu đề chủ đề>" --thanh-pho "Hà Nội" --muc-tieu follow [--nguon url1,url2] [--link url_bai_dang]
  python3 chon_chu_de.py lich_su [--n 20]

Lịch sử: ~/.lbvid03/okela_lich_su.json
"""
import argparse, datetime as dt, json, random, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from okela_cau_hinh import O, GOC  # noqa: E402

LS = GOC / "okela_lich_su.json"
NAM = dt.date.today().year

TU_KHOA = {
    "Hà Nội": ["metro Hà Nội", "đường sắt đô thị Hà Nội", "vành đai 4 Hà Nội", "vành đai 2,5", "cầu Tứ Liên", "cầu Trần Hưng Đạo",
               "cầu vượt sông Hồng", "trục đại lộ cảnh quan sông Hồng", "quy hoạch phân khu Hà Nội", "khởi công dự án Hà Nội",
               "đường Vành đai 3,5", "sân bay thứ hai vùng Thủ đô", "nút giao Hà Nội", "TOD Hà Nội", "đường sắt tốc độ cao Bắc Nam ga Ngọc Hồi"],
    "TP.HCM": ["metro TP.HCM", "Vành đai 3 TP.HCM", "cầu Cần Giờ", "đường sắt Thủ Thiêm Long Thành", "cao tốc TP.HCM",
               "quy hoạch TP.HCM", "sân bay Long Thành kết nối", "nút giao An Phú"],
    "Hải Phòng": ["hạ tầng Hải Phòng", "cầu Hải Phòng mới", "cảng Lạch Huyện", "đường ven biển Hải Phòng", "khu kinh tế Hải Phòng",
                  "quy hoạch Hải Phòng", "sân bay Cát Bi mở rộng"],
}


def doc_ls():
    return json.loads(LS.read_text()) if LS.exists() else []


def chon(a):
    ls = doc_ls()
    tl = O["ti_le_thanh_pho"]
    tp = a.thanh_pho or random.choices(list(tl), weights=list(tl.values()))[0]
    xoay = O["muc_tieu_xoay"]
    cuoi = ls[-1]["muc_tieu"] if ls else None
    mt = a.muc_tieu or (xoay[(xoay.index(cuoi) + 1) % len(xoay)] if cuoi in xoay else xoay[0])
    moc = (dt.date.today() - dt.timedelta(days=30)).isoformat()
    gan = [x["tieu_de"] for x in ls if x["ngay"] >= moc]
    kw = random.sample(TU_KHOA.get(tp, [f"hạ tầng {tp}"]), k=min(5, len(TU_KHOA.get(tp, [1]))))
    cau = [f"{k} tin mới nhất tháng {dt.date.today().month}/{NAM}" for k in kw] + [f"hạ tầng {tp} tuần này", f"{tp} khởi công thông xe {NAM}"]
    print(json.dumps({"thanh_pho": tp, "muc_tieu": mt, "cau_tim": cau, "da_lam_30_ngay": gan}, ensure_ascii=False, indent=1))


def ghi(a):
    ls = doc_ls()
    ls.append({"ngay": dt.date.today().isoformat(), "tieu_de": a.tieu_de, "thanh_pho": a.thanh_pho, "muc_tieu": a.muc_tieu,
               "nguon": [x for x in (a.nguon or "").split(",") if x], "link": [x for x in (a.link or "").split(",") if x]})
    GOC.mkdir(parents=True, exist_ok=True)
    LS.write_text(json.dumps(ls, ensure_ascii=False, indent=1))
    print(f"✔ đã ghi ({len(ls)} chủ đề trong lịch sử)")


if __name__ == "__main__":
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="lenh", required=True)
    c = s.add_parser("chon"); c.add_argument("--thanh-pho"); c.add_argument("--muc-tieu")
    g = s.add_parser("ghi"); g.add_argument("tieu_de"); g.add_argument("--thanh-pho", required=True); g.add_argument("--muc-tieu", required=True)
    g.add_argument("--nguon"); g.add_argument("--link")
    l = s.add_parser("lich_su"); l.add_argument("--n", type=int, default=20)
    a = p.parse_args()
    if a.lenh == "chon":
        chon(a)
    elif a.lenh == "ghi":
        ghi(a)
    else:
        for x in doc_ls()[-a.n:]:
            print(f"{x['ngay']} · {x['thanh_pho']} · {x['muc_tieu']} · {x['tieu_de']} {' '.join(x.get('link', []))}")
