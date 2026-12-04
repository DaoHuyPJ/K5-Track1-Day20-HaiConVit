# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Script: `work/analysis/c4_segments.py` (nhóm và bảng so sánh), số tổng hợp ở `dashboard/data/segments.csv`. Nhãn A cho mọi tin của 4 pro user: `3-labeling/pro-users-labels-A.csv` (chỉ có mã tin và nhãn).

## Định nghĩa nhóm

Người được xét: **588 người hoạt động**. Đó là các tài khoản đã lọc theo N1, có hoạt động từ 07/10 đến 30/11 (N2 ở Chặng 2). Nhóm được chia chỉ bằng số đếm hành vi, không dùng nhãn.

"Tin tự viết" là tin không do nút sinh, không chép nguyên câu gợi ý trên slide hay lời bạn học AI, và dài hơn 3 ký tự. Luật chép được phát hiện ở Chặng 3; nó bỏ thêm 130 tin so với luật bấm nút ở Chặng 2.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày có hoạt động (02, 04, 05, 07, 08) | 302 | 51,4% |
| Học đều | ≥ 3 ngày có hoạt động, không thuộc nhóm pro | 225 | 38,3% |
| Học chủ động (pro) | ≥ 3 ngày có hoạt động **và** (≥ 5 tin tự viết cho AI **hoặc** ≥ 1 ý viết trong Sổ hiểu bài) | 61 | 10,4% |

Độ nhạy của ngưỡng pro:
- ≥ 3 tin tự viết: 77 người.
- ≥ 10 tin tự viết: 38 người.
- ≥ 4 ngày và ≥ 5 tin: 47 người.

Trong 61 pro, 50 người vào nhóm nhờ tin AI và 11 người chỉ nhờ viết sổ.

**Không so trên chỉ số đã dùng để chia nhóm.** Số ngày, số tin tự viết và việc viết sổ dùng để chia nhóm, nên ở bảng dưới không dùng chúng để kết luận nhóm nào "hơn". Retention cũng gắn chặt với số ngày nên chỉ để tham khảo.

**Đã kiểm nhóm pro không lẫn tài khoản không phải người học:**
- 60/61 người thuộc nhóm lớp `AI20K Level 3-4`, 1 người thuộc `3B`. Không có ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`, vì đã lọc từ N1.
- Tin bấm nút và tin chép không được tính vào "tin tự viết", nên không ai lọt vào nhóm pro chỉ nhờ bấm nút. Đối chiếu: người bấm nút nhiều nhất có 72 tin bấm nút hoặc chép.
- Đã đếm tin dò hệ thống (có "system prompt", "bỏ qua", "ignore", "whoami") của từng pro: nhiều nhất là 3 tin (`HVE1F2C5`). Không ai có hành vi giống tài khoản test (nhắn hàng loạt, toàn tin thử phá). 4 người được chọn đọc kỹ có 0–1 tin như vậy.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video | Trợ giảng AI | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua (302) | 10,9% người xem hết ≥ 1 video; **9,6%** cặp người × video xem hết (1.162 cặp) | 20,2% có nhắn; 0,7% trả lời bạn học AI; **8,6%** tin trong mẫu là `hoi_sau`/`neu_y_rieng` (35 tin) | 9,9% mở sổ, 2,0% viết |
| Học đều (225) | 51,6% người xem hết ≥ 1 video; **50,7%** cặp xem hết (2.783 cặp) | 37,8% có nhắn, nhưng **76,5% số tin là bấm nút hoặc chép**; 4,0% trả lời bạn học AI; **1,3%** tin sâu (79 tin) | 23,6% mở sổ, 0% viết (theo định nghĩa) |
| Pro (61) | 77,0% người xem hết ≥ 1 video; **50,1%** cặp xem hết (1.016 cặp) | 96,7% có nhắn; 26,7% tin là bấm nút hoặc chép; **47,5%** trả lời bạn học AI; **23,9%** tin sâu (134 tin) | 49,2% mở sổ, 31,1% viết (một phần do định nghĩa) |

Ghi chú:
- **"Tin sâu"** là tỷ lệ tin có nhãn A `hoi_sau` hoặc `neu_y_rieng` (model gắn, prompt v1) trong mẫu 300 tin ngẫu nhiên, chỉ tính tin trong cửa sổ 07/10–30/11. Số tin mỗi nhóm ghi trong ngoặc.
- **Tua qua câu hỏi bật lên** (tính trên tổng số lần tua): ghé qua 1,0%, học đều 0,4%, pro 0,2%.
- **Quay lại tuần sau** (tham khảo, vì dính với định nghĩa): ghé qua 8,3%, học đều 72,9%, pro 80,3%.

**Đọc bảng:**
1. Pro **không xem video kỹ hơn** học đều: tỷ lệ cặp xem hết gần như bằng nhau (50,1% so với 50,7%). Pro chỉ xem nhiều video hơn (trung vị 5 video xem hết, so với 1). 14/61 pro không xem hết video nào.
2. Khác biệt lớn nằm ở **cách dùng AI**. Nhóm học đều có dùng AI, nhưng 3/4 số tin là bấm nút hoặc chép, và gần như không có tin sâu (1/79). Pro có tin sâu trên 23,9% và gần một nửa từng trả lời bạn học AI.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người khác kiểu nhau trong nhóm pro, đều thuộc lớp `AI20K Level 3-4`:
- người tự viết nhiều nhất;
- người trả lời bạn học AI nhiều nhất;
- người viết sổ nhiều nhất;
- một người vừa nhắn nhiều vừa xem nhiều.

Nhãn A gắn cho **mọi tin** của 4 người (174 tin) bằng model Claude Opus 5.5 theo prompt v1, cộng luật tin chép. Tin sâu là `hoi_sau` + `neu_y_rieng`.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HV2CCF09` | 5 ngày (10–17/11), hai đợt dài: sáng 11/11 9:30–10:26 học bù ngày 3 và 5, tối 15/11 22:54–23:24 học ngày 8. Xem hết 21/24 video, phủ trung vị 100%, 0 lần tua | Gần như không tự hỏi Snoop (5 tin). 30/38 tin là **trả lời bạn học AI** (Ducky, Naveen) về agent, test, ngưỡng chất lượng, idempotency | 38 tin: `dap_ngan` 24 · `neu_y_rieng` 11 · `hoi_sau` 2 · `tu_hoi` 1. **Sâu 34%** | **Sâu thật.** Nhiều chuỗi bắt đầu bằng câu đáp ngắn, bị bạn học AI hỏi vặn "Mình hiểu ý bạn, nhưng…" thì nói ra lý do: T01003 → T01004 → T01005 (hoàn phí "vừa mất tiền, mất khách"); T01439 → T01440 → T01441 (email gửi sai "ko thể thu hồi"). Huy soát thấy: càng bị hỏi thì càng trả lời sâu, nhưng các câu vẫn rào đón ("mình nghĩ", "chắc là"), tức là có lý do nhưng chưa tự tin | Để hiểu: tự đưa ý rồi để AI sửa (T00978 kiểm tra cách hiểu về agent không có bộ nhớ). Khi bí thì nói thẳng "mình ko biết" (T01420), Snoop trả lời thay | **4/5 tốt.** T00983: trả lời đủ cả 3 ý hỏi. T01011: sửa đúng hiểu lầm "mô hình kém". T01420: Snoop giải thích thay khi người học bí. T00979: trả lời đúng câu hỏi. **T00980 sai:** người học nói "ở mức B", AI đáp "đáp án là B chứ không phải C, chỗ bạn chọn C…", tức trả lời sai ý người học (data không ghi người học đã chọn gì ở câu hỏi bật lên) | Huy (Claude đọc nháp, Huy mở lại tin gốc để soát và sửa) |
| `HV2F457E` | 15 ngày (10–28/11), rải nhiều buổi, có đợt đêm 13/11 22:09 → 14/11 00:36. **Chỉ xem hết 4/17 video, phủ trung vị 1%** | Tóm tắt "nội dung chính" (T01385, T01389, T01391: cùng một câu hỏi 3 lần), định nghĩa cơ bản (AI/LLM hỏi 3 lần), xin file và slide, gửi email, gọi điện, mã số sinh viên. **32/48 tin tự viết gửi ở giây 0** của video | 49 tin: `tu_hoi` 25 · `ngoai_bai` 12 · `coc_loc` 7 · `hoi_sau` 2 · `neu_y_rieng` 1 · `dap_ngan` 1 · `bam_nut` 1. **Sâu 6%** | **Chỉ nhắn nhiều.** Nhắn nhiều nhất nhóm (48 tin tự viết) nhưng 39% là cộc lốc hoặc ngoài bài. Câu sâu hiếm: T00987 (xin giải thích "dễ hiểu đời sống"), T00997 | Dùng AI **thay cho video**: hỏi tóm tắt trước khi xem, hỏi lặp lại cùng câu. Coi Snoop như bàn hỗ trợ (xin file, gửi email) | **3/5 tốt.** T00987: ví dụ "quầy giao dịch" cho API, rõ. T01336: không gửi email được nhưng tóm tắt ngay trong chat, hữu ích. T01323: từ chối gửi file, đúng vai. **T00991 sai:** hỏi "MCP là gì", AI mở đầu bằng "Bạn chọn B là đúng rồi" (lẫn sang câu hỏi trắc nghiệm), người học phải hỏi lại (T00992). **T02132 trả lời đúng nhưng gắn nhầm "ngoài bài giảng":** AI vẫn giải thích chatbot đầy đủ, nhưng mở đầu bằng "phần này ngoài bài giảng", trong khi chính câu trả lời nói Phần 1 của ngày 1 có nhắc tới | Huy (Claude đọc nháp, Huy mở lại tin gốc để soát và sửa) |
| `HVFE6ABE` | 15 ngày (09–25/11), giờ trung vị 11h. Xem hết 53/57 video, 93 lần tua, 0 lần tua qua câu hỏi. **19 mục trong Sổ** (16 chế độ viết, 2 ôn tập, 1 không ghi chế độ), 29 lần nhờ nhận xét | 29/51 tin là bấm nút (giải thích slide, "vì sao chọn sai"). Tin tự viết hỏi ví dụ và so sánh (chi phí chìm, RAG, agent card) | 51 tin: `bam_nut` 29 · `tu_hoi` 11 · `hoi_sau` 5 · `neu_y_rieng` 5 · `dap_ngan` 1. **Sâu 20%** | **Có dấu hiệu đào sâu**, không chỉ nhắn nhiều: hỏi tiếp về gốc rễ (T00830–T00831), hỏi và tìm hiểu thêm RAG (T01431, T01433), tự so sánh Agent Card (T01681). Nhiều tin vẫn là bấm nút; log chưa chứng minh hiểu hoàn toàn. | Chủ yếu tìm hiểu và kiểm tra cách hiểu: hỏi ví dụ giả định (T00833), tự liên hệ agent (T00972); cũng nhờ giải thích câu chọn sai, nên có dùng AI hỗ trợ bài tập. Không suy chắc ý định từ log. | **Nhận xét Codex:** T00832 **tốt có giới hạn**: phân biệt hai hiệu ứng, không bịa ví dụ khóa trước nhưng chưa có ví dụ thực. T00833 **chưa tốt**: bỏ ngữ cảnh hai hiệu ứng ở lượt trước khi được xin ví dụ giả định. T00904 **chưa đủ**: giải thích temperature/top-p nhưng chưa xử lý phần lệch bài báo. T01707 **chưa đủ**: nói precision/recall theo quiz mà chưa giải thích cách lập confusion matrix. T01877 **sai trọng tâm**: hỏi AI/ML/LLM, câu trả lời lại nói về sampling. | Codex đọc và nháp; **Chủ đã đọc một phần, cần tự rà và chốt** |
| `HV949369` | 8 ngày (08–26/11), **75% hoạt động trong 21h–1h**. Xem hết 23/25 video; file 07 không có mục Sổ, file 08 ghi 2 lần mở | Nhiều lần "tóm tắt phần này" **giữa video** (T00698, T00700, T00702, T01168…, 12 tin). Có câu tự nêu ý về temperature và AI tạo sinh | 36 tin: `tu_hoi` 17 · `bam_nut` 7 · `neu_y_rieng` 6 · `hoi_sau` 3 · `dap_ngan` 3. **Sâu 25%** | **Có dấu hiệu đào sâu**: tự giải thích AI/ML/DL (T00660), so sánh các loại AI (T00662), đưa ví dụ về temperature (T00669). Nhiều yêu cầu tóm tắt; không suy rằng mọi lượt đều sâu hay đã hiểu bài. | Chủ yếu dùng AI để giải thích, kiểm tra cách hiểu và tóm tắt (T00660, T00698). Có trả lời bạn học AI (T00676); không đủ căn cứ kết luận chủ yếu nhằm lấy đáp án. | **Nhận xét Codex:** T00660 **tốt**: chỉ rõ chỗ hiểu chưa đúng về AI/ML/DL. T00669 **chưa tốt**: mở đầu lạc sang quiz, chưa sửa rõ giả định temperature 2 làm mọi lựa chọn bằng nhau. T00683 **chưa tốt**: giải thích top-p khá rõ nhưng nói ngoài bài rồi lại nói bài có nhắc; cần đối chiếu bài để kết luận có gắn nhầm ngoài bài không. T00695 **tốt**: nêu rõ ba lỗi system prompt. T00698 **tạm tốt**: có tóm tắt rõ, nhưng chưa đối chiếu được toàn bộ video gốc. | Codex đọc và nháp; **Chủ đã đọc một phần, cần tự rà và chốt** |

*(Huy đã soát hai dòng đầu bằng cách đọc lại tin gốc T01003–T01005, T01439–T01441, T00980, T01385/T01389/T01391, T02132. Hai dòng còn lại là Codex đọc và nháp; Chủ cho biết đã đọc một phần và cần tự rà, chấm lại để hoàn tất phần được phân công.)*

**Cách Chủ rà lại:** lọc `data/05_tutor_chat.csv` theo `ma_hv`, đọc 51 tin của `HVFE6ABE` và 36 tin của `HV949369`, đối chiếu `04`, `07`, `08`, rồi tìm 10 `ma_tin` trong bảng để tự chấm. Các nhận xét Codex chưa thay thế việc Chủ tự đọc và chấm. Không chép nội dung chat dài vào bài nộp.

**Kết luận về độ sâu:**
- Tạm có tín hiệu 3/4 người có tỷ lệ tin model gắn nhãn sâu 20–34%; hai chân dung Chủ phụ trách còn chờ đọc và chốt. Mức này cao hơn cả mẫu 300 tin (13%) và nhóm học đều (1,3%), nhưng các mẫu có phạm vi thời gian khác nhau.
- 1/4 người (`HV2F457E`) **chỉ nhắn nhiều**: nhắn nhiều nhất nhưng sâu 6% và gần như không xem video.
- Vậy "nhắn nhiều" không đồng nghĩa với "học sâu", đúng như đề cảnh báo. Nếu chọn pro chỉ theo số tin, người nhắn nhiều nhất lại là người nông nhất trong 4 người.

## So với số đông

| | Pro (61) | Học đều (225) | Ghé qua (302) |
|---|---|---|---|
| Trả lời bạn học AI ít nhất 1 lần | **47,5%** | 4,0% | 0,7% |
| Tin bấm nút hoặc chép / tổng tin | 26,7% | **76,5%** | 15,2% |
| Tin sâu trong mẫu 300 | **23,9%** | 1,3% | 8,6% |
| Cặp người × video xem hết | 50,1% | 50,7% | 9,6% |

- **Điều pro làm mà nhóm khác gần như không làm** là **đáp lời bạn học AI và để bị hỏi vặn tiếp**. Trên toàn bộ người học: khi bạn học AI hỏi tiếp một lượt ("Mình hiểu ý bạn, nhưng…"), câu trả lời của người học dài trung vị **14 chữ**, so với **8 chữ** ở lượt đầu (48 và 157 tin reply). Nhưng chỉ 16 người từng đi tới lượt hỏi tiếp, và 15/48 lượt là của một người (`HV2CCF09`).
- **Có dạy được cho nhóm khác không:** có thể thử qua thiết kế. Trong file 06, **5.266/5.772 = 91,2%** lượt Ducky/Naveen có dòng tiếp theo của cùng người là Snoop sau 25–60 giây. Đây là tín hiệu gần đúng của việc Snoop tự đáp, chưa kiểm từng lượt là câu hỏi hay ghép trực tiếp với câu trả lời của người học. Cần thử nghiệm để biết thay đổi này có tác dụng không.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Lượt bạn học AI hỏi tiếp có thể khuyến khích người học giải thích thêm.**
   - *Điều thấy:* các tin `neu_y_rieng` của pro thường nằm ở lượt 2–3 của một chuỗi hỏi đáp với bạn học AI, không ở lượt đầu.
     - `HV2CCF09`: T01003 ("vì mỗi việc… quan trọng khác nhau") → bị hỏi tiếp → T01004 (so sánh tra đơn với hoàn phí) → T01005 (thêm "mất tiền, mất khách").
     - `HVE3033F`: T00777 → bị hỏi "nói rõ chỗ ảo giác" → T00778 (tự đưa ví dụ "thời tiết lạnh"); T00784 → T00787 (ví dụ coding cần budget cao).
     - Trên toàn bộ: câu trả lời ở lượt hỏi tiếp dài 14 chữ, so với 8 chữ ở lượt đầu.
   - *Vì sao có thể như vậy:* câu hỏi vặn buộc người học nói *vì sao*. Câu hỏi của chính người học thường dừng ở "X là gì".
   - *Nên làm gì:* xem đề xuất bên dưới. *Kiểm tiếp:* gắn nhãn A cho toàn bộ 223 tin reply, so tỷ lệ `neu_y_rieng` giữa lượt đầu và lượt hỏi tiếp, thay vì chỉ so độ dài như hiện nay.

2. **Một kiểu "pro" dùng trợ giảng để khỏi phải xem video.**
   - *Điều thấy:*
     - `HV2F457E` gửi 32/48 tin tự viết ở **giây 0**, hỏi "nội dung chính buổi hôm nay" 3 lần (T01385, T01391), và chỉ xem hết 4/17 video.
     - `HV19B94B` cũng hỏi ở giây 0 hoặc xin tóm tắt cả ngày học (T01960 "mình cần học bài day 15", T02002 tóm tắt day 02) và **không xem hết video nào**.
     - Trong nhóm pro: 108/642 tin tự viết (17%) gửi ở giây 0; 14/61 pro không xem hết video nào.
   - *Vì sao có thể như vậy:* tóm tắt của Snoop đủ tốt để thay cho video 10–20 phút. Người học tối ưu thời gian, nhưng không còn nghe bài giảng.
   - *Nên làm gì / kiểm gì:* so điểm câu hỏi bật lên, hoặc chất lượng ý viết trong sổ, giữa người "tóm tắt trước khi xem" và người xem rồi mới hỏi. Hiện không làm được vì data không ghi đúng/sai của câu hỏi bật lên (xem phần sự kiện còn thiếu). Trên dashboard, **không nên đếm số tin AI làm thước đo "học chủ động"**.

**Đề xuất cho sản phẩm:** chạy thử A/B trên câu hỏi ngược của bạn học AI.
- **Nhóm B:** Snoop không tự trả lời sau 33 giây. Thay vào đó hiện nút "Gợi ý cho mình" và "Để Snoop trả lời". Khi người học đã trả lời, bạn học AI luôn hỏi vặn thêm một lượt.
- **Chỉ số chính:** % người học đáp ít nhất 1 câu hỏi ngược mỗi tuần, và % tin `neu_y_rieng`.
- **Chỉ số canh chừng:** tỷ lệ bỏ video ngay sau câu hỏi ngược (người học có bị làm phiền rồi bỏ đi không).

**Sự kiện còn thiếu:** kết quả **mức hiểu** mà app đã tạo ra nhưng không xuất:
- huy hiệu "Hiểu tốt / Cần xem lại" Snoop gắn cho ý trong sổ (thấy khi dùng thử ở Chặng 1, không có cột nào ở 07);
- **đúng hay sai của câu hỏi bật lên** (04 chỉ có `dang_lam_bai`, `tua_qua_cau_hoi`).

Chỉ cần thêm một sự kiện `understanding_assessed` (ma_hv, ngay_hoc, nguon = so|cau_hoi, ket_qua) là đo được outcome "hiểu bài", thay vì chỉ đo proxy "xem hết + có tương tác".

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ** để nói Preclass giúp người học *hiểu* bài. Log cho thấy một nhóm nhỏ hoạt động đều; tương tác với bạn học AI là hướng đáng thử nghiệm thêm, chưa chứng minh hiệu quả so với Snoop.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **10,4%** người hoạt động là "học chủ động" (61/588); 51,4% chỉ ghé qua (302/588) | Pro: ≥ 3 ngày có hoạt động và (≥ 5 tin tự viết cho AI hoặc ≥ 1 ý trong sổ). Ghé qua: ≤ 2 ngày | 588 người hoạt động 07/10–30/11, tài khoản đã lọc |
| **13,0%** tin trong mẫu được gắn nhãn hỏi đào sâu hoặc nêu ý riêng (39/300); trong phần mẫu theo nhóm, pro 23,9%, học đều 1,3% | Nhãn A `hoi_sau` + `neu_y_rieng`, model gắn theo prompt v1; hai người khớp nhãn tay 18/30, nên ranh giới còn mơ hồ | 300 tin ngẫu nhiên toàn bộ thời gian (seed 30), bỏ 30 tin phiếu tay; tỷ lệ theo nhóm chỉ tính tin trong 07/10–30/11 |
| **91,2%** lượt Ducky/Naveen có Snoop xuất hiện kế tiếp trong 25–60 giây (5.266/5.772). Câu trả lời của người học ở lượt hỏi tiếp dài trung vị 14 chữ, so với 8 chữ ở lượt đầu | Quy tắc trên file 06 xét dòng kế tiếp của cùng người; chưa xác minh từng lời là câu hỏi hay người học có đáp. Độ dài không chứng minh hiểu sâu | 5.772 lượt Ducky/Naveen trong kỳ 07/10–30/11; so độ dài dựa trên 48 tin hỏi tiếp và 157 tin lượt đầu, chỉ 16 người có lượt hỏi tiếp |

**Một đề xuất cho đội sản phẩm:** A/B test bỏ việc Snoop tự trả lời câu hỏi ngược sau 33 giây, thay bằng nút "Gợi ý cho mình", và luôn có một lượt hỏi vặn. Đo % người đáp câu hỏi ngược và % tin `neu_y_rieng`; chỉ số canh chừng là tỷ lệ bỏ video.

**Một điều tracking còn thiếu:** kết quả **đúng/sai của câu hỏi bật lên** và **huy hiệu mức hiểu** của Sổ hiểu bài. App có huy hiệu khi dùng thử; bộ log chưa xuất các trường này. Thiếu đánh giá phù hợp, các con số trên chỉ là proxy của "hiểu bài", nên chúng tôi chưa thể trả lời "Có".
