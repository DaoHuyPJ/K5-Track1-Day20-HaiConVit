# Chặng 1 · Hiểu sản phẩm

> Bản nháp do Codex hỗ trợ từ từ điển dữ liệu và ba ảnh Chủ gửi. Nhóm cần kiểm tra lại các nhận định trước khi nộp.

## Bản đồ dấu vết (Bước 1)

| Bước | File và sự kiện | Cột quan trọng | Dấu vết nói được gì, không nói được gì |
|---|---|---|---|
| Vào Lớp học AI | `02_app_sessions.csv`, `view_opened` | `ma_hv`, `thoi_diem_vn`, `man_hinh=classroom` | Biết màn được mở; không biết người học có học hay hiểu bài. |
| Mở và xem video | `04_video_events.csv`, `video_opened`, `video_segments_flushed` | `video`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`; độ dài ở file 03 | Biết các đoạn trình phát ghi đã phát; không chắc người học chú ý. Đoạn xem lại phải gộp. |
| Tua hay tới cuối video | `04_video_events.csv`, `video_seeked`, `video_ended` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | Tua tới cuối vẫn có thể sinh `video_ended`; sự kiện cuối không chứng minh đã xem toàn bộ. |
| Hỏi Snoop | `05_tutor_chat.csv` | `ma_tin`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` | Có câu hỏi và câu trả lời; không chứng minh câu trả lời đúng hay người học đã hiểu. Cần tách câu tự viết và câu app điền. |
| Bạn học AI lên tiếng và người học trả lời | `06_ai_classmate_messages.csv`; `05_tutor_chat.csv`, `video_discussion_reply` | `loi_ai_ma`, `dang_tra_loi_loi_ai_ma`, `vi_tri_trong_video_giay` | Có thể nối lời AI với câu trả lời khi có mã; việc AI hiện ra không chứng minh người học đã đọc. Cột nối chỉ có từ 23/09. |
| Mở Sổ, viết ý và nhờ nhận xét | `08_notebook_events.csv`, `so_hieu_bai_opened`, `so_hieu_bai_reviewed`; `07_notebook_entries.csv` | `y_chinh`, `che_do`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | Biết có mở sổ, bản viết và nhận xét; nhận xét AI không thay thế bài kiểm tra hiểu độc lập. |
| Trả lời câu hỏi bật lên trong video | Chưa thấy sự kiện trả lời và tính đúng/sai trong tám file | `tua_qua_cau_hoi` chỉ phản ánh tua vượt câu hỏi | Không thể kết luận đã trả lời hay trả lời đúng chỉ từ dấu vết tua. |

### Bằng chứng trải nghiệm Preclass của Vũ Văn Chủ

**Các bước đã thực hiện:** Chủ xác nhận đã xem video ít nhất 3 phút, trả lời câu hỏi bật lên giữa video (nếu có), hỏi và đọc câu trả lời của Snoop, trả lời một bạn học AI, và viết một ý trong Sổ hiểu bài rồi nhờ Snoop nhận xét. Bước bôi đen câu gợi ý để hỏi không áp dụng vì Chủ học bài dạng video, không phải slide.

**Câu hỏi và câu trả lời của Snoop:** Chủ hỏi “instruction là gì”. Snoop giải thích instruction prompt là lời yêu cầu thực hiện một việc cụ thể, đưa ví dụ tóm tắt ba sản phẩm và phân biệt nó với conversation prompt và system prompt. Trong cùng ảnh, Chủ cũng hỏi về prompt hỗn hợp; Snoop cho biết bài giảng không đề cập khái niệm đó và nhắc lại ba loại prompt được học.

![Chủ hỏi Snoop về instruction prompt và nhận câu trả lời](./img/snoop-hoi-dap.png)

**Nhận xét của Chủ:** Câu trả lời giúp tôi hiểu bài và củng cố thêm kiến thức vì Snoop giải thích instruction prompt bằng một ví dụ cụ thể, đồng thời phân biệt nó với conversation prompt và system prompt.

**Trao đổi trước đó:** Chủ trao đổi với Snoop về phân loại prompt; Snoop giải thích bài giảng không nêu khái niệm prompt hỗn hợp và phân biệt các loại prompt.

![Chủ trao đổi với Snoop về các loại prompt](./img/snoop-trao-doi.png)

**Sổ hiểu bài:** Chủ viết một ý và được Snoop đánh giá **“Cần củng cố”**. Snoop gợi ý nêu thông tin cụ thể hơn và giải thích vì sao prompt quá dài có thể gây hại. Ảnh hiển thị 1/4, chưa chứng minh hoàn thành cả bốn ý.

![Chủ nhận phản hồi trong Sổ hiểu bài](./img/so-hieu-bai.png)

Bạn cùng nhóm cũng tự dùng thử theo hướng dẫn; các bước chưa thấy bằng chứng thì không coi là đã hoàn thành.

## Core Action Card (Bước 2)

**Core job của người học:** chuẩn bị và hiểu những ý chính trước buổi học để có thể tham gia và áp dụng kiến thức.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học học nội dung trước lớp và tự giải thích hoặc áp dụng được một ý chính. | Người học tự giải thích/áp dụng đúng sau học; cần đo độc lập, chưa có sự kiện đáng tin tương ứng. | Mở app không đảm bảo hiểu. |
| Xem video | Người học xem video bài giảng và tự giải thích được ít nhất một ý chính của video. | Người học trả lời đúng một câu kiểm tra độc lập về ý đã xem; log đoạn phát chỉ là dấu hiệu thay thế. | Phát hết không đảm bảo có chú ý hoặc hiểu. |
| Trợ giảng AI | Người học hỏi Snoop điều chưa hiểu, đối chiếu câu trả lời và tự giải thích hoặc làm tiếp được điều vừa hỏi. | Người học giải thích hoặc làm đúng sau trao đổi; log chat hiện chưa trực tiếp xác nhận. | AI trả lời hay có nhiều tin nhắn không chứng minh giải quyết được vấn đề. |
| Sổ hiểu bài | Người học viết lại một ý chính bằng lời mình, đọc phản hồi và tự diễn đạt lại ý đó cho đúng, sửa nếu cần. | Người học diễn đạt đúng sau phản hồi qua kiểm tra độc lập; bản viết và nhận xét AI chỉ là tín hiệu gần đúng. | Mở tab hoặc nhờ AI nhận xét chưa chứng minh hiểu bài. |

## Kết luận nhịp (Bước 3)

Với người học Preclass, việc chuẩn bị bài có thể diễn ra theo từng đợt và cũng có người quay lại trong các tuần liên tiếp. Tạm chọn nhịp **tuần** để theo dõi quay lại thay vì mặc định yêu cầu học mỗi ngày; đây là lựa chọn thực dụng, chưa chứng minh một tuần là nhịp tự nhiên tối ưu. Khi có lịch buổi lớp, nên kiểm tiếp nhịp theo buổi học.

**Quan sát trong dữ liệu:** sau khi tạm loại `dev` và `labcoach-k3`, file `02_app_sessions.csv` có 203 người có ít nhất một sự kiện trong tuần 16–22/11 và 247 người trong tuần 23–29/11; **122 người xuất hiện ở cả hai tuần**. Riêng ngày 17/11 có 83 người và ngày 27/11 có 115 người có sự kiện file 02; trong khoảng 17–30/11, khung 09:00–09:59 có 75 người và 17:00–17:59 có 74 người có sự kiện. Số người theo từng giờ có thể trùng nhau, không cộng hai số.

Trong `04_video_events.csv`, các sự kiện `video_opened` của nội dung **ngày học 9** xuất hiện ở cả 14 ngày từ 17–30/11; riêng 17/11 có 201 sự kiện mở, 18/11 có 84 sự kiện. Đây là số lần mở, không phải số người. Quan sát cho thấy hoạt động diễn ra rải rác và có người trở lại qua hai tuần, phù hợp để thử đo theo tuần; **chưa đủ kết luận** tần suất tự nhiên của từng người hay lịch lớp, vì data không chứa lịch lớp và mở video chưa chắc là đã xem. Có thể chạy `python work/khao-sat-nhip.py` để tính lại; xem thêm giới hạn lọc ở `2-metrics-dashboard.md`.
