# Guideline v0 · Nhóm XeBayTestna (Day 24)

- **Phiên bản:** `v0` · **Phạm vi:** 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`), bán kính ngang `≤ 50 m` theo tâm hộp, chế độ **Shape** (không gán track).
- **Hệ trục VF:** `x` trái, `y` sau, `z` lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (rad).
- **Dải kích thước chuẩn (Bảng 4.3, `l × w × h`, m; dung sai `±15%`):**
  - `Car`: `3.8–5.3 × 1.7–2.1 × 1.4–2.1` | `Truck`: `2.0–16.0 × 1.5–2.6 × 0.8–4.1` | `Bus`: `10.0–18.5 × 2.5–3.1 × 3.0–3.5`
  - `Cyclist`: `1.6–3.5 × 0.5–1.5 × 1.4–2.0` | `Pedestrian`: `0.3–0.9 × 0.3–0.9 × 0.9–1.95`

## Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Quy tắc áp dụng (tiêu chí đo được) |
| --- | --- | --- |
| `[R-XBT-01]` | **Đáy chạm đường (`E2`)** | Đáy cuboid (`z - h/2`) phải chạm hàng điểm mặt đường xung quanh; sai lệch tuyệt đối `|đáy - z_đất| ≤ 0,30 m` (mục tiêu gold `≤ 0,20 m`). Khi chỉnh ở view Side, kéo **cả hộp**, không kéo riêng cạnh đáy. |
| `[R-XBT-02]` | **Hướng đầu xe (`E1`)** | Mũi tên `+x` của cuboid phải chỉ về **đầu vật** (đối chiếu đèn pha/đèn hậu và tư thế người trên ảnh camera, kể cả xe đỗ). Sai góc `≤ 30°`; lệch `30°–90°` là `E1` mức **chính**, lệch `> 90°` (ngược đầu) là `E1` mức **nặng**. |
| `[R-XBT-03]` | **Thưa điểm & phạm vi (`E5`/`E6`)** | Chỉ gán hộp cho vật thật trong `≤ 50 m` có `≥ 5` điểm LiDAR (hoặc thấy rõ hình khối trên camera và xác định được vị trí 3D). Xóa ngay hộp không có cụm điểm vật thật (`< 5` điểm, trùng mặt đường/tường/cây). |
| `[R-XBT-04]` | **Che khuất (`E8` & kích thước)** | Bật `occluded=1` khi `≥ 15–20%` thân vật bị che khuất trên camera/LiDAR; tắt `occluded=0` khi thấy trọn vẹn. Với vật bị che 1 phần, giữ kích thước chuẩn theo Bảng 4.3 (`±15%`), không cắt cụt hộp theo phần điểm nhìn thấy. |
| `[R-XBT-05]` | **Ranh giới Car / Truck / Bus (`E4`)** | Xe con, sedan, SUV, MPV, bán tải/van chở người cỡ nhỏ (`l ≤ 5,3 m`, `h ≤ 2,1 m`) → `Car`. Xe tải có thùng hàng riêng, bán tải thùng cao/chở hàng chuyên dụng hoặc tải nhẹ (`h > 2,1 m` hoặc có thùng tách khoang) → `Truck`. Xe khách chở người thân dài `≥ 10 m` → `Bus`. |
| `[R-XBT-06]` | **Ranh giới Pedestrian / Cyclist (`E4`)** | Người đang ngồi hoặc điều khiển xe đạp/xe máy (2 bánh di chuyển cùng người) gán **1 hộp `Cyclist`** bao cả người và xe. Người đi bộ đứng/dắt xe không ngồi trên yên → `Pedestrian`. Nhầm `Pedestrian ↔ Cyclist` luôn là mức **nặng**. |

## Bảng mã lỗi chốt (E1–E8)

| Mã | Tên lỗi | Tiêu chí nhận biết | Mức mặc định |
| --- | --- | --- | --- |
| `E1` | Sai hướng | Lệch `> 90°` (ngược đầu) = **nặng**; lệch `30°–90°` = **chính** | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Khoảng hở hoặc chìm `> 0,30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài/rộng/cao lệch `> 15%` so với vật hoặc ngoài Bảng 4.3 | `chinh` |
| `E4` | Sai lớp | Nhầm giữa 5 lớp (`Pedestrian ↔ Cyclist` là **nặng**) | `nang` / `chinh` |
| `E5` | Thiếu vật | Bỏ sót vật đủ điều kiện trong `≤ 50 m` (`≤ 30 m` = **nặng**) | `nang` / `chinh` |
| `E6` | Hộp ma / trùng | Không có vật thật (`< 5` điểm, mặt đất/tường/cây) hoặc 2 hộp trùng `IoU > 0,3` | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch cụm điểm `> 0,30 m` (so gold: `BEV-IoU ∈ [0,5; 0,7)`) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%` | `nhe` |
