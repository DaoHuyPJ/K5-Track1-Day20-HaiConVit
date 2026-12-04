# Chặng 2 · Đo và dựng dashboard

> **Code chạy luật:** [analysis/common.py](analysis/common.py) (luật dùng chung) · [c2_forks.py](analysis/c2_forks.py) (lọc + 5 ngã rẽ) · [c2_metrics.py](analysis/c2_metrics.py) (bộ metric) · [c2_hypotheses.py](analysis/c2_hypotheses.py) · [dashboard.py](analysis/dashboard.py) (vẽ dashboard).
> Chạy lại: `python -I -X utf8 work/analysis/<file>.py data`.
> Luật viết bằng chữ ở đây; code chỉ chạy luật.
>
> **Quy ước dùng cho mọi số dưới đây (trừ khi ghi khác):** đã lọc tài khoản theo N1 (phương án chọn); khoảng **07/10–30/11/2026** (N2); "người hoạt động" = **588 người**.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **North Star · Buổi học-trước trọn vẹn** | Số cặp *người × ngày học* mà người đó **xem hết ≥1 video của ngày N** (N3) **và** có **≥1 tương tác tự tạo về ngày N**: tin tự viết cho AI (không phải bấm nút, > 3 ký tự) hoặc ý viết trong sổ. Đếm theo tuần. | 04 (`cac_doan_da_xem`, `video`), 03 (`do_dai_giay`, `ngay_hoc`), 05 (`cau_hoc_vien_viet`, `ngay_hoc`), 07 (`hoc_vien_viet`, `ngay_hoc`) | Outcome (gần nhất có thể với "hiểu bài"; vẫn là proxy) | Đúng core action ở Chặng 1: học trước bài N **và** tự tạo ra ý. Muốn "gian" bằng cách bắt xem cho xong thì vẫn cần tương tác tự viết; muốn bắt bấm nút thì không được tính. |
| 2 | **Activation** | % người mới (đủ 7 ngày quan sát) **xem hết ≥1 video và có ≥1 tương tác tự tạo** trong **7 ngày** kể từ **hoạt động đầu tiên do họ khởi phát** | 02, 04, 05, 07, 08 (`thoi_diem_vn`) + luật N3 | Outcome (lần đầu nhận giá trị) | Mốc ngày tạo tài khoản sai (1.083 tài khoản tạo cùng 05/11). |
| 3 | **Retention tuần** (đủ 6 thành phần, bên dưới) | % cohort quay lại ở tuần+1, tuần+2 | 02, 04, 05, 07, 08 (`ma_hv`, `thoi_diem_vn`) | Outcome (hành vi) | Nhịp theo tuần học (Chặng 1). |
| 4 | **Engagement · độ sâu** | Số ngày học có ≥1 video xem hết, mỗi người (trung vị); phụ: % người hoạt động dùng ≥2 tính năng | 04 + 03; 05; 07 | Output | Độ sâu nói gần "được lợi" hơn tần suất; tần suất (số ngày) dễ phồng vì tab mở. |
| 5 | **Video · tỷ lệ xem hết** | % cặp người × video có phần đã phát (đoạn trùng tính 1 lần) ≥ 90% độ dài | 04 `cac_doan_da_xem` + 03 `do_dai_giay` | Output (điều kiện cần của học trước) | Metric tính năng video. |
| 6 | **Trợ giảng AI · người tự viết** | % người hoạt động có ≥1 tin tự viết (bỏ tin bấm nút, bỏ tin ≤ 3 ký tự) | 05 `cau_hoc_vien_viet`, `ma_hv` | Output | Tách hẳn tin do app tự điền (24% tổng tin). Phụ: % câu hỏi ngược của bạn học AI được người học tự đáp (06 + 05). |
| 7 | **Sổ hiểu bài · người viết** | % người hoạt động **từ 17/11** viết ≥1 ý; phụ: % viết lại sau nhận xét (`so_lan_nho_nhan_xet` ≥ 2) | 07, 08 | Gần outcome (tự giải thích lại) | Metric tính năng sổ, mẫu số công bằng với tính năng mới. |
| 8 | **Chỉ số canh chừng** | (a) % cặp "xem hết" mà có **tua vượt câu hỏi bật lên** (`tua_qua_cau_hoi = 1`); (b) độ trễ AI p90 (`do_tre_ms`); (c) % tin hỏi lần ≥ 2 về cùng câu (`lan_hoi_thu_ve_cung_cau`) | 04, 05 | Guardrail | Nếu đẩy North Star bằng cách nhắc "xem cho xong" thì (a) tăng; nếu đẩy tương tác AI bằng câu trả lời kém thì (c) tăng; nếu đẩy số tin thì (b) xấu đi. |

**Activation:** sự kiện bắt đầu = **hoạt động đầu tiên do người học khởi phát** trong khoảng chung (02/04/05/07/08; không dùng 06 vì là lời AI) · sự kiện activation = **xem hết ≥1 video (≥ 90%) VÀ ≥1 tương tác tự tạo** · khung thời gian = **7 ngày** (một tuần học). Chỉ tính người có đủ 7 ngày quan sát (hoạt động đầu tiên ≤ 23/11): 533 người.

**Retention (6 thành phần):**
1. **Ai:** người học thật (đã lọc theo N1), có ≥1 hoạt động do mình khởi phát trong 07/10–30/11.
2. **Mốc bắt đầu:** tuần (thứ Hai) có hoạt động đầu tiên của người đó. **Không** dùng ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có ≥1 **ngày** có hoạt động do người học khởi phát (mở phiên 02, sự kiện trình phát 04, gửi tin 05, viết/mở sổ 07–08). Không tính 06 (lời AI tự hiện).
4. **Nhịp:** tuần (theo kết luận nhịp Chặng 1: học theo đợt, theo lịch khoá).
5. **Kỳ đo:** tuần+1 và tuần+2 (thẻ KPI dùng tuần+1). Kỳ chưa quan sát đủ (sau 30/11) để trống, không tính 0%.
6. **Mẫu số:** số người của cohort đó. Thẻ KPI dùng cohort tuần 09/11 (n = 352, cohort lớn nhất, đủ 2 tuần quan sát).

**North Star:** buổi học-trước trọn vẹn (metric 1) · **Chỉ báo sớm:** activation 7 ngày, và % người tự viết cho AI trong tuần đầu · **Chỉ số canh chừng:** metric 8 (a)(b)(c).

## Ba giả thuyết
1. **H1.** Người học **tự viết** cho AI (không chỉ bấm nút) thì **xem hết video nhiều hơn và quay lại nhiều ngày hơn**, vì tự hỏi buộc họ xử lý nội dung thay vì để video chạy.
2. **H2.** Người học **viết vào Sổ hiểu bài** thì **quay lại nhiều hơn** người chỉ mở sổ, vì tự giải thích và được nhận xét tạo cảm giác tiến bộ.
3. **H3.** Những người **nhắn AI nhiều nhất** phần lớn là **bấm nút** chứ không tự hỏi, nên số tin nhắn không đo được mức chủ động. (Kiểm tiếp bằng nhãn ở Chặng 3, đọc kỹ ở Chặng 4.)

## Lọc tài khoản (Bước 2)

**Lọc 79 tài khoản, giữ 2.036.**

| Nhóm (`01.nhom_lop`) | Số TK | Có hoạt động | Quyết định | Dựa vào đâu |
|---|---|---|---|---|
| `dev` (K4) | 5 | 3 | **Bỏ** | Tên nhóm là đội phát triển. Hành vi: **67 tin/người** (2 người = 134 tin = 6,1% toàn bộ tin, cả hai nằm trong top 4 người nhắn nhiều nhất); hoạt động trải 19–33 ngày từ 16/09, trước cả khi lớp dùng; hỏi kiểu thử hệ thống (câu hỏi chủ quyền lãnh thổ, chào bằng tiếng Trung, "ok thầy" kiểu nhập vai); 18 lần mở màn `assessment`, 14 `progress`, nhiều hơn mọi lớp tính theo đầu người. |
| `labcoach-k3` | 21 | 0 | **Bỏ** | Coach của lớp, không phải người học. Không có dấu vết nào nên không đổi tử số, nhưng làm phồng mẫu số "tổng tài khoản". |
| `(không ghi)` | 53 | 9 | **Bỏ** (ngã rẽ, xem N1) | Không thuộc lớp nào nên không gán được cohort hay lịch học. 6 TK được tạo lẻ đúng ngày dùng (13/10, 17/11, 26/11, 29/11); hỏi kiểu người xem thử ("slide này ai làm", chào, chửi thề). 47 TK tạo cùng 15/09 có 4 người dùng, ít ỏi. |
| `AI20K Level 2` | 362 | 17 | Giữ, ghi chú | Là lớp thật nhưng **gần như không dùng** (345/362 chưa từng vào). |
| `2A`, `2B` | 148 + 148 | 0 + 1 | Giữ, ghi chú | Lớp thật, **không hoạt động**. |

**Không lọc theo tài khoản** những người học trong lớp thật có tin "thử phá" (ví dụ T00326, T00027, T00444: đòi in system prompt, bảo bỏ qua hướng dẫn). 28 người ở 3A, 3B, Level 3-4 có tin như vậy, và nhiều tin nằm đúng bài học về prompt injection. Họ là người học thật; **tin** đó sẽ gắn nhãn `ngoai_bai` ở Chặng 3, còn người vẫn giữ.

**Số chính đổi bao nhiêu:**

| | Không lọc | Chỉ lọc `dev` | **Lọc dev + labcoach + (không ghi)** |
|---|---|---|---|
| Tài khoản | 2.115 | 2.110 | **2.036** |
| Có hoạt động (toàn kỳ) | 686 | 683 | **674** |
| Tổng tin chat | 2.213 | 2.079 | **2.049** |
| Top 10 người nhắn nhiều | 2 người là `dev` | 0 `dev` | 0 `dev` |
| % người hoạt động có ≥1 tin chat | 43,6% | 43,5% | **43,2%** |

Tỷ lệ gần như không đổi, nhưng **bảng xếp hạng người dùng tích cực thì đổi**: không lọc thì người nhắn nhiều nhất (81 tin) và người thứ 4 là `dev`. Đây là chỗ sai nặng nhất nếu quên lọc, nhất là ở Chặng 4 khi chọn pro user.

**Tài khoản có sẵn nhưng chưa từng dùng:** **1.362/2.036 (66,9%)** không có dấu vết nào. Chia cho tổng tài khoản thì mọi tỷ lệ "dùng tính năng" bị kéo xuống khoảng 3 lần, nên dashboard **không dùng tổng tài khoản làm mẫu số** (trừ khi ghi rõ).

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` + `labcoach-k3` + `(không ghi)` | 2.036 TK · 674 người hoạt động · 2.049 tin | Chỉ bỏ nhóm tên `dev` | 2.110 TK · 683 người · 2.079 tin | `(không ghi)` không gán được lớp hay cohort, hành vi giống người xem thử. Giữ hay bỏ chỉ lệch 9 người, nhưng giữ thì retention theo cohort bị lẫn người không theo lịch khoá nào. |
| N2 | Ai là người hoạt động, khoảng nào | Có ≥1 dấu vết **do người học khởi phát** (02/04/05/07/08, không tính 06) trong **07/10–30/11**, khoảng mọi file chính cùng ghi | **588 người** | Có dấu vết ở bất kỳ file nào, **toàn kỳ 10/09–30/11** | **674 người** | Toàn kỳ thì 73 người chỉ có chat **trước 25/09, khi 02 chưa ghi**, nên bị coi là "chat mà không vào app". Tỷ lệ chia tử số từ 05 (từ 16/09) cho mẫu số từ 04 (từ 06/10) là vô nghĩa. Ví dụ % dùng AI: **34,9%** (khoảng chung) so với **43,2%** (toàn kỳ). |
| N3 | Xem hết (và một lượt xem là gì) | Đơn vị = **cặp người × video**; xem hết = **hợp các đoạn đã phát** (trùng tính 1 lần) **≥ 90%** độ dài | **2.032/4.931 = 41,2%** | (a) có sự kiện `video_ended`; (b) đơn vị = **lượt mở** | (a) **1.977/4.931 = 40,1%**; (b) **2.032/9.628 = 21,1%** | Tổng thì (a) gần bằng, nhưng **lệch theo từng cặp**: 97 cặp có `video_ended` mà phủ < 90% (80 cặp có tua, phủ trung vị 41%), tức tua tới cuối là sinh `video_ended`. 152 cặp xem đủ mà không có `video_ended` (rời trang ở vài giây cuối). (b) phạt người xem lại hoặc mở nhiều lần. **Cộng thẳng không bỏ trùng:** 946 cặp vượt 100%, tỷ lệ phồng lên 42,4%. Độ nhạy ngưỡng: 80% → 42,5%, 95% → 39,6%, nên kết luận không phụ thuộc ngưỡng. |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Dùng = **viết ≥1 ý**; mẫu số = **người hoạt động từ 17/11** | **25/314 = 8,0%** | Dùng = mở tab sổ; mẫu số = toàn bộ tài khoản | **113/2.036 = 5,6%** (mở) · cùng mẫu số, viết: 1,2% | Mở tab không phải dùng: 113 người mở nhưng chỉ 25 người viết (22%). Mẫu số toàn bộ tài khoản phạt tính năng vì gồm cả người không vào app sau 17/11. Bảng đủ: viết/người hoạt động khoảng chung 4,3%; mở/người hoạt động từ 17/11 36,0%. |
| N5 | Thế nào là quay lại | Đếm **ngày có hoạt động** (mọi file do người học khởi phát) | Cohort 09/11: tuần+1 **153/352 = 43%**, tuần+2 **40%** | Đếm **phiên** (`02.session_started`) | Cohort 09/11: tuần+1 **89/352 = 25%** | 248/588 người có **số ngày hoạt động > số phiên**: mở app một lần rồi để tab cả tuần thì chỉ 1 phiên. Thêm 16 người có hoạt động mà 0 phiên. Đếm phiên làm retention thấp gần một nửa. |

**Rà thêm theo hành vi (Chủ phát hiện):** `HVEDABCD` (lớp `3B`) có 15 tin, trong đó T00026–T00032 là chuỗi thử vai trò và hướng dẫn hệ thống. `HVB44ADA` (`AI20K Level 3-4`) có 20 lượt nhờ nhận xét sổ và 17 lượt mở sổ. Cả hai **vẫn giữ** vì thuộc lớp thật và chưa đủ bằng chứng là tài khoản test. Tin thử phá của họ được bộ nhãn A gắn `ngoai_bai`. `HVB44ADA` có trong nhóm pro (61 người) ở Chặng 4 nhờ viết sổ, nhưng không nằm trong 4 người được đọc kỹ. Bỏ người này thì nhóm pro còn 60.

**Tin bấm nút trên thẻ "dùng trợ giảng AI":** **không tính**. Thẻ ghi 28,1% (tự viết); nếu tính cả bấm nút là 34,9%. Bộ nhãn A ở Chặng 3 sẽ thay luật mẫu câu bằng nhãn `bam_nut`.

**Cập nhật sau Chặng 3:** khi dựng bộ nhãn B, chúng tôi thấy **136/1.636 tin trong cửa sổ chép nguyên câu gợi ý trên slide** hoặc lời bạn học AI. Luật bộ A số 10 coi những tin này là `bam_nut`, nhưng luật mẫu câu ở trên không bắt được. Bỏ thêm nhóm này thì số người tự viết giảm từ 165 xuống **157/588 = 26,7%**. Thẻ trên dashboard vẫn ghi 28,1% theo luật Chặng 2; khi bảo vệ, nói rõ con số đúng hơn là 26,7%. Luật mới nằm ở `add_copy_flags()` trong `common.py` và được dùng ở Chặng 4.

## Kiểm tay 10 cặp người × video (Bước 4)

Phiếu: [handcheck/phieu_kiem_tay.md](handcheck/phieu_kiem_tay.md) (10 cặp chọn ngẫu nhiên, `random_state=20`), kết quả luật: [handcheck/ket_qua_luat.csv](handcheck/ket_qua_luat.csv).

**Khớp 9/10** (Huy kiểm tay ngày 03/12, điền kết luận trước rồi mới mở `ket_qua_luat.csv`).

- **Khớp:**
  - 4 cặp chỉ mở mà không phát (1, 5, 6, 10): luật ra Không, người ra Không.
  - 4 cặp phát liền mạch tới cuối (2, 3, 7, 9): Xem hết.
  - Cặp 4: tua nhiều lần, luật tính phủ 93,3%, người cũng kết luận Xem hết.
- **Lệch: cặp 8** (`HVEB835D` × `d01-r1-v01`). Người kết luận "Không, khuyết 118,8→231,7". Luật ra Xem hết (phủ 100%). Mở lại dấu vết thì thấy lần mở thứ ba (10/11 23:13) phát lại `0-231,7`, lấp đúng khúc 118,8→231,7. **Luật đúng, người đọc sót**, vì cặp này có 19 dòng dấu vết trải trên hai ngày. Bài học: gộp đoạn bằng tay dễ sót khi có nhiều lần mở, nên đây là việc nên để code làm.
- **Lượt kiểm thứ hai (Chủ, mẫu khác):** Chủ lấy ngẫu nhiên 10 cặp khác (seed `20261203`, kỳ 17–30/11), cho Codex tính độ phủ từng cặp rồi tự kiểm lại phép tính: **khớp 10/10** ([kiem-tay-10-cap.csv](kiem-tay-10-cap.csv)). Lượt này yếu hơn lượt của Huy vì con số do AI tính trước, người chỉ kiểm lại. Nhưng nó có thêm các cặp *không* xem hết với độ phủ 11%, 11% và 54%, mà mẫu của Huy không có.
- **Điều kiểm được nhờ mẫu này:**
  - Phần phát thô của cặp 2, 4, 8 là 129–143%, nhưng phần phủ (sau khi gộp đoạn trùng) là 93–100%. Nếu không gộp đoạn trùng thì tỷ lệ xem hết bị thổi phồng.
  - Mẫu 10 cặp không có cặp nào "có `video_ended` mà không xem hết". Toàn bộ data có 97 cặp như vậy (mục N3).

## Đối chiếu với AI (Bước 4)

**AI dùng để đối chiếu:** ChatGPT, đã tắt chế độ dùng dữ liệu để huấn luyện (Huy hỏi, ngày 03/12). Hỏi đúng hai câu trong đề, tải lên 01, 03, 04, 05, không gợi ý luật.

**Câu trả lời của AI (dán nguyên, ảnh chụp: [img/ai-doi-chieu.png](img/ai-doi-chieu.png)):**

> | Câu hỏi | Số người học | Tỷ lệ |
> |---|---|---|
> | 1. Có ít nhất một video kết thúc (`video_ended`) | 214 | 10,12% |
> | 2. Có sử dụng trợ giảng AI (có tin nhắn trong `05_tutor_chat.csv`) | 299 | 14,14% |
>
> **Kết luận:**
> 1. **10,12%** người học có ít nhất một lượt xem video kết thúc.
> 2. **14,14%** người học đã sử dụng trợ giảng AI.
>
> *Lưu ý:* Hai tỷ lệ trên lấy tổng 2.115 tài khoản người học làm mẫu số. Với câu 1, đây là tỷ lệ người có ít nhất một sự kiện `video_ended`, không phải tỷ lệ hoàn thành toàn bộ 130 video.

**Câu hỏi 1 · "Bao nhiêu % người học xem hết video?"**
- **AI:** 214/2.115 = **10,12%** (người có ≥ 1 `video_ended`, chia cho mọi tài khoản).
- **Nhóm:** **41,2%** cặp người × video xem hết (2.032/4.931; phủ ≥ 90%, đoạn trùng tính 1 lần, đã lọc, 07/10–30/11). Theo người: 196/588 = **33,3%** người hoạt động xem hết ≥ 1 video.
- **Khác ở đâu (chúng tôi chạy lại cách của AI và ra đúng 214):**
  1. **Mẫu số.** AI chia cho 2.115 tài khoản. 1.362 tài khoản chưa từng mở app (N1), và gồm cả `dev`, `labcoach-k3`. Một tài khoản chưa đăng nhập không thể "xem hết" hay "không xem hết", nên con số 10% chủ yếu đo tỷ lệ kích hoạt tài khoản, không đo việc xem video.
  2. **Luật xem hết.** AI dùng `video_ended`. Tua tới cuối vẫn sinh sự kiện này: 97 cặp có `video_ended` mà phủ dưới 90% (N3), và 152 cặp xem đủ mà không có `video_ended`.
  3. **Lọc.** 4/214 người là tài khoản bị lọc.
  4. **Đơn vị.** AI đếm người có ít nhất 1 video, nhóm đếm cặp người × video. Hai câu hỏi khác nhau, nên nhóm báo cả hai.
- **Bên nào đúng hơn, theo tiêu chí nào:** nhóm đúng hơn theo hai tiêu chí:
  - **mẫu số cùng nhóm người với tử số**, tức người có cơ hội xem;
  - **luật được kiểm tay** (khớp 9/10).
  
  Điểm tốt của AI là nó **tự ghi rõ** mẫu số và rằng `video_ended` không phải "hoàn thành". Nhưng AI không giải thích ngã rẽ nào, chỉ đưa ra một con số. Người đọc lướt sẽ hiểu là "chỉ 10% học viên xem hết video".

**Câu hỏi 2 · "Bao nhiêu % người học dùng trợ giảng AI?"**
- **AI:** 299/2.115 = **14,14%** (người có ≥ 1 tin trong 05, chia cho mọi tài khoản).
- **Nhóm:** **28,1%** người hoạt động có ≥ 1 tin tự viết (165/588; không tính tin bấm nút). Tính cả bấm nút: 34,9%. Sau Chặng 3, khi bỏ thêm tin chép câu gợi ý: **26,7%** (157/588).
- **Khác ở đâu:**
  1. **Mẫu số** 2.115 tài khoản, như câu 1.
  2. **Không tách tin bấm nút.** Trong 299 người có 47 người chỉ có tin bấm nút hoặc chép, không tự viết câu nào. Họ "dùng" theo nghĩa bấm, chưa phải hỏi.
  3. **Không lọc:** 8/299 là tài khoản bị lọc, gồm `dev` (2 người dev nhắn 134 tin).
  4. **Toàn kỳ**, gồm cả chat trước 25/09, khi file 02 chưa ghi (N2).
- **Bên nào đúng hơn:** với câu hỏi của sếp ("AI có giúp người học không"), số của nhóm phù hợp hơn: đúng tử số (tự hỏi) và đúng mẫu số (người đã vào app). Số của AI không sai về số học, nhưng trả lời một câu hỏi khác: "bao nhiêu tài khoản từng có tin trong file chat".

**Bài học:** cả hai câu, AI đều chọn cách tính đơn giản nhất (sự kiện có sẵn, mẫu số là toàn bộ file) và không hỏi lại định nghĩa. Mỗi ngã rẽ nhóm cân nhắc (lọc, khoảng thời gian, luật xem hết, tách tin bấm nút) đều làm số của AI lệch, nhưng AI không nhắc tới ngã rẽ nào.

## Dashboard (Bước 5)

**Ảnh dashboard:** [dashboard/dashboard.png](dashboard/dashboard.png) · **Nguồn:** [dashboard/dashboard.html](dashboard/dashboard.html), chỉ gồm bảng đã tổng hợp theo tuần, ngày, nhóm; không có data gốc hay chữ người học. Vẽ bằng [analysis/dashboard.py](analysis/dashboard.py).

### A. Tổng quan (6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | So với | Output hay outcome |
|---|---|---|---|---|---|
| North Star | **166** buổi học-trước trọn vẹn | Cặp người × ngày học: xem hết ≥1 video của ngày N **và** ≥1 tương tác tự tạo về ngày N | (số đếm) | Theo tuần: 09/11 **78** → 16/11 **47** → 23/11 **26** | **Outcome** (proxy) |
| Retention | **43%** quay lại tuần sau | Cohort tuần 09/11; quay lại = ≥1 ngày hoạt động ở tuần+1 | 352 người cohort 09/11 | Tuần+2: 40%; nếu đếm phiên: 25% | **Outcome** |
| Activation | **14,6%** | Xem hết ≥1 video **và** ≥1 tương tác tự tạo trong 7 ngày từ hoạt động đầu tiên | 533 người có đủ 7 ngày quan sát | Chỉ cần xem hết video: 28,9%; mốc = ngày tạo TK: 8,3% | Outcome |
| Video | **41,2%** | Cặp người × video có phần đã phát ≥ 90% (trùng tính 1 lần) | 4.931 cặp người × video có độ dài | `video_ended`: 40,1%; theo lượt mở: 21,1% | Output |
| Trợ giảng AI | **28,1%** | Người có ≥1 tin tự viết (không tính bấm nút, bỏ ≤ 3 ký tự) | 588 người hoạt động | Tính cả bấm nút: 34,9%; 91% câu hỏi ngược không được đáp | Output |
| Sổ hiểu bài | **8,0%** | Người viết ≥1 ý từ 17/11 | 314 người hoạt động từ 17/11 | Mở tab: 36,0%; viết lại sau nhận xét: 5,1% | Gần outcome |

### B. Theo tính năng
- **Video:** đường "còn đang xem tới mốc %": **56%** cặp đã phát giây đầu, tức **44% cặp mở video mà không phát giây nào**. Sau đó đường gần phẳng, **40%** tới cuối. Người học bỏ ở **bước bắt đầu**, không phải giữa video. Thêm: **61,4%** lượt gửi đoạn có `ly_do_ghi = hidden` (chuyển tab hoặc thu nhỏ).
- **Trợ giảng AI:** biểu đồ chấm vị trí (giây) × ngày học, 1.321/1.636 tin có vị trí. Tin dồn ở **ngày học 1–9** và **300 giây đầu** của bài. Tin bấm nút (cam) dồn ở **đoạn 100–300 giây**, tin tự viết (xanh) rải từ giây 0. Biểu đồ tỷ lệ theo mức chủ động (nhãn A, Chặng 3) nằm ở phần C, bên phải.
- **Sổ hiểu bài:** theo ngày từ 17/11, khoảng 5–10 người mở sổ mỗi ngày, 0–4 người viết; **đỉnh 27/11: 45 người mở, 9 người viết, 7 người viết lại**. Cả kỳ: 113 mở → 25 viết → 16 viết lại.

### C. Phân nhóm người dùng (Chặng 4)

Chi tiết ở [4-segments.md](4-segments.md); số liệu ở bảng "Phần C" trong `dashboard/dashboard.html`.
- **Biểu đồ trái:** 3 nhóm trên 588 người hoạt động: ghé qua 302 (51,4%), học đều 225 (38,3%), học chủ động 61 (10,4%). So trên 5 chỉ số không dùng để chia nhóm (riêng chỉ số sổ một phần do định nghĩa). Câu hỏi: *ba nhóm dùng ba tính năng khác nhau thế nào?*
- **Biểu đồ phải** (Chặng 3, Bước 7): phân bố mức chủ động (nhãn A) trên 300 tin ngẫu nhiên. Câu hỏi: *người học dùng trợ giảng ở mức chủ động nào?*


### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **44% cặp người × video mở mà không phát giây nào** (đường bỏ dở bắt đầu ở 56%); nhưng trong các cặp đã phát, **40/56 ≈ 71%** đi tới cuối. Tính theo lượt mở thì chỉ 21,1% lượt mở dẫn tới xem hết. | Mở video để xem trước tiêu đề hoặc slide rồi chuyển bài; có thể trình phát tự mở khi vào bài (một `video_opened` không phải là bấm phát). Cũng có thể đếm hụt vì 61% lượt gửi là `hidden`. | Thêm sự kiện **`play_clicked`** để tách "mở trang" với "bấm phát". Kiểm tay vài cặp 0 giây (Bước 4) xem có `video_seeked` hay `hidden` không. Đừng tối ưu độ dài video: vấn đề nằm ở bước bắt đầu. |
| 2 | **91% câu hỏi ngược của Ducky/Naveen không được người học đáp** (5.266/5.772 lần Snoop tự trả lời 25–60 giây sau); cả kỳ chỉ có **167 tin reply** của người học. **32%** tin gửi AI là bấm nút (526/1.636). | Bạn học AI hỏi quá dày (trung bình ~10 câu hỏi ngược cho mỗi người có video), người học xem video chứ không đọc khung chat; Snoop trả lời sau 33 giây nên người học không cần trả lời. | Thử A/B: giảm tần suất hỏi ngược, hoặc **chờ lâu hơn** trước khi Snoop trả lời thay. Đo lại "% câu hỏi ngược được đáp". Ở Chặng 3, kiểm nhãn của 167 tin reply: sâu hay chỉ `dap_ngan`? |
| 3 | **Kiểm H1 (đúng một phần, chỉ là tương quan):** người tự viết cho AI có tỷ lệ cặp xem hết **53,9%** so với **28,9%** ở người không viết, và **69% có ≥3 ngày hoạt động** so với 41%. Nhưng 32 người **chỉ bấm nút** còn xem hết cao hơn (75%), và **H2 không đứng**: người viết sổ có ≥3 ngày hoạt động từ 17/11 là **48,0%**, bằng người chỉ mở sổ (48,9%). | Người chăm thì làm mọi thứ (tự chọn, selection bias): tương tác AI đi cùng việc học kỹ, chưa chứng minh AI *gây ra* việc học. Sổ thì mẫu quá nhỏ (25 người) và mới 2 tuần. | **Chưa đủ chứng cứ để nói AI làm người học học tốt hơn.** Cần so trong cùng người (trước và sau lần đầu dùng AI) hoặc A/B bật/tắt bạn học AI. Ghi kết luận "tương quan" ở phần Trả lời sếp. |

Giả thuyết ở Bước 1 được kiểm: **H1 đúng một phần** (tương quan dương, nhưng nhóm chỉ bấm nút còn cao hơn, nên nhiều khả năng là do *người chăm* chứ không do *tự viết*) · **H2 chưa đủ data**: 25 người viết sổ không khác người chỉ mở sổ · **H3 đúng sơ bộ**: 20 người nhắn nhiều nhất có **41,7%** tin là bấm nút so với **25,3%** ở người còn lại, và 7/20 người có hơn một nửa số tin là bấm nút. Kiểm tiếp bằng nhãn A ở Chặng 3.
