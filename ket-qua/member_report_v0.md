# Báo cáo điểm yếu v0 · Nhóm XeBayTestna

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`___` dòng, `___` lỗi tìm thấy sau lượt 3; đối chiếu `ket-qua/audit_report_r1.json`).
- **Phụ trách:** `Phuc` (Audit Lead).

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = T`)

| Tác giả | Phần việc | Tổng hộp (`r1_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Lỗi / 10 hộp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L1 | | | | | | | | | | | |
| `Trinh` | L2 | | | | | | | | | | | |
| `Khanh` | L3 | | | | | | | | | | | |
| `Phuc` | L4 | | | | | | | | | | | |
| `Dang` | L5 | | | | | | | | | | | |
| **Tổng** | **L1–L5** | | | | | | | | | | | |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm K1 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & lỗi K1 gây thêm (`nguon_loi = K1`)

| Người kiểm K1 | Phần việc kiểm (V1) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L5 | | | | | | | | | | |
| `Trinh` | L1 | | | | | | | | | | |
| `Khanh` | L2 | | | | | | | | | | |
| `Phuc` | L3 | | | | | | | | | | |
| `Dang` | L4 | | | | | | | | | | |
| **Tổng** | **L1–L5** | | | | | | | | | | |

## Mỗi người một điểm yếu, một hành động và mục tiêu Vòng 2

*(Bắt buộc chốt trước Vòng 2 cho **đủ cả 5 người**; dùng cùng định nghĩa, đơn vị và cơ sở so sánh ở Vòng 2 — ví dụ số lỗi/10 hộp; mục tiêu phải khác số Vòng 1.)*

| Thành viên | Điểm yếu cụ thể (có số) | Hành động đo được ở Vòng 2 | Chỉ số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | --- | --- |
| `Quan` | *(VD: E2 chiếm x/y lỗi phần L1, z lỗi/10 hộp)* | *(thao tác cụ thể trước khi lưu)* | `___ lỗi / 10 hộp` | `___ lỗi / 10 hộp` |
| `Trinh` | *(ghi mã lỗi + số liệu)* | *(thao tác cụ thể)* | `___` | `___` |
| `Khanh` | *(ghi mã lỗi + số liệu)* | *(thao tác cụ thể)* | `___` | `___` |
| `Phuc` | *(ghi mã lỗi + số liệu)* | *(thao tác cụ thể)* | `___` | `___` |
| `Dang` | *(ghi mã lỗi + số liệu)* | *(thao tác cụ thể)* | `___` | `___` |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`cr_form.csv`)

| Mã lỗi | Số lần (Vòng 1) | Quy tắc v0 liên quan | Mã đề xuất (`cr_form.csv`) | Trạng thái |
| --- | ---: | --- | --- | --- |
| `E_` | | `[R-XBT-__]` | `ĐX-01` | |
| `E_` | | `[R-XBT-__]` | `ĐX-02` | |
| `E_` | | `[R-XBT-__]` | `ĐX-03` | |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và thao tác gán/kiểm, **không dùng để xếp hạng thành viên**.
