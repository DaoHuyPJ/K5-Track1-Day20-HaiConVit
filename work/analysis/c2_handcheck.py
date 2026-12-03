"""Chặng 2 · Bước 4 · Lấy ngẫu nhiên 10 cặp người×video để KIỂM TAY.
Xuất: work/handcheck/phieu_kiem_tay.md   (dấu vết từng cặp, KHÔNG có kết quả luật, để người kiểm không bị lái)
      work/handcheck/ket_qua_luat.csv     (kết quả luật, chỉ mở SAU khi đã tự kết luận)
Chạy: python -I -X utf8 work/analysis/c2_handcheck.py data
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

SEED = 20
OUT = Path(os.path.dirname(os.path.abspath(__file__))).parent / "handcheck"
OUT.mkdir(exist_ok=True)
d = load()
K = keep_ids(d["L"])
P = video_pairs(d, K); P = P[P.dur.notna()]
sample = P.sample(10, random_state=SEED).reset_index(drop=True)
v = d["v"]
lines = ["# Phiếu kiểm tay · 10 cặp người × video", "",
         f"Lấy mẫu: `video_pairs(...).sample(10, random_state={SEED})` trên các cặp đã lọc tài khoản, video có độ dài.", "",
         "**Cách làm:** đọc từng dòng dấu vết, tự cộng các đoạn đã phát (đoạn trùng chỉ tính 1 lần), so với độ dài video, "
         "rồi điền cột *Kết luận tay* (Xem hết / Không) và *Lý do*. **Chỉ mở `ket_qua_luat.csv` sau khi đã điền xong cả 10.**", ""]
for i, r in sample.iterrows():
    ev = v[(v.ma_hv == r.ma_hv) & (v.video == r.video)].sort_values("thoi_diem_vn")
    lines += [f"## Cặp {i+1} · `{r.ma_hv}` × `{r.video}` · độ dài {r.dur:.1f} giây", "",
              "| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |", "|---|---|---|---|---|---|---|"]
    for _, e in ev.iterrows():
        f = lambda x: "" if pd.isna(x) else (f"{x:g}" if isinstance(x, float) else str(x))
        tua = f"{f(e.tua_tu_giay)} → {f(e.tua_den_giay)}" if e.su_kien == "video_seeked" else ""
        lines.append(f"| {e.thoi_diem_vn:%d/%m %H:%M:%S} | {e.su_kien} | {f(e.mo_tu_giay)} | {f(e.cac_doan_da_xem)} | {f(e.ly_do_ghi)} | {tua} | {f(e.tua_qua_cau_hoi)} |")
    lines += ["", "**Kết luận tay:** ______ · **Lý do:** ______", ""]
(OUT / "phieu_kiem_tay.md").write_text("\n".join(lines), encoding="utf-8")
sample.assign(phu_pct=(sample.cover * 100).round(1),
              phat_tho_pct=(sample.cover_raw * 100).round(1))[
    ["ma_hv", "video", "dur", "phu_pct", "phat_tho_pct", "complete", "has_ended", "n_seek"]
].rename(columns={"complete": "luat_xem_het_90", "has_ended": "co_video_ended"}).to_csv(OUT / "ket_qua_luat.csv", index=False)
print("Đã xuất", OUT)
print(sample[["ma_hv", "video"]].to_string())
