"""Chặng 2 · Kiểm 3 giả thuyết (tương quan, không phải nhân quả)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa
d = load(); L, c, ne = d["L"], d["c"], d["ne"]
K = keep_ids(L); A = learner_activity(d, K); ACT = set(A.ma_hv)
cK = in_window(c[c.ma_hv.isin(K)])
selfc = cK[~cK.is_button & (cK.cau_hoc_vien_viet.fillna('').str.strip().str.len() > 3)]
P = video_pairs(d, K); P = P[P.dur.notna() & P.ma_hv.isin(ACT)]
days = A.groupby("ma_hv").d.nunique()
u = pd.DataFrame(index=sorted(ACT))
u["ai_self"] = u.index.isin(set(selfc.ma_hv))
u["ai_btn_only"] = u.index.isin(set(cK[cK.is_button].ma_hv)) & ~u.ai_self
u["days"] = days
u["pairs"] = P.groupby("ma_hv").size(); u["comp"] = P.groupby("ma_hv").complete.sum()
u = u.fillna(0)
print("H1 · tự viết cho AI vs không (trong người có mở video)")
for k, g in u[u.pairs > 0].groupby("ai_self"):
    print(f"  ai_self={k}: n={len(g)} · tỷ lệ cặp xem hết {g.comp.sum()/g.pairs.sum():.1%} · ngày hoạt động trung vị {g.days.median():.0f} · ≥3 ngày {(g.days>=3).mean():.1%}")
g = u[(u.pairs > 0) & u.ai_btn_only]
print(f"  chỉ bấm nút: n={len(g)} · xem hết {g.comp.sum()/g.pairs.sum():.1%} · ngày trung vị {g.days.median():.0f}")
print("H2 · viết sổ vs chỉ mở sổ / không mở (người hoạt động từ 17/11), quay lại sau lần dùng sổ đầu")
nv = d["nv"][d["nv"].ma_hv.isin(K)]
wrote = set(ne[ne.ma_hv.isin(K) & (ne.hoc_vien_viet.fillna('').str.strip() != '')].ma_hv)
opened = set(nv[nv.su_kien == "so_hieu_bai_opened"].ma_hv)
since = A[A.d >= NOTEBOOK_LAUNCH]
dd = since.groupby("ma_hv").d.nunique()
for nm, ids in [("viết", wrote), ("mở không viết", opened - wrote), ("không mở", set(dd.index) - opened)]:
    x = dd[dd.index.isin(ids)]
    print(f"  {nm}: n={len(x)} · ngày hoạt động từ 17/11 trung vị {x.median():.0f} · ≥3 ngày {(x>=3).mean():.1%}")
print("H3 · người nhắn nhiều: tỷ lệ tin bấm nút")
per = cK.groupby("ma_hv").agg(n=("is_button", "size"), btn=("is_button", "sum"))
top = per.sort_values("n", ascending=False).head(20)
print(f"  top20 người nhắn nhiều: {top.btn.sum()}/{top.n.sum()} tin bấm nút = {top.btn.sum()/top.n.sum():.1%};"
      f" số người >50% bấm nút: {(top.btn/top.n > .5).sum()}/20")
rest = per.drop(top.index)
print(f"  còn lại: {rest.btn.sum()}/{rest.n.sum()} = {rest.btn.sum()/rest.n.sum():.1%}")
