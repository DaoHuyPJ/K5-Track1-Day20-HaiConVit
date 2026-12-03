"""Dựng work/dashboard/dashboard.png từ các bảng tổng hợp trong work/dashboard/data/.
Chạy sau c2_metrics.py (và c4_segments.py cho phần C).
"""
import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(os.path.dirname(os.path.abspath(__file__))).parent / "dashboard"
DD = ROOT / "data"
S1, S2, S3 = "#257de0", "#f47230", "#00b894"           # categorical slot 1-3 (palette tham chiếu, đã validate)
TXT, TXT2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 10, "axes.edgecolor": GRID,
                     "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2, "axes.titlecolor": TXT,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6})

summ = pd.read_csv(DD / "summary.csv").set_index("metric").gia_tri
nsw = pd.read_csv(DD / "north_star_weekly.csv", parse_dates=["week"])
drop = pd.read_csv(DD / "video_dropoff.csv")
pos = pd.read_csv(DD / "ai_question_positions.csv")
nb = pd.read_csv(DD / "notebook_daily.csv", parse_dates=["ngay"])
ret = pd.read_csv(DD / "retention_weekly.csv")
seg_path = DD / "segments.csv"

fig = plt.figure(figsize=(18, 22), facecolor=SURF)
fig.text(0.03, 0.985, "Preclass · Có giúp người học hiểu bài trước buổi lớp?", fontsize=22, weight="bold", color=TXT, va="top")
fig.text(0.03, 0.968, "Data 07/10–30/11/2026 (khoảng mọi file cùng ghi) · đã lọc dev, labcoach-k3, (không ghi) · 588 người hoạt động / 2.036 tài khoản",
         fontsize=11, color=TXT2, va="top")

# ---------------- A. Tổng quan ----------------
fig.text(0.03, 0.945, "A · Tổng quan (cho sếp, 30 giây)", fontsize=15, weight="bold", color=TXT)
w9 = int(nsw.loc[nsw.week == "2026-11-09", "tron_ven"].iloc[0]); w16 = int(nsw.loc[nsw.week == "2026-11-16", "tron_ven"].iloc[0])
w23 = int(nsw.loc[nsw.week == "2026-11-23", "tron_ven"].iloc[0])
r = ret[(ret.tuan_bat_dau == "2026-11-09")].set_index("ky")
cards = [
    ("NORTH STAR · OUTCOME", summ["north_star_tong"], "buổi học-trước trọn vẹn",
     "Cặp người × ngày học: xem hết ≥1 video của ngày N\nVÀ có ≥1 tương tác tự tạo về ngày N (tự hỏi AI,\nđáp bạn học AI, viết sổ).",
     f"Theo tuần: 09/11 {w9} → 16/11 {w16} → 23/11 {w23}  ▼"),
    ("RETENTION · OUTCOME", f"{r.loc[1,'ty_le']*100:.0f}%", "quay lại tuần sau",
     f"Cohort bắt đầu tuần 09/11 (n={int(r.loc[0,'n'])}). Quay lại = có ≥1 ngày\nhoạt động do người học khởi phát ở tuần+1.\nMẫu số: {int(r.loc[0,'n'])} người.",
     f"Tuần+2: {r.loc[2,'ty_le']*100:.0f}% · nếu đếm theo phiên 02: 25%"),
    ("ACTIVATION", summ["activation_chon"].split("= ")[1], "kích hoạt trong 7 ngày",
     "Xem hết ≥1 video VÀ ≥1 tương tác tự tạo trong 7 ngày\nkể từ hoạt động đầu tiên (không phải ngày tạo TK).\nMẫu số: " + summ["activation_chon"].split(" =")[0].split("/")[1] + " người có đủ 7 ngày quan sát.",
     "Chỉ cần xem hết video: " + summ["activation_chi_video"].split("= ")[1]),
    ("VIDEO", summ["video_xem_het_cap"].split("= ")[1], "cặp người×video xem hết",
     "Phần đã phát (đoạn trùng tính 1 lần) ≥ 90% độ dài.\nMẫu số: " + summ["video_xem_het_cap"].split(" =")[0].split("/")[1] + " cặp người×video có độ dài.",
     "Theo video_ended: 40.1% · theo lượt mở: 21.1%"),
    ("TRỢ GIẢNG AI", summ["ai_nguoi_dung_tu_viet"].split("= ")[1], "người hoạt động tự viết cho AI",
     "≥1 tin tự viết (KHÔNG tính tin bấm nút, bỏ tin ≤3 ký tự).\nMẫu số: 588 người hoạt động.",
     "Tính cả tin bấm nút: " + summ["ai_nguoi_dung_bat_ky"].split("= ")[1] + " · 91% câu hỏi ngược không được đáp"),
    ("SỔ HIỂU BÀI (từ 17/11)", "8.0%", "người hoạt động có viết ≥1 ý",
     "Viết ≥1 ý (07 có bản viết hoặc có lượt nhận xét).\nMẫu số: 314 người hoạt động từ 17/11.",
     "Mở tab sổ: 36.0% · viết lại sau nhận xét: 5.1%"),
]
cw, ch, x0, y0, gap = 0.30, 0.105, 0.03, 0.83, 0.015
for i, (tag, big, unit, defi, cmp_) in enumerate(cards):
    x = x0 + (i % 3) * (cw + gap); y = y0 - (i // 3) * (ch + gap)
    fig.patches.append(FancyBboxPatch((x, y), cw, ch, boxstyle="round,pad=0.004,rounding_size=0.008",
                                      transform=fig.transFigure, fc="#f7f8fa", ec=GRID, lw=1))
    fig.text(x + 0.012, y + ch - 0.012, tag, fontsize=9, color=TXT2, weight="bold", va="top")
    fig.text(x + 0.012, y + ch - 0.028, str(big), fontsize=28, color=TXT, weight="bold", va="top")
    fig.text(x + 0.012 + 0.012 * len(str(big)) * 0.95 + 0.01, y + ch - 0.042, unit, fontsize=11, color=TXT2, va="top")
    fig.text(x + 0.012, y + 0.044, defi, fontsize=8.6, color=TXT2, va="top", linespacing=1.35)
    fig.text(x + 0.012, y + 0.010, cmp_, fontsize=9, color=TXT, va="bottom")

# ---------------- B. Theo tính năng ----------------
fig.text(0.03, 0.695, "B · Theo tính năng (cho PM từng tính năng)", fontsize=15, weight="bold", color=TXT)
gs = fig.add_gridspec(2, 2, left=0.06, right=0.97, top=0.665, bottom=0.30, hspace=0.42, wspace=0.18)

ax = fig.add_subplot(gs[0, 0])
ax.plot(drop.pct_video, drop.ty_le * 100, color=S1, lw=2)
ax.set_ylim(0, 100); ax.set_xlim(0, 100)
ax.set_xlabel("% độ dài video"); ax.set_ylabel("% cặp người×video đã phát tới mốc")
ax.set_title("Video · Người học bỏ dở ở đâu?", loc="left", weight="bold")
ax.annotate(f"{drop.ty_le.iloc[0]*100:.0f}% · 44% cặp mở video\nnhưng chưa phát giây nào", (0, drop.ty_le.iloc[0] * 100),
            xytext=(8, 80), fontsize=9, color=TXT, arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))
ax.annotate(f"{drop.ty_le.iloc[-1]*100:.0f}% tới cuối", (100, drop.ty_le.iloc[-1] * 100), xytext=(72, 22),
            fontsize=9, color=TXT, arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))
ax.text(0, -0.28, "Mẫu số: 4.931 cặp người×video có độ dài. Sau khi đã bấm phát, đường gần như phẳng: ai đã xem thì phần lớn xem tới cuối.",
        transform=ax.transAxes, fontsize=8.5, color=TXT2)

ax = fig.add_subplot(gs[0, 1])
b = nsw[nsw.week >= "2026-11-02"]
ax.bar(b.week.dt.strftime("%d/%m"), b.xem_het, color=S1, width=0.6, label="có ≥1 video xem hết")
ax.bar(b.week.dt.strftime("%d/%m"), b.tron_ven, color=S2, width=0.6, label="… và có tương tác tự tạo (North Star)")
ax.grid(axis="x", visible=False)
ax.set_title("North Star theo tuần · cặp người × ngày học", loc="left", weight="bold")
ax.set_xlabel("tuần bắt đầu"); ax.legend(frameon=False, fontsize=9)
for xx, yy in zip(b.week.dt.strftime("%d/%m"), b.tron_ven):
    ax.text(xx, yy + 3, str(int(yy)), ha="center", fontsize=9, color=TXT)
ax.text(0, -0.28, "Tuần 30/11 chỉ có 1 ngày data. Tuần 12/10–26/10 (đợt K4) rất nhỏ, không vẽ.", transform=ax.transAxes, fontsize=8.5, color=TXT2)

ax = fig.add_subplot(gs[1, 0])
pos15 = pos[pos.ngay_hoc <= 15]; n_out = len(pos) - len(pos15)
own = pos15[~pos15.is_button]; btn = pos15[pos15.is_button]
ax.scatter(own.vi_tri_trong_video_giay, own.ngay_hoc, s=14, color=S1, alpha=0.55, lw=0, label=f"tự viết (n={len(own)})")
ax.scatter(btn.vi_tri_trong_video_giay, btn.ngay_hoc + 0.25, s=14, color=S2, alpha=0.55, lw=0, label=f"bấm nút (n={len(btn)})")
ax.set_xlabel("vị trí trong bài giảng khi gửi (giây)"); ax.set_ylabel("ngày học")
ax.set_xlim(0, 400); ax.set_ylim(15.8, 0.3); ax.set_yticks(range(1, 16, 2))
ax.set_title("Trợ giảng AI · Người học hỏi ở đoạn nào, ngày học nào?", loc="left", weight="bold")
ax.legend(frameon=False, fontsize=9, loc="lower right")
ax.text(0, -0.28, f"Mỗi chấm là 1 tin (1.321/1.636 tin có vị trí; bỏ {n_out} tin của ngày học 26–27, đợt K4). Tự viết rải từ giây 0; tin bấm nút dồn ở đoạn 100–300 giây.",
        transform=ax.transAxes, fontsize=8.5, color=TXT2)

ax = fig.add_subplot(gs[1, 1])
xs = nb.ngay.dt.strftime("%d/%m")
ax.plot(xs, nb.mo_so, color=S1, lw=2, marker="o", ms=4, label="người mở sổ")
ax.plot(xs, nb.viet, color=S2, lw=2, marker="o", ms=4, label="người viết ≥1 ý")
ax.plot(xs, nb.viet_lai, color=S3, lw=2, marker="o", ms=4, label="người viết lại sau nhận xét")
ax.set_title("Sổ hiểu bài · Từ ngày ra mắt 17/11: ai dùng, dùng tới đâu?", loc="left", weight="bold")
ax.legend(frameon=False, fontsize=9); ax.tick_params(axis="x", rotation=45)
ax.text(0, -0.32, "Số người mỗi ngày (đã lọc). Đỉnh 27/11: 45 người mở sổ, 9 người viết. Cả kỳ: 113 người mở → 25 người viết → 16 người viết lại.",
        transform=ax.transAxes, fontsize=8.5, color=TXT2)

# ---------------- C. Phân nhóm ----------------
fig.text(0.03, 0.235, "C · Phân nhóm người dùng (cho đội tăng trưởng)", fontsize=15, weight="bold", color=TXT)
if seg_path.exists():
    sg = pd.read_csv(seg_path).set_index("nhom")
    names = {"ghe_qua": "Ghé qua", "hoc_deu": "Học đều", "pro": "Học chủ động (pro)"}
    cols = {"ghe_qua": S1, "hoc_deu": S2, "pro": S3}
    NL = chr(10)
    mets = [("pct_cap_xem_het", "% cặp người×video" + NL + "xem hết"),
            ("pct_tin_bam_nut_hoac_chep", "% tin AI là" + NL + "bấm nút / chép"),
            ("pct_nguoi_tra_loi_ban_hoc_AI", "% người từng trả lời" + NL + "bạn học AI"),
            ("pct_tin_sau_mau300", "% tin sâu (hoi_sau +" + NL + "neu_y_rieng, mẫu 300)"),
            ("pct_mo_so", "% người mở" + NL + "Sổ hiểu bài")]
    axc = fig.add_axes([0.05, 0.055, 0.56, 0.135]); axc.set_axisbelow(True)
    import numpy as np
    x = np.arange(len(mets)); bw = 0.26
    for i, k in enumerate(["ghe_qua", "hoc_deu", "pro"]):
        vals = [sg.loc[k, m] for m, _ in mets]
        bars = axc.bar(x + (i - 1) * bw, vals, bw - 0.03, color=cols[k], label=f"{names[k]} · {int(sg.loc[k,'so_nguoi'])} người ({sg.loc[k,'pct_nguoi_hoat_dong']:.1f}%)")
        for b, v in zip(bars, vals):
            axc.text(b.get_x() + b.get_width() / 2, v + 1.2, f"{v:.0f}", ha="center", fontsize=8.5, color=TXT)
    axc.set_xticks(x); axc.set_xticklabels([l for _, l in mets], fontsize=9)
    axc.set_ylim(0, 100); axc.set_ylabel("%"); axc.grid(axis="x", visible=False)
    axc.legend(frameon=False, fontsize=9.5, loc="upper left", ncol=3, bbox_to_anchor=(0, 1.02))
    fig.text(0.05, 0.218, "Ba nhóm dùng ba tính năng khác nhau thế nào? (mẫu số: 588 người hoạt động)", fontsize=11, weight="bold", color=TXT)
    fig.text(0.05, 0.012, "Nhóm chia bằng số ngày hoạt động và số tin tự viết / ý trong sổ; các cột ở đây là chỉ số KHÔNG dùng để chia nhóm (trừ sổ: một phần do định nghĩa). "
             "Pro xem video không kỹ hơn học đều (50% ≈ 51%): khác ở cách dùng AI.", fontsize=8.5, color=TXT2)
    # nhãn A trên mẫu 300 (Chặng 3)
    lp = DD / "ai_labels_dist.csv"
    if lp.exists():
        la = pd.read_csv(lp)
        ax2 = fig.add_axes([0.70, 0.055, 0.27, 0.135]); ax2.set_axisbelow(True)
        ax2.barh(la.nhan_A[::-1], (la.ty_le * 100)[::-1], color=S1, height=0.6)
        for yv, v in zip(la.nhan_A[::-1], (la.ty_le * 100)[::-1]):
            ax2.text(v + 0.8, yv, f"{v:.0f}%", va="center", fontsize=8.5, color=TXT)
        ax2.set_xlim(0, 45); ax2.grid(axis="y", visible=False); ax2.set_xlabel("% tin")
        fig.text(0.66, 0.218, "Trợ giảng AI · Mức chủ động của tin nhắn (nhãn A)", fontsize=11, weight="bold", color=TXT)
        fig.text(0.66, 0.026, f"Model (prompt v1) + luật tin chép → bam_nut · {int(la.so_tin.sum())} tin ngẫu nhiên (seed 30).", fontsize=8.5, color=TXT2)
else:
    axc = fig.add_axes([0.04, 0.03, 0.93, 0.19]); axc.axis("off")
    axc.text(0, 0.6, "(điền ở Chặng 4)", fontsize=12, color=TXT2)

fig.savefig(ROOT / "dashboard.png", dpi=110, facecolor=SURF)
print("saved", ROOT / "dashboard.png")
