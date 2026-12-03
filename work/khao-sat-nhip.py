"""Tái lập quan sát nhịp Chặng 1; không ghi chữ người học.
Chạy tại thư mục repo: python work/khao-sat-nhip.py
"""
import collections
import csv
from pathlib import Path

data=Path(__file__).resolve().parent.parent/'data'
def read(name):
    with (data/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
groups={r['ma_hv']:r['nhom_lop'] for r in read('01_learners.csv')}
allowed={u for u,g in groups.items() if g not in ('dev','labcoach-k3')}
sessions=[r for r in read('02_app_sessions.csv') if r['ma_hv'] in allowed]
def people(start,end):
    return {r['ma_hv'] for r in sessions if start <= r['thoi_diem_vn'][:10] <= end}
w0=people('2026-11-16','2026-11-22')
w1=people('2026-11-23','2026-11-29')
print('02: tuần 16–22, tuần 23–29, giao hai tuần:',len(w0),len(w1),len(w0 & w1))
for day in ('2026-11-17','2026-11-27'):
    print('02:',day,'người có sự kiện:',len(people(day,day)))
for hour in ('09','17'):
    ids={r['ma_hv'] for r in sessions if '2026-11-17' <= r['thoi_diem_vn'][:10] <= '2026-11-30' and r['thoi_diem_vn'][11:13]==hour}
    print('02: khung giờ',hour,'số người:',len(ids))
opened=[r for r in read('04_video_events.csv') if r['ma_hv'] in allowed and '2026-11-17' <= r['thoi_diem_vn'][:10] <= '2026-11-30' and r['su_kien']=='video_opened' and r['ngay_hoc']=='9']
by_day=collections.Counter(r['thoi_diem_vn'][:10] for r in opened)
print('04: ngày học 9, số ngày có mở:',len(by_day),'lượt mở 17/11:',by_day['2026-11-17'],'18/11:',by_day['2026-11-18'])
