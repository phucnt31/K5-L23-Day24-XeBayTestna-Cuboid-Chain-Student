# Quyết định nghiệm thu lô · Phiếu QC 5 (Day 24)

## 1. Thông tin lô đã khóa (bản nhãn `v1`)

- **Mã lô & nhóm:** `DAY24-XeBayTestna-V1`
- **Bộ snapshot v1 đã khóa:** `ket-qua/snapshots/r2_L1_K2.csv` … `ket-qua/snapshots/r2_L5_K2.csv`
- **Mốc commit / SHA256 bộ snapshot v1:** `___` *(điền commit hash sau khi khóa v1 trước QC 5)*
- **Phiên bản guideline:** `guideline_v1.md`
- **Tổng số frame trong lô:** `30` frame (`L1`–`L5`, 6 frame/phần việc)
- **Seed bốc mẫu QC 5:** `___`
- **Người ký (QA Lead) & thời điểm:** `Dang` · `2026-12-10 __:__ (UTC+7)`
- **Đã đối chiếu phiên bản và phạm vi cho các phát hiện:** `Đã đối chiếu` / `Chưa`

## 2. Tổng hợp mẫu cuboid (`ket-qua/qc5.csv`)

| Chỉ số | Yêu cầu tối thiểu | Thực tế | Đạt? |
| --- | --- | ---: | :---: |
| Số cuboid duy nhất đã kiểm (`≤ 50 m`) | `≥ 60` | `___` | |
| Số cuboid ở phần việc ít mẫu nhất (`L1`–`L5`) | `≥ 10` | `___` (`L_`) | |
| Số cuboid trong frame bẫy do Coach chỉ định | `≥ 6` | `___` | |
| Có `Truck`/`Bus` và dải `30–50 m` (nếu có trong lô) | Có / N/A | `___` | |
| Lỗi nặng (`muc = nang`) | `0` | `___` | |
| Lỗi chính (`muc = chinh`) | `≤ 5%` (`≤ 3/60`) | `___ / ___` (`___%`) | |
| Khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính | *(từ `docs/qc5.html`)* | `___% – ___%` | — |
| Lỗi nhẹ (`muc = nhe`) | — | `___` | — |
| Cuboid chờ phân xử (`ambiguous_pending = yes`) | `0` | `___` | |

- **Phân bổ mẫu theo phần việc:** `L1: ___`, `L2: ___`, `L3: ___`, `L4: ___`, `L5: ___`.

## 3. Tổng hợp quét frame tìm E5 (`ket-qua/qc5-frames.csv`)

- **Danh sách frame quét (≥ 1 frame/phần việc):** `L1: ___`, `L2: ___`, `L3: ___`, `L4: ___`, `L5: ___` (Tổng kế hoạch: `___`, đã quét: `___`).
- **Số frame có E5 đã xác minh:** `___ / ___` frame đã quét.
- **Phát hiện E5 nặng (`≤ 30 m`):** `___` *(chỉ cần `≥ 1` ca đã xác minh → bắt buộc **Rework**)*
- **Phát hiện E5 chính (`> 30` đến `50 m`):** `___`
- **Phát hiện chờ phân xử:** `___`

## 4. Quyết định lô & Căn cứ

- **Quyết định (khớp [docs/qc5.html](../docs/qc5.html)):** **`[Release / Hold / Rework]`**
- **Căn cứ số liệu (đối chiếu đủ 6 bước luật QC 5):**
  1. Lỗi nặng trong mẫu cuboid = `___`, E5 nặng trong lượt quét frame = `___`.
  2. Tính hợp lệ & khớp phạm vi 2 CSV: `___`.
  3. Hạn ngạch mẫu: `___` cuboid (`min_part = ___`, `traps = ___`).
  4. Tỷ lệ lỗi chính mẫu cuboid: `___ / ___ = ___%` (Wilson 95%: `___% – ___%`).
  5. Quét frame: `___ / ___` frame đã quét; ca chờ phân xử = `___`.
- **Hành động tiếp theo:** *(nếu Release: chốt bàn giao & sẵn sàng mở Gold; nếu Hold: xử lý ca chờ/bổ sung mẫu; nếu Rework: nêu rõ phần việc/frame và lỗi cần sửa lại)*.

## 5. Hiệu suất dây chuyền (tham khảo, mục 9.3)

- **Tổng số cuboid trong bộ v1 (`r2_L1..L5_K2.csv`):** `___` hộp (trong 30 m: trước `___` → sau `___`).
- **Tổng số phút gán & kiểm 2 vòng:** `___` phút → **Hiệu suất:** `___` cuboid/giờ.
