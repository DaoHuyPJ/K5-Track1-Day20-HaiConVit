"""Chặng 3 · Bước 6–7 · Độ khớp và phân bố nhãn.

Đọc:  work/3-labeling/hand-labels.csv        (nhan_nguoi_1, nhan_nguoi_2, nhan_chot do HAI NGƯỜI điền, không dùng AI)
      work/3-labeling/_model_v1_phieu30.csv   (model gắn 30 tin phiếu tay bằng prompt v1)
      work/3-labeling/_model_v2_phieu30.csv   (nếu có: prompt v2, chỉ dùng để chấm trên stt 16–30)
      work/3-labeling/labels.csv              (model gắn 300 tin mẫu)
In ra các bảng markdown để dán vào agreement.md; ghi work/dashboard/data/ai_labels_dist.csv.
Chạy: python -I -X utf8 work/analysis/c3_agreement.py data
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

W = Path(os.path.dirname(os.path.abspath(__file__))).parent
LAB = W / "3-labeling"
A = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]


def kappa(a, b):
    a, b = pd.Series(a).reset_index(drop=True), pd.Series(b).reset_index(drop=True)
    po = (a == b).mean()
    cats = set(a) | set(b)
    pe = sum((a == k).mean() * (b == k).mean() for k in cats)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def line(name, a, b):
    m = (a.values == b.values).sum()
    return f"| {name} | {m}/{len(a)} | {m/len(a)*100:.0f}% | {kappa(a, b):.2f} |"


h = pd.read_csv(LAB / "hand-labels.csv", encoding="utf-8-sig")
if "stt" not in h:
    h = h.merge(pd.read_csv(DATA / "hand_label_sheet.csv", encoding="utf-8-sig")[["ma_tin", "stt"]], on="ma_tin")
filled = h.nhan_chot.notna().all() and h.nhan_nguoi_1.notna().all() and h.nhan_nguoi_2.notna().all()
m1 = pd.read_csv(LAB / "_model_v1_phieu30.csv")
x = h.merge(m1[["ma_tin", "nhan_A"]].rename(columns={"nhan_A": "v1"}), on="ma_tin")
v2p = LAB / "_model_v2_phieu30.csv"
if v2p.exists():
    x = x.merge(pd.read_csv(v2p)[["ma_tin", "nhan_A"]].rename(columns={"nhan_A": "v2"}), on="ma_tin", how="left")

if not filled:
    print("⚠ hand-labels.csv chưa đủ nhan_nguoi_1 / nhan_nguoi_2 / nhan_chot. Hai người gắn tay trước, rồi chạy lại.")
else:
    for col in ["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]:
        x[col] = x[col].str.strip()
    lo, hi = x[x.stt <= 15], x[x.stt > 15]
    print("| So sánh | Khớp | % | kappa |\n|---|---|---|---|")
    print(line("Người 1 với người 2 (trước khi chốt)", x.nhan_nguoi_1, x.nhan_nguoi_2))
    print(line("Model v1 với nhãn chốt · cả 30", x.v1, x.nhan_chot))
    print(line("Model v1 · nửa đầu stt 1–15 (dùng để sửa prompt)", lo.v1, lo.nhan_chot))
    print(line("Model v1 · nửa sau stt 16–30", hi.v1, hi.nhan_chot))
    if "v2" in x:
        print(line("Model v2 · nửa sau stt 16–30 (chưa từng dùng để sửa)", hi.v2, hi.nhan_chot))
    print("\n**Bảng nhầm lẫn prompt v1** (hàng là nhãn chốt, cột là nhãn model):\n")
    cm = pd.crosstab(pd.Categorical(x.nhan_chot, A), pd.Categorical(x.v1, A), dropna=False)
    print("| | " + " | ".join(A) + " |\n|" + "---|" * (len(A) + 1))
    for k in A:
        print(f"| **{k}** | " + " | ".join(str(v) if v else "·" for v in cm.loc[k]) + " |")
    print("\n**Khớp theo từng nhãn chốt (v1):**")
    for k, g in x.groupby("nhan_chot"):
        print(f"- {k}: {(g.v1 == k).sum()}/{len(g)}")
    print("\n**Tin model v1 gắn khác nhãn chốt:**")
    print(x.loc[x.v1 != x.nhan_chot, ["stt", "ma_tin", "nhan_chot", "v1"]].to_string(index=False))
    print("\n**Tin hai người lệch nhau:**")
    print(x.loc[x.nhan_nguoi_1 != x.nhan_nguoi_2, ["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]].to_string(index=False))

# ---- phân bố trên mẫu 300 -------------------------------------------------------
l = pd.read_csv(LAB / "labels.csv")
colA = "nhan_A" if "nhan_A" in l else "nhan_A_v1"
colB = "nhan_B" if "nhan_B" in l else "nhan_B_v1"
dA = l[colA].value_counts().reindex(A, fill_value=0)
dB = l[colB].value_counts()
print(f"\n**Phân bố nhãn A trên mẫu {len(l)} tin** (cột `{colA}`):\n\n| Nhãn A | Số tin | % |\n|---|---|---|")
for k, v in dA.items():
    print(f"| {k} | {v} | {v/len(l)*100:.1f}% |")
print(f"\n**Phân bố nhãn B** (cột `{colB}`):\n\n| Nhãn B | Số tin | % |\n|---|---|---|")
for k, v in dB.items():
    print(f"| {k} | {v} | {v/len(l)*100:.1f}% |")
own = l[~l[colA].isin(["bam_nut", "coc_loc", "ngoai_bai"])]
print(f"\nTin có nội dung học, do người học tự tạo (bỏ bam_nut, coc_loc, ngoai_bai): {len(own)}/{len(l)} = {len(own)/len(l)*100:.1f}%")
print(f"Trong đó mức 3–4 (hoi_sau + neu_y_rieng): {own[colA].isin(['hoi_sau','neu_y_rieng']).sum()}/{len(l)} = "
      f"{own[colA].isin(['hoi_sau','neu_y_rieng']).mean()*len(own)/len(l)*100:.1f}% tổng mẫu")
out = W / "dashboard" / "data"
pd.DataFrame({"nhan_A": dA.index, "so_tin": dA.values, "ty_le": (dA.values / len(l)).round(4)}).to_csv(out / "ai_labels_dist.csv", index=False)
dB.rename_axis("nhan_B").reset_index(name="so_tin").to_csv(out / "ai_needs_dist.csv", index=False)
