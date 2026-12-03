import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa
d = add_copy_flags(load()); K = keep_ids(d["L"])
a = learner_activity(d, K)
act = a.groupby("ma_hv").d.nunique().rename("days")
c = in_window(d["c"][d["c"].ma_hv.isin(K)])
f = pd.DataFrame(act)
f["self"] = c[c.self_written].groupby("ma_hv").size()
f["reply"] = c[c.self_written & (c.kieu == "reply")].groupby("ma_hv").size()
f["btn"] = c[c.is_button | c.is_copy].groupby("ma_hv").size()
P = in_window_pairs = video_pairs(d, K)
f["vdone"] = P[P.complete].groupby("ma_hv").size()
ne = d["ne"][d["ne"].ma_hv.isin(K)]
f["nb"] = ne.groupby("ma_hv").size()
f = f.fillna(0)
print(len(f)); print(f.describe(percentiles=[.5,.75,.9,.95]).round(1).to_string())
for dd in [2,3,4]:
    for s in [3,5,10]:
        print(dd, s, ((f.days>=dd)&(f.self>=s)).sum(), ((f.days>=dd)).sum())
