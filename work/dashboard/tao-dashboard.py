"""Tạo HTML độc lập từ bảng tổng hợp, không chứa log hay câu người học."""
import html
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
s=json.loads((HERE/'tong-hop.json').read_text(encoding='utf-8'))
def pc(n,d):
    return f'{100*n/d:.1f}%'.replace('.',',') if d else '—'
def h(x):
    return html.escape(str(x))
def bar(label, value, total, color='blue'):
    width=max(0,min(100,100*value/total)) if total else 0
    return f'<div class="bar-row"><span>{h(label)}</span><div class="track"><i class="{color}" style="width:{width:.1f}%"></i></div><b>{value:,}</b></div>'
def card(label, value, detail, typ):
    return f'<article class="kpi"><div class="tag">{h(typ)}</div><h3>{h(label)}</h3><strong>{h(value)}</strong><p>{h(detail)}</p></article>'

cards=''.join([
 card('Đạt ≥90% một video',pc(s['video_users'],s['active']),f"{s['video_users']}/{s['active']} người hoạt động",'Hành vi · video'),
 card('Có tin chat',pc(s['chat_users'],s['active']),f"{s['chat_users']}/{s['active']} người; gồm tin bấm nút",'Hành vi · AI'),
 card('Viết ý trong Sổ',pc(s['writers'],s['active']),f"{s['writers']}/{s['active']} người; chế độ viết, ý tạo trong kỳ",'Outcome hành vi gần đúng · đề xuất'),
 card('Nhận xét lần 2',pc(s['reviewed_twice'],s['reviewed_once']),f"{s['reviewed_twice']}/{s['reviewed_once']} ý có lần 1, cùng kỳ",'Hành vi tương tác'),
 card('Quay lại tuần sau',pc(s['cohort_week1_return'],s['cohort_week0']),f"{s['cohort_week1_return']}/{s['cohort_week0']} cohort 16–22/11",'Retention · tuần 1'),
 card('Phản hồi AI >5 giây',pc(s['slow_over_5s'],s['latency_n']),f"{s['slow_over_5s']}/{s['latency_n']} câu Snoop có độ trễ",'Canh chừng'),
])
reach=''.join(bar(r['label'],r['count'],s['pairs']) for r in s['video_last_bins'])
reach+=bar('Không có đoạn',s['video_without_segments'],s['pairs'],'muted')
positions=''.join(bar(x['label'],x['count'],s['chat_messages'],'purple') for x in s['positions'])
positions+=bar('Không có vị trí',s['positions_missing'],s['chat_messages'],'muted')
max_daily=max((max(d['open'],d['write'],d['repeat']) for d in s['notebook_daily']),default=1)
daily=''.join(f'<tr><th>{h(d["date"][5:])}</th><td>{d["open"]}</td><td>{d["write"]}</td><td>{d["repeat"]}</td></tr>' for d in s['notebook_daily'])
groups=''.join(f'<tr><th>{h(g["name"])}</th><td>{g["people"]}</td><td>{pc(g["people"],s["active"])}</td><td>{g["video"]}/{g["people"]}</td><td>{g["chat"]}/{g["people"]}</td><td>{g["write"]}/{g["people"]}</td></tr>' for g in s['groups'])
page='''<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Preclass · Chặng 2</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f0f4f8;color:#172b42;font:16px "Segoe UI",sans-serif}main{width:1480px;margin:0 auto;padding:42px 48px}header{display:flex;justify-content:space-between;align-items:start;margin-bottom:28px}h1{font-size:34px;margin:5px 0}header p{color:#5c7185;margin:0}.period{background:#e3effb;border:1px solid #c9dff3;border-radius:13px;padding:14px 20px;font-weight:600;font-size:15px}.notice{background:#fff7e1;color:#765315;border:1px solid #f0da9d;border-radius:10px;padding:14px 18px;margin-bottom:24px;line-height:1.5}h2{font-size:22px;margin:30px 0 13px}.subtitle{font-size:14px;color:#5c7185;margin:0 0 16px}.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.kpi,.panel{background:white;border:1px solid #d8e3ed;border-radius:13px;box-shadow:0 3px 14px #1538580c}.kpi{padding:18px 20px;min-height:150px}.tag{text-transform:uppercase;letter-spacing:.08em;color:#647f97;font-size:11px;font-weight:700}.kpi h3{font-size:15px;margin:8px 0 4px}.kpi strong{font-size:34px;color:#0a4e78}.kpi p{color:#5c7185;font-size:13px;margin:4px 0}.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}.panel{padding:20px}.panel h3{margin:0 0 8px;font-size:18px}.small{color:#61788a;font-size:13px;line-height:1.45}.bar-row{display:grid;grid-template-columns:110px 1fr 44px;gap:9px;align-items:center;margin:10px 0;font-size:13px}.bar-row b{text-align:right}.track{height:10px;border-radius:8px;background:#e9eff4;overflow:hidden}.track i{height:100%;display:block;border-radius:8px}.blue{background:#1580aa}.purple{background:#7e66ad}.muted{background:#a7b7c4}table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:6px 7px;border-bottom:1px solid #e8edf2;text-align:right}th:first-child{text-align:left}thead th{color:#637a8e;font-size:12px}.wide th,.wide td{padding:11px}.wide th:first-child{width:43%}.footer{padding:16px 0 0;color:#657b8c;font-size:12px;line-height:1.5}.note{padding:13px 16px;margin-top:14px;background:#eef5fb;border-radius:9px;color:#34576f;font-size:13px;line-height:1.4}
</style></head><body><main><header><div><div class="tag">AI THỰC CHIẾN · PRODUCT METRICS</div><h1>Preclass · Hiểu việc học trước lớp</h1><p>Chặng 2 · Bản phân tích để hai thành viên kiểm tra</p></div><div class="period">17–30/11/2026 · giờ Việt Nam<br>317 người hoạt động · 2.089 tài khoản sau lọc</div></header>
<div class="notice"><b>Kết luận hiện tại:</b> Thẻ viết Sổ là outcome hành vi gần đúng được đề xuất, chưa chứng minh nội dung đúng, tự viết hay hiểu bài. Nhận xét lần 2 chỉ là hành vi tương tác; chưa đo độc lập mức hiểu hay tác động của AI.</div>
<h2>A. Tổng quan</h2><p class="subtitle">Mẫu số và định nghĩa thể hiện trên từng thẻ. Các cohort không dùng cùng mẫu số 317.</p><section class="cards">__CARDS__</section>
<div class="note"><b>Activation theo proxy:</b> __ACT__ — số người có ≥90% độ phủ một video trong 7 × 24 giờ sau hoạt động đầu tiên quan sát được; cohort bắt đầu 17–23/11. Hoạt động đầu tiên trong log có thể không phải lần đầu thật.</div>
<h2>B. Ba tính năng</h2><section class="cols"><article class="panel"><h3>Video · điểm phát cuối được ghi</h3><p class="small">Phân bố điểm cuối đoạn phát cuối cùng ghi trong kỳ của 1.967 cặp người × video. Đây là tín hiệu bỏ dở, không xác nhận người học dừng vĩnh viễn; có thể tiếp tục ngoài kỳ.</p>__REACH__<p class="small">821 cặp không có đoạn phát nên chưa biết điểm dừng. 816/1.967 cặp có độ phủ ≥90%; đoạn lặp chỉ tính một lần.</p></article>
<article class="panel"><h3>Trợ giảng · người học nhắn ở đâu?</h3><p class="small">582 tin trong kỳ, theo vị trí đang phát (giây). Bao gồm tin do nút tự điền; 98 tin thiếu vị trí. Các video có độ dài khác nhau nên không đổi sang tỷ lệ %.</p>__POSITION__<p class="small">File chat dùng tên bản lời giảng khác mã video; không nối trực tiếp bằng mã video.</p></article>
<article class="panel"><h3>Sổ hiểu bài · hoạt động theo ngày</h3><p class="small">Số người riêng trong từng ngày. Viết tính theo ngày tạo ý ở chế độ viết; nhận xét lại là lần ≥2, không khẳng định đã sửa chữ.</p><table><thead><tr><th>Ngày</th><th>Mở</th><th>Viết</th><th>Nhận xét lại</th></tr></thead><tbody>__DAILY__</tbody></table></article></section>
<h2>C. Phân nhóm thăm dò</h2><p class="subtitle">Tạm phân theo số ngày và có chat/viết Sổ, chưa phải phân loại pro user hay độ sâu; sẽ rà lại ở Chặng 4.</p><section class="panel"><table class="wide"><thead><tr><th>Nhóm trong kỳ</th><th>Người</th><th>% trên 317</th><th>≥1 video ≥90%</th><th>Có chat</th><th>Viết Sổ</th></tr></thead><tbody>__GROUPS__</tbody></table><p class="small">Chat và Sổ đã được dùng để chia nhóm: các chênh lệch trên hai cột đó không phải phát hiện độc lập. Những khác biệt video là tương quan, không chứng minh nguyên nhân.</p></section>
<div class="footer">Nguồn: các tệp 01–08 trong bộ lab; loại nhóm dev và labcoach-k3, còn giữ nhóm không ghi. Các nguồn bắt đầu ghi ở các thời điểm khác nhau. Chủ đã xác nhận kiểm tay 10 cặp và cho biết nhóm đồng ý luật đo, cách lọc; UAT còn nghi vấn cần xác minh khi có thêm bằng chứng.</div></main></body></html>'''
page=(page.replace('__CARDS__',cards).replace('__ACT__',f"{s['activated']}/{s['activation_cohort']} ({pc(s['activated'],s['activation_cohort'])})").replace('__REACH__',reach).replace('__POSITION__',positions).replace('__DAILY__',daily).replace('__GROUPS__',groups))
(HERE/'dashboard.html').write_text(page,encoding='utf-8')
print('Đã tạo work/dashboard/dashboard.html từ tong-hop.json')
