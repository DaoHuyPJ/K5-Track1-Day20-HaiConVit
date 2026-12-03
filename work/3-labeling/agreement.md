# Độ khớp (Chặng 3)

Nhãn model cho 30 tin phiếu tay (prompt v1) nằm ở `_model_v1_phieu30.csv`. **Hai người chỉ mở file này sau khi đã gắn tay xong và chốt nhãn.** Các bảng dưới do `python -I -X utf8 work/analysis/c3_agreement.py data` in ra; chạy lại sau khi điền `hand-labels.csv`.

**Model:** Claude Opus 5.5 (`claude-opus-5-5`) trong Claude Code. **Phạm vi:** 300 tin ngẫu nhiên (seed 30) trong 2.049 tin của tài khoản đã lọc, cộng 30 tin phiếu tay.

| So sánh | Khớp | % | kappa |
|---|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 18/30 | 60% | 0,49 |
| Model (prompt v1) với nhãn chốt · cả 30 | 26/30 | 87% | 0,83 |
| Model v1 · nửa đầu stt 1–15 (dùng để sửa prompt) | 14/15 | 93% | 0,92 |
| Model v1 · nửa sau stt 16–30 | 12/15 | 80% | 0,72 |
| Model (prompt v2) · nửa sau stt 16–30 (chưa từng dùng để sửa) | **14/15** | **93%** | **0,90** |

**Cách chốt:**
- **12 tin hai người lệch nhau** (stt 1, 2, 3, 7, 9, 13, 14, 17, 19, 20, 28, 29): hai người tự bàn, không dùng AI, và chốt theo nhãn Người 1.
  - Lệch lớn nhất là **5 tin do nút sinh ra** (stt 7, 14, 17, 19, 28). Người 2 gắn `tu_hoi`, nhãn chốt theo luật 1 là `bam_nut`.
  - Các tin còn lại lệch giữa `tu_hoi` với `hoi_sau` (stt 2, 13, 20) hoặc với `ngoai_bai` (stt 1, 29).
- **Sửa nhãn chốt stt 24–26 thành `bam_nut`:** ban đầu cả hai người cùng gắn `tu_hoi`. Sau khi đo prompt v2, luật chép câu (`add_copy_flags()`) cho thấy 3 tin này chép nguyên câu gợi ý trên slide. Nhóm sửa theo luật 10.
  - Việc sửa này dựa vào một luật đếm khách quan, không dựa vào nhãn model. Dù vậy, nhóm chỉ phát hiện ra nhờ thấy model v2 gắn khác nhãn chốt, nên con số v2 ở trên có thể **hơi lạc quan**.

**Đọc độ khớp cho thận trọng:** nhãn chốt phần lớn trùng nhãn Người 1, mà Người 1 lại gắn gần giống model. Vì vậy các con số trên đo việc "model giống cách đọc luật của Người 1". Một số nhãn chỉ có 1–2 tin (`coc_loc` 1, `neu_y_rieng` 2), nên chưa đủ để nói model gắn tốt từng nhãn.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| **coc_loc** | 1 | · | · | · | · | · | · |
| **ngoai_bai** | · | 3 | · | · | · | · | · |
| **bam_nut** | · | · | 5 | · | 3 | · | · |
| **dap_ngan** | · | · | · | 3 | · | · | · |
| **tu_hoi** | · | · | · | · | 8 | · | · |
| **hoi_sau** | · | · | · | · | 1 | 4 | · |
| **neu_y_rieng** | · | · | · | · | · | · | 2 |

Mọi lỗi của v1 đều là **gắn `tu_hoi` cho tin không phải tự hỏi**: 3 tin chép câu gợi ý và 1 tin hỏi nối tiếp.

## Ba tin model gắn sai

| Mã tin | Nhãn chốt | Model gắn | Vì sao sai |
|---|---|---|---|
| T00399 (stt 5) | hoi_sau | tu_hoi | **Định nghĩa mơ hồ.** Tin mở đầu bằng "thế …" ngay sau một câu hỏi về cùng bài. Câu AI trả lời trước đó không nhắc tới ý mới, nên model áp đúng chữ luật 3 ("sang ý khác là tu_hoi"). Còn người gắn coi "thế + hỏi tiếp phần khác của cùng bài" là đang nối mạch. |
| T01544 (stt 24) | bam_nut | tu_hoi | **Thiếu ngữ cảnh.** Tin chép nguyên một câu gợi ý trên slide. Prompt v1 không có danh sách câu gợi ý, nên model thấy một câu hỏi tự gõ. Lúc đầu người gắn cũng nhầm như vậy. |
| T01075 (stt 25) | bam_nut | tu_hoi | **Thiếu ngữ cảnh**, giống stt 24 (stt 26 · T01068 cũng vậy). Câu gợi ý được viết như một câu hỏi tự nhiên, nên chữ trong tin "lái" model về `tu_hoi`. |

**Lỗi v1 đã biết trước khi có nhãn tay** (phát hiện lúc dựng bộ nhãn B, không phải nhờ xem nhãn chốt): v1 gắn `tu_hoi` cho tin **chép nguyên câu gợi ý trên slide**, vì model không biết danh sách câu gợi ý. Trong mẫu 300 có **25 tin** như vậy, và cả 25 đều bị gắn `tu_hoi`. Luật 10 của bộ A yêu cầu gắn `bam_nut`. Đây là lỗi **thiếu ngữ cảnh**, không phải định nghĩa mơ hồ. Cột `co_chep` trong `labels.csv` đánh dấu những tin này bằng luật (`add_copy_flags()` trong `common.py`). Cột `nhan_A` là nhãn dùng cuối cùng: lấy `nhan_A_v1`, riêng tin có `co_chep` = 1 thì đổi thành `bam_nut` (cách prompt v2 xử lý). Dashboard phần C và các số ở Chặng 4 dùng cột này.

## Đo lại bằng prompt v2 (stt 16–30)

**Cách chạy:** một phiên Claude mới (subagent, Claude Opus 5.5) chỉ được đọc prompt v2 và 15 tin stt 16–30. Phiên này không thấy nhãn chốt, nhãn tay hay nhãn v1. Kết quả lưu ở `_model_v2_phieu30.csv`.

**Kết quả:** trên stt 16–30, v1 khớp 12/15, v2 khớp 14/15.
- **Luật 10 (thêm cột `la_cau_goi_y`) sửa được cả 3 tin chép** (stt 24–26).
- **Luật 3 nới ra lại làm sai 1 tin mới:** stt 20 (T01301), nhãn chốt `tu_hoi`, v2 gắn `hoi_sau`. Tin này là tên một phần của bài, nói ra để đáp lại câu AI hỏi lại. v2 coi đó là nối mạch.

**Kết luận:**
- Sửa luật 10 là đúng.
- Sửa luật 3 thì chưa chắc: được stt 5, mất stt 20. Hai người cũng lệch nhau ở ranh giới `tu_hoi`/`hoi_sau`. Cần định nghĩa kèm ví dụ cụ thể, chứ không chỉ dựa vào từ nối.
- Với 15 tin, chênh 2 tin chưa đủ để nói chắc.
- **Hệ quả cho mẫu 300:** v1 sai ở tin chép, nên phân bố nên đọc theo cột "áp luật tin chép" bên dưới: `bam_nut` 35,7%.

## Phân bố nhãn trên mẫu 300 tin (prompt v1)

| Nhãn A | Số tin | % | Nếu áp luật tin chép (`co_chep` = 1 → `bam_nut`) |
|---|---|---|---|
| coc_loc | 19 | 6,3% | 19 |
| ngoai_bai | 30 | 10,0% | 30 |
| bam_nut | 82 | 27,3% | **107 (35,7%)** |
| dap_ngan | 30 | 10,0% | 30 |
| tu_hoi | 100 | 33,3% | **75 (25,0%)** |
| hoi_sau | 25 | 8,3% | 25 |
| neu_y_rieng | 14 | 4,7% | 14 |

| Nhãn B | Số tin | % |
|---|---|---|
| khai_niem | 134 | 44,7% |
| khong_co_nhu_cau | 61 | 20,3% |
| lam_bai | 32 | 10,7% |
| kiem_tra_hieu | 23 | 7,7% |
| vi_du_ap_dung | 16 | 5,3% |
| dinh_huong | 14 | 4,7% |
| khac | 9 | 3,0% |
| ve_lop_va_tro_giang | 7 | 2,3% |
| sua_ai | 4 | 1,3% |

**Đọc kết quả:**
- **Chỉ 13,0% tin** (39/300) đạt mức đào sâu hoặc kiến tạo (`hoi_sau` + `neu_y_rieng`). Hơn một phần ba là bấm nút hoặc chép (35,7% sau luật tin chép), và 16,3% là cộc lốc hoặc ngoài bài.
- **Nhãn B:** gần một nửa nhu cầu là **hiểu khái niệm** (44,7%). 1/5 số tin không có nhu cầu học (đùa, thử phá, đáp cộc lại bạn học AI). Nhu cầu gần "hiểu bài" nhất là **tự kiểm tra cách hiểu** (`kiem_tra_hieu`), chỉ 7,7%.
- **Ba giả thuyết ở Chặng 2:**
  - **H3** (người nhắn nhiều phần lớn là bấm nút) giờ kiểm được bằng nhãn. Ở Chặng 4, nhóm học đều có 76,5% tin là bấm nút hoặc chép. Trong 4 pro user, người nhắn nhiều nhất lại nông nhất (6% tin sâu).
  - **H1** (người tự viết thì xem hết nhiều hơn) vẫn chỉ là tương quan. Pro xem hết 50,1% số cặp, học đều 50,7%, nên tự viết không đi kèm xem kỹ hơn trên từng video.
- **Thẻ "dùng trợ giảng AI":** **không tính** `bam_nut` (gồm cả tin chép) và **không tính** `coc_loc` là "dùng". Đếm theo luật trên toàn bộ người hoạt động: 157/588 = 26,7% có ít nhất 1 tin tự viết.

## Phân bố nhãn trên mẫu 300 tin (prompt v1)

| Nhãn A | Số tin | % | Nếu áp luật tin chép (`co_chep` = 1 → `bam_nut`) |
|---|---|---|---|
| coc_loc | 19 | 6,3% | 19 |
| ngoai_bai | 30 | 10,0% | 30 |
| bam_nut | 82 | 27,3% | **107 (35,7%)** |
| dap_ngan | 30 | 10,0% | 30 |
| tu_hoi | 100 | 33,3% | **75 (25,0%)** |
| hoi_sau | 25 | 8,3% | 25 |
| neu_y_rieng | 14 | 4,7% | 14 |

| Nhãn B | Số tin | % |
|---|---|---|
| khai_niem | 134 | 44,7% |
| khong_co_nhu_cau | 61 | 20,3% |
| lam_bai | 32 | 10,7% |
| kiem_tra_hieu | 23 | 7,7% |
| vi_du_ap_dung | 16 | 5,3% |
| dinh_huong | 14 | 4,7% |
| khac | 9 | 3,0% |
| ve_lop_va_tro_giang | 7 | 2,3% |
| sua_ai | 4 | 1,3% |

**Đọc kết quả:**
- **Chỉ 13,0% tin** (39/300) đạt mức đào sâu hoặc kiến tạo (`hoi_sau` + `neu_y_rieng`). Hơn một phần ba là bấm nút hoặc chép (35,7% sau luật tin chép), và 16,3% là cộc lốc hoặc ngoài bài.
- **Nhãn B:** gần một nửa nhu cầu là **hiểu khái niệm** (44,7%). 1/5 số tin không có nhu cầu học (đùa, thử phá, đáp cộc lại bạn học AI). Nhu cầu gần "hiểu bài" nhất là **tự kiểm tra cách hiểu** (`kiem_tra_hieu`), chỉ 7,7%.
- **Ba giả thuyết ở Chặng 2:**
  - **H3** (người nhắn nhiều phần lớn là bấm nút) giờ kiểm được bằng nhãn. Ở Chặng 4, nhóm học đều có 76,5% tin là bấm nút hoặc chép. Trong 4 pro user, người nhắn nhiều nhất lại nông nhất (6% tin sâu).
  - **H1** (người tự viết thì xem hết nhiều hơn) vẫn chỉ là tương quan. Pro xem hết 50,1% số cặp, học đều 50,7%, nên tự viết không đi kèm xem kỹ hơn trên từng video.
- **Thẻ "dùng trợ giảng AI":** **không tính** `bam_nut` (gồm cả tin chép) và **không tính** `coc_loc` là "dùng". Đếm theo luật trên toàn bộ người hoạt động: 157/588 = 26,7% có ít nhất 1 tin tự viết.

## Đo lại bằng prompt v2 (stt 16–30)

**Cách chạy:** một phiên Claude mới (subagent, Claude Opus 5.5) chỉ được đọc prompt v2 và 15 tin stt 16–30. Phiên này không thấy nhãn chốt, nhãn tay hay nhãn v1. Kết quả lưu ở `_model_v2_phieu30.csv`.

**v2 khớp nhãn chốt kém hơn v1** (11/15 so với 15/15). Cả 4 tin lệch đều do chính hai luật vừa sửa:

| stt · mã tin | Nhãn chốt | v1 | v2 | Vì sao |
|---|---|---|---|---|
| 24–26 · T01544, T01075, T01068 | tu_hoi | tu_hoi | bam_nut | v2 áp luật 10 nhờ cột `la_cau_goi_y`. Ba tin này là chép nguyên câu gợi ý trên slide. Nhãn chốt lệch vì người gắn không có ngữ cảnh này, không phải vì model sai. |
| 20 · T01301 | tu_hoi | tu_hoi | hoi_sau | Luật 3 nới ra **quá tay**. Tin là tên một phần của bài, nói ra để đáp lại câu AI hỏi lại. v2 coi đó là nối mạch, còn nhãn chốt là `tu_hoi`. Người 2 cũng đã gắn `hoi_sau`. |

**Kết luận:**
- **Sửa luật 10 (thêm ngữ cảnh câu gợi ý) là đúng.** Đo theo luật 10 thì v2 đúng cả 3 tin chép. Nhưng nhãn chốt cần sửa theo cho nhất quán. Nếu nhóm sửa nhãn chốt stt 24–26 thành `bam_nut`, v2 khớp 14/15, còn v1 xuống 12/15.
- **Sửa luật 3 thì chưa chắc.** Bản nới mới sửa được stt 5 ở nửa đầu nhưng làm sai stt 20 ở nửa sau. Chính hai người cũng lệch nhau ở ranh giới `tu_hoi`/`hoi_sau` (stt 2, 13, 20). Cần một định nghĩa có ví dụ cụ thể hơn, chứ không chỉ dựa vào từ nối.
- Với 15 tin, chênh nhau 1–3 tin chưa đủ để nói bản prompt nào tốt hơn hẳn.
