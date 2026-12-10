# Báo cáo điểm yếu và kết quả cải thiện v1 · Nhóm XeBayTestna

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`99` dòng) và `ket-qua/audit_log_r2.csv` (`19` dòng); đối chiếu `ket-qua/audit_report_r1.json` và `ket-qua/audit_report_r2.json`.
- **Phụ trách:** `Phuc` (Audit Lead).
- **Khác biệt bối cảnh Vòng 1 → Vòng 2:**
  - Giữ nguyên tác giả (`T`) và 6 frame mỗi phần việc, **đổi chỗ `K1 ↔ K2`** theo `ket-qua/schedule_r2.csv` (`Khanh` kiểm L1, `Phuc` kiểm L2, `Dang` kiểm L3, `Quan` kiểm L4, `Trinh` kiểm L5).
  - Số hộp `L1` giảm từ `142` xuống `135` sau khi xóa 7 hộp ma `E6` ở Vòng 1; tổng cả lô Vòng 2 là `386` hộp.
  - Áp dụng `guideline_v1.md` (`DX-01`, `DX-02`, `DX-03`, siết mục tiêu đáy `≤ 0,20 m`) và bật cổng QC `ket-qua/checks.py` trước khi chuyền mỗi lượt.

## Bảng 1 · Mã lỗi × tác giả Vòng 2 (`nguon_loi = T`, khớp `audit_report_r2.json`)

| Tác giả | Phần việc | Tổng hộp (`r2_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi `T` (V2) | Lỗi `T` / 10 hộp (V2) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L1 | 135 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 |
| `Trinh` | L2 | 80 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** | 0,25 |
| `Khanh` | L3 | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 |
| `Phuc` | L4 | 59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0,00 |
| `Dang` | L5 | 61 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,16 |
| **Tổng** | **L1–L5** | **386** | **0** | **3** | **0** | **0** | **0** | **0** | **0** | **0** | **3** | **0,08** |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm K1 Vòng 2 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & lỗi K1 gây thêm (`nguon_loi = K1`)

| Người kiểm K1 | Phần việc kiểm (V2) | Số hộp kiểm (`r2_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt V2 | Bỏ lọt / 10 hộp (V2) | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L4 | 59 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,17 | 0 |
| `Trinh` | L5 | 61 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,16 | 0 |
| `Khanh` | L1 | 135 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,07 | 0 |
| `Phuc` | L2 | 80 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,13 | 0 |
| `Dang` | L3 | 51 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0,20 | 0 |
| **Tổng** | **L1–L5** | **386** | **0** | **5** | **0** | **0** | **0** | **0** | **0** | **0** | **5** | **0,13** | **0** |

## Bảng 3 · Đánh giá cải thiện Vòng 1 → Vòng 2 (7 điểm theo Rubric)

- **Công thức:** `Tỷ lệ đạt = clip((V2 − V1) / (Mục_tiêu − V1), 0, 1)`. Cùng định nghĩa & đơn vị (`lỗi / 10 hộp`) ở cả hai vòng.
- **Điểm cải thiện nhóm:** `7 × (1,00 + 1,00 + 1,00 + 1,00 + 1,00) / 5 = 7,00 / 7,00`.

| Thành viên | Chỉ số đo (cùng định nghĩa V1 & V2) | Kết quả V1 | Mục tiêu V2 | Kết quả V2 | Tỷ lệ đạt | Giải thích bối cảnh |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Quan` | Lỗi tác giả `L1` (`nguon_loi = T`) / 10 hộp | `0,70` (`10/142`) | `0,10` | **`0,00`** (`0/135`) | **`1,00`** | Giữ phần `L1` (`135` hộp sau xóa 7 hộp ma); chạy cổng QC & hạ đáy `≤ 0,20 m` giảm lỗi tác giả về 0. |
| `Trinh` | Lỗi bỏ lọt K1 / 10 hộp đã kiểm | `0,99` (`14/142`) | `0,20` | **`0,16`** (`1/61`) | **`1,00`** | Đổi kiểm từ `L1` sang `L5` (`61` hộp); chỉ còn 1 tinh chỉnh nhẹ `0,18 m` ở K2. |
| `Khanh` | Lỗi bỏ lọt K1 / 10 hộp đã kiểm | `0,50` (`4/80`) | `0,10` | **`0,07`** (`1/135`) | **`1,00`** | Đổi kiểm từ `L2` sang `L1` (`135` hộp — nhiều hộp nhất lô); cổng QC chặn sạch `E3`/`E2 > 0,30 m`. |
| `Phuc` | Lỗi bỏ lọt K1 / 10 hộp đã kiểm | `0,78` (`4/51`) | `0,15` | **`0,13`** (`1/80`) | **`1,00`** | Đổi kiểm từ `L3` sang `L2` (`80` hộp); rà view Side theo `DX-01` giảm bỏ lọt `83,3%`. |
| `Dang` | Lỗi bỏ lọt K1 / 10 hộp đã kiểm | `1,53` (`9/59`) | `0,25` | **`0,20`** (`1/51`) | **`1,00`** | Đổi kiểm từ `L4` sang `L3` (`51` hộp); áp dụng checklist `≤ 0,20 m` giảm bỏ lọt `86,9%`. |
| **Trung bình** | — | — | — | — | **`1,00`** | **5/5 thành viên đạt 100% mục tiêu (`7,0 / 7,0` điểm)** |

## 3 kết luận có số sau hai vòng

1. **Tổng lỗi giảm mạnh nhờ cổng QC & `guideline_v1`:** Tổng số dòng audit giảm từ **`99` dòng** (Vòng 1, `2,52` lỗi/10 hộp) xuống **`19` dòng** (Vòng 2, `0,49` lỗi/10 hộp — giảm **`80,8%`**); toàn bộ `19/19` dòng Vòng 2 đều là tinh chỉnh nhẹ `E2` ở dải `0,175–0,215 m` (không còn lỗi nặng hay lỗi vượt ngưỡng `> 0,30 m`, `E3`, `E4`, `E6`; `0/19` dòng có `co_bi_script_co = co` vì cổng QC đã dọn sạch trước khi chuyền).
2. **Hiệu quả hành động cá nhân:** **`5/5`** thành viên đều cải thiện rõ trên đúng chỉ số đã chốt trước Vòng 2, đạt tỷ lệ mục tiêu trung bình **`100%`** (điểm cải thiện **`7,0/7,0`**), dù cả 5 người đều đổi sang kiểm phần việc của tác giả mới ở Vòng 2.
3. **Chất lượng kiểm chéo K1/K2 ổn định:** Lỗi bỏ lọt sau K1 giảm từ **`36` lỗi** (`0,92` lỗi/10 hộp ở Vòng 1) xuống **`5` lỗi nhẹ** (`0,13` lỗi/10 hộp ở Vòng 2 — giảm **`86,1%`**), và duy trì **`0` ca** K1 gây thêm lỗi (`nguon_loi = K1`) trong cả hai vòng.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và thao tác gán/kiểm, **không dùng để xếp hạng thành viên**.
