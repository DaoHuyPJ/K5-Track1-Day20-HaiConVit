# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> **Bản nháp thăm dò:** phân nhóm theo số ngày và dấu vết chat/Sổ, chưa xác định pro user, chưa kiểm UAT và chưa đọc log định tính. Kỳ 17–30/11, người hoạt động và luật lọc theo `2-metrics-dashboard.md`; tính lại bằng `python work/phan-tich-chang2.py`. Chat dưới đây bao gồm cả câu do nút tự điền, nên không được gọi là chủ động hay học sâu. Sổ chỉ tính bản ở chế độ `viet`.

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé một ngày | Có dấu vết đúng 1 ngày trong kỳ | 121 | 38,2% |
| Nhiều ngày, không chat hay viết Sổ | ≥2 ngày; không có tin chat và không có ý Sổ mới trong kỳ | 118 | 37,2% |
| Nhiều ngày, có chat hoặc viết Sổ | ≥2 ngày; có ít nhất một tin chat hoặc ý Sổ mới trong kỳ | 78 | 24,6% |

**Kiểm pro user:** chưa chọn pro user và chưa xác minh đầy đủ test, UAT, nội bộ. Cần kiểm trước khi đọc sâu.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài |
|---|---|---|---|
| Ghé một ngày | 13/121 người có ≥1 video đạt ≥90% | 29/121 có tin chat, kể cả tin tự điền | 7/121 có ý mới không rỗng |
| Nhiều ngày, không chat hay viết Sổ | 32/118 người có ≥1 video đạt ≥90% | 0/118 | 0/118 |
| Nhiều ngày, có chat hoặc viết Sổ | 55/78 người có ≥1 video đạt ≥90% | 73/78 có tin chat, kể cả tin tự điền | 18/78 có ý mới không rỗng |

Số chat và Sổ là một phần định nghĩa nhóm, không dùng để kết luận nhóm khác nhau. Tỷ lệ video chỉ là liên hệ mô tả, có thể chịu ảnh hưởng của số ngày quan sát và không chứng minh nguyên nhân.

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## So với số đông

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1.
2.

**Đề xuất cho sản phẩm:**

**Sự kiện còn thiếu:**

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận sơ bộ:** Chưa đủ chứng cứ để khẳng định người học hiểu bài hoặc AI tạo ra cải thiện; có tín hiệu sử dụng để tiếp tục kiểm chứng đầu tư bằng thử nghiệm.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| 100/317 (31,5%) | Người có ít nhất một video đạt 90% đoạn phát duy nhất | 317 người hoạt động trong kỳ |
| 102/317 (32,2%) | Người có ít nhất một tin chat, gồm cả câu tự điền | 317 người hoạt động trong kỳ |
| 25/317 (7,9%) | Người có ít nhất một ý Sổ không rỗng tạo trong kỳ ở chế độ `viet` | 317 người hoạt động trong kỳ |

**Một đề xuất cho đội sản phẩm:** thử một bước yêu cầu người học tự giải thích lại sau khi hỏi AI, rồi so với nhóm không dùng bước đó bằng bài kiểm tra độc lập; kiểm tra tác động và mức bỏ cuộc.

**Một điều tracking còn thiếu:** kết quả đánh giá độc lập trước và sau khi học/hỏi AI, liên kết với nội dung và thời điểm, để đo thay đổi mức hiểu thay vì chỉ đo tương tác.
