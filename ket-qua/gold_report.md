# Báo cáo đối chiếu Gold ẩn · Nhóm XeBayTestna (Day 24)

- **Bộ snapshot `v1` đã khóa dùng chấm Gold:** `ket-qua/snapshots/r2_L1_K2.csv` … `ket-qua/snapshots/r2_L5_K2.csv` (`386` cuboid trong `≤ 50 m`).
- **SHA256 bộ snapshot `v1`:** `72b43f2c8d5615496be1b88f2547ab2f83572832410fbc96e2549a4f26bb90dd`.
- **Trạng thái đối chiếu Gold:** *Nhãn Gold ẩn chỉ lưu trên máy Coach (không nằm trong fork Public). Phần số liệu nhóm (`v1` và tự kiểm hình học LiDAR) đã điền đầy đủ bên dưới; các cột F1/chuyển tiếp theo Gold cập nhật ngay khi Coach chiếu bảng kết quả.*
- **Phụ trách tổng hợp:** `Quan` (Lead).

## 1. Bảng kết quả đối chiếu Gold (bản nhãn `v1` · `386` cuboid)

| Lớp | Số hộp Gold *(Coach chiếu)* | Số hộp Nhóm (`v1`) | TP (`BEV-IoU ≥ 0,50`) | F1 theo lớp | Ghi chú (`E7`: `IoU ∈ [0,5; 0,7)`) |
| --- | ---: | ---: | ---: | ---: | --- |
| `Car` | *(chờ Coach)* | **304** | *(chờ Coach)* | *(chờ Coach)* | `78,8%` tổng hộp `v1` |
| `Cyclist` | *(chờ Coach)* | **53** | *(chờ Coach)* | *(chờ Coach)* | `13,7%` tổng hộp `v1` |
| `Pedestrian` | *(chờ Coach)* | **18** | *(chờ Coach)* | *(chờ Coach)* | `4,7%` tổng hộp `v1` |
| `Truck` | *(chờ Coach)* | **6** | *(chờ Coach)* | *(chờ Coach)* | Đã sửa `+1` ca `E4` (`s05f44 #6838`) |
| `Bus` | *(chờ Coach)* | **5** | *(chờ Coach)* | *(chờ Coach)* | Đã sửa `+1` ca `E4` (`s05f40 #4210`) |
| **Tổng / F1 trọng số** | *(chờ Coach)* | **386** | *(chờ Coach)* | *(chờ Coach)* | Khớp `100%` bộ `r2_L1..L5_K2.csv` |

### Chất lượng hình học & hướng đầu (tự đo trên LiDAR + chờ đối chiếu Gold)
- **Sai số đáy trung bình so với `ground_z` sạch (`|Δz_đáy|`):** giảm **`63,5%`** qua dây chuyền — từ **`0,189 m`** (`r1_T`, `p90 = 0,422 m`, `107` hộp `> 0,20 m`) → **`0,086 m`** (`r1_K2`) → **`0,069 m`** (`r2_K2` bản `v1`, `p90 = 0,151 m`, đạt sâu dưới ngưỡng Gold `≤ 0,20 m`).
- **Số hộp vi phạm kích thước Bảng 4.3 `±15%` (`R_SIZE`):** giảm từ **`11` hộp** (`r1_T`) → **`0` hộp** (`r2_K2`).
- **Số ca ngược đầu `> 90°` theo Gold:** *(điền từ bảng Coach chiếu; lưu ý dây chuyền không xoay tự động yaw theo PCA để tránh làm hỏng hướng xe nhìn từ đuôi)*.
- **Sai số đáy & kích thước TB theo Gold:** *(điền từ bảng Coach chiếu)*.

## 2. Chuyển tiếp giữa các lượt kiểm so với Gold (`chuyen_tiep_theo_gold`)

| Cặp chuyển tiếp | Số ca sửa theo Audit nội bộ | Bắt thật (`sai → đúng`) | Gây thêm (`đúng → sai`) | Bỏ lọt (`sai → sai`) | Giữ đúng (`đúng → đúng`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vòng 1 · `T → K1` | `63` ca (`46 E2, 8 E3, 7 E6, 2 E4`) | *(chờ Coach)* | *(chờ Coach)* | *(chờ Coach)* | *(chờ Coach)* |
| Vòng 1 · `K1 → K2` | `36` ca (`35 E2, 1 E3`) | *(chờ Coach)* | *(chờ Coach)* | *(chờ Coach)* | *(chờ Coach)* |
| Vòng 2 · `T → K1 → K2` | `19` ca (`19 E2` tinh chỉnh `DX-01`) | *(chờ Coach)* | *(chờ Coach)* | *(chờ Coach)* | *(chờ Coach)* |

## 3. Ba nhận xét cốt lõi có số liệu

1. **Lỗi còn tồn tiềm ẩn sau bản `v1`:** Dù sai số đáy trung bình trên mặt đường sạch đã hạ xuống **`0,069 m`** và **`0/386`** hộp vượt Bảng 4.3, bộ `v1` vẫn còn **`5/386`** hộp (`1,3%`, gồm 2 ca lọt vào mẫu QC 5 là `L1 s04f57 #1046` lệch `+1,34 m` và `L2 s01f51 #6731` lệch `+1,05 m`) có cụm điểm nằm cao bất thường so với `ground_z`, cùng **`0` dòng audit `E1`/`E5`** ở cả hai vòng do ưu tiên kiểm hình học LiDAR — đây là nhóm lỗi có rủi ro cao nhất khi đối chiếu Gold.
2. **Rủi ro thao tác kiểm gây thêm lỗi (`đúng → sai`) và cách phòng tránh:** Trong Vòng 1, `checks.py` bản đầu sinh tới **`528`** cờ `R_CENTER` và **`41`** cờ `R_AXIS` nhầm (ví dụ `L4 s05f00 #21322 Truck` có `v_span = 2,22 m > u_span = 1,54 m` khiến trục PCA lệch `87,6°`) cộng thêm **`13`** cờ `R_DAY` bị nhiễu tường/vỉa hè (`L3 s01f12 #4134` có `ground_z = −0,95 m` trong khi `road_z = −1,76 m`). Nếu người kiểm tin mù quáng vào script mà xoay yaw hoặc nâng hộp theo `ground_z` nhiễu, sẽ biến hộp đúng thành sai hình học. Cách phòng tránh đã áp dụng: chỉ hạ đáy khi `|ground_z − road_z| ≤ 0,65 m` kết hợp giữ độ phủ điểm LiDAR, và tuyệt đối không xoay yaw khi chưa đối chiếu ảnh camera.
3. **Bài học "đồng thuận cao ≠ đúng" từ pre-label `r0`:** Có tới **`80/99` (`80,8%`)** lỗi Vòng 1 là lỗi thừa hưởng trực tiếp từ pre-label (`nguon_loi = PL`), trong đó có **`5`** hộp ma trùng thân xe ego ở `L1` (`s03f09 #965`, `s03f28 #983`, `s04f00 #1028`, `s04f57 #1039/#1044`) và **`243/386` (`63,0%`)** hộp được giữ nguyên hình học từ `r0` qua `T → K1 → K2` (tính tổng `kept` của 5 phần việc). Điều đó cho thấy nếu cả 3 lượt cùng bỏ qua một lỗi pre-label (như ngược đầu `E1` hoặc thiếu vật `E5` không nhìn camera), nhật ký audit sẽ không ghi dòng nào dù Gold vẫn chấm sai.
