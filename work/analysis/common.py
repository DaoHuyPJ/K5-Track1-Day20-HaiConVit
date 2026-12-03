"""Luật dùng chung cho Chặng 2–4. Mọi luật viết bằng chữ ở work/2-metrics-dashboard.md; file này chỉ chạy luật.

Không ghi chữ của người học ra file nào. Chỉ xuất mã (ma_hv, ma_tin) và số tổng hợp.
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data")

# ---- Luật N1: lọc tài khoản ---------------------------------------------------
INTERNAL_BY_NAME = {"dev", "labcoach-k3"}          # nội bộ: đội dev, coach
UNASSIGNED = "(không ghi)"                          # không thuộc lớp nào
EXCLUDE_CHOSEN = INTERNAL_BY_NAME | {UNASSIGNED}    # phương án chọn
EXCLUDE_ALT = {"dev"}                               # phương án bỏ: chỉ lọc nhóm tên "dev"

# ---- Luật N2: khoảng thời gian chung -----------------------------------------
# 05 từ 16/09, 02 từ 25/09, 04 từ 06/10, 06 từ 07/10 -> mọi file hành vi chính cùng ghi từ 07/10.
# 08 bắt đầu 17/11 vì Sổ hiểu bài ra mắt ngày đó (không phải lỗ hổng ghi), nên không dời mốc theo 08.
WIN_START = pd.Timestamp("2026-10-07")
WIN_END = pd.Timestamp("2026-11-30 23:59:59")
NOTEBOOK_LAUNCH = pd.Timestamp("2026-11-17")

# ---- Luật tin bấm nút ---------------------------------------------------------
BTN_SLIDE = "giải thích giúp mình đoạn này trong bài giảng"
BTN_WRONG = "vì sao mình chọn sai câu này"

# ---- Luật N3: xem hết ---------------------------------------------------------
COMPLETE_THRESHOLD = 0.90


def _read(name, dates=("thoi_diem_vn",)):
    df = pd.read_csv(DATA / name, low_memory=False)
    for c in dates:
        if c in df.columns:
            df[c] = pd.to_datetime(df[c])
    return df


def load():
    d = {
        "L": _read("01_learners.csv", ()),
        "s": _read("02_app_sessions.csv"),
        "vid": _read("03_videos.csv", ()),
        "v": _read("04_video_events.csv"),
        "c": _read("05_tutor_chat.csv"),
        "m": _read("06_ai_classmate_messages.csv"),
        "ne": _read("07_notebook_entries.csv", ("tao_luc_vn", "cap_nhat_luc_vn")),
        "nv": _read("08_notebook_events.csv"),
    }
    t = d["c"].cau_hoc_vien_viet.fillna("").str.strip().str.lower()
    d["c"]["is_button"] = t.str.contains(BTN_SLIDE, regex=False) | t.str.contains(BTN_WRONG, regex=False)
    return d


def keep_ids(L, exclude=EXCLUDE_CHOSEN):
    return set(L.loc[~L.nhom_lop.isin(exclude), "ma_hv"])


def in_window(df, col="thoi_diem_vn"):
    return df[(df[col] >= WIN_START) & (df[col] <= WIN_END)]


def learner_activity(d, ids=None, window=True):
    """Một dòng = một hoạt động do người học khởi phát (ma_hv, thoi_diem_vn, nguon).
    06 không tính: đó là lời AI hiện ra, không phải việc người học làm."""
    parts = [
        d["s"][["ma_hv", "thoi_diem_vn"]].assign(nguon="02"),
        d["v"][["ma_hv", "thoi_diem_vn"]].assign(nguon="04"),
        d["c"][["ma_hv", "thoi_diem_vn"]].assign(nguon="05"),
        d["ne"][["ma_hv", "tao_luc_vn"]].rename(columns={"tao_luc_vn": "thoi_diem_vn"}).assign(nguon="07"),
        d["nv"][["ma_hv", "thoi_diem_vn"]].assign(nguon="08"),
    ]
    a = pd.concat(parts, ignore_index=True).dropna(subset=["thoi_diem_vn"])
    if ids is not None:
        a = a[a.ma_hv.isin(ids)]
    if window:
        a = in_window(a)
    a["d"] = a.thoi_diem_vn.dt.normalize()
    return a


# ---- Phủ video: hợp các đoạn đã phát -----------------------------------------
_SEG = re.compile(r"(-?\d+(?:\.\d+)?)\s*-\s*(-?\d+(?:\.\d+)?)")


def parse_segments(s):
    if not isinstance(s, str) or not s.strip():
        return []
    out = []
    for a, b in _SEG.findall(s):
        a, b = float(a), float(b)
        if b > a:
            out.append((a, b))
    return out


def union_len(segs, cap=None):
    if not segs:
        return 0.0
    segs = sorted(segs)
    tot, (cs, ce) = 0.0, segs[0]
    for s, e in segs[1:]:
        if s <= ce:
            ce = max(ce, e)
        else:
            tot += ce - cs
            cs, ce = s, e
    tot += ce - cs
    return min(tot, cap) if cap else tot


def video_pairs(d, ids):
    """Một dòng = một cặp người × video, trong khoảng 04 có ghi."""
    v = d["v"][d["v"].ma_hv.isin(ids)].copy()
    dur = d["vid"].set_index("video").do_dai_giay
    fl = v[v.su_kien == "video_segments_flushed"].copy()
    fl["segs"] = fl.cac_doan_da_xem.map(parse_segments)
    g = fl.groupby(["ma_hv", "video"]).segs.sum().reset_index()
    g["dur"] = g.video.map(dur)
    g["played_raw"] = g.segs.map(lambda x: sum(b - a for a, b in x))
    g["played_union"] = [union_len(s) for s in g.segs]
    g["cover"] = (g.played_union / g.dur).clip(upper=1.0)
    g["cover_raw"] = g.played_raw / g.dur
    ended = v[v.su_kien == "video_ended"].groupby(["ma_hv", "video"]).size().rename("n_ended")
    opened = v[v.su_kien == "video_opened"].groupby(["ma_hv", "video"]).size().rename("n_opened")
    seek = v[v.su_kien == "video_seeked"].copy()
    seek["skip_q"] = seek.tua_qua_cau_hoi.fillna(0).astype(float) > 0
    sk = seek.groupby(["ma_hv", "video"]).agg(n_seek=("skip_q", "size"), n_skip_q=("skip_q", "sum"))
    keys = pd.concat([opened, ended], axis=1).reset_index()[["ma_hv", "video"]]
    p = keys.merge(g, on=["ma_hv", "video"], how="outer")
    p = p.join(opened, on=["ma_hv", "video"]).join(ended, on=["ma_hv", "video"]).join(sk, on=["ma_hv", "video"])
    for c in ["n_ended", "n_opened", "n_seek", "n_skip_q", "played_raw", "played_union"]:
        p[c] = p[c].fillna(0)
    p["dur"] = p.video.map(dur)
    p["ngay_hoc"] = p.video.map(d["vid"].set_index("video").ngay_hoc)
    p["complete"] = p.cover >= COMPLETE_THRESHOLD
    p["has_ended"] = p.n_ended > 0
    return p


def pct(a, b):
    return f"{a}/{b} = {100 * a / b:.1f}%" if b else f"{a}/0"


# ---- Luật tin chép (Chặng 3, luật 10 bộ A) -----------------------------------
def _norm(s):
    return s.fillna("").str.lower().str.replace(r'[\s\?\.!:"“”]+', " ", regex=True).str.strip()


def add_copy_flags(d):
    """Thêm vào d['c']: is_copy = tin không do nút sinh nhưng chép nguyên câu gợi ý trên slide
    (câu nằm trong ngoặc của các tin bấm nút) hoặc chép nguyên một lời bạn học AI; self_written = tin tự viết."""
    c = d["c"]
    t = c.cau_hoc_vien_viet.fillna("").str.strip()
    sug = set(_norm(t.str.extract(r'trong bài giảng:\s*["“](.+?)["”]\s*$')[0].dropna()))
    ai = set(_norm(c.loi_ai_dang_duoc_tra_loi.dropna()))
    n = _norm(t)

    def multi(s):
        parts = [p.strip() for p in s.lower().split("?") if p.strip()]
        return len(parts) >= 2 and all(_norm(pd.Series([p])).iloc[0] in sug for p in parts)

    c["is_copy"] = (~c.is_button) & (n.isin(sug) | n.isin(ai) | t.apply(multi))
    c["self_written"] = (~c.is_button) & (~c.is_copy) & (t.str.len() > 3)
    return d
