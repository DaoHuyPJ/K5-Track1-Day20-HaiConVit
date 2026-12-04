# Chặng 1 · Hiểu sản phẩm

> Số liệu trong file này tính bằng [analysis/c1_rhythm.py](analysis/c1_rhythm.py) (chạy: `python -X utf8 work/analysis/c1_rhythm.py data`). Chưa lọc tài khoản test/UAT, việc đó làm ở Chặng 2.

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào Lớp học AI | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` (man_hinh = `classroom`) | `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** người học vào app lúc nào, trên thiết bị gì, mở màn nào. **Không nói được:** họ ở lại bao lâu. Chỉ có 75 dòng `logged_out` trên 1.850 `logged_in` nên không tính được thời lượng phiên. **Nói sai:** để tab mở cả tuần thì vẫn chỉ 1 phiên. |
| Chọn module, mở video | `04_video_events`: `video_opened` | `video`, `ngay_hoc`, `mo_tu_giay` | **Nói được:** đã bấm mở video nào; `mo_tu_giay` > 0 nghĩa là xem tiếp chỗ cũ. **Không nói được:** có xem thật không. Mở rồi bỏ đi vẫn là 1 dòng. |
| Xem video ≥ 3 phút, dừng, chuyển tab | `04_video_events`: `video_segments_flushed`, `video_seeked`, `video_ended` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab`, `toc_do_phat`; `tua_tu_giay`, `tua_den_giay` | **Nói được:** những đoạn (giây) trình phát đã phát, lý do gửi (pause/hidden/unmount/ended). **Nói sai:** video vẫn phát khi người học đã đi pha cà phê, hay chạy ở tab nền. Tua tới gần cuối là sinh `video_ended` dù không xem. Đoạn xem lại bị ghi 2 lần. |
| Trả lời câu hỏi bật lên giữa video | **Không có dòng ghi câu trả lời.** Chỉ có dấu gián tiếp: `video_seeked.tua_qua_cau_hoi = 1` khi *tua vượt* câu hỏi; `05_tutor_chat.dang_lam_bai` khi hỏi AI lúc đang làm câu | `tua_qua_cau_hoi`, `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` | **Không nói được:** người học trả lời đúng hay sai, đây là chỗ gần "hiểu bài" nhất mà log lại không ghi. Chỉ biết ai *né* câu hỏi (tua qua). |
| Hỏi Snoop một câu | `05_tutor_chat`: `kieu = question`, `kenh = video_question` | `ma_tin`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `agent_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì, mất bao lâu. **Không nói được:** câu trả lời có giúp hiểu không. Không có nút "hữu ích" hay đánh giá. **Lưu ý:** cột `video` là tên file lời giảng, không nối thẳng được với mã video ở 04. |
| Trả lời bạn học AI (Ducky/Naveen/Cụt/Dino) | `06_ai_classmate_messages` (lời AI hiện ra) + `05_tutor_chat`: `kieu = reply`, `kenh = video_discussion_reply` | `agent`, `loi_ai_ma` ↔ `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi` | **Nói được:** lời AI nào đã hiện ra và người học có đáp lại không. **Nói sai:** 06 tính *lần hiện ra*; xem lại đoạn đó thì cùng lời bị đếm lại. "Hiện ra" cũng không có nghĩa là người học đã đọc. **Bẫy:** khi dùng thử, Snoop tự trả lời câu hỏi của Naveen (AI nói với AI), và những lời đó cũng nằm trong 06. Có 7.095/16.577 dòng 06 (43%) là `agent = Trợ giảng Snoop` với `loi_ai_ma` trống. Đếm "bạn học AI lên tiếng" mà không bỏ Snoop thì thổi phồng gần gấp đôi. Câu mình trả lời Naveen ("nên gắn cờ ocr nha") là `kieu = reply`, ngắn, không có lý do, nên theo bộ nhãn A là `dap_ngan` chứ không phải `neu_y_rieng`. 70/223 tin reply (31%) có ≤ 5 chữ. Ảnh: ![](./img/classmate-reply.png) **Giải mã lời Snoop trong 06:** app hiện dòng "Naveen Thinking đang chờ bạn trả lời · Trả lời hoặc để Snoop trả lời sau ít giây" (ảnh ![](./img/bam-nut-answer.png)). Kiểm data: trong 7.095 dòng Snoop ở 06, 5.567 dòng đứng ngay sau một câu của Naveen/Ducky, **trung vị cách 33 giây** (10% đến 90% đều trong khoảng 32–33 giây). Vậy **Snoop xuất hiện ~33 giây sau câu hỏi ngược nghĩa là người học đã không trả lời**. Dùng được để đo "tỷ lệ người học tự đáp lời bạn học AI" mà không cần nhãn. |
| Bôi đen câu gợi ý trên slide, bấm hỏi | `05_tutor_chat`: tin có câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet` | **Nói sai:** trông giống người học tự hỏi nhưng thực ra do nút sinh ra. Không có cột riêng đánh dấu "bấm nút", phải nhận ra bằng mẫu câu. Đếm sơ bộ: 434 tin mẫu bôi đen slide và 105 tin "Vì sao mình chọn sai câu này?", tức 539/2.213 tin (24%). Nếu không tách thì số "người học chủ động hỏi AI" bị thổi phồng. **Khi dùng thử:** bôi đen thì hiện 2 nút "Hỏi tutor" và "Ghi vào sổ". Bấm "Hỏi tutor" thì câu được **điền vào ô nhập chứ chưa gửi**, nên người học sửa được trước khi gửi. Trong data, 3/434 tin có thêm chữ sau đoạn trích (đã sửa), và cả 434 tin đều là `kieu = question` (không phải mention), giống hệt một câu tự hỏi. App hiện tự điền "@Snoop giải thích…", nhưng 0/434 tin trong data bắt đầu bằng "@": **app đã đổi mẫu câu sau bản xuất**, nên luật nhận diện tin bấm nút viết theo data có thể lọt tin mới. Nút "Ghi vào sổ" từ slide **không có sự kiện tương ứng** ở 08. Ảnh: ![](./img/bam-nut-slide.png) |
| Mở Sổ hiểu bài, viết một ý, nhờ Snoop nhận xét | `08_notebook_events`: `so_hieu_bai_opened`, `…_reviewed`, `…_closed`; `07_notebook_entries` | `so_y_da_viet`, `lan_nho_nhan_xet`, `so_giay`; `che_do`, `so_lan_nho_nhan_xet` | **Nói được:** có viết, viết lại mấy lần. **Không nói được:** các bản nháp trước (07 chỉ giữ bản cuối), nên không thấy bài viết có tốt lên sau nhận xét không. **Khi dùng thử:** sau khi nhận xét, Snoop gắn **huy hiệu mức hiểu ("Hiểu tốt")**, nhưng 07 **không có cột mức hiểu** (chỉ có chữ nhận xét "đúng \| nên sửa"; 0/104 nhận xét chứa chữ "hiểu tốt"). Tín hiệu gần "hiểu bài" nhất mà app tạo ra lại không được xuất. App ghi "Đã lưu nháp", nhưng data không có bản nháp. 499 lượt `opened` mà chỉ 19 `closed`, nên `so_giay` (mở bao lâu) gần như không dùng được. **Nói sai:** đoạn viết của mình do AI soạn hộ mà vẫn được "Hiểu tốt": data không phân biệt tự viết, dán vào hay nhờ AI viết. Ảnh: ![](./img/notebook-write.png) ![](./img/notebook-review.png) |

**Phát hiện (app có, data không có):**
- **Chuỗi ngày học** (biểu tượng 🔥 + số ở thanh trên cùng): không có cột hay file nào ghi chuỗi ngày.
- **Nút phản hồi (biểu tượng ↩ và 😊) cạnh câu trả lời của Snoop**: data không có sự kiện "react" hay "đánh giá câu trả lời". Đây đúng là tín hiệu "câu trả lời có giúp không" mà ta cần nhất, nhưng không xuất hiện trong bản xuất.
- **Chip "Trong bài giảng ở Phần 3 · 00:22 / 00:34 / 00:40"** dưới câu trả lời (bấm để nhảy tới đoạn giảng): không có sự kiện ghi việc bấm chip. Không biết người học có quay lại nghe đoạn được dẫn hay không.
- **Huy hiệu mức hiểu ("Hiểu tốt") sau nhận xét của Snoop**: không có trong 07. Đây là phát hiện quan trọng nhất, vì nó gần câu hỏi của sếp ("có hiểu bài không") hơn mọi cột đang có.
- **"Thử một câu tình huống về ý này"** và **"Hỏi Snoop thêm về ý này"** trong sổ: không rõ có sự kiện riêng (08 chỉ có `on_tap_shown/clicked`, 10 và 3 lượt).
- **Bộ đếm "Sổ hiểu bài 0/3"** hiện ngay trên tab Trao đổi: gần với `so_y_da_viet / so_y_cua_phan` ở 08, nhưng chỉ được ghi khi mở tab sổ.
- Bài này là **slide có thuyết minh chạy trong trình phát video** (thanh phát 1:43/3:21, tốc độ 1×, CC, slide 15/33), nên các thao tác dừng, tua, đổi tốc độ vẫn đi vào `04_video_events` (`toc_do_phat`, `video_seeked`). Data không ghi **bật/tắt phụ đề (CC)** và **slide số mấy** đang hiện.
- **Bạn học AI nói chuyện với nhau và với Snoop** (Naveen hỏi "Dạ thầy…", Snoop "Trả lời Naveen Thinking"). Trong data, lời Snoop nằm lẫn trong file 06 "bạn học AI" (xem dòng trả lời bạn học AI ở bản đồ dấu vết).

## Câu hỏi Snoop và câu trả lời (mỗi người tự dùng thử)

### Người 1 · Vũ Văn Chủ

**Các bước đã thực hiện:** Chủ xác nhận đã xem video ít nhất 3 phút, trả lời câu hỏi bật lên giữa video (nếu có), hỏi và đọc câu trả lời của Snoop, trả lời một bạn học AI, và viết một ý trong Sổ hiểu bài rồi nhờ Snoop nhận xét. Ảnh cho thấy nội dung dạng slide được trình chiếu trong trình phát video; Chủ xác nhận mình học bài dạng video và không thực hiện bước bôi đen câu gợi ý.

**Câu hỏi và câu trả lời của Snoop:** Chủ hỏi “instruction là gì”. Snoop giải thích instruction prompt là lời yêu cầu thực hiện một việc cụ thể, đưa ví dụ tóm tắt ba sản phẩm và phân biệt nó với conversation prompt và system prompt. Trong cùng ảnh, Chủ cũng hỏi về prompt hỗn hợp; Snoop cho biết bài giảng không đề cập khái niệm đó và nhắc lại ba loại prompt được học.

![Chủ hỏi Snoop về instruction prompt và nhận câu trả lời](./img/snoop-hoi-dap.png)

**Nhận xét của Chủ:** Câu trả lời giúp tôi hiểu bài và củng cố thêm kiến thức vì Snoop giải thích instruction prompt bằng một ví dụ cụ thể, đồng thời phân biệt nó với conversation prompt và system prompt.

**Trao đổi trước đó:** Chủ trao đổi với Snoop về phân loại prompt; Snoop giải thích bài giảng không nêu khái niệm prompt hỗn hợp và phân biệt các loại prompt.

![Chủ trao đổi với Snoop về các loại prompt](./img/snoop-trao-doi.png)

**Sổ hiểu bài:** Chủ viết một ý và được Snoop đánh giá **“Cần củng cố”**. Snoop gợi ý nêu thông tin cụ thể hơn và giải thích vì sao prompt quá dài có thể gây hại. Ảnh hiển thị 1/4, chưa chứng minh hoàn thành cả bốn ý.

![Chủ nhận phản hồi trong Sổ hiểu bài](./img/so-hieu-bai.png)

### Người 2 · Đào Quang Huy

**Câu hỏi Snoop và câu trả lời** (ảnh chụp, đã cắt bỏ thanh tên tài khoản): ![](./img/snoop-1.png)

*Câu hỏi:* "Vì sao PDF scan lại 'trích hỏng im lặng'? Làm sao phát hiện được là nó đã hỏng?" (bài *Data Engineering cho Agent*, Phần 3 "PDF chưa phải là dữ liệu").

Câu trả lời đó có giúp bạn hiểu không, vì sao: **Có.** Câu trả lời của Snoop giúp tôi hiểu bài hơn, vì thay vì chỉ đưa câu trả lời, Snoop còn trích dẫn cả thời điểm nội dung đó ở phút, giây thứ bao nhiêu trong bài, và tôi có thể bấm để xem hoặc theo dõi lại chỗ chưa hiểu trong bài giảng.

**Đối chiếu hai lần dùng thử:** Sổ của Huy được gắn huy hiệu "Hiểu tốt", sổ của Chủ được gắn **"Cần củng cố"**. Vậy app có **ít nhất hai mức hiểu**, nhưng `07_notebook_entries.csv` không có cột nào ghi mức này (xem mục "Phát hiện").

## Core Action Card (Bước 2)

**Core job của người học:** đến buổi lớp đã nắm được ý chính của bài hôm đó (nắm được thì tự giải thích lại được bằng lời mình), để trên lớp theo kịp và hỏi được câu sâu hơn.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học của một lớp · học trước nội dung của **ngày học N** · trước hoặc trong ngày diễn ra buổi đó · xong khi đã xem phần lớn video của ngày N **và** có ít nhất một tương tác tự tạo ra (tự hỏi AI, trả lời bạn học AI có ý, hoặc viết một ý vào sổ) | Người học có bằng chứng tự giải thích được ý chính: một ý viết trong sổ được Snoop xác nhận đúng, hoặc một tin `neu_y_rieng`/`hoi_sau` về bài của ngày N | "Mở app" hay "mở video" chỉ cho thấy app được dùng. Người mở video rồi bỏ đi không mang được gì vào lớp. |
| Xem video | Người học · xem video bài của ngày N · xong khi phần đã phát (đoạn trùng chỉ tính 1 lần) ≥ ngưỡng % độ dài video, ngưỡng chốt ở N3 Chặng 2 | Đã xem đủ phần lớn của tất cả video của ngày N | `video_opened` hay `video_ended` có thể sinh ra khi tua tới cuối, khi để chạy tab nền. Phải dựa vào phần thật sự phát. |
| Trợ giảng AI | Người học · **tự viết** câu hỏi hoặc câu trả lời về bài (bỏ tin do bấm nút, bỏ tin cộc lốc) · xong khi được trả lời và hỏi tiếp hoặc nói lại được ý (một vòng hỏi, đáp, hỏi tiếp) | Một tin `hoi_sau` hoặc `neu_y_rieng` (nhãn A, Chặng 3) | "AI đã trả lời" chỉ là output. Gửi tin cho AI có thể là bấm nút, "hi", hay hỏi đi hỏi lại vì AI trả lời chưa trúng. |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình · xong khi nhờ Snoop nhận xét và có bản viết cuối (tốt nhất là viết lại sau nhận xét, `so_lan_nho_nhan_xet` ≥ 2) | Ý được ghi trong `07` có nhận xét của Snoop, và/hoặc trả lời được câu ôn (`tra_loi_khi_on_tap`) | Mở tab sổ (`so_hieu_bai_opened`) không có nghĩa là đã viết. Viết mà không đọc nhận xét thì chưa đối chiếu được mình hiểu đúng chưa. |

**Khi nào một lượt hỏi đáp với AI "xong việc"?** Khi sau câu trả lời người học làm được điều gì đó *thêm*: hỏi tiếp đúng ý (hoi_sau), nói lại bằng lời mình (neu_y_rieng), hoặc trả lời được câu hỏi sau. Data không có nút "đã hiểu" hay điểm câu hỏi bật lên, nên phải **tự suy** từ tin kế tiếp của cùng người. Đây là chỗ tracking còn thiếu.

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (học trước bài của ngày N) **thường xảy ra theo đợt, dồn vào đúng ngày diễn ra buổi học của nội dung đó, chủ yếu ngày thường và khung giờ 9h, 14h–18h, 21h–23h**, vì người học mở app khi có bài mới theo lịch khoá, không phải vì nhu cầu hằng ngày. Vì vậy **nhịp đo hợp là theo tuần học** (hoặc theo ngày học của khoá: "có học bài N trong khoảng quanh ngày N không"), **không phải DAU**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`:**

1. **Mỗi nội dung có một ngày đỉnh rõ, và ngày đỉnh trôi dần theo lịch.** Ngày đỉnh của từng ngày học (ngày lịch có nhiều lượt mở video nhất, theo `04 video_opened`): ngày học 1 và 2 cùng 09/11, ngày học 4 là 10/11, ngày học 3 là 11/11, ngày học 5 là 12/11, ngày học 6 là 13/11, ngày học 7 là 14/11, ngày học 8 là 16/11 (thứ Hai), ngày học 9 là 17/11, ngày học 10 là 18/11, ngày học 11 là 19/11 … ngày học 15 là 27/11. Mỗi ngày làm việc gần như mở thêm một ngày học mới, nên người học đi theo lịch khoá.
2. **Dồn đợt mạnh.** Ngày học 8 có 54,8% lượt mở rơi vào đúng ngày đỉnh 16/11, ngày học 9 có 43,1%, ngày học 6 có 40,9%. Riêng ngày học 1 thì rải dài (15%, xem từ 02/11 đến 30/11), vì người vào muộn đều bắt đầu từ bài 1.
3. **Người hoạt động theo ngày** (`02`) cao nhất ngày 09/11 (177 người) và 10/11 (181 người), cuối tuần thấp hẳn: thứ Hai 431 người-ngày, thứ Bảy 183, Chủ nhật 190.
4. **Không ai dùng mỗi ngày.** Trong những tuần có hoạt động, 684/1.149 lượt người-tuần (60%) chỉ có **1 ngày** hoạt động, 257 lượt có 2 ngày. Trung vị số ngày hoạt động mỗi người cả kỳ là 2 ngày (611 người có dấu vết ở 02). Đo DAU sẽ kết luận nhầm là app "chết", trong khi người học chỉ vào đúng hôm có bài.
5. **Giờ:** đỉnh lúc 9h (956 dòng), rồi 14h (533), 16h–18h và 22h. Đỉnh 9h sáng ngày thường gợi ý một phần người học mở bài **ngay đầu giờ buổi học**, không hẳn "trước buổi lớp". Cần kiểm thêm ở Chặng 2 (data không có lịch buổi lớp).
6. **Hai đợt người dùng khác nhau:** tháng 10 có một đợt nhỏ (13–15/10, ngày học 26–27, khoảng 50 người); từ 05/11 có đợt lớn, khớp với hơn 1.000 tài khoản được tạo ngày 05/11. Khi tính retention phải tách theo đợt (cohort).

**Nhịp thật có khớp với điều đoán không?** Khớp phần "theo đợt, theo lịch khoá". Điều chưa đoán trước: đỉnh 9h sáng cho thấy nhiều người xem *trong ngày học*, không phải tối hôm trước. "Học trước buổi lớp" có thể chỉ trước vài giờ.

**Quan sát thêm (Chủ, kỳ 17–30/11):** sau khi tạm loại `dev` và `labcoach-k3`, file `02_app_sessions.csv` có 203 người có ít nhất một sự kiện trong tuần 16–22/11 và 247 người trong tuần 23–29/11; **122 người xuất hiện ở cả hai tuần**. Riêng ngày 17/11 có 83 người và ngày 27/11 có 115 người có sự kiện file 02; trong khoảng 17–30/11, khung 09:00–09:59 có 75 người và 17:00–17:59 có 74 người có sự kiện. Số người theo từng giờ có thể trùng nhau, không cộng hai số.

Trong `04_video_events.csv`, các sự kiện `video_opened` của nội dung **ngày học 9** xuất hiện ở cả 14 ngày từ 17–30/11; riêng 17/11 có 201 sự kiện mở, 18/11 có 84 sự kiện. Đây là số lần mở, không phải số người. Quan sát cho thấy hoạt động diễn ra rải rác và có người trở lại qua hai tuần, phù hợp để thử đo theo tuần; **chưa đủ kết luận** tần suất tự nhiên của từng người hay lịch lớp, vì data không chứa lịch lớp và mở video chưa chắc là đã xem. Có thể chạy `python work/khao-sat-nhip.py` để tính lại; xem thêm giới hạn lọc ở `2-metrics-dashboard.md`.
