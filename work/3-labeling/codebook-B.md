# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin: từ `data/05_tutor_chat.csv` trên toàn bộ thời gian dữ liệu, chỉ giữ các tài khoản trong `data/01_learners.csv` không thuộc nhóm `dev` hoặc `labcoach-k3`, theo luật đã chọn ở Chặng 2. Giữ nhóm không ghi và các trường hợp nghi vấn chưa xác minh. Có **2.079 tin** đủ điều kiện, mỗi `ma_tin` duy nhất. Sắp xếp mã tin, dùng Python `random.Random(20261203).sample(ds_ma_tin, 50)` để lấy mẫu không hoàn lại. Đây là mẫu để hai thành viên đọc và **tự dựng** bộ nhãn, chưa phải kết quả gắn nhãn.

50 mã tin: `T00644`, `T00225`, `T00848`, `T01403`, `T01243`, `T01400`, `T00392`, `T01622`, `T00667`, `T00424`, `T01877`, `T01941`, `T00748`, `T01867`, `T01390`, `T01235`, `T00670`, `T01748`, `T00186`, `T01750`, `T02025`, `T00196`, `T01979`, `T00014`, `T01938`, `T00814`, `T01353`, `T01345`, `T01163`, `T01261`, `T01483`, `T01206`, `T01843`, `T00326`, `T00623`, `T01896`, `T00886`, `T00543`, `T01356`, `T00420`, `T01467`, `T00791`, `T01334`, `T01289`, `T02028`, `T00211`, `T00351`, `T00130`, `T02131`, `T01847`.

**Nhóm tự làm:** lọc `data/05_tutor_chat.csv` theo từng `ma_tin` ở trên, đọc đủ 50 tin và gộp nhu cầu thấy được thành 5–8 nhãn. Điền bảng dưới; mỗi nhãn cần hai mã ví dụ và một trường hợp dễ nhầm. Chỉ ghi mã tin, không chép nội dung người học. Sau khi thử phân loại cả mẫu, đếm tỷ lệ nhãn “khác”.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| | | | | |

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: **chưa tính, chờ nhóm đọc và tự dựng nhãn**.
