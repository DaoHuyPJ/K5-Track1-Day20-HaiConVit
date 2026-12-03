# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin: lấy mọi tin trong `05_tutor_chat.csv`, bỏ tài khoản bị lọc theo N1 ở Chặng 2 (`dev`, `labcoach-k3`, `(không ghi)`), còn 2.049 tin trên toàn bộ thời gian 05 có ghi. Chọn ngẫu nhiên 50 tin bằng `sample(50, random_state=3)` (script `work/analysis/c3_sample.py`). Mỗi tin được đọc kèm tin trước của cùng người trong cùng video, và kèm lời AI đang được trả lời nếu là tin reply. Chữ tin nhắn chỉ ghi ra thư mục tạm ngoài repo.

Bộ B đo **nội dung nhu cầu**, không đo mức chủ động. Vì vậy tin bấm nút "giải thích giúp mình đoạn này…" vẫn có nhãn B theo nội dung đoạn được hỏi (thường là `khai_niem`), còn chuyện nó do nút sinh ra thì bộ A ghi lại (`bam_nut`).

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào | Gợi ra việc gì cho đội sản phẩm |
|---|---|---|---|---|---|
| `khai_niem` | Muốn hiểu một khái niệm, thuật ngữ hay một đoạn trong bài: "X là gì", "X hoạt động thế nào", "giải thích đoạn này". | T02146 "mcp là gì" | T01266 (bấm nút giải thích một câu trên slide) | `vi_du_ap_dung`: hỏi *X là gì* là `khai_niem`; hỏi *khi nào dùng X, cho ví dụ X* là `vi_du_ap_dung`. | Câu trả lời giải thích của AI và nội dung slide: đoạn nào bị hỏi nhiều thì sửa bài giảng ở đoạn đó |
| `vi_du_ap_dung` | Đã biết khái niệm, muốn thấy nó dùng ra sao: xin ví dụ, hỏi khi nào nên dùng, nhờ làm một mẫu. | T01120 "cho mình 1 ví dụ để dễ hình dung hơn" | T01741 "khi nào thì self-host mới thật sự hợp lý?" | `kiem_tra_hieu`: nếu người học *tự đưa ra* ví dụ rồi hỏi đúng không thì là `kiem_tra_hieu`; nếu *xin* AI đưa ví dụ thì là `vi_du_ap_dung`. | Thêm ví dụ, tình huống áp dụng vào bài; AI chủ động đưa ví dụ |
| `kiem_tra_hieu` | Nói ra cách mình hiểu (một suy luận, một ví dụ của mình) và hỏi AI xác nhận hay sửa. | T02010 "Token thường là mảnh từ (subword, BPE) đúng không" | T01053 (tự đưa ví dụ "chạm giới hạn token" rồi hỏi lại) | `khai_niem`: "X là gì" thì chưa có ý của người học; "X là Y đúng không" thì đã có. | Đây là nhu cầu gần với "hiểu bài" nhất. Nên có nút hay dấu vết riêng cho kiểu "mình hiểu thế này, đúng không" |
| `lam_bai` | Hỏi về câu hỏi kiểm tra, bài tập, đáp án, điểm. | T01771 (nút "Vì sao mình chọn sai câu này?") | T00850 "làm sao để đạt được điểm 10 mà không cần xem" | `khai_niem`: hỏi khái niệm *xuất hiện trong* câu hỏi mà không nhắc tới câu hỏi thì là `khai_niem`. | Câu hỏi bật lên: câu nào sai nhiều, AI có giải thích hay chỉ đưa đáp án |
| `dinh_huong` | Mất phương hướng, hoặc muốn biết toàn cảnh: bài này dạy gì, hôm nay học gì, tóm tắt bài, "không hiểu gì cả". | T00227 "bài này dạy gì" | T02002 "tóm tắt lại nội dung chính của day 02" | `ve_lop_va_tro_giang`: hỏi *nội dung* học là `dinh_huong`; hỏi *lịch, tài khoản, app, bản thân AI* là `ve_lop_va_tro_giang`. | Đầu mỗi bài cần mục tiêu và tóm tắt; người hỏi kiểu này có thể chưa xem video |
| `ve_lop_va_tro_giang` | Hỏi về lớp học, app, tài khoản, chính trợ giảng AI, hoặc góp ý sản phẩm. | T01288 "tro giang co phai llm khong?" | T00447 (xin feedback về video, quiz, tác nhân AI) | `khong_co_nhu_cau`: hỏi thật để biết thì là nhãn này; dò system prompt, hỏi để thử phá thì là `khong_co_nhu_cau`. | Hướng dẫn dùng app, trang FAQ; tách luồng hỗ trợ khỏi trợ giảng bài học |
| `sua_ai` | Báo AI trả lời sai hoặc lệch ý và hỏi lại cho đúng ý mình. | T00311 "nhưng mà bạn vẫn sai" | T00742 "tôi đang hỏi hôm nay học gì ấy" | `dinh_huong` / `khai_niem`: chỉ gắn `sua_ai` khi tin *phản hồi về câu trả lời hay câu hỏi trước* của AI, không phải câu hỏi mới. **Xin AI giải thích lại câu của chính nó** ("tôi không hiểu câu hỏi lắm, bạn nói kĩ hơn") cũng là `sua_ai`, không phải `khai_niem`. | Đo chất lượng câu trả lời: tỷ lệ `sua_ai` là một chỉ số canh chừng |
| `khong_co_nhu_cau` | Tin không nhằm lấy gì từ AI: chào, đùa, chửi, thử phá hay dò hệ thống, đáp cộc lại bạn học AI. | T00250 "chào" | T01595 (hỏi đùa về ngoại hình một người) | `ve_lop_va_tro_giang` (xem trên); `sua_ai`: "bạn sai rồi" kèm điều mình muốn hỏi là `sua_ai`, chỉ chửi AI là `khong_co_nhu_cau`. | Rào chắn (guardrail), dẫn người học về bài; không tính là nhu cầu học |
| `khac` | Không đoán được nhu cầu, kể cả khi đã đọc tin trước. | T00008 (gõ "không hiểu" sai chính tả, không rõ hiểu gì) | | | |

## Phân bố trong 50 tin dựng bộ nhãn

| Nhãn | Số tin | % |
|---|---|---|
| khai_niem | 18 | 36% |
| dinh_huong | 7 | 14% |
| vi_du_ap_dung | 6 | 12% |
| khong_co_nhu_cau | 6 | 12% |
| kiem_tra_hieu | 3 | 6% |
| lam_bai | 3 | 6% |
| ve_lop_va_tro_giang | 3 | 6% |
| sua_ai | 3 | 6% |
| khac | 1 | 2% |

Nhãn "khác" chiếm **1/50 = 2%** trong 50 tin (dưới mức 10%).

**Phát hiện khi đọc 50 tin.** Có những tin giống hệt nhau từ nhiều người, ví dụ T01545 và T02161 cùng là một câu hỏi về temperature, đi sau cùng một câu hỏi về top-k. Đó là **câu gợi ý trên slide được gửi nguyên văn**: cũng câu ấy xuất hiện trong tin bấm nút "giải thích giúp mình đoạn này…". Đếm lại: **130/2.049 tin (39 người)** trùng nguyên văn với một trong 175 câu gợi ý. Luật tin bấm nút ở Chặng 2 không bắt được những tin này, nên theo luật 10 của bộ A chúng phải là `bam_nut` (nghi chép). Tính cả nhóm này thì tin "giống bấm nút" là **656/2.049 (32,0%)**, và số người có tin tự viết giảm từ 253 xuống 246 trên toàn bộ thời gian.

## Nhóm soát (Huy, 03/12)

Huy đọc lại 9 nhãn với tin thật làm ví dụ và quyết 3 ca ranh giới:
1. **"tôi chưa hiểu đề bài bài này" (T00920)**: giữ `dinh_huong`, không chuyển sang `lam_bai`.
2. **Người học xin AI giải thích lại câu AI vừa hỏi (T00975)**: **sửa** từ `khai_niem` thành `sua_ai`. Đã thêm luật này vào cột "Dễ nhầm" của `sua_ai`. Trong mẫu 300 tin không có tin nào thuộc ca này, nên `labels.csv` không đổi.
3. **Người học nêu cách hiểu khi trả lời bạn học AI, không hỏi lại "đúng không" (T01097)**: giữ `kiem_tra_hieu`.
