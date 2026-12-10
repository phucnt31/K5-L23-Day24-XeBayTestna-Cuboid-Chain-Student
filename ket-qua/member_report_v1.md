# Báo cáo điểm yếu và kết quả cải thiện v1 · Nhóm XeBayTestna

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`___` dòng) và `ket-qua/audit_log_r2.csv` (`___` dòng); đối chiếu `audit_report_r1.json` và `audit_report_r2.json`.
- **Phụ trách:** `Phuc` (Audit Lead).
- **Khác biệt bối cảnh Vòng 1 → Vòng 2:** Giữ nguyên tác giả (`T`) và 6 frame mỗi phần việc, **đổi chỗ `K1 ↔ K2`** theo `schedule_r2.csv`; áp dụng `guideline_v1.md` (Đơn đổi yêu cầu của Coach) và bật cổng QC `checks.py` trước khi chuyền.

## Bảng 1 · Mã lỗi × tác giả Vòng 2 (`nguon_loi = T`)

| Tác giả | Phần việc | Tổng hộp (`r2_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi V2 | Lỗi / 10 hộp (V2) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L1 | | | | | | | | | | | |
| `Trinh` | L2 | | | | | | | | | | | |
| `Khanh` | L3 | | | | | | | | | | | |
| `Phuc` | L4 | | | | | | | | | | | |
| `Dang` | L5 | | | | | | | | | | | |
| **Tổng** | **L1–L5** | | | | | | | | | | | |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm K1 Vòng 2 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & lỗi K1 gây thêm (`nguon_loi = K1`)

| Người kiểm K1 | Phần việc kiểm (V2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt V2 | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L4 | | | | | | | | | | |
| `Trinh` | L5 | | | | | | | | | | |
| `Khanh` | L1 | | | | | | | | | | |
| `Phuc` | L2 | | | | | | | | | | |
| `Dang` | L3 | | | | | | | | | | |
| **Tổng** | **L1–L5** | | | | | | | | | | |

## Bảng 3 · Đánh giá cải thiện Vòng 1 → Vòng 2 (7 điểm theo Rubric)

- **Công thức:** `Tỷ lệ đạt = clip((V2 - V1) / (Mục_tiêu - V1), 0, 1)`. Giữ nguyên, xấu đi hoặc thiếu số so sánh cùng đơn vị = `0`.
- **Điểm cải thiện nhóm ước tính:** `7 × trung bình tỷ lệ đạt của 5 thành viên = ___ / 7`.

| Thành viên | Điểm yếu & Hành động | Chỉ số V1 | Mục tiêu V2 | Kết quả V2 | Tỷ lệ đạt (0–1) | Giải thích (vai đổi, số hộp, quy tắc v1) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Quan` | | | | | | |
| `Trinh` | | | | | | |
| `Khanh` | | | | | | |
| `Phuc` | | | | | | |
| `Dang` | | | | | | |
| **Trung bình** | | | | | **`___`** | |

## 3 kết luận có số sau hai vòng

1. **Tổng lỗi & cổng QC:** Tổng số lỗi ghi nhận giảm/thay đổi từ `___` (Vòng 1) xuống `___` (Vòng 2); trong đó `___ / ___` (`___%`) dòng audit vòng 2 có `co_bi_script_co = co`.
2. **Hiệu quả hành động cá nhân:** `___ / 5` thành viên cải thiện chỉ số mục tiêu, tỷ lệ đạt trung bình `___%` (cao nhất `___`, thấp nhất `___`).
3. **Chất lượng kiểm chéo (K1/K2):** Lỗi bỏ lọt sau K1 thay đổi từ `___` (Vòng 1) sang `___` (Vòng 2); số ca K1 gây thêm lỗi (`nguon_loi = K1`) là `___` ở Vòng 1 và `___` ở Vòng 2.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và thao tác gán/kiểm, **không dùng để xếp hạng thành viên**.
