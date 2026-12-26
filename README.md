# Network Programming - CAN

Mạng CAN 10 nút cho xe tự hành mô phỏng: mỗi ECU là một tiến trình riêng chỉ giao tiếp qua CAN
(SocketCAN `vcan0`), xe được mô phỏng bằng `sim2d` hoặc CARLA. Dự án phân tích thời gian đáp ứng
(WCRT), mô phỏng bus bằng SimPy để thử nghiệm bitrate/tải/lỗi, có gateway CAN↔UDP bằng raw
socket và bộ phát hiện bất thường dựa trên ngưỡng/thống kê.

Câu hỏi nghiên cứu chính: khi bus CAN bị tấn công, **phải phát hiện trong bao lâu** để phanh khẩn cấp
(AEB) vẫn tránh được va chạm, và mạng phải thiết kế thế nào để kịp? Câu trả lời được kiểm chứng bằng mô
phỏng vòng kín (bus có phân xử nối với xe) và minh họa trên CARLA.

Đồ án môn Lập trình mạng, viết theo hướng bài báo nghiên cứu
([bản nháp](report/draft/00_tom_tat_gioi_thieu.md)).

## Kiến trúc

Xe chạy theo một vòng khép kín: **cảm biến → ra quyết định → chấp hành → xe di chuyển → cảm biến**.
Mọi trao đổi giữa các ECU đều đi qua bus CAN.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/architecture-dark.svg">
  <img alt="Kiến trúc mạng CAN: cảm biến, ra quyết định, chấp hành, thân xe và chẩn đoán trên bus vcan0" src="docs/images/architecture-light.svg">
</picture>

**Chú thích:** mọi ECU cắm chung vào một bus CAN và nghe được mọi frame. Nét đứt là UDP qua
`127.0.0.1` giữa xe mô phỏng, ECU và monitor. Đường đỏ là lệnh phanh khẩn cấp: `AEB_BrakeRequest`
có ID nhỏ nhất (0x010) nên luôn thắng phân xử trên bus.

| Nhóm message | CAN ID | Chu kỳ | Gửi → Nhận |
|---|---|---|---|
| `AEB_BrakeRequest` | 0x010 | 10 ms | AEB → ThrottleBrakeActuator |
| `Steer_Cmd`, `ThrottleBrake_Cmd` | 0x100–0x101 | 10 ms | Control → Actuator |
| `WheelSpeed`, `IMU` | 0x200–0x201 | 10 ms | ChassisSensors → Planning, Control |
| `GNSS_Pose` | 0x210 | 100 ms | GNSS → Planning |
| `ObjectList_0..7`, `TrafficLight_Lane` | 0x300–0x310 | 50 ms | Perception → AEB, Planning |
| `TargetPath_0..1` | 0x400–0x401 | 50 ms | Planning → Control |
| `VehicleStatus` | 0x500 | 100 ms | BodyHMI → Gateway |
| `Diag_Request` / `Diag_Response` | 0x7DF / 0x7E8 | theo sự kiện | Gateway ↔ BodyHMI |

ID càng nhỏ thì ưu tiên càng cao. Danh sách đầy đủ ở `config/network/matrix.yaml`.

Toàn bộ mạng được định nghĩa ở một nơi là `config/network/matrix.yaml`. Từ file này, dự án sinh
ra file DBC (`make dbc`) và dùng chung cho hai tầng:

- **Tầng online**: các ECU chạy thật trên `vcan0`, nối với xe mô phỏng như sơ đồ trên.
- **Tầng SimPy**: mô hình bus CAN (phân xử, bit stuffing, lỗi, bus-off) dùng cho các thí nghiệm
  quét tham số. Kết quả ghi ra log `candump` cùng định dạng với tầng online để dùng chung một bộ
  phân tích.

Mọi kênh UDP chỉ dùng `127.0.0.1`, không mở cổng ra ngoài.

## Tính năng

- 20 message: 18 message định kỳ và 2 message chẩn đoán. Message định kỳ có bảo vệ E2E (CRC8 SAE
  J1850 + alive counter 4 bit).
- Phân tích thời gian đáp ứng xấu nhất (WCRT) để kiểm chứng mô hình mô phỏng, tính bằng số hữu tỉ chính xác.
- Mô hình bus SimPy với thời gian tính bằng ns: phân xử theo ID, stuffing, lỗi theo xác suất/BER,
  bộ đếm TEC và bus-off, gateway nối hai bus.
- 9 ECU online với logic lái thật: Pure Pursuit + PI tốc độ, AEB theo TTC, watchdog đưa actuator
  về safe state.
- Gateway CAN↔UDP chỉ dùng raw socket (không dùng python-can), lấy timestamp từ kernel và gom
  frame (batching).
- Bộ phát hiện bất thường theo cửa sổ 100 ms cho 4 loại tấn công/lỗi: flood, silent, spoof,
  unknown_id.
- Mô phỏng vòng kín AEB dưới 6 kiểu tấn công, dùng chính mã ECU online trên mô hình bus SimPy; so sánh
  bộ phát hiện cửa sổ 10–200 ms, kiểm từng frame và Binning (Blevins và cộng sự 2021).
- Demo CARLA ba màn: không tấn công, bị tấn công, bị tấn công có phát hiện.

## Yêu cầu hệ thống

| Thành phần | Ghi chú |
|---|---|
| Linux có module `vcan` | Cần SocketCAN; quyền root một lần sau mỗi lần khởi động máy để tạo `vcan0` |
| Python 3.10 | Ghim trong `.python-version` |
| [uv](https://docs.astral.sh/uv/) | Quản lý môi trường và thư viện |
| `can-utils` | `candump`, `cangen`, `canbusload` (chỉ cần cho phần online) |
| CARLA 0.9.16 server | Tùy chọn, chỉ cần cho `make demo-carla` và `make demo-attack` |

Phần SimPy và toàn bộ test chạy được mà không cần `vcan0` hay CARLA.

## Cài đặt

```bash
git clone https://github.com/adungm75/NetworkProgramming-CAN.git
cd NetworkProgramming-CAN
make setup      # uv sync, kèm các extra: carla client, pyarrow
make test       # toàn bộ test, không cần vcan/CARLA
```

## Sử dụng

**Thí nghiệm SimPy và hình** (không cần quyền root):

```bash
make experiments figures   # E0-E5, E7, E8 + đánh giá E9 + bảng tiêu chí (~3 phút), rồi hình + docs/results.md
```

Kết quả: `results/` (không commit), `report/tables/*.csv`, `report/figures/*.png`, `docs/results.md`.

**Phần online trên `vcan0`:**

```bash
sudo scripts/setup_vcan.sh   # tạo vcan0 (thêm --vcan1 cho thí nghiệm hai bus)
make demo-2d                 # chạy toàn bộ stack với sim2d (120 s)
make experiments-online      # E0, E7, E8 online (~7 phút), rồi chạy lại: make figures
make gateway-bench           # đo độ trễ gateway theo batching (~3 phút)
scripts/start_carla.sh       # terminal riêng: CARLA server, map Town02 rút gọn (--window để hiện cửa sổ)
make demo-carla              # cần CARLA 0.9.16 server đang chạy (lấy số liệu: launch_stack.py --no-render)
```

Nếu chưa chạy phần online, bảng tiêu chí và các hình vẫn được sinh từ dữ liệu SimPy (các dòng/series
online bị bỏ qua). Bảng gateway (`report/tables/gateway_latency.csv`) đã được commit sẵn.

**Vòng kín AEB dưới tấn công (N1–N5) và demo CARLA:**

```bash
make experiments-loop        # khoảng 1 giờ trên 6 nhân; sinh docs/results_closed_loop.md và hình 10-13
# tùy chọn, trước lệnh trên: 10 phút và 1 giờ lưu lượng bình thường trên vcan0 để đếm báo động giả
uv run python scripts/launch_stack.py --duration 600 --no-stop-on-goal --no-gateway --out results/online_exp/normal_600s
uv run python scripts/measure_exec.py --duration 3600 --out results/online_exp/normal_3600s  # 1 giờ, kèm thời gian xử lý
scripts/start_carla.sh       # terminal riêng
make demo-attack             # 3 màn: bình thường / flood không phát hiện / flood có phát hiện
```

`make demo-attack` không cần `vcan0`: bus là mô hình SimPy, vì `vcan0` không phân xử nên flood ở đó không
làm trễ AEB.

**Các lệnh Make khác:** `lint`, `dbc` (sinh lại file DBC), `theory` (bảng WCRT lý thuyết),
`sim-baseline`, `budget` (budget thời gian chuỗi AEB), `clean-results`.

## Kết quả chính

Số liệu đầy đủ: [`docs/results.md`](docs/results.md) (thiết kế mạng, E0–E9) và
[`docs/results_closed_loop.md`](docs/results_closed_loop.md) (vòng kín AEB, N1–N5), đều sinh tự động.

**Thiết kế mạng và bộ phát hiện:**

- Kiểm chứng mô hình: tải bus lý thuyết 17.58 % ở 500 kbit/s, đo trên `vcan0` 17.56 %; cả 18/18 ID
  định kỳ có thời gian đáp ứng mô phỏng không vượt WCRT.
- Bitrate thấp nhất mà mọi deadline vẫn đạt là **250 kbit/s**.
- Khi gán ID kiểu `naive` (AEB ở 0x600), WCRT của AEB tăng lên 10.02 ms ở 90 % tải, vượt deadline
  10 ms. Với `safety_first` (0x010), WCRT giữ ở 0.46 ms ở mọi mức tải.
- Bộ phát hiện bất thường (k = 3) trên dữ liệu online: FPR 0 % trên 1118 cửa sổ bình thường, TPR
  100 % với flood/silent/spoof và 99.01 % với unknown_id.
- Gateway với batch 1: độ trễ p50 0.26 ms, p99 0.81 ms; không mất gói UDP ở cả 6 cấu hình.

**Vòng kín AEB dưới tấn công** (30 seed mỗi điểm):

- Không có phát hiện, 5/6 kiểu tấn công gây va chạm 30/30 lần từ 20 km/h trở lên.
- Thời hạn phát hiện khi AEB bị chặn, trường hợp xấu nhất: **296 ms ở 50 km/h, 85 ms ở 60 km/h**
  (dùng thời gian xử lý ECU đo thật trong 1 giờ).
- Ở 60 km/h, bộ phát hiện cửa sổ 100 ms để xảy ra va chạm ở 4/30 lần (AEB bị chặn) và 11/30 lần (Perception
  im lặng); kiểm từng frame thì 0/30.
- Rút chu kỳ ObjectList từ 50 xuống 20 ms nới thời hạn, với giá là tải bus tăng từ 17.6 lên 24.9 %; đổi
  bitrate hay gán ID gần như không đổi thời hạn.
- Phanh theo cấp không tốt hơn "xác nhận rồi mới phanh mạnh": phanh nhẹ khi nghi ngờ không giảm thêm va chạm mà làm
  xe chậm đi vô ích, còn chờ lỗi kéo dài mới phanh mạnh thì va chạm 62/300 lần.
- Trên dữ liệu xe thật (ROAD, 2.63 giờ), luật thiếu frame báo động giả 52 đợt mỗi giờ: chưa thể cho xe tự phanh gấp.
- Mạo danh hoàn hảo lệnh AEB (đúng ID, chu kỳ, counter, CRC) không bị phương pháp nào ở đây phát hiện.

![Demo CARLA: flood không phát hiện (trên) và có phát hiện (dưới)](report/figures/fig14_carla_demo.png)

![So sánh gán ID safety_first và naive cho AEB_BrakeRequest](report/figures/fig4_id_scheme_aeb.png)

*Gán ID ảnh hưởng trực tiếp tới an toàn: khi AEB mang ID 0x600 (`naive`), thời gian đáp ứng xấu
nhất tăng theo tải và chạm deadline 10 ms ở 90 % tải. Với ID 0x010 (`safety_first`), nó giữ ở
0.46 ms ở mọi mức tải.*

## Cấu trúc thư mục

```
NetworkProgramming-CAN/
├── config/
│   ├── network/        # matrix.yaml (định nghĩa mạng), id_schemes.yaml
│   ├── dbc/            # canav.dbc (sinh tự động, không sửa tay)
│   ├── experiments/    # cấu hình thí nghiệm E0-E8, N1-N4, budget AEB
│   ├── online/         # tham số ECU, gateway
│   └── scenarios/      # kịch bản sim2d, CARLA Town02, demo tấn công
├── src/canav/
│   ├── netdef/         # đọc và kiểm tra matrix.yaml, sinh DBC
│   ├── e2e/            # CRC8 + alive counter
│   ├── timing/         # tính bit frame, tải bus, WCRT, budget AEB
│   ├── busmodel/       # mô hình bus CAN bằng SimPy
│   ├── experiments/    # chạy thí nghiệm, quét tham số, tạo anomaly, vòng kín AEB
│   ├── ecu/            # 9 ECU online
│   ├── vehicle/        # sim2d, CARLA bridge, route
│   ├── sidechannel/    # kênh UDP giữa xe mô phỏng và ECU
│   ├── gateway/        # gateway CAN↔UDP (raw socket), giao thức CAV1
│   ├── monitor/        # bên nhận uplink của gateway
│   └── analysis/       # metric, đặc trưng, bộ phát hiện, tiêu chí, hình
├── scripts/            # tạo vcan, chạy stack, thí nghiệm online, đo gateway, CARLA, demo tấn công
├── tests/
├── docs/               # tài liệu kỹ thuật
└── report/             # hình, bảng CSV, bản nháp bài báo
```

## Tài liệu

| File | Nội dung |
|---|---|
| [`docs/architecture.md`](docs/architecture.md) | Định nghĩa mạng, E2E, lý thuyết thời gian, mô hình SimPy, tầng online, CARLA |
| [`docs/gateway_protocol.md`](docs/gateway_protocol.md) | Giao thức CAV1, batching, phương pháp đo độ trễ |
| [`docs/experiments.md`](docs/experiments.md) | Thí nghiệm E0–E9, N1–N5 và dữ liệu xe thật ROAD, tiêu chí, bộ phát hiện, giới hạn của phép đo |
| [`docs/results.md`](docs/results.md) | Kết quả E0–E9: hình, nhận xét và kết luận từng tiêu chí (sinh tự động) |
| [`docs/results_closed_loop.md`](docs/results_closed_loop.md) | Kết quả vòng kín N1–N5 (sinh tự động) |
| [`docs/related_work.md`](docs/related_work.md) | Khảo sát tài liệu 2020–2026 |
| [`report/paper/`](report/paper/) | Bài báo tiếng Anh (LaTeX, IEEE hai cột): tải cả thư mục lên Overleaf; `make paper` sinh lại hình và số |
| [`report/draft/`](report/draft/) | Bản nháp bài báo: giới thiệu, thiết kế, phương pháp, kết quả, thảo luận |

## Giấy phép

Phát hành theo giấy phép [MIT](LICENSE). © 2026 Hoàng Anh Dũng.
