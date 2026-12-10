# Phiên làm việc · Day 24

- **Mã nhóm:** XeBayTestna
- **Lớp:** K5-L23
- **Nguồn dữ liệu:** `Data-VF` (`sequence_01` – `sequence_05`, 300 frame)
- **SEED:** Không áp dụng (Coach cho chọn ngẫu nhiên 30 frame, lấy đều 6 frame/sequence rồi xáo trộn)
- **SHA256 danh sách frame (`local/frames.txt`):** `070564f949e51d2f550cd06a634138696471a811beb6d03e11f24543f6342f14`
- **Cấu hình PointPillars chung (`best_config.json`):** `ket-qua/best_config.json` (`score_thr=0.5`, `min_points=10`; xem `ket-qua/pp_compare_summary.md`, SHA256: `0f8b2f468c9c88b37a5574be44075a7da6a39cc41d19ec66dbba4eda8626a3e0`)

## Thành viên và vai phụ trách

| STT | Bí danh | Vai phụ trách cố định |
| :---: | --- | --- |
| 1 | `Quan` | Lead · Điều phối lịch chuyền, đồng hồ, soát snapshot & `labkit` |
| 2 | `Trinh` | Guideline Owner (`guideline_v0.md`, `cr_form.csv`, `guideline_v1.md`) |
| 3 | `Khanh` | Script Lead (`checks.py`, `script_eval`, `script_report.md`) |
| 4 | `Phuc` | Audit Lead (`audit_log_r1/r2.csv`, `member_report_v0/v1.md`) |
| 5 | `Dang` | QA Lead (QC 5: `qc5.csv`, `qc5-frames.csv`, `decision.md` / `qc5.pdf`) |

## Lịch chuyền Vòng 1 (`ket-qua/schedule.csv`)

| Phần việc | 6 frame được giao | Tác giả (T) | K1 vòng 1 | K2 vòng 1 | CVAT Task ID |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s03f28 s03f09 s04f57 s04f00 s02f36 s01f58` | `Quan` | `Trinh` | `Khanh` | 5 |
| `L2` | `s01f52 s01f59 s05f44 s02f03 s01f51 s02f58` | `Trinh` | `Khanh` | `Phuc` | 42 |
| `L3` | `s03f13 s02f44 s01f12 s03f16 s05f40 s05f38` | `Khanh` | `Phuc` | `Dang` | 27 |
| `L4` | `s05f20 s02f02 s03f14 s01f47 s05f00 s04f13` | `Phuc` | `Dang` | `Quan` | 94 |
| `L5` | `s05f53 s02f47 s04f38 s04f42 s04f06 s03f05` | `Dang` | `Quan` | `Trinh` | 81 |

## Lịch chuyền Vòng 2 (`ket-qua/schedule_r2.csv`)

- **Đơn đổi yêu cầu (phút 145):** Coach không công bố Đơn A/B; áp dụng `guideline_v1.md` (`DX-01`, `DX-02`, `DX-03` đã duyệt) và bật cổng QC `ket-qua/checks.py` (8 luật).
- **Quy tắc đổi lượt:** Giữ nguyên tác giả `T` và 6 frame mỗi phần việc, **đổi chỗ `K1 ↔ K2`** bằng `python scripts/session.py local/frames.txt Quan Trinh Khanh Phuc Dang --round 2 --out ket-qua/schedule_r2.csv`.

| Phần việc | 6 frame được giao | Tác giả (T) | K1 vòng 2 | K2 vòng 2 | CVAT Task ID |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s03f28 s03f09 s04f57 s04f00 s02f36 s01f58` | `Quan` | `Khanh` | `Trinh` | 5 |
| `L2` | `s01f52 s01f59 s05f44 s02f03 s01f51 s02f58` | `Trinh` | `Phuc` | `Khanh` | 42 |
| `L3` | `s03f13 s02f44 s01f12 s03f16 s05f40 s05f38` | `Khanh` | `Dang` | `Phuc` | 27 |
| `L4` | `s05f20 s02f02 s03f14 s01f47 s05f00 s04f13` | `Phuc` | `Quan` | `Dang` | 94 |
| `L5` | `s05f53 s02f47 s04f38 s04f42 s04f06 s03f05` | `Dang` | `Trinh` | `Quan` | 81 |
