# Báo cáo Script kiểm lỗi (`checks.py`) · Nhóm XeBayTestna

- **Phụ trách:** `Khanh` (Script Lead), hỗ trợ: `Phuc`, `Dang`
- **Tệp nguồn:** `ket-qua/checks.py`
- **Lệnh đo Vòng 1:** `python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "data/Data-VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json`
- **Lệnh đo Vòng 2:** `python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "data/Data-VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json`

## 1. Danh sách luật trong `checks.py` (≥ 6 luật)

| Tên hàm / Mã luật | Nguồn | Mã lỗi gắn cờ | Tiêu chí / ngưỡng đo | Lý do chọn (theo audit vòng 1) |
| --- | --- | --- | --- | --- |
| `rule_day` (`R_DAY`) | Starter | `E2` | `|bottom - ground_z| > 0,30 m` | Luật mẫu đáy hộp |
| `rule_size` (`R_SIZE`) | Starter | `E3` | Ngoài Bảng 4.3 `±15%` *(cập nhật v1 nếu có Đơn A)* | Luật mẫu kích thước |
| `rule_pts` (`R_PTS`) | Starter | `E6` | Số điểm LiDAR trong hộp `< 5` | Luật mẫu hộp ma / thưa điểm |
| `rule_<luat_4>` (`R_<LUAT_4>`) | **Mới 1** | `E_` | *(ghi ngưỡng đo cụ thể)* | *(VD: E6 chiếm x/y lỗi vòng 1)* |
| `rule_<luat_5>` (`R_<LUAT_5>`) | **Mới 2** | `E_` | *(ghi ngưỡng đo cụ thể)* | *(ghi số liệu vòng 1)* |
| `rule_<luat_6>` (`R_<LUAT_6>`) | **Mới 3** | `E_` | *(ghi ngưỡng đo cụ thể)* | *(ghi số liệu vòng 1)* |

## 2. Kết quả đo Vòng 1 (`script_eval_r1.json`)

- **Snapshot đã chạy:** 10 file (`r1_L1..L5_T.csv` và `r1_L1..L5_K1.csv`).
- **Tổng quan:** `audit_so_duoc = ___`, `audit_ngoai_mau = ___` *(giải thích: E5 không có box_id hoặc ID ngoài snapshot)*, `co = ___`, `khop = ___`.
- **Recall tổng:** `khop / audit_so_duoc = ___ / ___ = ___` *(ghi `null` nếu mẫu số = 0 và nêu lý do)*.
- **Precision tối thiểu tổng:** `khop / co = ___ / ___ = ___`.

### 2.1 Theo mã lỗi

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Ghi chú |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `E1` | | | | | | |
| `E2` | | | | | | |
| `E3` | | | | | | |
| `E4` | | | | | | |
| `E6` | | | | | | |
| `E7` | | | | | | |
| `E8` | | | | | | |

### 2.2 Theo từng luật

| Mã luật | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Đánh giá (bắt tốt / cờ nhầm vì sao) |
| --- | ---: | ---: | --- | --- |
| `R_DAY` | | | | |
| `R_SIZE` | | | | |
| `R_PTS` | | | | |
| `R_<LUAT_4>` | | | | |
| `R_<LUAT_5>` | | | | |
| `R_<LUAT_6>` | | | | |

## 3. Minh họa cờ đúng & cờ nhầm (đối chiếu `bev_viz.py`)

*(Ghi tối đa 3 ví dụ cờ đúng và 2 ví dụ cờ nhầm từ dữ liệu thật; nếu luật mới không có ca thật, ghi rõ số ca thật = 0 và bổ sung ca tự tạo tách riêng ngoài số đo.)*

### Cờ đúng (tối đa 3 ca)
1. `snapshot / frame / box_id` · Luật `R_...` → `E_`: *(bằng chứng đo được + khớp audit/BEV)*.
2. `snapshot / frame / box_id` · Luật `R_...` → `E_`: *(bằng chứng)*.
3. `snapshot / frame / box_id` · Luật `R_...` → `E_`: *(bằng chứng)*.

### Cờ nhầm (`khop_audit=0`, đã mở kiểm bằng `bev_viz.py`, tối đa 2 ca)
1. `snapshot / frame / box_id` · Luật `R_...` → `E_`: *(giải thích vì sao báo nhầm hoặc thực chất là lỗi người bỏ sót)*.
2. `snapshot / frame / box_id` · Luật `R_...` → `E_`: *(giải thích)*.

## 4. Cổng QC ở Vòng 2 & đối chiếu `script_eval_r2.json`

- **Cập nhật sau phút 145:** *(nêu thay đổi ngưỡng/luật theo Đơn đổi yêu cầu đã duyệt)*.
- **Vận hành cổng QC Vòng 2:** Tổng số cờ khi chạy cổng = `___`; số cờ đã sửa trước khi chuyền = `___`; số cờ giữ lại có lý do = `___` *(liệt kê lý do chính)*.
- **Kết quả Vòng 2:** `audit_so_duoc = ___`, `co = ___`, `khop = ___`, `Recall = ___/___`, `Precision tối thiểu = ___/___`.
- **So sánh Vòng 1 → Vòng 2:** *(nhận xét có số về việc cổng QC giúp giảm lỗi lặp lại thế nào)*.
