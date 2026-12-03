# Chặng 2 · Đo và dựng dashboard

> **Bản chuẩn bị để nhóm kiểm tra, chưa tự nhận đã qua Gate 2.** Đã tính các chỉ số, so sánh năm ngã rẽ, tạo dashboard, kiểm tay 10 cặp và đối chiếu lại bằng Codex đọc CSV. Vũ Văn Chủ cho biết nhóm đã đồng ý các luật đo và cách lọc, đồng thời cài đặt không dùng dữ liệu để huấn luyện đã tắt từ trước lượt đối chiếu. Thẻ outcome là proxy cần được đánh giá theo yêu cầu của coach. Không suy từ hành vi rằng người học đã hiểu bài.

**Nguồn và cách kiểm:** số liệu lấy từ các file gốc trong `data/`, theo các định nghĩa, kỳ đo và luật lọc bên dưới. Chạy `python work/phan-tich-chang2.py` để tính lại, rồi `python work/dashboard/tao-dashboard.py` và `powershell -NoProfile -ExecutionPolicy Bypass -File work/dashboard/tao-anh.ps1` để tạo lại dashboard. File nguồn dashboard và ảnh chỉ chứa số tổng hợp; không sửa `data/`. Mã giữ nguyên phiếu 10 cặp nếu file đã tồn tại.

## 1. Bộ metric và giả thuyết

Quy ước: với báo cáo 17–30/11/2026, một người hoạt động có ≥1 dấu vết trong các file 02, 04, 05, 06 hoặc 08 sau lọc. Thời gian đã là giờ Việt Nam. Các cohort dưới đây có kỳ và mẫu số riêng.

| # | Metric | Định nghĩa, nguồn và kết quả | Loại | Vì sao chọn / giới hạn |
|---|---|---|---|---|
| 1 | Activation theo proxy | 4/20 = **20,0%** người có mốc đầu tiên quan sát được 17–23/11 đạt độ phủ ≥90% của một video trong 7 × 24 giờ; 02/04/05/06/08 `ma_hv`, `thoi_diem_vn`, 04 `cac_doan_da_xem`, 03 `do_dai_giay` | Hành vi, proxy | Sự kiện khởi đầu là dấu vết sớm nhất quan sát được; file ghi từ các ngày khác nhau, nên không chắc đây là lần dùng thật đầu tiên. Phát ≥90% không chứng minh hiểu. |
| 2 | Retention tuần 1 | **12/25 = 48,0%** người có hoạt động đầu tiên được ghi trong tuần 16–22/11 có ≥1 dấu vết trong tuần 23–29/11; file 02/04/05/06/08 `ma_hv`, `thoi_diem_vn` | Hành vi | Tính quay lại sau tuần đầu; cohort nhỏ và có thể bị ảnh hưởng bởi thời điểm bắt đầu ghi. |
| 3 | Độ phủ video | **816/1.967 = 41,5%** cặp người × video biết độ dài có tổng độ dài hợp các đoạn phát ≥90%; 04 `video`, `cac_doan_da_xem`, 03 `do_dai_giay` | Output, proxy | Đo mức bao phủ video, không đo sự chú ý hay hiểu. |
| 4 | Dùng chat | **102/317 = 32,2%** người hoạt động có ≥1 tin trong 05; `ma_hv`, `thoi_diem_vn`, `agent_tra_loi` | Output | Có cả tin bấm nút và tin trả lời bạn học AI; không khẳng định tất cả là câu hỏi tự viết cho Snoop. Trong kỳ này, cả 102 người cũng có ít nhất một tin được Snoop trả lời, không có nghĩa rằng mọi tin đều là tin Snoop. |
| 5 | Viết Sổ | **25/317 = 7,9%** người hoạt động có ≥1 bản viết không rỗng, `che_do=viet`, tạo trong kỳ; 07 `ma_hv`, `tao_luc_vn`, `che_do`, `hoc_vien_viet` | **Outcome hành vi gần đúng (đề xuất)** | Có sản phẩm viết của người học, gần với việc diễn đạt lại hơn thao tác mở Sổ. Chưa xác nhận nội dung đúng, tự viết hay hiểu bài; dữ liệu chỉ lưu bản cuối. Cần coach xét có đủ là outcome cho gate. |
| 6 | Nhờ nhận xét lần 2 sau lần 1 | **31/94 = 33,0%** ý được nhận xét lần 1 có lần 2 sau đó trong cùng kỳ; 08 `ma_hv`, `ngay_hoc`, `module`, `y_chinh`, `che_do=viet`, `lan_nho_nhan_xet`, `thoi_diem_vn` | Hành vi tương tác | Người học quay lại yêu cầu nhận xét cùng ý; không chứng minh đã sửa chữ, hiểu đúng hay tiến bộ. |
| 7 | Độ trễ Snoop >5 giây | **61/567 = 10,8%** tin Snoop có `do_tre_ms` ghi nhận lớn hơn 5.000 ms trong kỳ; 05 `agent_tra_loi`, `do_tre_ms` | Output · chỉ số canh chừng | Chậm có thể làm việc học gián đoạn; ngưỡng 5 giây là lựa chọn đo của nhóm, không phải SLA có sẵn. |
| 8 | Người hoạt động | **317** người sau lọc, có ít nhất một dấu vết trong 02/04/05/06/08 trong kỳ | Output | Là mẫu số các thẻ cùng kỳ; không bao gồm ý Sổ trong 07 riêng lẻ nếu không có dấu vết trong các file trên. |

**Activation:** mốc bắt đầu là hoạt động đầu tiên quan sát được, activation proxy là lần đầu đạt ≥90% đoạn phát duy nhất của một video, trong 7 × 24 giờ từ mốc đó. Số 4/20 là kết quả tính theo cửa sổ này, không phải số người đã chứng minh hiểu.

**Retention đủ 6 thành phần:** (1) người sau lọc `dev`, `labcoach-k3`; (2) mốc là hoạt động đầu tiên quan sát được trong tuần 16–22/11; (3) quay lại là ≥1 dấu vết file 02/04/05/06/08; (4) nhịp tuần theo lịch; (5) kỳ 1 là 23–29/11; (6) mẫu số là 25 người trong cohort 16–22/11 có đủ tuần tiếp theo trong dữ liệu; tử số là 12 người quay lại. File 08 chỉ bắt đầu 17/11, nên không thể khẳng định lần đầu quan sát là lần đầu thật.

**North Star mong muốn:** số người tự giải thích hoặc vận dụng đúng sau khi học qua kiểm tra độc lập. Data hiện không có đánh giá độc lập, nên không tính được North Star đó. **Chỉ báo sớm / outcome hành vi gần đúng:** người có bản viết Sổ không rỗng (25/317); **canh chừng:** tỷ lệ phản hồi Snoop quá 5 giây (61/567). Bản viết có thể sai hoặc được sao chép, nên proxy không thay thế North Star về hiểu bài. Một cách đo tốt hơn là chấm độc lập khả năng tự giải thích đúng bằng tiêu chí thống nhất; hiện chưa có số này.

**Ba giả thuyết:** (H1) người viết Sổ có tỷ lệ đạt ≥90% một video cao hơn người chưa viết; (H2) người có tin chat có tỷ lệ hoạt động ≥2 ngày cao hơn người không có tin chat; (H3) số người mở Sổ lớn hơn số người tạo ý viết vì viết có thể đòi hỏi nhiều nỗ lực hơn. Đây là liên hệ mô tả, không chứng minh nguyên nhân.

## 2. Lọc tài khoản và thời gian

- **Quy tắc nhóm đồng ý cho kết quả chính:** loại hai nhóm có tên gợi ý phát triển/hỗ trợ `dev`, `labcoach-k3`; giữ tài khoản không ghi nhóm và hai mã nghi vấn dưới đây khi chưa đủ bằng chứng để loại. Vũ Văn Chủ thông báo nhóm đồng ý các luật đo và cách lọc. Nếu sau này xác minh được UAT khác, cập nhật danh sách và tính lại. Lựa chọn này không phải xác nhận đã lọc sạch UAT.
- `01_learners.csv`: loại nhóm `dev` **5 tài khoản** và `labcoach-k3` **21 tài khoản** theo tên nhóm; còn **2.089/2.115**. Giữ 53 tài khoản `(không ghi)` vì thiếu thông tin không chứng minh đó là test.
- Đã rà thêm hành vi bất thường, không chỉ tên nhóm: tài khoản mã giả `HVEDABCD` thuộc `3B` có 15 tin từ 05, trong đó các mã `T00026`–`T00032` có chuỗi thử vai trò/hướng dẫn; không có dấu vết trong kỳ 17–30/11. Đây là **dấu hiệu cần xác minh**, không chứng minh người đó thuộc đội UAT: thử prompt cũng có thể là bài học. Nếu tạm loại thêm mã này thì số tài khoản được giữ giảm **2.089 → 2.088**, còn số người hoạt động trong kỳ vẫn **317 → 317**.
- Một trường hợp khác, `HVB44ADA` thuộc `AI20K Level 3-4`, có 20 sự kiện nhận xét Sổ và 17 lượt mở Sổ trong kỳ. Đây chỉ là dấu hiệu sử dụng bất thường, chưa đủ kết luận là test. Giữ trong kết quả chính; nếu loại để thử độ nhạy, số người hoạt động **317 → 316**, số người viết Sổ **25 → 24**, số ý nhận xét lần 2/lần 1 **31/94 → 30/93**. Không suy đoán danh tính thật của các mã.
- Cùng kỳ 17–30/11, trước/sau lọc: người hoạt động **318 → 317**; người có sự kiện `video_ended` **105 → 104**; người có tin chat **103 → 102**; người mở Sổ **116 → 115**. N1 còn phải kiểm tra UAT/nội bộ bị đặt tên giống lớp học; không thể kết luận đã lọc sạch chỉ dựa vào tên nhóm.
- Trên toàn bộ thời gian được ghi ở 02/04/05/06/07/08, **1.429/2.115** tài khoản không có dấu vết quan sát được; không đồng nghĩa chắc chắn chưa từng dùng. Ví dụ nhóm `2A`: 0/148; `2B`: 1/148 có dấu vết. Các nguồn có thời điểm bắt đầu ghi khác nhau.
- Các chỉ số so sánh trên dùng cùng kỳ và tập người; cohort activation, retention và số liệu toàn bộ lịch sử có mốc riêng như đã nêu. File 07 dùng `tao_luc_vn` và `che_do=viet`: ý tạo trước kỳ nhưng cập nhật trong kỳ không tính là ý tạo mới; bản ôn tập hoặc thiếu chế độ không tính là viết.

## 3. Năm ngã rẽ

| # | Câu hỏi | Phương án chọn | Số | Phương án so sánh | Số | Lý do / giới hạn |
|---|---|---|---:|---|---:|---|
| N1 | Lọc ai? | Loại `dev`, `labcoach-k3` | 317 người hoạt động / 2.089 tài khoản | Giữ tất cả | 318 / 2.115 | Tên nhóm cho thấy khả năng test/hỗ trợ; cần rà thêm UAT ẩn và không loại chỉ vì sử dụng nhiều. |
| N2 | Ai hoạt động? | Có dấu vết 02, 04, 05, 06 **hoặc** 08 trong kỳ | 317 | Chỉ có dấu vết 02 cùng kỳ | 316 | Hợp nhiều nguồn giữ người có log khác nhưng thiếu phiên. `06` chỉ là lời AI hiện ra, không chứng minh đã học. |
| N3 | Xem hết? | Một cặp người × video có hợp đoạn phát ≥90% | 816/1.967 = 41,5% | Một cặp có `video_ended` | 788/1.967 = 40,1% | Cùng kỳ, cùng mẫu cặp có độ dài; 22 cặp tới cuối nhưng chưa đạt 90%. Tua, xem lại và thiếu đoạn phát làm hai tập khác nhau. |
| N4 | Dùng Sổ? | Có bản viết `che_do=viet` không rỗng tạo trong kỳ | 25/317 = 7,9% | Mở tab Sổ | 115/317 = 36,3% | Bản viết gần tự diễn đạt hơn mở tab; hai tập nguồn khác nhau nên không gọi 25/115 là chuyển đổi. |
| N5 | Quay lại? | Hoạt động ≥2 ngày trong kỳ | 196/317 = 61,8% | Có ≥2 sự kiện `session_started` | 128/317 = 40,4% | Hai phiên có thể ở cùng ngày; so sánh này khác retention cohort theo tuần. |

N3 gộp các khoảng phát chồng nhau, giới hạn trong [0, độ dài], rồi chia cho độ dài. Một cặp là một người × video trong cả kỳ; 0 cặp có dấu vết kỳ này thiếu độ dài. Trong 1.967 cặp có **821 cặp không ghi đoạn phát**: phép tính chọn coi độ phủ quan sát được là 0, không khẳng định thực tế họ không xem. Nếu chỉ giữ **1.146 cặp có ít nhất một đoạn**, số đạt ≥90% vẫn là 816, tức **71,2%**; đây là phân tích độ nhạy và có thể thiên lệch vì các cặp thiếu đoạn không ngẫu nhiên. Đoạn phát trước kỳ không được tính, nên một người xem dở trước 17/11 có thể bị đánh giá thấp trong kỳ.

## 4. Kiểm tay 10 cặp và đối chiếu AI

### Phiếu kiểm tay

Đã chọn ngẫu nhiên 10 cặp từ 1.967 cặp biết độ dài bằng hạt giống `20261203`. Phép kiểm **tự động** bằng cách quét điểm đầu/cuối khoảng, độc lập với cách gộp khoảng ban đầu, khớp **10/10** giá trị làm tròn; có thể chạy `python work/doi-chieu-10-cap.py` để kiểm tra lại. Đây không phải kiểm tay của hai thành viên. Có thể dùng thêm [phiếu CSV](./kiem-tay-10-cap.csv) và [bảng dấu vết](./kiem-tay-dau-vet.csv) để thuận tiện khi lọc.

| # | Mã giả người học | Video | Độ dài (giây) | Số sự kiện 04 trong kỳ | Độ phủ chương trình | Đạt ≥90% | Phép tính được Chủ kiểm lại |
|---|---|---|---:|---:|---:|---|---|
| 1 | HVEA447C | d01-r1-v03 | 195,1 | 3 | 95,59% | Có | Hợp đoạn 0–186,5 = 186,5 giây; 186,5/195,1 = 95,59%. |
| 2 | HV1A6F32 | d15-r1-v01 | 189,6 | 7 | 0% | Không | Không có đoạn phát được ghi; 0% là độ phủ quan sát, chưa kết luận thực tế không xem. |
| 3 | HV0B88BC | d01-r1-v01 | 343,8 | 1 | 0% | Không | Không có đoạn phát được ghi; 0% là độ phủ quan sát, chưa kết luận thực tế không xem. |
| 4 | HVF4A4C6 | d14-r1-v01 | 268,1 | 9 | 11,00% | Không | Hợp đoạn 0–29,5 = 29,5 giây; 29,5/268,1 = 11,00%. |
| 5 | HV292CB1 | d01-r1-v02 | 369,8 | 73 | 11,09% | Không | 0–34 và 34–41 gộp thành 0–41 = 41 giây; 41/369,8 = 11,09%. |
| 6 | HV3D0A00 | d01-r1-v01 | 343,8 | 1 | 0% | Không | Không có đoạn phát được ghi; 0% là độ phủ quan sát, chưa kết luận thực tế không xem. |
| 7 | HV344230 | d09-r2-v04 | 230,7 | 25 | 54,01% | Không | Năm đoạn chồng/lặp gộp thành 0–124,6 = 124,6 giây; 124,6/230,7 = 54,01%. |
| 8 | HV372AC3 | d13-r1-v01 | 292,0 | 8 | 0% | Không | Không có đoạn phát được ghi; 0% là độ phủ quan sát, chưa kết luận thực tế không xem. |
| 9 | HV12BE81 | d08-r1-v01 | 279,9 | 1 | 0% | Không | Không có đoạn phát được ghi; 0% là độ phủ quan sát, chưa kết luận thực tế không xem. |
| 10 | HV702F6E | d13-r1-v06 | 206,3 | 3 | 100,00% | Có | Hợp đoạn 0–206,3 = 206,3 giây; 206,3/206,3 = 100%. |

**Cách kiểm:** đối chiếu các kết quả với [bảng dấu vết](./kiem-tay-dau-vet.csv), hoặc lọc `data/04_video_events.csv` theo `ma_hv`, `video`, ngày 17–30/11 và sự kiện `video_segments_flushed`. Kiểm các đoạn trong `cac_doan_da_xem`, đối chiếu độ dài với `data/03_videos.csv`, gộp phần chồng nhau rồi so tỷ lệ. Với cặp không có đoạn phát, ghi **không có đoạn quan sát được**, không kết luận chắc chắn người học không xem. Giữ dữ liệu gốc không sửa.

**Kết quả kiểm tay:** Vũ Văn Chủ xác nhận đã tự tính lại cả 10 cặp và kết quả **khớp 10/10** với chương trình; không có trường hợp lệch được báo. Có 5 cặp không có đoạn phát quan sát được, nên 0% là độ phủ trong log chứ không khẳng định người học thực tế không xem. Codex chuẩn bị phép tính và bảng đối chiếu; việc kiểm tay do Chủ xác nhận.

### Đối chiếu AI

**Chạy lại theo yêu cầu của Chủ:** Codex đọc lại trực tiếp các CSV cho cùng kỳ và luật lọc, dùng phép quét đầu/cuối đoạn; không lấy kết quả từ bảng tổng hợp hay chạy chương trình tính chính. Chỉ số tổng hợp được đưa ra hội thoại. Câu trả lời nguyên văn của Codex:

> Kết quả chạy lại: trong kỳ 17–30/11, **100/317 người hoạt động (31,5%)** có ít nhất một video đạt độ phủ từ 90%; **102/317 người (32,2%)** có ít nhất một lượt được Snoop trả lời. Hai kết quả khớp với bài hiện tại; độ phủ video chưa chứng minh đã hiểu, và lượt Snoop có thể gồm tin tự điền.

Lượt chạy lại cũng cho **816/1.967 cặp** có độ phủ ≥90% và **104/317 người** có `video_ended`; so sánh hai định nghĩa xem video và các mẫu số được giải thích bên dưới. Phép kiểm do cùng Codex thực hiện, không phải kết luận của một model hay người khác.

**Lượt kiểm trực tiếp CSV ngày 03/12/2026:** Codex trong phiên này viết và chạy một phép tính riêng trên các file 01–06 và 08, không dùng bảng tổng hợp hay import chương trình tính chính. Phép kiểm lấy hợp đoạn bằng cách quét đầu/cuối khoảng; chỉ đưa số tổng hợp ra kết quả. Câu trả lời nguyên văn của Codex:

> Đối chiếu trực tiếp từ các CSV cho kỳ 17–30/11: trong 317 người hoạt động sau lọc, **100 người (31,5%)** có ít nhất một video đạt độ phủ đoạn phát từ 90% trở lên; **102 người (32,2%)** có ít nhất một lượt được Snoop trả lời. Chỉ số video chưa chứng minh người học hiểu bài; số dùng Snoop có thể bao gồm tin do nút tự điền. Mình đang đưa kết quả và giới hạn này vào bài.

**So sánh:** phép kiểm cho 816/1.967 cặp người × video đạt 90%, khớp phép tính chính; nếu dùng `video_ended` có 104/317 người, khác 100/317 do tới cuối không đồng nghĩa phủ 90% nội dung. Với chat, số người có tin bất kỳ và số được Snoop trả lời cùng là 102/317 trong kỳ, nhưng hai định nghĩa khác nhau. Cách phủ đoạn phù hợp hơn với câu hỏi xem phần lớn nội dung; cả hai đều không xác minh việc hiểu. Cùng một Codex thực hiện phép tính chính và phép kiểm, nên không xem đây là kiểm độc lập bởi người/model khác.

**Điều kiện dữ liệu:** Vũ Văn Chủ xác nhận cài đặt `Improve the model for everyone` đã tắt từ lâu, trước các lượt đối chiếu. Đây là xác nhận của người dùng; Codex không trực tiếp kiểm tra được cài đặt tài khoản. Với tài khoản cá nhân, cài đặt nằm ở `Settings → Data controls` theo [hướng dẫn OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt). Không đưa dữ liệu học viên sang công cụ khác trước khi kiểm chế độ tương ứng.

**Lượt trước, chỉ dùng bảng tổng hợp:**

Đã đặt hai câu hỏi dưới đây cho một lượt Codex riêng (GPT-6), cung cấp **bảng tổng hợp** tính từ cùng CSV cho kỳ 17–30/11: tổng 2.115 tài khoản, 105 tài khoản có `video_ended`, 103 tài khoản có tin chat; số chưa lọc test. Câu trả lời nguyên văn ở dưới. Lượt AI này **không trực tiếp đọc toàn bộ CSV**, nên đây là đối chiếu từ số tổng hợp chứ chưa phải phép kiểm trực tiếp với cùng data như đề mong muốn.

**Câu 1:** “Bao nhiêu % người học xem hết video?”

> Dựa trên bảng tổng hợp được cung cấp cho kỳ **17–30/11/2026**:
>
> 1. **Bao nhiêu % người học xem hết video?** Nếu định nghĩa là tài khoản có ít nhất một sự kiện `video_ended`, tỷ lệ là **105/2.115 = 4,96%**. Đây là tỷ lệ tài khoản có sự kiện kết thúc video; sự kiện này chưa tự chứng minh người đó đã xem toàn bộ nội dung.
>
> 2. **Bao nhiêu % người học dùng trợ giảng AI?** Nếu tạm định nghĩa là tài khoản gửi ít nhất một tin chat, tỷ lệ là **103/2.115 = 4,87%**. Cách tính này có thể đếm cả tin nhắn bằng nút và chưa xác nhận mọi tin đều gửi cho trợ giảng AI.
>
> Cả hai tỷ lệ dùng **toàn bộ 2.115 tài khoản**, bao gồm tài khoản test, làm mẫu số. Vì vậy không nên coi đây là tỷ lệ chính xác của người học thực tế. Tôi chỉ dùng số tổng hợp được cung cấp, **chưa trực tiếp đọc CSV gốc**.

**Đối chiếu:** theo luật nhóm, **100/317 = 31,5% người hoạt động** có ít nhất một video đạt ≥90% các đoạn phát. Đơn vị đều là người, nhưng nhóm lọc và mẫu số khác, đồng thời `video_ended` khác độ phủ ≥90%. Số 816/1.967 là **cặp người × video**, không được trình bày như tỷ lệ người.

**Câu 2:** “Bao nhiêu % người học dùng trợ giảng AI?” Câu trả lời nguyên văn nằm ở mục 2 trong khối trích dẫn trên.

**Đối chiếu:** nhóm tính **102/317 = 32,2% người hoạt động** sau lọc có ít nhất một tin chat, gồm cả tin bấm nút và tin với bạn học AI. Kiểm theo `agent_tra_loi=Trợ giảng Snoop`, cũng có **102/317** người được Snoop trả lời ít nhất một lần trong kỳ; hai số bằng nhau trong kỳ này nhưng định nghĩa không giống nhau. Nếu chỉ tính câu tự viết thì cần phân loại tin. Chia cho người hoạt động cùng kỳ phù hợp hơn khi hỏi tỷ lệ sử dụng trong nhóm có hoạt động; chia cho toàn bộ tài khoản phù hợp câu hỏi khác về mức tiếp cận toàn danh sách. Hai số không mâu thuẫn.

## 5. Dashboard và ba insight

**Ảnh toàn bộ dashboard:** [dashboard/dashboard.png](./dashboard/dashboard.png) · **Nguồn HTML độc lập:** [dashboard/dashboard.html](./dashboard/dashboard.html) · **Số tổng hợp:** [dashboard/tong-hop.json](./dashboard/tong-hop.json). Ảnh có phần A (6 thẻ), B (3 tính năng), C (nhóm thăm dò). Phần C chưa hoàn tất yêu cầu phân nhóm pro user của Chặng 4.

| Thẻ | Số | Định nghĩa | Mẫu số | Loại |
|---|---:|---|---:|---|
| ≥1 video đạt ≥90% | 100, 31,5% | Người có ít nhất một cặp đạt ngưỡng độ phủ | 317 người hoạt động | Hành vi / proxy |
| Có tin chat | 102, 32,2% | Người có ≥1 tin, tính cả tin bấm nút | 317 người hoạt động | Output |
| Viết Sổ | 25, 7,9% | Người có ≥1 ý không rỗng tạo trong kỳ ở chế độ `viet` | 317 người hoạt động | Outcome hành vi gần đúng đề xuất; chưa chứng minh hiểu |
| Nhận xét lần 2 | 31, 33,0% | Ý có lần 2 sau lần 1 trong kỳ | 94 ý có lần 1 | Hành vi tương tác |
| Retention tuần 1 | 12, 48,0% | Cohort hoạt động đầu tiên tuần 16–22/11 quay lại tuần 23–29 | 25 người cohort | Hành vi |
| Snoop >5 giây | 61, 10,8% | Tin Snoop có `do_tre_ms` >5.000 | 567 tin Snoop có ghi độ trễ | Output / canh chừng |

**Phần B:** video biểu thị điểm cuối của đoạn phát cuối cùng được ghi trong kỳ, chia nhóm theo % độ dài; đây là tín hiệu về nơi có thể bỏ dở, không chứng minh người học dừng vĩnh viễn vì có thể tiếp tục ngoài kỳ. Có **821/1.967 cặp không có đoạn phát**, nên không biết điểm cuối. Chat biểu thị số tin theo khoảng giây video và 98/582 tin thiếu vị trí; Sổ biểu thị số người mở, tạo ý, nhận xét lại theo từng ngày. Vị trí chat là số giây có thể là thập phân; mã bản lời giảng trong 05 không nối trực tiếp với mã video trong 03/04.

| # | Điều thấy và kiểm giả thuyết | Giải thích có thể có | Cần làm / kiểm tiếp |
|---|---|---|---|
| 1 | H1: **13/25 = 52,0%** người viết Sổ có ≥1 video ≥90%, so với **87/292 = 29,8%** người còn lại. Có liên hệ cùng chiều trong kỳ. | Người quan tâm học có thể vừa xem vừa viết; độ dài thời gian tham gia cũng có thể khác. | Kiểm theo thời điểm, số ngày và loại nội dung; không suy rằng viết Sổ gây ra xem hết. |
| 2 | H2: **73/102 = 71,6%** người có tin chat hoạt động ≥2 ngày, so với **123/215 = 57,2%** người không có tin. | Người dùng nhiều ngày có nhiều cơ hội nhắn hơn; một số tin là do nút sinh. | Phân loại tin ở Chặng 3 và kiểm thứ tự thời gian; chưa kết luận chat gây quay lại. |
| 3 | H3: **115/317** người mở Sổ so với **25/317** người tạo ý mới không rỗng ở chế độ `viet`. Tổng mở lớn hơn tổng viết, nhưng chưa đo được nguyên nhân. | Việc viết có thể tốn công hoặc người dùng đang xem lại ý cũ. | Ghép cùng người và lần mở trước khi tính chuyển đổi; phỏng vấn hoặc quan sát rào cản viết. |

**Trạng thái Gate 2:** Chủ đã xác nhận kiểm tay 10/10, nhóm đồng ý các luật đo và cách lọc, và cài đặt không dùng dữ liệu huấn luyện đã tắt trước lượt đối chiếu. Đã chạy lại đối chiếu AI trực tiếp trên CSV. Còn điểm cần làm rõ với coach là liệu thẻ viết Sổ có được chấp nhận là outcome proxy; chưa có bằng chứng kết luận đã qua Gate 2.
