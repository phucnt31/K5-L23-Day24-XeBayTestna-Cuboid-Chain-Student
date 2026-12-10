# Báo cáo điểm yếu v0 · Nhóm XeBayTestna

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`99` dòng: `63` dòng lượt 2 + `36` dòng lượt 3; đối chiếu `ket-qua/audit_report_r1.json`).
- **Tổng số hộp sau Lượt 1 (`r1_L1..L5_T.csv`):** `393` cuboid (`L1: 142`, `L2: 80`, `L3: 51`, `L4: 59`, `L5: 61`).
- **Phân bổ nguồn lỗi Vòng 1:** `19` lỗi do tác giả (`nguon_loi = T`), `80` lỗi thừa hưởng từ pre-label (`nguon_loi = PL`), `0` lỗi do K1 gây thêm (`nguon_loi = K1`).
- **Phụ trách:** `Phuc` (Audit Lead).

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = T`, khớp `audit_report_r1.json`)

| Tác giả | Phần việc | Tổng hộp (`r1_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi (`T`) | Lỗi `T` / 10 hộp | Lỗi thừa hưởng `PL` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L1 | 142 | 0 | 9 | 1 | 0 | 0 | 0 | 0 | 0 | **10** | 0,70 | 47 (`38 E2, 7 E6, 2 E3`) |
| `Trinh` | L2 | 80 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | **3** | 0,38 | 7 (`4 E2, 3 E3`) |
| `Khanh` | L3 | 51 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | **2** | 0,39 | 7 (`7 E2`) |
| `Phuc` | L4 | 59 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | **2** | 0,34 | 11 (`11 E2`) |
| `Dang` | L5 | 61 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | **2** | 0,33 | 8 (`8 E2`) |
| **Tổng** | **L1–L5** | **393** | **0** | **13** | **4** | **2** | **0** | **0** | **0** | **0** | **19** | **0,48** | **80** |

*(Số liệu khớp hoàn toàn từng ô với `ket-qua/audit_report_r1.json`: tổng `loi_tac_gia = 19` và `loi_con_ton_sau_k1 = 36`.)*

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm K1 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & lỗi K1 gây thêm (`nguon_loi = K1`)

| Người kiểm K1 | Phần việc kiểm (V1) | Số hộp kiểm (`r1_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Bỏ lọt / 10 hộp | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Quan` | L5 | 61 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | **5** | 0,82 | 0 |
| `Trinh` | L1 | 142 | 0 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | **14** | 0,99 | 0 |
| `Khanh` | L2 | 80 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | **4** | 0,50 | 0 |
| `Phuc` | L3 | 51 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | **4** | 0,78 | 0 |
| `Dang` | L4 | 59 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | **9** | 1,53 | 0 |
| **Tổng** | **L1–L5** | **393** | **0** | **35** | **1** | **0** | **0** | **0** | **0** | **0** | **36** | **0,92** | **0** |

## Mỗi người một điểm yếu, một hành động và mục tiêu Vòng 2

*(Chốt trước Vòng 2 cho đủ 5 thành viên; Vòng 2 đo lại trên đúng cùng định nghĩa, đơn vị `lỗi / 10 hộp` và cơ sở so sánh.)*

| Thành viên | Điểm yếu cụ thể (có số liệu V1) | Hành động đo được ở Vòng 2 | Chỉ số V1 | Mục tiêu V2 |
| --- | --- | --- | ---: | ---: |
| `Quan` | Tác giả `L1` phát sinh `10` lỗi tự tạo (`9 E2, 1 E3` trên `142` hộp = `0,70 lỗi/10 hộp`), tập trung vào đáy hộp chưa hạ sát mặt đường. | Trước khi lưu `r2_L1_T.csv`, chạy cổng QC `checks.py` (`R_DAY`, `R_EGO`, `R_SIZE`) và hạ cả hộp ở view Side để `|đáy − g| ≤ 0,20 m` trên `100%` hộp mặt đường sạch. | `0,70` lỗi `T` / 10 hộp | `≤ 0,10` lỗi `T` / 10 hộp |
| `Trinh` | Khi kiểm K1 phần `L1` (`142` hộp) bỏ lọt `14` lỗi `E2` ở dải `0,23–0,35 m` (`0,99 lỗi bỏ lọt/10 hộp`). | Khi kiểm K1 phần `L5` ở Vòng 2, đối chiếu `z − h/2` với `ground_z` theo ngưỡng `≤ 0,20 m` (`DX-01`) và kiểm toàn bộ cờ `R_DAY` trước khi xuất `K1`. | `0,99` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,20` lỗi bỏ lọt K1 / 10 hộp |
| `Khanh` | Khi kiểm K1 phần `L2` (`80` hộp) bỏ lọt `4` lỗi (`3 E2, 1 E3` trên `s05f44 #6839`, tỷ lệ `0,50 lỗi bỏ lọt/10 hộp`). | Khi kiểm K1 phần `L1` ở Vòng 2, chạy `checks.py` làm cổng QC bắt buộc và kiểm tra đủ cả kích thước Bảng 4.3 (`R_SIZE`) lẫn độ cao đáy `≤ 0,20 m`. | `0,50` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,10` lỗi bỏ lọt K1 / 10 hộp |
| `Phuc` | Khi kiểm K1 phần `L3` (`51` hộp) bỏ lọt `4` lỗi `E2` ở dải `0,23–0,35 m` (`0,78 lỗi bỏ lọt/10 hộp`). | Khi kiểm K1 phần `L2` ở Vòng 2, soát view Side mọi hộp có khoảng hở `> 0,20 m` và đối chiếu cờ `R_DAY` trước khi chuyển cho K2. | `0,78` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,15` lỗi bỏ lọt K1 / 10 hộp |
| `Dang` | Khi kiểm K1 phần `L4` (`59` hộp) bỏ lọt `9` lỗi `E2` (`1,53 lỗi bỏ lọt/10 hộp`). | Khi kiểm K1 phần `L3` ở Vòng 2, dùng checklist đáy `≤ 0,20 m` theo `DX-01` và chạy cổng QC `checks.py` trước khi xuất `r2_L3_K1.csv`. | `1,53` lỗi bỏ lọt K1 / 10 hộp | `≤ 0,25` lỗi bỏ lọt K1 / 10 hộp |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần V1 | Tỷ trọng | Quy tắc v0 liên quan | Mã đề xuất | Trạng thái |
| --- | ---: | ---: | --- | --- | --- |
| `E2` | 81 | 81,8% | `[R-XBT-01]` | `DX-01` | `da_duyet` |
| `E6` | 7 | 7,1% | `[R-XBT-03]` | `DX-02` | `da_duyet` |
| `E4` | 2 | 2,0% | `[R-XBT-05]` | `DX-03` | `da_duyet` |
| `E7` / `E1` *(cờ nhầm script)* | 41 cờ | — | `[R-XBT-07]` | `DX-04` | `cho_duyet` |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và thao tác gán/kiểm, **không dùng để xếp hạng thành viên**.
