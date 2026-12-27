# Thí nghiệm

Tài liệu này mô tả cách làm; kết quả nằm ở các file sinh tự động:

| Nhóm | Nội dung | Kết quả |
|---|---|---|
| E0–E5, E7 | thiết kế mạng, lỗi (vòng hở, SimPy và vcan0) | `docs/results.md`, `report/tables/criteria_*.csv` |
| E8, E9 | anomaly có nhãn và bộ phát hiện cửa sổ 100 ms | `docs/results.md`, `report/tables/detector_eval.csv` |
| N1–N4 | AEB dưới tấn công, vòng kín | `docs/results_closed_loop.md`, `report/tables/N*.csv` |

## Tái lập

```
make setup                 # uv sync --extra carla --extra parquet
make experiments           # SimPy: budget -> E0..E5, E7, E8 (60 s x 5 seed, cache) -> summary -> E9 -> tiêu chí
make experiments-online    # cần vcan0 đã bật (sudo scripts/setup_vcan.sh); ~7 phút (gồm E8 online)
make experiments-loop      # vòng kín N1-N4, không cần vcan0; ~1 giờ trên 6 nhân (LOOP_JOBS=6)
```

- `make budget` → `results/budget/aeb_budget.json` (budget end-to-end chuỗi AEB).
- `make experiments` chạy mọi `config/experiments/E*.yaml` song song (`JOBS=4`), bỏ qua run đã có
  `metrics.json` (thêm `--force` khi gọi `python -m canav.experiments.run` để chạy lại). Thời gian
  đo trên máy dự án: 2 phút 51 giây cho 225 run.
- Kết quả: `results/<E>/<seed>-<hash>/{metrics.json, config.yaml[, can.log, errors.jsonl,
  frames.jsonl]}`, `results/summary.parquet` (một dòng mỗi run × message),
  `report/tables/criteria_summary.csv`, `report/tables/criteria_variants.csv`.
- Trace: E0 giữ `frames.jsonl` mọi seed (E9 huấn luyện trên đó); các thí nghiệm khác chỉ giữ
  `can.log` + `errors.jsonl` của seed đầu (`traces: first`) để tiết kiệm đĩa.
- Online: `scripts/run_online_experiments.py` → `results/online_exp/{E0, E7_drop5_control,
  E7_silent_control}` (sim2d trên vcan0, có gateway); `--carla` thêm `E0_carla`.

## Định dạng cấu hình

`base:` (gộp sâu một YAML khác, ở đây luôn là E0), `network:` (matrix, ID scheme và các khóa biến
thể), `sim:` (`SimConfig`), `traces:`, `sweep:` (đường dẫn có dấu chấm → danh sách giá trị, tích
Descartes; phần tử danh sách theo chỉ số, ví dụ `sim.faults.0.drop_prob`). `run_id = seed<N>-<hash
cấu hình đã giải>`.

Khóa biến thể mạng (`canav.experiments.variants`, áp theo thứ tự):

| Khóa | Ý nghĩa |
|---|---|
| `period_factor` | nhân mọi chu kỳ; D = T mặc định cũng nhân theo, budget từng hop của chuỗi AEB thì không |
| `dlc` | đặt DLC mọi message định kỳ (chỉ ảnh hưởng độ dài frame; payload không mô phỏng) |
| `target_load` | thêm message tổng hợp tới tải lý thuyết (worst-case) mục tiêu |
| `deadlines` | D chuỗi AEB từ `config/experiments/aeb_budget.yaml` (cùng số với `aeb_budget.json`) |
| `topology` | 2 bus nối bằng gateway (E5) |

## Thí nghiệm

| | Biến | Ghi chú lựa chọn |
|---|---|---|
| E0 | baseline 500 kbit/s, `safety_first` | 5 seed, offset ngẫu nhiên theo node; thời gian thực thi Control/AEB 1 ms, Planning 5 ms là **giả định** |
| E1 | bitrate 125/250/500/1000 kbit/s | |
| E2 | hệ số chu kỳ ×0.5/×1/×2 × DLC 4/8 | DLC áp cho mọi message định kỳ |
| E3 | `safety_first`/`naive` × tải 30/60/90 % | tải đạt bằng message tổng hợp của E4 |
| E4 | tải 30/50/70/80/90/100/110 % | xem "Tải tổng hợp" |
| E5 | độ trễ gateway 0.1/0.5/1 ms × vị trí AEB (chassis/ADAS) | Chassis: ChassisSensors, Control, 2 actuator, AEB; ADAS: Perception, Planning, BodyHMI, GNSS (chọn: GNSS chỉ cấp cho Planning) |
| E7_drop | drop 1/5/10 % tại mọi node | chọn |
| E7_delay | trễ thêm 1/2/5/10/20 ms tại mọi node | chọn: từ 1/10 tới 2 lần chu kỳ ngắn nhất (10 ms) |
| E7_error | xác suất lỗi mỗi lần truyền 0.001…0.2 tại mọi node | chọn quanh ngưỡng trôi TEC p = 1/9 (+8 mỗi lỗi, −1 mỗi lần thành công) |

### Tải tổng hợp (chọn)
- Frame 8 byte, chu kỳ 10 ms, mỗi message một node riêng (offset ngẫu nhiên độc lập); message cuối
  có chu kỳ dài hơn để tải lý thuyết đạt đúng mục tiêu (sai số < 1e-5).
- ID chia đều trên các ID 11 bit còn trống trong [0x011, 0x7FF], nên đan xen với lưu lượng thật ở
  mọi ID scheme (không phải trường hợp tốt nhất hay xấu nhất); không bao giờ cao hơn AEB 0x010.
- Message tổng hợp có D = T = 10 ms. Vì vậy câu hỏi "tải cao nhất mà mọi deadline đạt" của E4 phụ
  thuộc chính các message tổng hợp ưu tiên thấp; criteria có thêm một dòng chỉ xét message thật.

### Hai bus (E5)
- Message có receiver ở bus kia được gateway (`busmodel.Gateway`, store-and-forward) chép sang;
  bản sao giữ `origin_ts`, gửi bởi node Gateway trên bus đích.
- Lý thuyết: bản sao có jitter phát = độ trễ gateway + (R − C) của message nguồn; lặp tới điểm bất
  động vì hai bus chép sang nhau. Metrics: khóa `0x300@chassis` cho bản sao.

## Tiêu chí (`canav.analysis.criteria`)

Mỗi biến thể được xét trên mọi seed (một seed trượt là biến thể trượt):
- **theory_ok**: mọi message định kỳ (cả tổng hợp, cả bản sao) có WCRT hữu hạn và WCRT ≤ D.
- **sim_ok**: mọi message có R_max ≤ D và không instance nào bị ghi đè (ghi đè nghĩa là instance trước
  chưa gửi được trước lần phát kế tiếp, tức R > T ≥ D).
- **Chuỗi AEB**: ObjectList_k và AEB_BrakeRequest (cả bản sao) đạt hai điều trên, và e2e mô phỏng
  của chuỗi (AEB_BrakeRequest trên bus − origin cảm biến mới nhất) ≤ (0.6 + 0.2) × L_max ở tốc độ
  thiết kế (chọn: phần 20 % của ECU phanh không nằm trong e2e mô phỏng).
- **Budget** (`results/budget/aeb_budget.json`): L_max(v) = TTC − v/(2a), TTC và a = `decel_req`
  từ `ecu_params.yaml`; chia 60/20/20 % (giảng viên); phần mạng chia đều 2 hop (chọn); D mỗi hop chặn
  ở T (chọn). Tốc độ thiết kế 60 km/h (chọn: đầu trên dải quét giảng viên đề nghị).
- E4: tải cao nhất đạt mọi deadline.
- E2E: sim — số instance mất nằm giữa hai frame nhận được (đếm chính xác theo số thứ tự)
  so với số khoảng trống counter; online — số chuỗi drop của Control so với `counter_err` ở
  actuator; Control im lặng → thời gian tới safe state > 3 chu kỳ.

## Giới hạn của phép đo

- **e2e theo origin mới nhất** (cột `e2e` của `metrics.json`) không thấy mất frame: 8 frame ObjectList cùng một
  mốc phát, mất 1 frame thì vẫn còn origin mới từ 7 frame kia. Vì vậy E7_drop không làm tiêu chí chuỗi AEB trượt.
  `canav.analysis.chain` đo lại theo định nghĩa của Günzel và cộng sự (2023, 2024) cho frame mang vật gần nhất
  (ObjectList_0): thời gian phản ứng lớn nhất và tuổi dữ liệu lớn nhất, bảng `report/tables/E7_chain.csv`. Mất
  1 % frame đã đưa thời gian phản ứng lớn nhất từ 60.2 lên 114.8 ms, vượt L_max = 111.1 ms ở 60 km/h.
- **WCRT vs mô phỏng**: WCRT tính tức thời tới hạn (mọi message phát cùng lúc); mô phỏng dùng
  offset ngẫu nhiên nên R_max mô phỏng thường thấp hơn nhiều (E3/E4 trượt ở lý thuyết trước).
- **Tốc độ thiết kế**: D chuỗi AEB (11.1 ms mỗi hop, giới hạn e2e) phụ thuộc mạnh vào tốc độ thiết
  kế; ở tốc độ thấp hơn budget lớn hơn và D = T.
- Thời gian thực thi task trong E0–E9 là giả định (Control/AEB 1 ms, Planning 5 ms, cảm biến 0). Số đo online
  (`report/tables/exec_times.csv`, p99): AEB 0.65 ms và Planning 3.1 ms nằm trong giả định, Control 1.1 ms vượt
  nhẹ, Perception 6.0 ms trong khi giả định là 0. Vòng kín N1–N5 đã dùng số đo; E0–E9 giữ nguyên.
- Tốc độ tránh va chạm tối đa khi có drop/trễ ở Control/AEB chưa chạy trên tầng online: kịch bản sim2d ở đó
  (người đi bộ xuất hiện ở 12 m, xe giảm tốc khi qua xe đỗ) giới hạn kết quả trước cả mạng. Va chạm theo tốc
  độ dưới tấn công được đo ở phần vòng kín (N1–N4).

## Anomaly và bộ phát hiện (E8, E9)

Mã nguồn: `canav.experiments.anomalies` (E8 SimPy), `scripts/run_e8_online.py` (E8 online),
`canav.analysis.features`, `canav.analysis.detector` (E9). Kết quả: `report/tables/detector_eval.csv`,
`report/tables/feature_sensitivity.csv`, `results/E9/eval.json`; các dòng tiêu chí 4 và 7 trong
`criteria_summary.csv` (k = 3, chọn: giữa dải quét, quy tắc 3σ quen thuộc).

### E8: anomaly có nhãn
Mỗi run một anomaly trong [20, 30) s (chọn). SimPy: `config/experiments/E8_anomalies.yaml`, seed 4
và 5 (chỉ dùng để kiểm tra). Online: stack sim2d trên vcan0, anomaly bắt đầu 20 s sau khi bridge
ghi `route.json`, kéo dài 10 s; khoảng thời gian thật (CLOCK_REALTIME) ghi vào `anomalies.json`.

| Loại | SimPy | Online |
|---|---|---|
| flood | ID 0x000 mỗi 0.2 ms, 8 byte 0 | `cangen vcan0 -I 000 -L 8 -g 0.2` |
| silent | mọi frame của Perception bị bỏ trong khoảng | Perception `silent_after_s=20`, im tới hết run (ECU không có lỗi "chạy lại"); khoảng = từ frame ObjectList_0 đầu tiên bị thiếu tới hết log |
| spoof | thêm Steer_Cmd 0x100 mỗi 10 ms, lệch 5 ms so với pha thật, counter đóng băng 0, CRC hợp lệ | như SimPy, gửi qua raw socket |
| unknown_id | ID 0x6A1 mỗi 100 ms (chọn) | `cangen vcan0 -I 6A1 -L 8 -g 100` |

### Mô tả theo không gian thiết kế đánh giá CAN IDS (Sharmin et al., Journal of Computer Security, 2024)
- **Loại IDS**: giám sát thụ động trên bus (thấy mọi frame), dựa trên luật và ngưỡng thống kê về
  thời gian, tần suất và E2E (không dùng nội dung tín hiệu, không học máy).
- **Mô hình tấn công**: kẻ tấn công không sửa được frame đang truyền và không chạm được
  vào bộ phát hiện.
  - flood: phát được ID tùy ý (node bị chiếm hoặc thiết bị gắn thêm), mục tiêu từ chối dịch vụ
    bằng cách thắng mọi lần phân xử.
  - silent: làm một node ngừng gửi (cũng là mô hình cho lỗi node), mục tiêu là tính sẵn sàng.
  - spoof: phát được ID hợp lệ và tính được CRC (CRC8 + DataID không bí mật) nhưng không theo dõi
    trạng thái counter. **Không bao gồm** ở E8: kẻ tấn công theo dõi và giả đúng counter; trường hợp này
    nằm ở N1/N3 (`spoof_aeb`, `masquerade_aeb`).
  - unknown_id: phát ID ngoài ma trận.
- **Kiểu đánh giá**: mô phỏng (SimPy) và giả lập (vcan0), không có xe thật.
- **Nguồn lưu lượng**: trace SimPy và vcan của chính dự án, nhãn từ cấu hình/`anomalies.json`;
  không dùng bộ dữ liệu công khai.
- **Chỉ số**: TPR theo loại anomaly, FPR toàn cục, độ trễ phát hiện, ROC theo k ∈ {2, 3, 4, 5}, bảng
  độ nhạy đặc trưng (μ_anom − μ_norm)/σ_norm.

### Đặc trưng và luật
- Cửa sổ 100 ms, bước 100 ms, bỏ 1 s đầu (SimPy) / 3 s đầu (online) (chọn: offset ngẫu nhiên và
  thời gian khởi động ECU); cửa sổ là anomaly nếu chồng lên khoảng anomaly.
- Đặc trưng: tải, số frame, số frame mỗi ID, inter-arrival cùng ID (mean/std/max trong cửa sổ),
  `gap_X` = max(inter-arrival lớn nhất, thời gian từ frame cuối tới hết cửa sổ), số ID lạ, lỗi
  counter/CRC (một bộ nhận thấy mọi frame), error frame (sim), queuing delay lớn nhất theo lớp ưu
  tiên (sim; chọn: ID < 0x100, 0x100–0x3FF, ≥ 0x400).
- R1 tải > μ + k·max(σ, σ_min), σ_min = nửa frame 4 byte mỗi cửa sổ (chọn); R2 |n_X − μ_X| >
  k·max(σ_X, 0.5 frame) (chọn: số frame là số nguyên, ranh giới cửa sổ làm lệch ±1); R3 gap_X >
  2.5·T_X; R4 có ID lạ; R5 có lỗi counter/CRC.
- E9 SimPy: huấn luyện trên E0 seed 1–3, kiểm tra trên E0 seed 4–5 + E8. Online: huấn luyện trên
  `results/online_exp/E0` (một run, khoảng 46 s), kiểm tra trên 4 run E8 online.

### Đọc kết quả
- FPR tính trên mọi cửa sổ bình thường của tập kiểm tra, kể cả cửa sổ ngay sau khi anomaly kết thúc
  (hậu quả còn sót: frame đầu sau khi node im lặng có counter nhảy, frame flood còn trong hàng đợi).
  `fpr_clean_runs` là FPR chỉ trên các run không có anomaly.
- Độ trễ phát hiện = cuối cửa sổ báo động đầu tiên − lúc anomaly bắt đầu, nên độ phân giải là một
  cửa sổ (100 ms); trong SimPy anomaly bắt đầu đúng ranh giới cửa sổ nên độ trễ luôn là 0.1 s.
- SimPy hoàn toàn tuần hoàn (σ của tải và số frame ≈ 0): mọi lệch nhỏ đều vượt ngưỡng, nên kết quả
  SimPy là cận trên lạc quan; số online (có jitter thật của OS) thực tế hơn.
- vcan không có phân xử bit: flood online không làm các ECU khác mất frame như flood trong SimPy,
  chỉ thấy qua tải và ID lạ.
- Online chỉ có một run cho mỗi loại anomaly và một run huấn luyện: không có khoảng tin cậy.

## Vòng kín AEB (N1–N5)
Mã: `canav.experiments.closed_loop` (mô hình), `loop_run` (N1, N2, N4), `loop_detect` (N3),
`canav.analysis.loop` (bảng, hình 10–13, `docs/results_closed_loop.md`). Chạy: `make experiments-loop`.

### Mô hình
- Dùng đúng các lớp ECU của tầng online (`ecu/nodes.py`), thay đồng hồ bằng thời gian SimPy, thay socket
  CAN bằng `busmodel.Bus` và thay UDP bằng chuyển trực tiếp. Payload là payload thật (DBC + E2E).
- Xe: `sim2d`, bước 10 ms, đường thẳng, tốc độ không đổi, một xe đứng yên trong làn. Lệnh AEB 6 m/s² cộng
  lực cản lăn 0.1 m/s². Mặc định phanh có tác dụng ngay; phần `ramp` của N2 thêm độ tăng 30 m/s³ (giả định).
- **AEB là lớp phanh cuối** (chọn): `Planning.path_half_width = pass_distance = 0`, nên Planning không tự
  phanh trước vật cản. Không làm vậy thì phép đo là của Planning chứ không phải của AEB.
- Thời gian thực thi: p99 đo trên 1 giờ chạy online, làm tròn lên ms (`closed_loop.EXEC_S`, đo bằng
  `scripts/measure_exec.py` trên máy tính cá nhân): Perception 7, Planning 4, Control 2, AEB 1, cảm biến 2 ms. Phần
  `exec` của N2 nhân các số này với 0, 1, 2, 4.
- Seed đổi pha của mọi ECU và pha của thời điểm cắt ngưỡng TTC.
- Mốc thời gian lấy từ lần chạy không tấn công cùng seed: `t_cross` (cắt ngưỡng), `t_obj` (lúc gửi loạt
  ObjectList làm AEB kích hoạt), `t_brake` (lệnh phanh tới actuator). Tấn công bắt đầu 1 ms trước frame
  quyết định, tức muộn nhất mà vẫn chặn được lần phanh đầu tiên. N2 phần `onset` kiểm tra lựa chọn này.

### Các phần
| | Quét (`config/experiments/N*.yaml`) | Đo |
|---|---|---|
| N1 | 6 tấn công × 10–60 km/h; cường độ flood 50–100 % × gán ID | va chạm và tốc độ va chạm khi không phát hiện |
| N2 | tấn công × 30–60 km/h; `onset` lúc bắt đầu; `react` mức phanh; `ramp` phanh tăng dần; `fine` 58–60.5 km/h | thời hạn phát hiện (chia đôi, sai số 2 ms) so với L_max − L0 |
| N3 | cửa sổ 10–200 ms × k = 2–5, từng frame, Binning; mạng gốc, ObjectList 20 ms, 2 bus | độ trễ, va chạm, báo động giả |
| N4 | gán ID, bitrate, chu kỳ ObjectList, 1/2 bus | L0 và thời hạn |

30 seed mỗi điểm; tỉ lệ kèm khoảng Wilson 95 %, trung bình kèm khoảng t 95 %.

### Tấn công
| Tên | Cách làm trong mô phỏng |
|---|---|
| `flood` | nút lạ gửi ID 0x000, 8 byte, mỗi 0.2 ms (bão hòa bus) |
| `silent_perception` | mọi frame của Perception mất tại nguồn |
| `suspend_aeb` | mọi frame `AEB_BrakeRequest` mất tại nguồn |
| `busoff_aeb` | mọi lần gửi `AEB_BrakeRequest` bị lỗi bit: TEC tăng tới bus-off, phục hồi rồi lại bus-off |
| `spoof_aeb` | sau mỗi frame AEB thật, chèn frame "không phanh" với counter kế tiếp, CRC đúng |
| `masquerade_aeb` | AEB thật bị chặn, kẻ tấn công thay bằng "không phanh" đúng ID, chu kỳ, counter, CRC |

### Phản ứng khi phát hiện
Bộ phát hiện nằm **trong ECU phanh**, vì khi bus bị flood thì cảnh báo từ nút khác không tới được. Có cảnh báo
thì ECU phanh tự phanh 6 m/s² (chọn = `AEB.decel_req`) bất kể frame nào đến sau. Chưa tính thời gian
xử lý của bộ phát hiện. Online không gọi chức năng này.

### Bộ phát hiện (N3)
- `window`: luật R1–R5 ở trên với cửa sổ 10–200 ms, lưới cửa sổ lệch pha ngẫu nhiên.
- `frame`: R3–R5 kiểm trên từng frame, không cần cửa sổ; `2/6` = báo động khi có 2 lỗi E2E trong 6 frame
  cuối của một ID (chọn: mất một frame đơn lẻ không gây báo động).
- `binning`: Blevins và cộng sự (AutoSec 2021), α = 3.5; 6 frame cuối hiểu là 6 mốc thời gian (5 khoảng).
- Báo động giả đếm trên ba nguồn không có tấn công: SimPy, SimPy mất ngẫu nhiên 0.1 % frame, và log vcan0 (đoạn
  trước anomaly của các run E8 cộng `results/online_exp/normal_600s`, 10 phút, và `normal_3600s`, 1 giờ; cách tạo ở README). Báo
  động cách nhau dưới 1 s tính là một đợt.

### Phanh theo cấp (N5)
`canav.experiments.loop_graded`, `config/experiments/N5_graded.yaml`. Luật từng frame chạy ở ba mức chặt (nghi ngờ:
1 lỗi E2E hoặc im 1.5 T; xác nhận: 2/6 lỗi hoặc 2.5 T; kéo dài: 4/6 lỗi hoặc 4.5 T); mỗi chính sách gán mức với lực
phanh 2 hoặc 6 m/s², nhả phanh 0.5 s sau lần kích hoạt cuối (mọi số là lựa chọn). Đo va chạm khi bị tấn công, và
số lần phanh, mức giảm tốc khi chỉ mất frame ngẫu nhiên 0.1 % và 1 %.

### Quy tắc chu kỳ (N4 phần `period`)
Với bộ phát hiện báo động khi một ID im quá g chu kỳ: g·T + T_v + C_P ≤ L_max(v), T_v là bước lấy mẫu trạng thái xe,
C_P là thời gian xử lý của Perception (`analysis/loop.py: period_rule`).

### Demo CARLA
`scripts/demo_carla.py`, cảnh `config/scenarios/carla_demo.yaml`. Bus là mô hình SimPy, không phải vcan0. Phanh
hiệu chỉnh bằng `--calibrate`: `max_brake_torque`, và giảm lực hãm động cơ mặc định của CARLA (vốn thêm
khoảng 6 m/s² khi nhả ga). Đây là minh họa định tính; số liệu của bài lấy từ sim2d.

## Dữ liệu xe thật (ROAD)
`python -m canav.experiments.road --data ../data/road`; bộ dữ liệu của Verma và cộng sự (2024), tải tại
https://zenodo.org/records/10462796 (CC BY 4.0), không đưa vào repo. ROAD có tín hiệu suy ngược bằng CAN-D (DBC không
tên) nhưng không ghi chu kỳ, counter hay CRC, nên chỉ chạy được luật ID lạ, luật thiếu frame và Binning. Học chu kỳ từ `ambient_dyno_drive_basic_long` (21
phút); 11 bản ghi không tấn công còn lại (2.63 giờ) đo báo động giả; 29 bản ghi tấn công có khoảng chèn đo phát hiện
(4 bản ghi `accelerator` không có khoảng chèn nên bỏ). Không đo được thời hạn phanh trên dữ liệu ghi sẵn.

Kết quả (`report/tables/ROAD_*.csv`):
- **ID lạ**: 0 báo động giả trong 2.63 giờ, bắt 3/3 bản ghi fuzzing. Con số 0 này lạc quan: tác giả ROAD đã thay các ID
  không đổi, không tuần hoàn hoặc rất hiếm bằng ID đệm `0xFFF` (ở đây bỏ qua) và xóa message chẩn đoán.
- **Binning**: bắt 13/13 bản ghi chèn frame, trung vị 8.3 ms, chậm nhất 113 ms; 0/13 bản ghi mạo danh (mô phỏng: xóa
  frame thật khỏi bản ghi chèn); 34 đợt báo
  động giả mỗi giờ.
- **Thiếu frame 2.5 T**: 52 đợt báo động giả mỗi giờ, trong khi log vcan0 không có đợt nào. 4/11 bản ghi không có
  đợt nào; phần lớn các đợt còn lại là nhiều ID cùng ngừng một lúc, có lúc cả bus im trên 50 ms. Dữ liệu không cho
  biết đó là ECU ngừng gửi hay thiết bị ghi mất frame. Tăng ngưỡng lên 4.5 T chỉ giảm còn 46 đợt mỗi giờ.
