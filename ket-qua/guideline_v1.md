# Guideline v1 · Nhóm XeBayTestna (Day 24)

- **Phiên bản:** `v1` (cập nhật từ `v0` lúc phút 145–150, áp dụng cho Vòng 2 và QC 5).
- **Nguyên tắc:** Chỉ áp dụng các đề xuất có trạng thái `da_duyet` trong `cr_form.csv` và Đơn đổi yêu cầu chính thức của Coach. Các đề xuất `cho_duyet` giữ nguyên quy tắc `v0` và đánh dấu `ambiguous_pending=yes` nếu rơi vào mẫu QC 5.

## Changelog v0 → v1 (gắn mã đề xuất đã duyệt)

| Mã đề xuất (`cr_form.csv`) | Rule ID bị ảnh hưởng | Thay đổi cụ thể | Người duyệt |
| --- | --- | --- | --- |
| `ĐX-01` | `[R-XBT-__]` | *(điền nội dung thay đổi đã duyệt)* | *(Coach)* |
| `ĐX-__` *(Đơn A/B)* | `[R-XBT-__]` | *(điền nội dung Đơn đổi yêu cầu của Coach ở phút 145)* | *(Coach)* |

## Quy tắc hiện hành v1

*(Sao chép lại bảng 6 Rule ID từ `guideline_v0.md` và cập nhật đúng các dòng nằm trong Changelog ở trên, ghi rõ ngưỡng đo mới.)*

| Rule ID | Chủ đề | Quy tắc v1 (tiêu chí đo được) |
| --- | --- | --- |
| `[R-XBT-01]` | Đáy chạm đường (`E2`) | *(giữ nguyên hoặc cập nhật theo ĐX đã duyệt)* |
| `[R-XBT-02]` | Hướng đầu xe (`E1`) | *(giữ nguyên hoặc cập nhật theo ĐX đã duyệt)* |
| `[R-XBT-03]` | Thưa điểm & phạm vi (`E5`/`E6`) | *(giữ nguyên hoặc cập nhật theo Đơn A nếu áp dụng phạm vi 30 m)* |
| `[R-XBT-04]` | Che khuất (`E8` & kích thước) | *(giữ nguyên hoặc cập nhật dung sai ±5%/±10% nếu Đơn A)* |
| `[R-XBT-05]` | Ranh giới Car / Truck / Bus (`E4`) | *(giữ nguyên hoặc cập nhật theo ĐX đã duyệt)* |
| `[R-XBT-06]` | Ranh giới Pedestrian / Cyclist (`E4`) | *(giữ nguyên hoặc cập nhật tách 2 hộp nếu Đơn B)* |

## Bảng mã lỗi v1

*(Giữ nguyên bảng E1–E8 từ v0; ghi rõ nếu có cập nhật ngưỡng hoặc bổ sung E9/E10 đã duyệt.)*
