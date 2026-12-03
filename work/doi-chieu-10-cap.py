"""Kiểm tự động độc lập bằng quét điểm đầu/cuối, không phải kiểm tay.
Chạy: python work/doi-chieu-10-cap.py
"""
import collections
import csv
from pathlib import Path

root=Path(__file__).resolve().parent.parent
with (root/'work'/'kiem-tay-10-cap.csv').open(encoding='utf-8-sig',newline='') as f:
    sample=list(csv.DictReader(f))
keys={(r['ma_hv'],r['video']) for r in sample}
segments=collections.defaultdict(list)
with (root/'data'/'04_video_events.csv').open(encoding='utf-8-sig',newline='') as f:
    for row in csv.DictReader(f):
        key=(row['ma_hv'],row['video'])
        if key in keys and '2026-11-17' <= row['thoi_diem_vn'][:10] <= '2026-11-30' and row['su_kien']=='video_segments_flushed':
            segments[key].extend(row['cac_doan_da_xem'].split(';'))
correct=0
for row in sample:
    key=(row['ma_hv'],row['video'])
    duration=float(row['do_dai_giay'])
    boundaries=[]
    for part in segments[key]:
        if not part:
            continue
        a,b=map(float,part.split('-'))
        a,b=max(0,a),min(duration,b)
        if a < b:
            boundaries.extend(((a,1),(b,-1)))
    active=0
    previous=0
    total=0
    for point,change in sorted(boundaries):
        if active>0:
            total+=point-previous
        active+=change
        previous=point
    independent=round(total/duration*100,2)
    matches=abs(independent-float(row['phu_song_code_pct']))<0.01
    correct+=matches
    print(f"{key[0]} {key[1]}: {independent:.2f}% — {'khớp' if matches else 'lệch'}")
print(f"Kiểm tự động độc lập: {correct}/{len(sample)}; không phải kiểm tay.")
