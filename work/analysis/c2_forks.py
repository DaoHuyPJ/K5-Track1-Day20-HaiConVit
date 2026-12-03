"""Chặng 2 · Số cho lọc tài khoản và 5 ngã rẽ, mỗi ngã rẽ hai phương án.
Chạy: python -I -X utf8 work/analysis/c2_forks.py data
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

d = load()
L, c, s, v, ne, nv = d["L"], d["c"], d["s"], d["v"], d["ne"], d["nv"]
ALL = set(L.ma_hv)
K = keep_ids(L)                       # phương án chọn
K_ALT = keep_ids(L, EXCLUDE_ALT)      # phương án bỏ
gmap = L.set_index("ma_hv").nhom_lop

print("=" * 70, "\nN1 · LỌC TÀI KHOẢN")
print(L.nhom_lop.value_counts().to_string())
for name, ids in [("Không lọc", ALL), ("Bỏ: chỉ lọc 'dev'", K_ALT), ("Chọn: lọc dev + labcoach-k3 + (không ghi)", K)]:
    a = learner_activity(d, ids, window=False)
    act = a.ma_hv.nunique()
    cc = c[c.ma_hv.isin(ids)]
    per = cc.groupby("ma_hv").size()
    top10 = per.sort_values(ascending=False).head(10)
    print(f"\n[{name}] tài khoản={len(ids)} · có hoạt động (toàn kỳ)={act} · tin chat={len(cc)}"
          f" · tin/người có chat={per.mean():.1f} · top10 nhóm={top10.index.map(gmap).value_counts().to_dict()}")
    print(f"   % người hoạt động có ≥1 tin chat: {pct(cc.ma_hv.nunique(), act)}")
dev_chat = c[c.ma_hv.map(gmap) == "dev"]
print(f"\nNhóm dev: {dev_chat.ma_hv.nunique()} người, {len(dev_chat)} tin = {len(dev_chat)/len(c)*100:.1f}% tổng tin;"
      f" tin/người = {len(dev_chat)/max(dev_chat.ma_hv.nunique(),1):.1f}")

print("\nTài khoản chưa từng dùng (sau lọc):")
a_all = learner_activity(d, K, window=False)
never = K - set(a_all.ma_hv)
print(f"   {pct(len(never), len(K))}")
print("   theo nhóm (chưa dùng / tổng):")
for g_, ids_g in L[L.ma_hv.isin(K)].groupby("nhom_lop").ma_hv:
    ids_g = set(ids_g)
    print(f"     {g_}: {len(ids_g & never)}/{len(ids_g)}")

print("=" * 70, "\nN2 · AI LÀ NGƯỜI HOẠT ĐỘNG, KHOẢNG NÀO")
a_full = learner_activity(d, K, window=False)
a_win = learner_activity(d, K, window=True)
print(f"Bỏ: có dấu vết ở bất kỳ file nào, toàn kỳ 10/09–30/11: {a_full.ma_hv.nunique()} người")
print(f"Chọn: có dấu vết do người học khởi phát (02,04,05,07,08), khoảng chung 07/10–30/11: {a_win.ma_hv.nunique()} người")
only02 = set(s[s.ma_hv.isin(K)].ma_hv)
print(f"Phương án hẹp (chỉ tính 02 phiên app), toàn kỳ: {len(only02)} người")
chat_users = set(c[c.ma_hv.isin(K)].ma_hv)
print(f"Có chat nhưng không có dòng 02 nào: {len(chat_users - only02)} người"
      f" (trong đó chat trước 25/09, khi 02 chưa ghi: {c[c.ma_hv.isin(chat_users-only02) & (c.thoi_diem_vn < '2026-09-25')].ma_hv.nunique()})")
# ví dụ: tỷ lệ dùng AI theo hai mẫu số
for nm, act_set, cc in [("Toàn kỳ", set(a_full.ma_hv), c[c.ma_hv.isin(K)]),
                        ("Khoảng chung", set(a_win.ma_hv), in_window(c[c.ma_hv.isin(K)]))]:
    print(f"  % dùng AI ({nm}): ≥1 tin bất kỳ {pct(cc.ma_hv.nunique(), len(act_set))};"
          f" ≥1 tin tự viết (bỏ bấm nút) {pct(cc[~cc.is_button].ma_hv.nunique(), len(act_set))}")

print("=" * 70, "\nN3 · XEM HẾT")
p = video_pairs(d, K)
p = p[p.dur.notna()]
opens = v[(v.su_kien == "video_opened") & v.ma_hv.isin(K) & v.video.isin(p.video)]
print(f"Cặp người×video (có độ dài): {len(p)} · lượt mở: {len(opens)}")
print(f"Chọn: phủ (hợp đoạn, trùng tính 1 lần) ≥ 90%: {pct(int(p.complete.sum()), len(p))}")
print(f"Bỏ: có sự kiện video_ended: {pct(int(p.has_ended.sum()), len(p))}")
print(f"Bỏ: tính theo lượt mở (cặp xem hết / số lượt mở): {pct(int(p.complete.sum()), len(opens))}")
for th in [0.8, 0.9, 0.95]:
    print(f"   ngưỡng {int(th*100)}%: {pct(int((p.cover >= th).sum()), len(p))}")
raw = p.cover_raw >= 0.9
print(f"Cộng thẳng không bỏ trùng ≥90%: {pct(int(raw.sum()), len(p))} · số cặp cover_raw > 100%: {int((p.cover_raw > 1.0).sum())}")
e_not = p[p.has_ended & ~p.complete]
print(f"Có video_ended nhưng phủ < 90%: {len(e_not)} cặp; trong đó có tua: {int((e_not.n_seek>0).sum())}; phủ trung vị {e_not.cover.median():.0%}")
c_not = p[p.complete & ~p.has_ended]
print(f"Phủ ≥ 90% nhưng không có video_ended: {len(c_not)} cặp")
peo = p.groupby("ma_hv").complete.any()
print(f"Người xem hết ≥1 video: {pct(int(peo.sum()), len(peo))} người có mở video;"
      f" theo video_ended: {pct(int(p.groupby('ma_hv').has_ended.any().sum()), len(peo))}")
print(f"Mẫu số người hoạt động khoảng chung: xem hết ≥1 video {pct(int(peo.sum()), a_win.ma_hv.nunique())}")

print("=" * 70, "\nN4 · AI DÙNG SỔ HIỂU BÀI")
nvK, neK = nv[nv.ma_hv.isin(K)], ne[ne.ma_hv.isin(K)]
opened = set(nvK[nvK.su_kien == "so_hieu_bai_opened"].ma_hv)
wrote = set(neK[neK.hoc_vien_viet.fillna("").str.strip() != ""].ma_hv) | set(nvK[nvK.su_kien == "so_hieu_bai_reviewed"].ma_hv)
rewrote = set(neK[neK.so_lan_nho_nhan_xet >= 2].ma_hv)
act_since = set(a_win[a_win.thoi_diem_vn >= NOTEBOOK_LAUNCH].ma_hv)
print(f"Mở tab sổ: {len(opened)} · viết ≥1 ý: {len(wrote)} · viết lại sau nhận xét (≥2 lần nhờ): {len(rewrote)}")
for nm, den in [("toàn bộ tài khoản (đã lọc)", len(K)), ("người hoạt động khoảng chung", a_win.ma_hv.nunique()),
                ("người hoạt động từ 17/11", len(act_since))]:
    print(f"  mẫu số {nm}={den}: mở {len(opened)/den*100:.1f}% · viết {len(wrote)/den*100:.1f}% · viết lại {len(rewrote)/den*100:.1f}%")
print(f"  viết trong số người mở: {pct(len(wrote & opened), len(opened))}")
print(f"  07 trước 17/11? {int((neK.tao_luc_vn < NOTEBOOK_LAUNCH).sum())} dòng")

print("=" * 70, "\nN5 · QUAY LẠI")
sK = in_window(s[s.ma_hv.isin(K)])
sess = sK[sK.su_kien == "session_started"].groupby("ma_hv").size()
days02 = sK.assign(d=sK.thoi_diem_vn.dt.normalize()).groupby("ma_hv").d.nunique()
days_all = a_win.groupby("ma_hv").d.nunique()
both = pd.concat([sess.rename("sess"), days02.rename("days02"), days_all.rename("days_all")], axis=1).fillna(0)
print(f"Người có ≥2 phiên (session_started): {int((both.sess>=2).sum())} · có ≥2 ngày hoạt động (mọi file): {int((both.days_all>=2).sum())}"
      f" · trên {len(both)} người")
print(f"Người có số ngày hoạt động > số phiên: {int((both.days_all > both.sess).sum())}"
      f" (để tab mở / phiên không được ghi lại); người 0 phiên mà có hoạt động: {int((both.sess==0).sum())}")
# retention theo tuần, mốc = tuần hoạt động đầu tiên
a = a_win.copy()
a["wk"] = ((a.d - pd.Timestamp("2026-10-05")).dt.days // 7)   # tuần bắt đầu thứ Hai 05/10
first = a.groupby("ma_hv").wk.min().rename("w0")
a = a.join(first, on="ma_hv"); a["k"] = a.wk - a.w0
coh = a.groupby("w0").ma_hv.nunique()
ret = a[a.k == 1].groupby("w0").ma_hv.nunique().reindex(coh.index).fillna(0)
ret2 = a[a.k == 2].groupby("w0").ma_hv.nunique().reindex(coh.index).fillna(0)
wk_label = {w: (pd.Timestamp("2026-10-05") + pd.Timedelta(weeks=int(w))).strftime("%d/%m") for w in coh.index}
print("Cohort theo tuần bắt đầu (ngày-hoạt-động, mọi file):")
for w in coh.index:
    print(f"  tuần {wk_label[w]}: n={coh[w]} · quay lại tuần+1 {ret[w]:.0f} ({ret[w]/coh[w]*100:.0f}%) · tuần+2 {ret2[w]:.0f} ({ret2[w]/coh[w]*100:.0f}%)")
# phương án bỏ: dựa trên phiên 02
sa = sK[sK.su_kien == "session_started"].copy()
sa["wk"] = ((sa.thoi_diem_vn.dt.normalize() - pd.Timestamp("2026-10-05")).dt.days // 7)
sa = sa.join(first, on="ma_hv"); sa["k"] = sa.wk - sa.w0
r_s = sa[sa.k == 1].groupby("w0").ma_hv.nunique().reindex(coh.index).fillna(0)
for w in coh.index:
    print(f"  [phiên 02] tuần {wk_label[w]}: quay lại tuần+1 {r_s[w]:.0f} ({r_s[w]/coh[w]*100:.0f}%)")
