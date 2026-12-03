"""Chặng 2 · Bộ metric + bảng tổng hợp cho dashboard (chỉ số, không chữ người học).
Chạy: python -I -X utf8 work/analysis/c2_metrics.py data
Xuất: work/dashboard/data/*.csv
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

OUT = Path(os.path.dirname(os.path.abspath(__file__))).parent / "dashboard" / "data"
OUT.mkdir(parents=True, exist_ok=True)

d = load()
L, c, s, v, m, ne, nv = d["L"], d["c"], d["s"], d["v"], d["m"], d["ne"], d["nv"]
K = keep_ids(L)
A = learner_activity(d, K, window=True)              # hoạt động người học, khoảng chung
ACT = set(A.ma_hv)
cK = in_window(c[c.ma_hv.isin(K)]).copy()
P = video_pairs(d, K); P = P[P.dur.notna()]
summary = {}

def put(k, val, note=""):
    summary[k] = (val, note); print(f"{k}: {val}  {note}")

# ---------- tương tác tự tạo (self-generated) ----------
self_chat = cK[~cK.is_button & (cK.cau_hoc_vien_viet.fillna('').str.strip().str.len() > 3)]
nb_write = ne[ne.ma_hv.isin(K) & (ne.hoc_vien_viet.fillna('').str.strip() != '')]
sg = pd.concat([self_chat[["ma_hv", "thoi_diem_vn", "ngay_hoc"]],
                nb_write[["ma_hv", "tao_luc_vn", "ngay_hoc"]].rename(columns={"tao_luc_vn": "thoi_diem_vn"})])

# ---------- Activation ----------
first = A.groupby("ma_hv").thoi_diem_vn.min().rename("t0")
obs = first[first <= WIN_END - pd.Timedelta(days=7)]           # đủ 7 ngày quan sát
vflush = v[(v.su_kien == "video_segments_flushed") & v.ma_hv.isin(K)].copy()
# thời điểm một cặp người×video lần đầu đạt ngưỡng: lấy thời điểm flush cuối cùng của cặp đã xem hết (xấp xỉ)
comp_pairs = P[P.complete][["ma_hv", "video"]]
ct = vflush.merge(comp_pairs, on=["ma_hv", "video"]).groupby(["ma_hv", "video"]).thoi_diem_vn.max().reset_index()
first_comp = ct.groupby("ma_hv").thoi_diem_vn.min()
first_sg = sg.groupby("ma_hv").thoi_diem_vn.min()
df = obs.to_frame().join(first_comp.rename("tc")).join(first_sg.rename("ts"))
w = pd.Timedelta(days=7)
act_v = (df.tc - df.t0 <= w)
act_vs = act_v & (df.ts - df.t0 <= w)
put("activation_chon", pct(int(act_vs.sum()), len(df)), "xem hết ≥1 video VÀ ≥1 tương tác tự tạo trong 7 ngày từ hoạt động đầu tiên")
put("activation_chi_video", pct(int(act_v.sum()), len(df)), "chỉ cần xem hết ≥1 video trong 7 ngày")
# so sánh mốc = ngày tạo tài khoản
created = pd.to_datetime(L.set_index("ma_hv").ngay_tao_tai_khoan)
df2 = df.join(created.rename("tc0"))
put("activation_moc_tao_tk", pct(int(((df2.tc - df2.tc0 <= w) & (df2.ts - df2.tc0 <= w)).sum()), len(df2)),
    "cùng luật nhưng mốc = ngày tạo tài khoản")

# ---------- North Star: buổi học-trước trọn vẹn ----------
cp = P[P.complete].groupby(["ma_hv", "ngay_hoc"]).size().rename("n_comp").reset_index()
sgd = sg.dropna(subset=["ngay_hoc"]).groupby(["ma_hv", "ngay_hoc"]).size().rename("n_sg").reset_index()
ns = cp.merge(sgd, on=["ma_hv", "ngay_hoc"], how="left").fillna({"n_sg": 0})
ns_full = ns[ns.n_sg > 0]
put("north_star_tong", len(ns_full), "cặp người×ngày học: xem hết ≥1 video của ngày N VÀ ≥1 tương tác tự tạo về ngày N")
put("cap_xem_het_ngay_hoc", len(ns), "cặp người×ngày học có ≥1 video xem hết (không cần tương tác)")
# theo tuần (tuần của lần flush cuối của video xem hết)
ct["ngay_hoc"] = ct.video.map(d["vid"].set_index("video").ngay_hoc)
wk = ct.groupby(["ma_hv", "ngay_hoc"]).thoi_diem_vn.min().reset_index()
wk = wk.merge(ns_full[["ma_hv", "ngay_hoc"]], on=["ma_hv", "ngay_hoc"], how="left", indicator=True)
wk["week"] = wk.thoi_diem_vn.dt.to_period("W-SUN").dt.start_time
nsw = wk.groupby("week").agg(xem_het=("ma_hv", "size"), tron_ven=("_merge", lambda x: (x == "both").sum())).reset_index()
nsw.to_csv(OUT / "north_star_weekly.csv", index=False)
print(nsw.to_string())

# ---------- Engagement ----------
days = A.groupby("ma_hv").d.nunique()
feat = pd.DataFrame(index=sorted(ACT))
feat["video"] = feat.index.isin(set(v[v.ma_hv.isin(ACT) & v.su_kien.eq("video_opened")].ma_hv))
feat["ai"] = feat.index.isin(set(self_chat.ma_hv))
feat["sổ"] = feat.index.isin(set(nb_write.ma_hv))
put("engagement_ngay_hoat_dong_trung_vi", f"{days.median():.0f} ngày (p75 {days.quantile(.75):.0f})", "trên người hoạt động khoảng chung")
put("engagement_do_rong_2tn", pct(int((feat.sum(axis=1) >= 2).sum()), len(feat)), "≥2 tính năng (mở video / chat tự viết / viết sổ)")
nday = cp.groupby("ma_hv").size()
put("engagement_do_sau_ngay_hoc_xem_het", f"trung vị {nday.median():.0f} ngày học (người có ≥1 video xem hết, n={len(nday)})", "")

# ---------- Video: drop-off ----------
bins = np.arange(0, 101)
reach = np.zeros(len(bins))
for segs, dur in zip(P.segs, P.dur):
    if not isinstance(segs, list) or not segs or not dur:
        continue
    cov = np.zeros(len(bins), bool)
    for a, b in segs:
        lo, hi = int(max(0, a / dur * 100)), int(min(100, b / dur * 100))
        cov[lo:hi + 1] = True
    reach += cov
drop = pd.DataFrame({"pct_video": bins, "so_cap_da_phat_toi": reach.astype(int)})
drop["ty_le"] = drop.so_cap_da_phat_toi / len(P)
drop.to_csv(OUT / "video_dropoff.csv", index=False)
print("drop-off @0,10,25,50,75,90,100:", drop.set_index("pct_video").ty_le.loc[[0, 10, 25, 50, 75, 90, 100]].round(3).to_dict())
byday = P.groupby("ngay_hoc").agg(cap=("complete", "size"), xem_het=("complete", "sum")).reset_index()
byday["ty_le"] = byday.xem_het / byday.cap
byday.to_csv(OUT / "video_completion_by_day.csv", index=False)
put("video_xem_het_cap", pct(int(P.complete.sum()), len(P)), "cặp người×video, phủ ≥90% (trùng tính 1 lần)")
hid = vflush.ly_do_ghi.value_counts()
put("video_ly_do_hidden", pct(int(hid.get("hidden", 0)), int(hid.sum())), "lượt flush do chuyển tab/thu nhỏ")

# ---------- Guardrail ----------
skipq = P[P.complete & (P.n_skip_q > 0)]
put("guardrail_xem_het_nhung_tua_qua_cau_hoi", pct(len(skipq), int(P.complete.sum())), "cặp xem hết mà có tua vượt câu hỏi bật lên")
seekK = v[(v.su_kien == "video_seeked") & v.ma_hv.isin(K)]
put("tua_qua_cau_hoi_tong", pct(int((seekK.tua_qua_cau_hoi.fillna(0) > 0).sum()), len(seekK)), "lượt tua vượt câu hỏi / tổng lượt tua")
lat = cK.do_tre_ms.dropna()
put("guardrail_do_tre_ai_p50_p90", f"p50 {lat.median()/1000:.1f}s · p90 {lat.quantile(.9)/1000:.1f}s (n={len(lat)})", "")
rep = cK.lan_hoi_thu_ve_cung_cau.dropna()
put("hoi_lai_cung_cau", pct(int((rep >= 2).sum()), len(rep)), "tin hỏi lần ≥2 về cùng câu, trong các tin hỏi khi đang làm bài")

# ---------- AI: tự đáp lời bạn học AI ----------
mK = in_window(m[m.ma_hv.isin(K)]).sort_values(["ma_hv", "thoi_diem_vn"]).copy()
mK["next_agent"] = mK.groupby("ma_hv").agent.shift(-1)
mK["gap_next"] = (mK.groupby("ma_hv").thoi_diem_vn.shift(-1) - mK.thoi_diem_vn).dt.total_seconds()
ask = mK[mK.agent.isin(["Ducky Hay Hỏi", "Naveen Thinking"])]
auto = (ask.next_agent == "Trợ giảng Snoop") & ask.gap_next.between(25, 60)
put("hoi_nguoc_bi_snoop_tu_tra_loi", pct(int(auto.sum()), len(ask)), "câu hỏi ngược của Ducky/Naveen mà Snoop tự trả lời 25–60s sau (người học không đáp)")
replies = cK[cK.kieu == "reply"]
put("tin_reply_nguoi_hoc", len(replies), f"so với {len(ask)} câu hỏi ngược hiện ra")
put("ai_tin_bam_nut", pct(int(cK.is_button.sum()), len(cK)), "tin bấm nút / tổng tin (khoảng chung)")
put("ai_nguoi_dung_tu_viet", pct(self_chat.ma_hv.nunique(), len(ACT)), "người có ≥1 tin tự viết (>3 ký tự, bỏ bấm nút) / người hoạt động")
put("ai_nguoi_dung_bat_ky", pct(cK.ma_hv.nunique(), len(ACT)), "người có ≥1 tin bất kỳ / người hoạt động")
sc = cK[["ngay_hoc", "vi_tri_trong_video_giay", "is_button", "kieu"]].dropna(subset=["vi_tri_trong_video_giay"])
sc.to_csv(OUT / "ai_question_positions.csv", index=False)   # chỉ vị trí và loại, không chữ
put("ai_tin_co_vi_tri", pct(len(sc), len(cK)), "tin có vi_tri_trong_video_giay")

# ---------- Sổ hiểu bài theo ngày ----------
nvK = nv[nv.ma_hv.isin(K)].copy(); nvK["d"] = nvK.thoi_diem_vn.dt.normalize()
neK = ne[ne.ma_hv.isin(K)].copy(); neK["d"] = neK.tao_luc_vn.dt.normalize()
days_idx = pd.date_range(NOTEBOOK_LAUNCH, "2026-11-30")
nbd = pd.DataFrame(index=days_idx)
nbd["mo_so"] = nvK[nvK.su_kien == "so_hieu_bai_opened"].groupby("d").ma_hv.nunique()
nbd["viet"] = neK[neK.hoc_vien_viet.fillna('').str.strip() != ''].groupby("d").ma_hv.nunique()
nbd["viet_lai"] = nvK[(nvK.su_kien == "so_hieu_bai_reviewed") & (nvK.lan_nho_nhan_xet >= 2)].groupby("d").ma_hv.nunique()
nbd["hoat_dong"] = A[A.d >= NOTEBOOK_LAUNCH].groupby("d").ma_hv.nunique()
nbd = nbd.fillna(0).astype(int).rename_axis("ngay").reset_index()
nbd.to_csv(OUT / "notebook_daily.csv", index=False)
print(nbd.to_string())

# ---------- Retention tuần ----------
a = A.copy()
a["wk"] = (a.d - pd.Timestamp("2026-10-05")).dt.days // 7
f0 = a.groupby("ma_hv").wk.min().rename("w0"); a = a.join(f0, on="ma_hv"); a["k"] = a.wk - a.w0
rows = []
last_wk = (pd.Timestamp("2026-11-30") - pd.Timestamp("2026-10-05")).days // 7
for w0, g in a.groupby("w0"):
    n = g.ma_hv.nunique()
    for k in range(0, 4):
        observable = w0 + k <= last_wk
        rows.append({"tuan_bat_dau": (pd.Timestamp("2026-10-05") + pd.Timedelta(weeks=int(w0))).date(), "n": n, "ky": k,
                     "quay_lai": g[g.k == k].ma_hv.nunique() if observable else None,
                     "ty_le": g[g.k == k].ma_hv.nunique() / n if observable else None})
ret = pd.DataFrame(rows); ret.to_csv(OUT / "retention_weekly.csv", index=False)
main = ret[ret.tuan_bat_dau == pd.Timestamp("2026-11-09").date()]
print(main.to_string())

# ---------- trước / sau 17/11 ----------
pre = (A.d >= "2026-11-09") & (A.d < NOTEBOOK_LAUNCH); post = (A.d >= NOTEBOOK_LAUNCH) & (A.d <= "2026-11-23")
put("nguoi_hd_tuan_09_11", A[pre].ma_hv.nunique(), ""); put("nguoi_hd_17_23_11", A[post].ma_hv.nunique(), "")

pd.DataFrame([{"metric": k, "gia_tri": v_, "ghi_chu": n_} for k, (v_, n_) in summary.items()]).to_csv(OUT / "summary.csv", index=False)
