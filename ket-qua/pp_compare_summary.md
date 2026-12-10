# PointPillars – Shared Best Configuration

## 1. Mục tiêu

Thống nhất một cấu hình PointPillars để 5 máy sử dụng chung trong quá trình tạo pre-label cho Lab Day24.

## 2. Cấu hình được chọn

File: `best_config.json`

Hai tham số được điều chỉnh:
- `score_thr`: 0.1 → 0.5
- `min_points`: 0 → 10

## 3. Kết quả kiểm chứng

| Frame | Chi phí gốc | Cấu hình mới |
|---|---:|---:|
| s01f19 | 7.0 | 1.9 |
| s04f30 | 3.5 | 2.3 |
| s05f01 | 8.7 | 5.2 |
| **Tổng** | **19.2** | **9.4** |

Mức giảm chi phí sửa: **51%** trên 3 frame kiểm thử.

## 4. Kết luận

Cấu hình mới được đề xuất làm cấu hình chung cho nhóm. Kết quả hiện tại là kiểm chứng ban đầu trên 3 frame, cần tiếp tục theo dõi khi 5 máy chạy trên các phần việc được phân công.

Các thành viên cần sử dụng cùng file `best_config.json` và xác nhận SHA256 trước khi chạy PointPillars.
