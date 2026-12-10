# Báo cáo đối chiếu Gold ẩn · Nhóm XeBayTestna (Day 24)

- **Bộ snapshot v1 đã chấm:** `ket-qua/snapshots/r2_L1_K2.csv` … `ket-qua/snapshots/r2_L5_K2.csv` (cùng bộ đã khóa ở T7).
- **Nguồn số liệu:** Ghi lại từ bảng kết quả Coach chiếu ở phút 200 (Gold không lưu trong repo).
- **Phụ trách tổng hợp:** `Quan` (Lead).

## 1. Kết quả đối chiếu Gold (bản nhãn v1)

| Lớp | Số hộp Gold | Số hộp Nhóm (v1) | TP (`BEV-IoU ≥ 0,50`) | F1 theo lớp | Ghi chú (`E7`: `IoU ∈ [0,5; 0,7)`) |
| --- | ---: | ---: | ---: | ---: | --- |
| `Car` | | | | | |
| `Truck` | | | | | |
| `Bus` | | | | | |
| `Cyclist` | | | | | |
| `Pedestrian` | | | | | |
| **F1 có trọng số theo Gold** | **`___`** | **`___`** | **`___`** | **`___`** | |

### Chất lượng hình học & hướng đầu
- **Số ca ngược đầu (góc lệch `> 90°`):** `___` ca *(0 ca = 4đ; 1 ca = 3đ; 2 ca = 1đ; ≥ 3 ca = 0đ)*.
- **Sai số đáy trung bình (`|Δz_đáy|`):** `___ m` *(ngưỡng mục tiêu ≤ 0,20 m)*.
- **Sai số kích thước tương đối trung bình (`max(|Δl|/l, |Δw|/w, |Δh|/h)`):** `___%` *(ngưỡng mục tiêu ≤ 15%)*.
- **Số cặp bị tính lỗi `E7` (`0,50 ≤ BEV-IoU < 0,70`):** `___` cặp.

## 2. Chuyển tiếp giữa các lượt kiểm so với Gold (`chuyen_tiep_theo_gold`)

| Cặp chuyển tiếp | Bắt thật (`sai → đúng`) | Gây thêm (`đúng → sai`) | Bỏ lọt (`sai → sai`) | Giữ đúng (`đúng → đúng`) |
| --- | ---: | ---: | ---: | ---: |
| `T → K1` | | | | |
| `K1 → K2` | | | | |

## 3. Ba nhận xét bắt buộc (có số liệu)

1. **Lỗi còn sót sau bản v1:** *(Nêu rõ lớp nào F1 thấp nhất / lỗi hình học hoặc E5 nào còn tồn tại, dẫn số liệu cụ thể từ bảng trên.)*
2. **Thao tác kiểm gây thêm lỗi (`đúng → sai`) và cách phòng tránh:** *(Dẫn số ca gây thêm từ bảng 2 + 1 ca cụ thể `frame / box_id` từ snapshot/audit; nêu thao tác phòng tránh cụ thể như kiểm lại view Side/camera trước khi chỉnh.)*
3. **Ca cả 3 lượt cùng giữ nguyên sai từ pre-label ("đồng thuận ≠ đúng"):** *(Dẫn ít nhất 1 ca cụ thể `frame / box_id` có mặt từ `r0` qua `T → K1 → K2` mà không có dòng audit nào nhưng Gold cho thấy sai; giải thích nguyên nhân và bài học cho Day 25.)*
