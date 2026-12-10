# Báo cáo Script kiểm lỗi (`checks.py`) · Nhóm XeBayTestna

- **Phụ trách:** `Khanh` (Script Lead), hỗ trợ: `Phuc`, `Dang`
- **Tệp nguồn:** `ket-qua/checks.py` (tổng **8 luật**: 3 luật starter + 5 luật nhóm viết/tinh chỉnh)
- **Lệnh đo Vòng 1:** `python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "data/Data-VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json`
- **Lệnh đo Vòng 2:** `python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "data/Data-VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json`

## 1. Danh sách 8 luật trong `ket-qua/checks.py`

| Tên hàm (`Mã luật`) | Nguồn | Mã lỗi | Tiêu chí / ngưỡng đo | Lý do chọn từ audit Vòng 1 |
| --- | --- | :---: | --- | --- |
| `rule_day` (`R_DAY`) | Starter | `E2` | `|bottom − ground_z| > 0,30 m` | `E2` chiếm `81/99` (`81,8%`) lỗi Vòng 1 |
| `rule_size` (`R_SIZE`) | Starter | `E3` | `l, w, h` ngoài Bảng 4.3 `±15%` | `E3` chiếm `9/99` (`9,1%`) lỗi Vòng 1 |
| `rule_pts` (`R_PTS`) | Starter | `E6` | Số điểm LiDAR trong hộp `< 5` | Bắt hộp ma thưa điểm (`2/7` ca `E6`) |
| `rule_ego` (`R_EGO`) | **Mới 1** | `E6` | `d < 1,60 m` và `|x| < 0,45 m` (vùng thân xe ego) | Bắt `5/7` hộp ma trùng thân xe ego ở `L1` (`DX-02`) |
| `rule_class_dim` (`R_CLASS_DIM`) | **Mới 2** | `E4` | Nhãn `Car` nhưng `l > 6,5 m` hoặc `(w > 2,35 m ∧ h > 2,40 m)` | Bắt `2/2` ca gán nhầm `Car` cho `Truck`/`Bus` (`DX-03`) |
| `rule_overlap` (`R_OVERLAP`) | **Mới 3** | `E6` | Hai hộp lân cận (`≤ 8 m`) có `BEV-IoU > 0,30` (gắn cờ cả 2 hộp) | Chặn hộp trùng từ pre-label/gán tay |
| `rule_center` (`R_CENTER`) | **Mới 4** | `E7` | Lệch trung vị `(u, v)` theo kích thước: `Ped/Cyc > 0,55 m` (`> 0,42·l/w`), `Car/Truck/Bus > 1,85 m` (`> 0,45·l/w`), `n ≥ 15` | Tinh chỉnh từ ngưỡng `0,75 m` (ban đầu báo `528` cờ nhầm → giảm còn `35` cờ) |
| `rule_axis` (`R_AXIS`) | **Mới 5** | `E1` | `Car/Truck/Bus`, `n ≥ 20`, `u_span ≥ 1,2 m`, tỷ lệ PCA `≥ 3,0`, góc lệch `> 35°` | Tinh chỉnh từ bản đầu (`41` cờ → `6` cờ) để tránh cờ nhầm đuôi xe trực diện |

## 2. Kết quả đo Vòng 1 (`ket-qua/script_eval_r1.json`)

- **Snapshot đã chạy:** `10` tệp (`r1_L1..L5_T.csv` và `r1_L1..L5_K1.csv`, không đo trên `_K2`).
- **Tổng quan:** `audit_so_duoc = 99`, `audit_ngoai_mau = 0`, `co = 155`, `khop = 73`.
- **Recall tổng:** `73 / 99 = 0,737` (**73,7%**; tăng từ `66/99 = 66,7%` trước khi thêm `R_EGO` và `R_CLASS_DIM`).
- **Precision tối thiểu tổng:** `73 / 155 = 0,471` (**47,1%**; tăng gần 5 lần từ `66/676 = 9,8%` sau khi tinh chỉnh `R_CENTER` và `R_AXIS`).

### 2.1 Theo mã lỗi (Vòng 1)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Giải thích |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `E1` | 0 | 6 | 0 | `null` (`0/0`) | `0,000` (`0/6`) | Không có dòng audit `E1` ở Vòng 1 (mẫu số recall = 0); 6 cờ là PCA mặt phẳng đuôi/cạnh xe |
| `E2` | 81 | 93 | 55 | `0,679` (`55/81`) | `0,591` (`55/93`) | 26 ca `E2` không bị cờ do nằm trong dải `0,23–0,30 m` (`< 0,30 m` của `R_DAY`); 38 cờ không khớp chủ yếu do `ground_z` dính tường/vỉa hè |
| `E3` | 9 | 12 | 9 | `1,000` (`9/9`) | `0,750` (`9/12`) | Bắt đủ 100% lỗi `E3`; 3 cờ thêm thuộc 2 hộp `E4` (`#4210`, `#6838`) có kích thước vượt `Car` |
| `E4` | 2 | 2 | 2 | `1,000` (`2/2`) | `1,000` (`2/2`) | `R_CLASS_DIM` bắt chính xác 2/2 ca `Car` gán nhầm cho `Bus`/`Truck` |
| `E6` | 7 | 7 | 7 | `1,000` (`7/7`) | `1,000` (`7/7`) | `R_EGO` (`5/5`) + `R_PTS` (`2/2`) bắt trọn 7/7 hộp ma không cờ nhầm |
| `E7` | 0 | 35 | 0 | `null` (`0/0`) | `0,000` (`0/35`) | Không có dòng audit `E7` ở Vòng 1 (mẫu số recall = 0); 35 cờ do LiDAR chỉ quét 1 mặt gần |

### 2.2 Theo từng luật (Vòng 1)

| Mã luật | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Đánh giá |
| --- | ---: | ---: | --- | --- |
| `R_EGO` | 5 | 5 | `1,000` (`5/5`) | Bắt tuyệt đối hộp ma trên thân xe ego ở `L1` |
| `R_PTS` | 2 | 2 | `1,000` (`2/2`) | Bắt chính xác 2 hộp `< 5` điểm (`#1040`, `#1041`) |
| `R_CLASS_DIM` | 2 | 2 | `1,000` (`2/2`) | Bắt chính xác `Bus`/`Truck` bị gán nhầm `Car` |
| `R_SIZE` | 12 | 9 | `0,750` (`9/12`) | Bắt 100% `E3`; 3 cờ phụ trùng với ca sai lớp `E4` |
| `R_DAY` | 93 | 55 | `0,591` (`55/93`) | Luật chủ lực; cần đối chiếu `road_z` tránh nhiễu tường/vỉa hè |
| `R_OVERLAP` | 0 | 0 | `null` (`0/0`) | Không có cặp hộp trùng `IoU > 0,30` trên dữ liệu thật Vòng 1 (mẫu số = 0) |
| `R_AXIS` | 6 | 0 | `0,000` (`0/6`) | Đã giảm từ `41` → `6` cờ; vẫn nhạy ở xe phản xạ chủ yếu mặt đuôi |
| `R_CENTER` | 35 | 0 | `0,000` (`0/35`) | Đã giảm từ `528` → `35` cờ (`−93,4%`); cần đối chiếu camera vì LiDAR chỉ thấy 1 mặt |

## 3. Minh họa cờ đúng & cờ nhầm (đối chiếu bằng `scripts/bev_viz.py`)

*(Đã xuất ảnh BEV cục bộ vào `ket-qua/bev/r1_L1_T` và `ket-qua/bev/r1_L3_T` để kiểm trực tiếp, không commit ảnh lên fork Public.)*

### 3 ví dụ cờ đúng (dữ liệu thật)
1. **`r1_L1_T.csv / s03f09 / #965` (`R_EGO` → `E6`):** Hộp `Car` nằm tại `x = 0,12 m, y = −1,32 m` (`d = 1,33 m`), trùng ngay phần đầu xe ego trên ảnh BEV; đã xóa ở K1.
2. **`r1_L3_T.csv / s05f40 / #4210` (`R_CLASS_DIM` → `E4`):** Cụm `2.804` điểm có kích thước `11,25 × 2,55 × 3,25 m` nhưng mang nhãn `Car`; luật mới gắn cờ `E4`, K1 xác nhận và đổi sang `Bus`.
3. **`r1_L1_T.csv / s01f58 / #908` (`R_DAY` → `E2` & `R_SIZE` → `E3`):** `Car` bị cụt chiều dài `l = 2,80 m` (`< 3,23 m`) và đáy lơ lửng `+0,49 m` so với `ground_z = −1,77 m`; K1 sửa cả chiều dài (`3,70 m`) và hạ đáy sát mặt đường.

### 2 ví dụ cờ nhầm (`khop_audit = 0`, đã xác minh qua `bev_viz.py`)
1. **`r1_L3_T.csv / s01f12 / #4134` (`R_DAY` → `E2`):** View bên BEV cho thấy đáy hộp ở `z = −1,58 m`, khớp sát mặt đường khung (`road_z = −1,76 m`, lệch chỉ `0,18 m`), nhưng vòng 4 m xung quanh dính tường/dải phân cách nên `ground_z` bị kéo lên `−0,95 m` làm `R_DAY` báo nhầm `−0,63 m`.
2. **`r1_L4_T.csv / s05f00 / #21322` (`R_AXIS` → `E1`):** `Truck` (`7,25 × 2,35 m`, `3.277` điểm) cách ego `9,9 m` quay đuôi trực diện; LiDAR phản xạ dày ở mặt đuôi (`v_span = 2,22 m` > `u_span = 1,54 m`) khiến trục PCA xoay vuông góc với trục xe (`delta = 87,6°`) dù hộp hướng đúng.

### Minh họa ca tự tạo cho `R_OVERLAP` (tách riêng ngoài số đo do dữ liệu thật có `0` ca trùng)
- Hai hộp `Car` tự tạo tại cùng `frame = s01f12`, tâm `(10,0; 5,0)` và `(10,8; 5,2)`, kích thước `4,2 × 1,9 × 1,5 m`, `yaw = 0` có `BEV-IoU = 0,58 > 0,30` → `rule_overlap` gắn cờ `E6` cho cả hai hộp.

## 4. Cổng QC Vòng 2 & đối chiếu `ket-qua/script_eval_r2.json`

- **Vận hành cổng QC Vòng 2 (`r2_L1..L5_T/K1/K2.csv`):**
  - Toàn bộ `5/5` phần việc chạy `checks.py` trước khi chuyền.
  - Tổng số cờ nghiêm trọng (`R_EGO`, `R_PTS`, `R_SIZE`, `R_CLASS_DIM`, `R_OVERLAP`, và `R_DAY` trên mặt đường sạch) sau cổng QC = **`0`**.
  - Số cờ giữ lại có lý do rõ ràng trên bộ cuối `r2_L1..L5_K2.csv` = **`35` cờ** trên `386` hộp (`13` cờ `R_DAY` do nhiễu tường/vỉa hè `|g − road_z| > 0,65 m` theo `DX-01`, `19` cờ `R_CENTER` do phản xạ 1 mặt LiDAR, `3` cờ `R_AXIS` do mặt phẳng đuôi xe trực diện).
- **Kết quả đo `script_eval_r2.json` (trên 10 snapshot `r2_*_T` & `r2_*_K1`):**
  - `audit_so_duoc = 19`, `audit_ngoai_mau = 0`, `co = 70` (chính là `35` cờ giữ lại nêu trên xuất hiện ở cả `_T` và `_K1`), `khop = 0`, `Recall = 0/19 = 0,000`, `Precision tối thiểu = 0/70 = 0,000`.
  - **Giải thích:** Tất cả `19` dòng audit Vòng 2 đều là tinh chỉnh đáy hộp nhẹ ở dải `0,175–0,215 m` theo mục tiêu mới `≤ 0,20 m` của `DX-01` (nằm dưới ngưỡng cảnh báo `0,30 m` của `R_DAY`), chứng minh cổng QC Vòng 2 đã chặn sạch `100%` lỗi vượt chuẩn (`> 0,30 m`, sai kích thước, sai lớp, hộp ma).
