# Guideline v1 · Nhóm XeBayTestna (Day 24)

- **Phiên bản:** `v1` · **Chủ:** `Trinh` (Guideline Owner) · **Áp dụng:** Vòng 2 (`schedule_r2.csv`, có cổng QC `checks.py`) và nghiệm thu QC 5.
- **Đơn đổi yêu cầu của Coach (phút 145):** Coach **không** ban hành Đơn A hay Đơn B trong buổi này; giữ nguyên phạm vi `≤ 50 m`, dung sai kích thước Bảng 4.3 `±15%` và 1 hộp `Cyclist` bao cả người và xe.
- **Nguyên tắc áp dụng CR:** Chỉ áp dụng `3` đề xuất trạng thái `da_duyet` (`DX-01`, `DX-02`, `DX-03`). Đề xuất `DX-04` (`cho_duyet`) **không** thay đổi quy tắc `[R-XBT-07]` ở v1; nếu hộp mơ hồ do phản xạ LiDAR 1 mặt rơi vào mẫu QC 5 thì đánh dấu `ambiguous_pending=yes`.

## Changelog v0 → v1 (gắn mã đề xuất trong `cr_form.csv`)

| Mã đề xuất | Rule ID | Thay đổi đã duyệt | Căn cứ số liệu Vòng 1 | Người duyệt |
| --- | --- | --- | --- | --- |
| `DX-01` | `[R-XBT-01]` | Bắt buộc kiểm chứng `ground_z` so với mặt đường khung (`|g − road_z| ≤ 0,65 m`) để tránh nhiễu tường/vỉa hè; siết mục tiêu chỉnh đáy hộp ở Vòng 2 xuống `≤ 0,20 m` (khớp ngưỡng Gold). | `E2` chiếm `81/99` (`81,8%`) lỗi Vòng 1; `35/36` lỗi bỏ lọt sau K1 là `E2`; có `7` ca `ground_z` bị nhiễu tường (VD `s01f12 #4134`). | Coach / Lead |
| `DX-02` | `[R-XBT-03]` | Bổ sung điều kiện xóa bắt buộc mọi cuboid nằm trong vùng thân xe ego (`d < 1,60 m` và `|x| < 0,45 m`) và bật luật `R_EGO` tại cổng QC Vòng 2. | `E6` chiếm `7/99` (`7,1%`) lỗi Vòng 1 ở `L1`, gồm `5/7` ca hộp ma ngay thân xe ego (`s03f09 #965`, `s04f57 #1044`…). | Coach / Lead |
| `DX-03` | `[R-XBT-05]` | Bắt buộc kiểm tra kích thước Bảng 4.3 và bật luật `R_CLASS_DIM` (cờ `Car` có `l > 6,5 m` hoặc `w > 2,35 m ∧ h > 2,40 m`) trước khi lưu. | `E4` xảy ra `2` lần ở `L2` (`s05f44 #6838`) và `L3` (`s05f40 #4210`), cả hai đều gắn nhầm `Car` cho `Truck`/`Bus`. | Coach / Lead |

*(Ghi chú: `DX-04` trạng thái `cho_duyet` — giữ nguyên `[R-XBT-07]` bản v0.)*

## Quy tắc hiện hành v1

| Rule ID | Chủ đề | Quy tắc v1 (tiêu chí đo được) | Mã lỗi |
| --- | --- | --- | --- |
| `[R-XBT-01]` *(cập nhật `DX-01`)* | Đáy chạm đường | Đáy hộp `z − h/2` cách mặt đường quanh hộp `≤ 0,30 m` (bắt buộc xử lý ở cổng QC), mục tiêu tinh chỉnh Vòng 2 **`≤ 0,20 m`** khi `|ground_z − road_z| ≤ 0,65 m`. Bỏ qua cờ `R_DAY` và ghi lý do nếu `ground_z` bị nhiễu tường/vỉa hè (`|ground_z − road_z| > 0,65 m`). | `E2` |
| `[R-XBT-02]` *(giữ v0)* | Hướng đầu xe | Mũi tên `+x` chỉ về đầu vật theo ảnh camera, sai góc `≤ 30°`; lệch `30°–90°` là `E1` chính, `> 90°` là `E1` nặng. | `E1` |
| `[R-XBT-03]` *(cập nhật `DX-02`)* | Thưa điểm & hộp ma ego | Chỉ gán vật có `≥ 5` điểm LiDAR hoặc thấy rõ trên camera; xóa hộp `< 5` điểm không thấy vật và **xóa mọi hộp nằm trong vùng thân xe ego (`d < 1,60 m, |x| < 0,45 m`)** qua luật `R_EGO`. | `E6` / `E5` |
| `[R-XBT-04]` *(giữ v0)* | Che khuất | `occluded = 1` khi che `≥ 20%`, `0` khi `< 15%`, vùng `15–20%` ghi `occ-xam`. Vật bị che vẫn giữ đủ kích thước Bảng 4.3 `±15%`. | `E8` / `E3` |
| `[R-XBT-05]` *(cập nhật `DX-03`)* | Ranh giới Car / Truck / Bus | `Car`: `l ≤ 5,3 m` và `h ≤ 2,1 m`. `Truck`: có thùng tách khoang hoặc `h > 2,1 m` hoặc `l > 5,3 m` không chở khách. `Bus`: chở khách `l ≥ 8,5 m`. Bật cổng QC `R_CLASS_DIM` kiểm `Car` vượt ngưỡng `l > 6,5 m` hoặc `w > 2,35 m ∧ h > 2,40 m`. | `E4` (chính) |
| `[R-XBT-06]` *(giữ v0)* | Ranh giới Pedestrian / Cyclist | Người ngồi/điều khiển xe 2 bánh → `1` hộp `Cyclist`; đi bộ/dắt xe → `Pedestrian`. | `E4` (nặng) |
| `[R-XBT-07]` *(giữ v0; `DX-04` chờ duyệt)* | Kích thước và tâm | Hộp bao trọn cụm điểm ở Top và Front; tâm hộp lệch tâm cụm điểm `≤ 0,30 m`. | `E3` / `E7` |

## Cổng QC bắt buộc ở Vòng 2

Trước khi chuyền mỗi phần việc (`T → K1`, `K1 → K2`, và chốt `K2`), chạy `python ket-qua/checks.py <snapshot> --data-vf data/Data-VF`. Mọi cờ `R_EGO`, `R_PTS`, `R_SIZE`, `R_CLASS_DIM`, `R_OVERLAP` và `R_DAY` (trên mặt đường sạch) phải xử lý hết; các cờ giữ lại (nhiễu tường/phản xạ LiDAR 1 mặt) phải ghi rõ lý do trong nhật ký và báo cáo script.
