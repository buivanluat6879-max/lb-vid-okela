#!/usr/bin/env python3
"""Tạo thư mục dự án cho một lần OKELA và in đường dẫn.

  python3 tao_du_an.py "<tên ngắn không dấu>"   -> <thu_muc_du_an>/OKELA/<ngày>_<ten>/{lam/broll,ra/dang}
"""
import datetime as dt, re, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path.home() / ".claude/skills/lb-vid03-edit-video/scripts"))
from cau_hinh import C  # noqa: E402


def slug(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")[:40] or "video"


ten = slug(" ".join(sys.argv[1:]) or "video")
d = Path(C["thu_muc_du_an"]) / "OKELA" / f"{dt.date.today().isoformat()}_{ten}"
for sub in ("lam/broll", "ra/dang"):
    (d / sub).mkdir(parents=True, exist_ok=True)
print(d)
