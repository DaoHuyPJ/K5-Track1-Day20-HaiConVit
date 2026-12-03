"""Chặng 1 · Quan sát nhịp từ 02_app_sessions và 04_video_events. Chỉ in số tổng hợp."""
import pandas as pd, sys
D = sys.argv[1] if len(sys.argv) > 1 else "data"
s = pd.read_csv(f"{D}/02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
v = pd.read_csv(f"{D}/04_video_events.csv", parse_dates=["thoi_diem_vn"], low_memory=False)
L = pd.read_csv(f"{D}/01_learners.csv")

print("== 02 su_kien:\n", s.su_kien.value_counts())
s["d"] = s.thoi_diem_vn.dt.date
print("\n== 02: số người hoạt động theo ngày (top 25 ngày đông nhất)")
dau = s.groupby("d").ma_hv.nunique()
print(dau.sort_values(ascending=False).head(25).to_string())
print("\n== 02: thứ trong tuần (số người-ngày)")
pdays = s.drop_duplicates(["ma_hv","d"]).copy()
pdays["wd"] = pd.to_datetime(pdays.d).dt.day_name()
print(pdays.wd.value_counts().to_string())
print("\n== 02: giờ trong ngày (số dòng)")
print(s.thoi_diem_vn.dt.hour.value_counts().sort_index().to_string())

print("\n== 04: video_opened theo ngày (số người)")
vo = v[v.su_kien=="video_opened"].copy()
vo["d"] = vo.thoi_diem_vn.dt.date
print(vo.groupby("d").ma_hv.nunique().to_string())

print("\n== 04: nội dung ngày học N được mở vào những ngày nào (ngày lịch đầu tiên, trung vị, số ngày lịch khác nhau, số người)")
g = vo.groupby("ngay_hoc").agg(first=("d","min"), median=("thoi_diem_vn", lambda x: x.median().date()),
                               last=("d","max"), n_dates=("d","nunique"), n_users=("ma_hv","nunique"))
print(g.to_string())

# % lượt mở của ngày học N rơi vào ngày đỉnh của nó
top = vo.groupby(["ngay_hoc","d"]).size().reset_index(name="n")
share = top.sort_values("n").groupby("ngay_hoc").tail(1).set_index("ngay_hoc")
share["tong"] = vo.groupby("ngay_hoc").size()
share["pct_ngay_dinh"] = (share.n/share.tong*100).round(1)
print("\n== 04: ngày đỉnh của từng ngày học")
print(share[["d","n","tong","pct_ngay_dinh"]].to_string())

# số ngày hoạt động mỗi người mỗi tuần (02)
pdays["wk"] = pd.to_datetime(pdays.d).dt.isocalendar().week
per = pdays.groupby(["ma_hv","wk"]).size()
print("\n== 02: số ngày hoạt động / người / tuần (khi tuần đó có hoạt động)")
print(per.value_counts().sort_index().to_string())
print("\n== 02: số ngày hoạt động khác nhau mỗi người (phân vị)")
print(pdays.groupby("ma_hv").size().describe(percentiles=[.25,.5,.75,.9]).to_string())
