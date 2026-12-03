# Phiếu kiểm tay · 10 cặp người × video

Lấy mẫu: `video_pairs(...).sample(10, random_state=20)` trên các cặp đã lọc tài khoản, video có độ dài.

**Cách làm:** đọc từng dòng dấu vết, tự cộng các đoạn đã phát (đoạn trùng chỉ tính 1 lần), so với độ dài video, rồi điền cột *Kết luận tay* (Xem hết / Không) và *Lý do*. **Chỉ mở `ket_qua_luat.csv` sau khi đã điền xong cả 10.**

## Cặp 1 · `HVCB560E` × `d02-r2-v04` · độ dài 185.5 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 27/11 12:42:08 | video_opened | 0 |  |  |  |  |

**Kết luận tay (Huy):** Không · **Lý do:** mở nhưng không phát

## Cặp 2 · `HV539DFD` × `d09-r2-v01` · độ dài 262.2 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 17/11 08:45:15 | video_opened | 0 |  |  |  |  |
| 17/11 08:46:38 | video_segments_flushed |  | 0-77.2 | hidden |  |  |
| 17/11 08:46:38 | video_segments_flushed |  |  | hidden |  |  |
| 17/11 08:46:39 | video_opened | 0 |  |  |  |  |
| 17/11 08:46:42 | video_segments_flushed |  |  | hidden |  |  |
| 17/11 08:49:51 | video_segments_flushed |  | 0-113 | pause |  |  |
| 17/11 08:51:08 | video_segments_flushed |  | 113-185.6 | pause |  |  |
| 17/11 08:52:54 | video_segments_flushed |  | 185.6-211.8 | pause |  |  |
| 17/11 08:54:40 | video_segments_flushed |  | 211.8-262.2 | ended |  |  |
| 17/11 08:54:40 | video_ended |  |  |  |  |  |

**Kết luận tay (Huy):** Xem hết · **Lý do:** xem 2 lần, đoạn 0–77,2 trùng nên tính 1 lần, nối liền 0→262,2

## Cặp 3 · `HVFA75C6` × `d05-r2-v02` · độ dài 219.8 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 16/11 19:52:26 | video_opened | 0 |  |  |  |  |
| 16/11 19:55:33 | video_segments_flushed |  | 0-174 | pause |  |  |
| 16/11 19:56:10 | video_segments_flushed |  | 174-219.8 | ended |  |  |
| 16/11 19:56:10 | video_ended |  |  |  |  |  |

**Kết luận tay (Huy):** Xem hết · **Lý do:** 0–174 nối 174–219,8, liền tới cuối

## Cặp 4 · `HVFAD227` × `d03-r2-v06` · độ dài 190.9 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 10/11 17:32:46 | video_opened | 0 |  |  |  |  |
| 10/11 17:33:11 | video_seeked |  |  |  | 34.6 → 47.4 | 0 |
| 10/11 17:33:17 | video_seeked |  |  |  | 102.8 → 116.2 | 0 |
| 10/11 17:33:19 | video_segments_flushed |  | 0-34.6;47.4-102.8;116.2-190.9 | ended |  |  |
| 10/11 17:33:19 | video_ended |  |  |  |  |  |
| 12/11 08:51:31 | video_opened | 0 |  |  |  |  |
| 12/11 08:51:38 | video_seeked |  |  |  | 0 → 9.1 | 0 |
| 12/11 08:51:40 | video_seeked |  |  |  | 9.1 → 82.7 | 0 |
| 12/11 08:51:40 | video_segments_flushed |  | 82.7-190.9 | ended |  |  |
| 12/11 08:51:40 | video_ended |  |  |  |  |  |

**Kết luận tay (Huy):** Xem hết · **Lý do:** không liền mạch, tua nhiều lần (34,6→47,4; 102,8→116,2; lần 2 tua 0→82,7)

## Cặp 5 · `HV4F0E3E` × `d07-r2-v01` · độ dài 309.4 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 14/11 09:37:03 | video_opened | 0 |  |  |  |  |
| 14/11 09:37:17 | video_opened | 0 |  |  |  |  |

**Kết luận tay (Huy):** Không · **Lý do:** mở 2 lần nhưng không phát

## Cặp 6 · `HVDD0F67` × `d01-r1-v02` · độ dài 369.8 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 08/11 22:06:42 | video_opened | 0 |  |  |  |  |

**Kết luận tay (Huy):** Không · **Lý do:** mở nhưng không phát

## Cặp 7 · `HV2FBEA3` × `d15-r1-v03` · độ dài 136.1 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 26/11 16:32:22 | video_opened | 0 |  |  |  |  |
| 26/11 16:33:30 | video_segments_flushed |  | 0-87.4 | pause |  |  |
| 26/11 16:33:37 | video_segments_flushed |  | 87.4-136.1 | ended |  |  |
| 26/11 16:33:37 | video_ended |  |  |  |  |  |

**Kết luận tay (Huy):** Xem hết · **Lý do:** 0–87,4 nối 87,4–136,1, liền tới cuối

## Cặp 8 · `HVEB835D` × `d01-r1-v01` · độ dài 343.8 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 09/11 09:17:25 | video_opened | 0 |  |  |  |  |
| 09/11 09:21:03 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 09:21:09 | video_opened | 0 |  |  |  |  |
| 09/11 09:21:12 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 09:21:19 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 09:24:11 | video_segments_flushed |  | 0-101.1 | hidden |  |  |
| 09/11 09:24:25 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 09:24:36 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 09:41:10 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 09:48:12 | video_segments_flushed |  |  | hidden |  |  |
| 09/11 12:06:44 | video_segments_flushed |  | 101.1-118.8 | pause |  |  |
| 09/11 12:06:48 | video_segments_flushed |  |  | hidden |  |  |
| 10/11 23:13:33 | video_opened | 0 |  |  |  |  |
| 10/11 23:17:41 | video_segments_flushed |  | 0-231.7 | pause |  |  |
| 10/11 23:18:59 | video_segments_flushed |  | 231.7-241.3 | hidden |  |  |
| 10/11 23:19:20 | video_segments_flushed |  | 241.3-265.3 | hidden |  |  |
| 10/11 23:19:51 | video_segments_flushed |  | 265.3-286.9 | hidden |  |  |
| 10/11 23:20:58 | video_segments_flushed |  | 286.9-343.8 | ended |  |  |
| 10/11 23:20:58 | video_ended |  |  |  |  |  |

**Kết luận tay (Huy):** Không · **Lý do:** khuyết đoạn 118,8→231,7 vì tua

## Cặp 9 · `HVFE6ABE` × `d10-r2-v04` · độ dài 216.8 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 19/11 22:36:45 | video_opened | 0 |  |  |  |  |
| 19/11 22:36:56 | video_segments_flushed |  | 0-3.9 | hidden |  |  |
| 19/11 22:40:03 | video_segments_flushed |  | 3.9-171.7 | pause |  |  |
| 19/11 22:40:53 | video_segments_flushed |  | 171.7-210.7 | pause |  |  |
| 19/11 22:40:57 | video_segments_flushed |  | 210.7-216.8 | ended |  |  |
| 19/11 22:40:57 | video_ended |  |  |  |  |  |

**Kết luận tay (Huy):** Xem hết · **Lý do:** các đoạn nối liền 0→216,8

## Cặp 10 · `HV4CB043` × `d01-r1-v01` · độ dài 343.8 giây

| Thời điểm | Sự kiện | mo_tu_giay | cac_doan_da_xem | ly_do_ghi | tua_tu → tua_den | tua_qua_cau_hoi |
|---|---|---|---|---|---|---|
| 10/11 17:34:17 | video_opened | 0 |  |  |  |  |

**Kết luận tay (Huy):** Không · **Lý do:** mở nhưng không phát
