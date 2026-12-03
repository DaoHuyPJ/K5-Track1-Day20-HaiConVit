"""Chặng 3 · Lấy mẫu tin để dựng bộ nhãn B (50 tin) và cho model gắn nhãn (300 tin + 30 tin phiếu tay).

Phạm vi: mọi tin trong 05 của tài khoản đã lọc theo N1 (bỏ dev, labcoach-k3, (không ghi)); toàn bộ thời gian 05 có ghi.
Hạt giống: B_SEED = 3 (50 tin bộ nhãn B), M_SEED = 30 (300 tin cho model).

File đầu ra CHỨA CHỮ TIN NHẮN nên KHÔNG ghi vào repo: truyền thư mục ngoài repo làm đối số thứ hai.
Chạy: python -I -X utf8 work/analysis/c3_sample.py data <thu_muc_tam_ngoai_repo>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

B_SEED, M_SEED = 3, 30
OUT = Path(sys.argv[2])
assert "work" not in OUT.resolve().parts, "Không ghi chữ tin nhắn vào repo"
OUT.mkdir(parents=True, exist_ok=True)

d = load()
K = keep_ids(d["L"])
c = d["c"][d["c"].ma_hv.isin(K)].sort_values("thoi_diem_vn").copy()
# tin trước của cùng người trong cùng video (cùng "hội thoại")
c["tin_truoc"] = c.groupby(["ma_hv", "video"]).cau_hoc_vien_viet.shift(1)
c["tra_loi_ai_truoc"] = c.groupby(["ma_hv", "video"]).cau_ai_tra_loi.shift(1)
cols = ["ma_tin", "kieu", "dang_lam_bai", "loi_ai_dang_duoc_tra_loi", "tin_truoc", "tra_loi_ai_truoc", "cau_hoc_vien_viet"]

hand = pd.read_csv(DATA / "hand_label_sheet.csv").ma_tin
b50 = c.sample(50, random_state=B_SEED)
m300 = c[~c.ma_tin.isin(hand)].sample(300, random_state=M_SEED)
for name, df in [("b50", b50), ("m300", m300), ("hand30", c[c.ma_tin.isin(hand)])]:
    df[cols].to_csv(OUT / f"{name}.csv", index=False)
    print(name, len(df))
print("Tổng tin sau lọc:", len(c))
