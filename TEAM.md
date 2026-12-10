# TEAM · Day 24

- Mã nhóm: XeBayTestna
- Lớp: K5-L23

Dùng bí danh hoặc mã vai (khớp hoàn toàn với `schedule.csv`, `schedule_r2.csv` và `audit_log_r*.csv`):

- `Quan` — Lead / Điều phối (Thành viên 1)
- `Trinh` — Guideline Owner (Thành viên 2)
- `Khanh` — Script Lead (Thành viên 3)
- `Phuc` — Audit Lead (Thành viên 4)
- `Dang` — QA Lead (Thành viên 5)

Điền lịch theo từng vòng. T là tác giả, K1 và K2 là hai người kiểm khác nhau. Thứ tự chạy `scripts/session.py`: `Quan Trinh Khanh Phuc Dang`.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | Quan | Trinh | Khanh | Khanh | Trinh |
| L2 | Trinh | Khanh | Phuc | Phuc | Khanh |
| L3 | Khanh | Phuc | Dang | Dang | Phuc |
| L4 | Phuc | Dang | Quan | Quan | Dang |
| L5 | Dang | Quan | Trinh | Trinh | Quan |

| Trách nhiệm | Thành viên |
| --- | --- |
| Điều phối lịch chuyền, đồng hồ, kiểm snapshot & `labkit` (Lead) | Quan |
| Guideline và mã lỗi | Trinh |
| Gom audit và snapshot | Phuc (Audit Lead) · Quan (soát snapshot) |
| Sprint script | Khanh (Script Lead) · Phuc (hỗ trợ code) |
| Nghiệm thu QC 5 | Dang (QA Lead) |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm (`member_report_v0.md`, `member_report_v1.md`).

| Thành viên | Việc đã làm (vòng 1) | Thay đổi sẽ thử ở vòng 2 |
| --- | --- | --- |
| Quan | Điều phối lịch chuyền (`session.py`, `labkit`), gán tác giả `L1` (`142` hộp), kiểm K1 `L5` và K2 `L4`. | Chạy cổng QC `checks.py` (`R_DAY`, `R_EGO`, `R_SIZE`) và hạ đáy view Side `≤ 0,20 m` trước khi xuất `r2_L1_T.csv` (giảm lỗi `T` từ `0,70` xuống `≤ 0,10/10 hộp`). |
| Trinh | Soạn `guideline_v0.md` (7 Rule ID), gán tác giả `L2` (`80` hộp), kiểm K1 `L1` và K2 `L5`, soạn `cr_form.csv` & `guideline_v1.md`. | Khi kiểm K1 phần `L5`, soi đáy `≤ 0,20 m` (`DX-01`) và đối chiếu cờ `R_DAY` để giảm lỗi bỏ lọt K1 từ `0,99` xuống `≤ 0,20/10 hộp`. |
| Khanh | Chốt `best_config.json` (giảm 51% chi phí sửa), viết & tinh chỉnh `checks.py` (8 luật), gán tác giả `L3`, kiểm K1 `L2` và K2 `L1`. | Bật cổng QC `checks.py` đầy đủ trên phần `L1` khi kiểm K1 để giảm lỗi bỏ lọt từ `0,50` xuống `≤ 0,10/10 hộp`. |
| Phuc | Quản lý repo fork, gán tác giả `L4`, kiểm K1 `L3` và K2 `L2`, gom `audit_log_r1.csv` (`99` dòng) và lập `member_report_v0.md`. | Soát khoảng hở đáy `≤ 0,20 m` ở view Side trên mọi hộp phần `L2` khi kiểm K1 để giảm lỗi bỏ lọt từ `0,78` xuống `≤ 0,15/10 hộp`. |
| Dang | Gán tác giả `L5` (`61` hộp), kiểm K1 `L4` và K2 `L3`, phụ soi `bev_viz.py` và chuẩn bị lấy mẫu QC 5. | Áp dụng checklist đáy `≤ 0,20 m` và cổng QC trên phần `L3` khi kiểm K1 để giảm lỗi bỏ lọt từ `1,53` xuống `≤ 0,25/10 hộp`. |
