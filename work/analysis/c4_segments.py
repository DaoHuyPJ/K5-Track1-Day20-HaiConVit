"""Chặng 4 · Bước 1 · Phân nhóm người dùng.

Người được xét: 588 người hoạt động (N1 + N2: tài khoản đã lọc, có hoạt động 07/10–30/11).
Luật nhóm (chỉ dùng SỐ ĐẾM HÀNH VI, không dùng nhãn):
  ghe_qua    : số ngày có hoạt động <= 2
  pro        : số ngày >= 3  VÀ  (tin tự viết cho AI >= 5  HOẶC  viết >= 1 ý trong Sổ hiểu bài)
               tin tự viết = không do nút sinh, không chép nguyên câu gợi ý / lời bạn học AI, dài > 3 ký tự
  hoc_deu    : số ngày >= 3, không phải pro
Chỉ số dùng để CHIA nhóm (số ngày, số tin tự viết, số ý trong sổ) không dùng để kết luận nhóm khác nhau.
Chỉ số để SO: tỷ lệ xem hết video, tua qua câu hỏi, quay lại tuần sau, độ sâu tin nhắn (nhãn A trên mẫu 300).
Xuất: work/dashboard/data/segments.csv (số tổng hợp theo nhóm). Không xuất chữ của người học.
Chạy: python -I -X utf8 work/analysis/c4_segments.py data
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

W = Path(os.path.dirname(os.path.abspath(__file__))).parent
MIN_DAYS, MIN_SELF = 3, 5

d = add_copy_flags(load())
K = keep_ids(d["L"])
a = learner_activity(d, K)
f = a.groupby("ma_hv").d.nunique().rename("days").to_frame()
c = in_window(d["c"][d["c"].ma_hv.isin(K)])
f["self"] = c[c.self_written].groupby("ma_hv").size()
f["reply"] = c[c.self_written & (c.kieu == "reply")].groupby("ma_hv").size()
f["msgs"] = c.groupby("ma_hv").size()
f["btn"] = c[c.is_button | c.is_copy].groupby("ma_hv").size()
P = video_pairs(d, K)
P = P[P.ma_hv.isin(f.index)]
f["pairs"] = P.groupby("ma_hv").size()
f["vdone"] = P[P.complete].groupby("ma_hv").size()
f["skipq"] = P.groupby("ma_hv").n_skip_q.sum()
f["seeks"] = P.groupby("ma_hv").n_seek.sum()
ne = d["ne"][d["ne"].ma_hv.isin(K)]
f["nb"] = ne.groupby("ma_hv").size()
nv = d["nv"][d["nv"].ma_hv.isin(K)]
f["nb_open"] = nv[nv.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
f = f.fillna(0)
f["seg"] = np.where(f.days <= 2, "ghe_qua",
                    np.where((f.self >= MIN_SELF) | (f.nb >= 1), "pro", "hoc_deu"))
# quay lại tuần sau: có hoạt động trong tuần ngay sau tuần đầu tiên (chỉ người có tuần đầu <= 23/11 để quan sát được)
a["w"] = a.d.dt.to_period("W-SUN").dt.start_time
first = a.groupby("ma_hv").w.min()
nxt = a.merge(first.rename("w0"), left_on="ma_hv", right_index=True)
ret = nxt[nxt.w == nxt.w0 + pd.Timedelta(days=7)].ma_hv.unique()
f["obs_ret"] = f.index.map(first) <= pd.Timestamp("2026-11-23")
f["ret"] = f.index.isin(ret)
# nhóm lớp
f["nhom_lop"] = f.index.map(d["L"].set_index("ma_hv").nhom_lop)

# độ sâu: nhãn A model trên mẫu 300 (chỉ tin trong cửa sổ, của người hoạt động)
lab = pd.read_csv(W / "3-labeling" / "labels.csv")
colA = "nhan_A" if "nhan_A" in lab else "nhan_A_v1"
lab = lab.merge(d["c"][["ma_tin", "ma_hv", "thoi_diem_vn"]], on="ma_tin")
lab = in_window(lab)
lab["seg"] = lab.ma_hv.map(f.seg)

order = ["ghe_qua", "hoc_deu", "pro"]
rows = []
N = len(f)
for s in order:
    g = f[f.seg == s]
    pg = P[P.ma_hv.isin(g.index)]
    lg = lab[lab.seg == s]
    own = lg[~lg[colA].isin(["bam_nut", "coc_loc", "ngoai_bai"])]
    rows.append(dict(
        nhom=s, so_nguoi=len(g), pct_nguoi_hoat_dong=round(len(g) / N * 100, 1),
        trung_vi_ngay=g.days.median(),
        # video (không dùng để chia nhóm)
        cap_nguoi_video=len(pg), pct_cap_xem_het=round(pg.complete.mean() * 100, 1) if len(pg) else np.nan,
        pct_nguoi_xem_het_1=round((g.vdone >= 1).mean() * 100, 1),
        trung_vi_video_xem_het=g.vdone.median(),
        pct_tua_qua_cau_hoi=round(g.skipq.sum() / max(g.seeks.sum(), 1) * 100, 1),
        # AI
        pct_nguoi_nhan_AI=round((g.msgs > 0).mean() * 100, 1),
        tong_tin=int(g.msgs.sum()), pct_tin_bam_nut_hoac_chep=round(g.btn.sum() / max(g.msgs.sum(), 1) * 100, 1),
        pct_nguoi_tra_loi_ban_hoc_AI=round((g.reply > 0).mean() * 100, 1),
        tin_mau300=len(lg), pct_tin_sau_mau300=round(lg[colA].isin(["hoi_sau", "neu_y_rieng"]).mean() * 100, 1) if len(lg) else np.nan,
        # sổ
        pct_mo_so=round((g.nb_open > 0).mean() * 100, 1), pct_viet_so=round((g.nb > 0).mean() * 100, 1),
        # quay lại (không dùng để chia nhóm trực tiếp, nhưng liên quan số ngày: chỉ đọc tham khảo)
        n_quan_sat_ret=int(g.obs_ret.sum()), pct_quay_lai_tuan_sau=round(g[g.obs_ret].ret.mean() * 100, 1),
    ))
S = pd.DataFrame(rows)
S.to_csv(W / "dashboard" / "data" / "segments.csv", index=False)
pd.set_option("display.width", 250)
print(S.T.to_string())
print("\nNhóm lớp của pro:\n", f[f.seg == "pro"].nhom_lop.value_counts().to_string())
print("\nPro chỉ vì sổ (tự viết < 5):", ((f.seg == "pro") & (f.self < MIN_SELF)).sum(),
      "· pro vì AI:", ((f.seg == "pro") & (f.self >= MIN_SELF)).sum())
# độ nhạy ngưỡng
for dd, ss in [(3, 3), (3, 10), (4, 5)]:
    n = ((f.days >= dd) & ((f.self >= ss) | (f.nb >= 1))).sum()
    print(f"Ngưỡng ngày>={dd}, tự viết>={ss}: pro = {n}")
f.to_pickle(Path(os.environ.get("TEMP", ".")) / "c4_features.pkl")
