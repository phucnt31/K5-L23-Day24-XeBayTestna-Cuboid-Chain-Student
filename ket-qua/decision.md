# Quyết định nghiệm thu lô · Phiếu QC 5 (Day 24)

## 1. Thông tin lô đã khóa (bản nhãn `v1`)

- **Mã lô & nhóm:** `DAY24-XeBayTestna-V1`
- **Task CVAT các phần việc:** `L1: #5`, `L2: #42`, `L3: #27`, `L4: #94`, `L5: #81`
- **Bộ snapshot v1 đã khóa:** `ket-qua/snapshots/r2_L1_K2.csv` … `ket-qua/snapshots/r2_L5_K2.csv` (`386` cuboid trong `≤ 50 m`)
- **Mã băm SHA256 bộ 5 snapshot v1:** `72b43f2c8d5615496be1b88f2547ab2f83572832410fbc96e2549a4f26bb90dd`
- **Phiên bản guideline:** `ket-qua/guideline_v1.md` (`DX-01`, `DX-02`, `DX-03` đã duyệt)
- **Tổng số frame trong lô:** `30` frame (`L1`–`L5`, `6` frame/phần việc)
- **Seed bốc mẫu phân tầng QC 5:** `242026`
- **Người ký (QA Lead) & thời điểm:** `Dang` · `2026-12-10 18:50 (UTC+7)`
- **Đã đối chiếu đúng phiên bản và phạm vi cho các phát hiện:** `Đã đối chiếu` (`scope = yes`, `logs = yes`)

## 2. Tổng hợp mẫu cuboid (`ket-qua/qc5.csv`)

| Chỉ số | Yêu cầu tối thiểu | Thực tế | Đạt? |
| --- | --- | ---: | :---: |
| Số cuboid duy nhất đã kiểm (`≤ 50 m`) | `≥ 60` | **`65`** | Đạt |
| Số cuboid ở phần việc ít mẫu nhất (`L1`–`L5`) | `≥ 10` | **`13`** (đều cả `L1`–`L5`) | Đạt |
| Số cuboid trong frame khó/bẫy (`s01f58, s05f44, s05f40, s05f00, s02f47`) | `≥ 6` | **`24`** | Đạt |
| Độ phủ `Truck`/`Bus` và dải `30–50 m` | Có / N/A | **Đủ** (`Truck`/`Bus` + dải `30–50 m`) | Đạt |
| Lỗi nặng (`muc = nang`) | `0` | **`0`** | Đạt |
| Lỗi chính (`muc = chinh`) | `≤ 5%` (`20 × major ≤ n`) | **`2 / 65` (`3,08%`)** | Đạt |
| Khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính | *(tính theo `docs/qc5.html`)* | **`0,8% – 10,5%`** | Tham chiếu |
| Lỗi nhẹ (`muc = nhe`) | — | **`0`** | — |
| Cuboid chờ phân xử (`ambiguous_pending = yes`) | `0` | **`0`** | Đạt |

- **Phân bổ mẫu theo phần việc:** `L1: 13`, `L2: 13`, `L3: 13`, `L4: 13`, `L5: 13` (tổng `65` cuboid duy nhất).
- **2 phát hiện lỗi chính trong mẫu:**
  - `QC-13` (`L1 / s04f57 / #1046`, `Pedestrian`, `19,8 m`): `E2` chính — đáy lệch `+1,34 m` so với `g = −1,87 m` (nhưng chưa hạ tự động do cụm điểm nâng cao khỏi mặt đường — cần xác minh thêm trên camera nếu rework).
  - `QC-16` (`L2 / s01f51 / #6731`, `Car`, `36,5 m`): `E2` chính — đáy lệch `+1,05 m` so với `g = −1,88 m` (cùng nhóm dốc/nền cao).

## 3. Tổng hợp quét frame tìm E5 (`ket-qua/qc5-frames.csv`)

- **Danh sách `10` frame quét (`2` frame/phần việc, ưu tiên frame thưa nhất + frame dày/khó nhất):**
  - `L1`: `s03f28`, `s01f58` | `L2`: `s02f58`, `s05f44` | `L3`: `s02f44`, `s03f13` | `L4`: `s05f20`, `s03f14` | `L5`: `s05f53`, `s04f06`
- **Số frame đã quét / kế hoạch:** **`10 / 10`** (`≥ 1` frame mỗi phần việc: **Có**).
- **Số frame có E5 đã xác minh:** **`0 / 10`** frame đã quét.
- **Phát hiện E5 nặng (`≤ 30 m`):** **`0`** · **E5 chính (`> 30` đến `50 m`):** **`0`** · **Chờ phân xử:** **`0`**.

## 4. Quyết định lô & Căn cứ (khớp thuật toán `docs/qc5.html`)

- **Quyết định chính thức:** **`RELEASE`**
- **Đối chiếu lần lượt 6 bước luật QC 5:**
  1. Lỗi nặng trong mẫu cuboid = `0`, E5 nặng trong lượt quét frame = `0` → không Rework.
  2. Hai CSV khớp phạm vi, không trùng ID, đủ bằng chứng (`scope = yes`, `logs = yes`) → không Hold.
  3. Đủ hạn ngạch mẫu cuboid: `65 ≥ 60`, `minPart = 13 ≥ 10`, `traps = 24 ≥ 6`, đủ `Truck`/`Bus` và dải `30–50 m` → không Hold.
  4. Tỷ lệ lỗi chính trong mẫu = `2 / 65 = 3,08% ≤ 5%` (`20 × 2 = 40 ≤ 65`) → không Rework.
  5. Quét đủ `10/10` frame (`2` frame/phần việc), `0` ca chờ phân xử ở cả hai nhật ký → không Hold.
  6. Đạt đủ mọi điều kiện → **`Release`**.
- **Lưu ý thống kê & hành động kế tiếp:** Với mẫu `n = 65`, tỷ lệ `2/65 (3,08%)` có khoảng tin cậy Wilson 95% là **`0,8%–10,5%`** (cận trên vẫn vượt `5%` do cỡ mẫu nhỏ). Lô đủ điều kiện ký **Release** theo quy ước QC 5 để bàn giao và đối chiếu Gold; khuyến nghị kiểm trực quan 2 ca `s04f57 #1046` và `s01f51 #6731` khi mở CVAT.

## 5. Hiệu suất dây chuyền (tham khảo, mục 9.3)

- **Tổng số cuboid bản v1 (`r2_L1..L5_K2.csv`, `≤ 50 m`):** **`386`** hộp (`Car: 304`, `Cyclist: 53`, `Pedestrian: 18`, `Truck: 6`, `Bus: 5`).
- **Số hộp trong bán kính `≤ 30 m`:** giảm từ **`418`** hộp (`r0` pre-label gốc) xuống **`277`** hộp (`v1` sau dọn hộp ma/nhiễu — giảm `141` hộp).
- **Tổng thời gian gán & kiểm 2 vòng:** `45` phút (Vòng 1) + `40` phút (Vòng 2) = **`85` phút** → **Hiệu suất:** `386 × 60 / 85 =` **`272,5` cuboid/giờ** (trung bình **`54,5` cuboid/giờ/thành viên**).
