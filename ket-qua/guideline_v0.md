# Guideline v0 · Nhóm XeBayTestna (Day 24)

- **Phiên bản:** `v0` · **Chủ:** `Trinh` (Guideline Owner) · **Áp dụng:** Vòng 1 (T → K1 → K2).
- **Phạm vi:** 5 lớp cố định `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`; chỉ hộp có tâm cách cảm biến `√(x²+y²) ≤ 50 m`; cuboid **Shape** từng frame, không track.
- **Hướng hộp:** mặt trước của hộp là trục `+x` của hộp (mũi tên trong CVAT và `bev_viz.py`); `yaw` tính bằng rad.
- **Bảng 4.3 (`l × w × h`, m), dung sai `±15%`** (khớp `SIZES` trong `checks.py`): `Car` 3,8–5,3 × 1,7–2,1 × 1,4–2,1 · `Truck` 2,0–16,0 × 1,5–2,6 × 0,8–4,1 · `Bus` 10,0–18,5 × 2,5–3,1 × 3,0–3,5 · `Cyclist` 1,6–3,5 × 0,5–1,5 × 1,4–2,0 · `Pedestrian` 0,3–0,9 × 0,3–0,9 × 0,9–1,95.
- **Nhật ký:** mọi dòng `audit_log_r*.csv` ghi Rule ID ở đầu `ghi_chu` (vd. `R-XBT-01: đáy hở 0,45 m`).

## Quy tắc đo được

| Rule ID | Chủ đề | Quy tắc (tiêu chí đo được) | Mã lỗi khi vi phạm |
| --- | --- | --- | --- |
| `[R-XBT-01]` | Đáy chạm đường | Đáy hộp `z − h/2` cách mặt đường quanh hộp `≤ 0,30 m` (mục tiêu `≤ 0,20 m` để đạt điểm Gold). Sửa ở view **Side** bằng cách kéo **cả hộp**, không kéo riêng cạnh đáy. | `E2` |
| `[R-XBT-02]` | Hướng đầu xe | Mũi tên `+x` chỉ về đầu vật, xác nhận trên ảnh camera (đèn pha/đèn hậu, hướng mặt người), kể cả xe đỗ. Lệch `≤ 30°` là đạt. Xoay ở view **Top**. | `E1` |
| `[R-XBT-03]` | Thưa điểm | Chỉ gán hộp khi vật có `≥ 5` điểm LiDAR trong hộp **hoặc** thấy rõ trên camera và định được vị trí 3D. Hộp `< 5` điểm và không thấy vật trên camera → xóa. Vật đủ điều kiện mà chưa có hộp → thêm. | `E6` / `E5` |
| `[R-XBT-04]` | Che khuất | `occluded = 1` khi `≥ 20%` thân vật bị che; `occluded = 0` khi `< 15%`. Vùng `15–20%`: giữ giá trị đang có, ghi `occ-xam` trong `ghi_chu`, không ghi E8. Vật bị che vẫn giữ kích thước đủ theo Bảng 4.3, không cắt hộp theo phần điểm nhìn thấy. | `E8` / `E3` |
| `[R-XBT-05]` | Ranh giới Car / Truck / Bus (bán tải, van) | Bán tải và van có `l ≤ 5,3 m` **và** `h ≤ 2,1 m` → `Car`. Xe có thùng hàng kín tách khỏi cabin, **hoặc** `h > 2,1 m`, **hoặc** `l > 5,3 m` mà không chở khách → `Truck`. Xe chở khách nhiều hàng cửa sổ, `l ≥ 8,5 m` (10 m − 15%) → `Bus`. Minibus chở khách `< 8,5 m` → ghi ca chờ phân xử, tạm gán theo dải kích thước khớp. | `E4` (chính) |
| `[R-XBT-06]` | Ranh giới Pedestrian / Cyclist | Người đang ngồi trên xe đạp/xe máy → **một** hộp `Cyclist` bao cả người và xe. Người đứng, đi bộ hoặc dắt xe (không ngồi trên yên) → `Pedestrian`; xe dắt bên cạnh không gán hộp riêng. | `E4` (nặng) |
| `[R-XBT-07]` | Kích thước và tâm | Hộp bao trọn cụm điểm của vật ở cả view Top và Front; tâm hộp lệch tâm cụm điểm `≤ 0,30 m`. Hộp cắt thân vật → nới cạnh (view **Front**); hộp đủ cỡ nhưng sai chỗ → dời cả hộp. | `E3` / `E7` |

## Bảng mã lỗi chốt (theo mục 8.1, không thêm E9/E10)

| Mã | Lỗi | Cách nhận ra | Mức |
| --- | --- | --- | --- |
| `E1` | Sai hướng | Lệch `> 90°` (ngược đầu) → **nặng**; lệch `30°–90°` → **chính** | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy lơ lửng hoặc chìm `> 0,30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài, rộng hoặc cao lệch `> 15%` so với vật, hoặc ngoài Bảng 4.3 `±15%` | `chinh` |
| `E4` | Sai lớp | Nhầm Car/Truck, Bus/Truck → **chính**; `Pedestrian ↔ Cyclist` → **nặng** | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện (R-XBT-03) trong `50 m` không có hộp; `≤ 30 m` → **nặng**, `30–50 m` → **chính** | `nang` / `chinh` |
| `E6` | Hộp ma / trùng | Hộp không có vật thật (`< 5` điểm, trùng đất, tường, cây) hoặc hai hộp chồng nhau `IoU > 0,3` | `chinh` |
| `E7` | Lệch tâm | Kiểm mắt: tâm lệch cụm điểm `> 0,30 m`. Chấm Gold: cặp có BEV-IoU trong `[0,5; 0,7)` | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt trái R-XBT-04 (`≥ 20%` → 1, `< 15%` → 0) | `nhe` |

Ca không đủ bằng chứng để chọn quy tắc: ghi `cho-phan-xu` trong `ghi_chu`, báo `Trinh` để đưa vào `cr_form.csv`. Không sửa guideline bằng miệng.
