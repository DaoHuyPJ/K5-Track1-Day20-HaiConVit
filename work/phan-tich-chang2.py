"""Tính Chặng 2 từ CSV gốc. Không đưa nội dung người học vào kết quả.
Chạy tại thư mục repo: python work/phan-tich-chang2.py
"""
import collections
import csv
import datetime as dt
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
OUT = ROOT / 'work' / 'dashboard'
START, END = '2026-11-17', '2026-11-30'
EXCLUDED = {'dev', 'labcoach-k3'}

def read(name):
    with (DATA / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

files = {p.name[:2]: read(p.name) for p in DATA.glob('0*.csv')}
groups = {r['ma_hv']: r['nhom_lop'] for r in files['01']}
all_ids = set(groups)
allowed = {u for u, group in groups.items() if group not in EXCLUDED}
ids = ('02', '04', '05', '06', '08')

def within(r):
    return START <= r['thoi_diem_vn'][:10] <= END

def active(pool):
    return {r['ma_hv'] for n in ids for r in files[n] if r['ma_hv'] in pool and within(r)}

users = active(allowed)
days = collections.defaultdict(set)
first = {}
for n in ids:
    for r in files[n]:
        user = r['ma_hv']
        if user not in allowed:
            continue
        stamp = r['thoi_diem_vn']
        if user not in first or stamp < first[user]:
            first[user] = stamp
        if within(r):
            days[user].add(stamp[:10])
session_rows = [r for r in files['02'] if r['ma_hv'] in users and within(r)]
session_counts = collections.Counter(r['ma_hv'] for r in session_rows if r['su_kien'] == 'session_started')
window_events = [r for r in files['04'] if r['ma_hv'] in users and within(r)]
length = {r['video']: float(r['do_dai_giay']) for r in files['03'] if r['do_dai_giay']}

def parse_segments(value, max_length):
    result = []
    for part in value.split(';'):
        if not part:
            continue
        try:
            a, b = map(float, part.split('-'))
        except ValueError as exc:
            raise ValueError(f'Invalid segment: {part!r}') from exc
        a, b = max(0.0, a), min(max_length, b)
        if b > a:
            result.append((a, b))
    return result

def union(intervals):
    out = []
    for a, b in sorted(intervals):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out

segments = collections.defaultdict(list)
last_recorded = {}
seen = set()
ended = set()
for sequence, r in enumerate(window_events):
    key = (r['ma_hv'], r['video'])
    seen.add(key)
    if r['su_kien'] == 'video_ended':
        ended.add(key)
    if r['su_kien'] == 'video_segments_flushed' and r['video'] in length:
        parts = parse_segments(r['cac_doan_da_xem'], length[r['video']])
        segments[key].extend(parts)
        if parts:
            observation = (r['thoi_diem_vn'], sequence, parts[-1][1])
            if key not in last_recorded or observation[:2] > last_recorded[key][:2]:
                last_recorded[key] = observation
merged = {key: union(parts) for key, parts in segments.items()}
eligible = {key for key in seen if key[1] in length}
coverage = {key: sum(b-a for a,b in merged.get(key, [])) / length[key[1]] for key in eligible}
completed = {key for key in eligible if coverage[key] >= .9}

chats = [r for r in files['05'] if r['ma_hv'] in users and within(r)]
chat_users = {r['ma_hv'] for r in chats}
snoop_users = {r['ma_hv'] for r in chats if r['agent_tra_loi'] == 'Trợ giảng Snoop'}
opens = {r['ma_hv'] for r in files['08'] if r['ma_hv'] in users and within(r) and r['su_kien'] == 'so_hieu_bai_opened'}
entries = [r for r in files['07'] if r['ma_hv'] in users and START <= r['tao_luc_vn'][:10] <= END and r['che_do'] == 'viet' and r['hoc_vien_viet'].strip()]
writers = {r['ma_hv'] for r in entries}

# A 2nd review for the same entry AFTER a first review is a subsequent behavior,
# not proof that text changed, or that learning occurred.
review = collections.defaultdict(dict)
for r in files['08']:
    if r['ma_hv'] not in users or not within(r) or r['su_kien'] != 'so_hieu_bai_reviewed' or r['che_do'] != 'viet':
        continue
    key = (r['ma_hv'], r['ngay_hoc'], r['module'], r['y_chinh'])
    if r['lan_nho_nhan_xet'] in ('1', '2'):
        rank = r['lan_nho_nhan_xet']
        review[key][rank] = min(review[key].get(rank, r['thoi_diem_vn']), r['thoi_diem_vn'])
review1 = {key for key,v in review.items() if '1' in v}
review2 = {key for key,v in review.items() if '1' in v and '2' in v and v['2'] > v['1']}

# Cohort: calendar week 16-22 November, first *observed* activity in available
# logs; week 1 is 23-29 November. First observed can differ from true first use.
cohort = {u for u,t in first.items() if '2026-11-16' <= t[:10] <= '2026-11-22'}
returned = {u for u in cohort if any('2026-11-23' <= d <= '2026-11-29' for d in days[u])}

# Activation proxy: cohort first observed 17-23 November and has >=90% unique
# coverage of a single video in the first 7*24 hours of observed activity.
activation_cohort = {u for u,t in first.items() if '2026-11-17' <= t[:10] <= '2026-11-23'}
act_segments = collections.defaultdict(list)
for r in files['04']:
    u, video = r['ma_hv'], r['video']
    if u not in activation_cohort or video not in length or r['su_kien'] != 'video_segments_flushed':
        continue
    when = dt.datetime.fromisoformat(r['thoi_diem_vn'])
    start = dt.datetime.fromisoformat(first[u])
    if start <= when < start + dt.timedelta(days=7):
        act_segments[(u,video)].extend(parse_segments(r['cac_doan_da_xem'], length[video]))
activated = {u for (u,v), spans in act_segments.items() if sum(b-a for a,b in union(spans)) / length[v] >= .9}

# The latency guardrail is restricted to captured Snoop responses, preventing a
# missing value from being mistaken for a fast response.
latencies = [int(r['do_tre_ms']) for r in chats if r['agent_tra_loi'] == 'Trợ giảng Snoop' and r['do_tre_ms'].isdigit()]
slow = sum(x > 5000 for x in latencies)
video_users = {u for u,v in completed}
group_members = [
    ('Ghé một ngày', {u for u in users if len(days[u]) == 1}),
    ('Nhiều ngày · không chat / viết Sổ', {u for u in users if len(days[u]) >= 2 and u not in chat_users and u not in writers}),
    ('Nhiều ngày · có chat / viết Sổ', {u for u in users if len(days[u]) >= 2 and (u in chat_users or u in writers)}),
]

# Distribution of observed reach: any flushed segment contains the point at
# 10%, 20%, ... 90%. Seeking can reach a point without watching earlier parts.
reach = []
for pct in range(10,100,10):
    count = sum(any(a <= length[v] * pct / 100 < b for a,b in merged.get((u,v),[])) for u,v in eligible)
    reach.append({'pct': pct, 'count': count})
last_position = {key: observation[2] / length[key[1]] for key,observation in last_recorded.items()}
last_bins = []
for lo in range(0,100,20):
    hi=lo+20
    count=sum(1 for pos in last_position.values() if lo/100 <= pos and (pos < hi/100 if hi < 100 else pos <= 1.0))
    last_bins.append({'label':f'{lo}–{hi}%', 'count':count})

time_bins = [('0–2 phút',0,120),('2–5 phút',120,300),('5–10 phút',300,600),('10 phút trở lên',600,float('inf'))]
def numeric(value):
    try:
        return float(value)
    except ValueError:
        return None

positions = []
for label,lo,hi in time_bins:
    positions.append({'label': label, 'count': sum(1 for r in chats if numeric(r['vi_tri_trong_video_giay']) is not None and lo <= numeric(r['vi_tri_trong_video_giay']) < hi)})
position_missing = sum(numeric(r['vi_tri_trong_video_giay']) is None for r in chats)
calendar = []
for n in range(14):
    date = (dt.date(2026,11,17)+dt.timedelta(days=n)).isoformat()
    opening = {r['ma_hv'] for r in files['08'] if r['ma_hv'] in users and r['thoi_diem_vn'][:10] == date and r['su_kien'] == 'so_hieu_bai_opened'}
    writing = {r['ma_hv'] for r in entries if r['tao_luc_vn'][:10] == date}
    repeated = {r['ma_hv'] for r in files['08'] if r['ma_hv'] in users and r['thoi_diem_vn'][:10] == date and r['su_kien'] == 'so_hieu_bai_reviewed' and r['che_do'] == 'viet' and r['lan_nho_nhan_xet'].isdigit() and int(r['lan_nho_nhan_xet']) >= 2}
    calendar.append({'date':date, 'open':len(opening), 'write':len(writing), 'repeat':len(repeated)})

all_events = {r['ma_hv'] for n in ('02','04','05','06','07','08') for r in files[n] if r['ma_hv'] in all_ids}
group_activity = []
for group in sorted(set(groups.values())):
    members = {u for u,g in groups.items() if g == group}
    group_activity.append({'group': group, 'accounts': len(members), 'ever_observed': len(members & all_events)})

summary = {
  'window': {'start': START, 'end': END},
  'accounts': len(all_ids), 'allowed_accounts': len(allowed), 'excluded_accounts': len(all_ids-allowed),
  'active_all':len(active(all_ids)), 'active':len(users), 'no_any_record':len(all_ids-all_events),
  'active_sessions':len({r['ma_hv'] for r in session_rows}),
  'sessions_twice':sum(n>=2 for n in session_counts.values()), 'days_twice':sum(len(d)>=2 for d in days.values()),
  'pairs':len(eligible), 'pairs_unknown_length':len(seen-eligible), 'pairs_90':len(completed), 'pairs_ended':len(ended & eligible), 'ended_under_90':len((ended & eligible)-completed),
  'video_users':len(video_users), 'chat_users':len(chat_users), 'snoop_users':len(snoop_users), 'chat_messages':len(chats), 'chat_snoop':sum(r['agent_tra_loi']=='Trợ giảng Snoop' for r in chats),
  'opens':len(opens), 'writers':len(writers), 'reviewed_once':len(review1), 'reviewed_twice':len(review2),
  'cohort_week0':len(cohort), 'cohort_week1_return':len(returned),
  'activation_cohort':len(activation_cohort), 'activated':len(activated),
  'slow_over_5s':slow, 'latency_n':len(latencies), 'latency_all':sum(r['agent_tra_loi']=='Trợ giảng Snoop' for r in chats),
  'groups':[{'name':name, 'people':len(m), 'video':len(m & video_users), 'chat':len(m & chat_users), 'write':len(m & writers)} for name,m in group_members],
  'reach':reach, 'video_last_bins':last_bins, 'video_without_segments':len(eligible)-len(last_position), 'positions':positions, 'positions_missing':position_missing, 'notebook_daily':calendar,
  'group_activity':group_activity,
  'hypotheses':{'writers_video':len(writers & video_users), 'nonwriters_video':len((users-writers) & video_users),
                'chat_2days':len({u for u in chat_users if len(days[u])>=2}), 'nochat_2days':len({u for u in users-chat_users if len(days[u])>=2})}
}

# Random sample for genuine manual verification by the learners. The proposed
# software result is deliberately distinct from the blank manual result.
sample = random.Random(20261203).sample(sorted(eligible), 10)
sample_path = ROOT / 'work' / 'kiem-tay-10-cap.csv'
if not sample_path.exists():
    with sample_path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['ma_hv','video','do_dai_giay','so_su_kien_04','phu_song_code_pct','code_dat_90','tu_tinh_pct','tu_ket_luan','giai_thich'])
        for key in sample:
            w.writerow([*key, length[key[1]], sum((r['ma_hv'],r['video'])==key for r in window_events), round(coverage[key]*100,2), 'co' if key in completed else 'khong','','',''])

# Sheet to make the human check practical: exactly the 10 selected pairs and
# the relevant event metadata, no chat messages or other learner text.
with sample_path.open(encoding='utf-8-sig',newline='') as f:
    sampled_keys = {(r['ma_hv'],r['video']) for r in csv.DictReader(f)}
with (ROOT/'work'/'kiem-tay-dau-vet.csv').open('w',encoding='utf-8-sig',newline='') as f:
    cols=['ma_hv','video','thoi_diem_vn','su_kien','cac_doan_da_xem','ly_do_ghi','tua_tu_giay','tua_den_giay']
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore')
    w.writeheader()
    w.writerows(sorted((r for r in window_events if (r['ma_hv'],r['video']) in sampled_keys),key=lambda r:(r['ma_hv'],r['video'],r['thoi_diem_vn'])))

OUT.mkdir(exist_ok=True)
with (OUT / 'tong-hop.json').open('w',encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)
print(json.dumps(summary,ensure_ascii=True,indent=2))
