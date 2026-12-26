# 4. Phương pháp

> Bản nháp. Chi tiết: `docs/architecture.md`, `docs/experiments.md`.

## 4.1 Phân tích thời gian

- Số bit của frame cổ điển 11 bit với stuffing worst-case:
  `bits = 34 + 8s + 13 + ⌊(34 + 8s − 1)/4⌋` (4 byte: 95 bit, 8 byte: 135 bit); tùy chọn đếm stuffing
  thực tế bằng cách dựng chuỗi bit và CRC-15.
- Tải lý thuyết U = Σ C/T. Thời gian đáp ứng xấu nhất (WCRT) theo phương pháp dùng trong CANASTA
  (Ikumapayi và cộng sự 2023) và Berisa (2024), công thức gốc của Davis và cộng sự (2007): blocking
  của frame ưu tiên thấp dài nhất, busy period, xét mọi instance trong busy period; tính bằng phân số
  chính xác. Kiểm chứng bằng ví dụ ba message (R_A/B/C = 2.0/3.0/3.5 ms).

## 4.2 Mô hình SimPy

- Phân xử khi bus rảnh: mọi frame đã xếp hàng tại thời điểm t cạnh tranh, ID nhỏ nhất thắng, không
  ngắt; các lần phát cùng thời điểm được xếp hàng trước khi phân xử (sự kiện ưu tiên thấp).
- Ghi đè instance chưa gửi (overwrite), lỗi khung theo xác suất mỗi lần truyền (khung lỗi 31 bit,
  truyền lại), TEC +8/−1, error-passive > 127, bus-off > 255, phục hồi sau 128 × 11 bit.
- Chuỗi nhân quả: task tiêu thụ (Control, AEB, Planning) có chu kỳ và thời gian thực thi; output
  mang `origin_ts` mới nhất của input → e2e = lúc gửi xong − origin. Thời gian thực thi trong phần vòng hở là **giả định**;
  phần vòng kín dùng số đo (4.7).
- Kiểm chứng mô hình (E0, Hình 2; không phải đóng góp của bài): tải mô phỏng và lý thuyết cùng 17.58 % ở
  500 kbit/s, log candump trên vcan0 17.56 %; R_max ≤ WCRT ở cả 18/18 ID. Cách kết hợp mô phỏng với WCRT
  cho CAN đã có ở Chung và Lee (2026); ở đây chỉ dùng để tin được mô hình trong các thí nghiệm sau.

## 4.3 Chỉ số

Tải bus (toàn run và cửa sổ 100 ms), thời gian đáp ứng R (mean/p99/max) so với WCRT, thời gian xếp
hàng, e2e, jitter, mất frame theo counter, tỉ lệ trễ deadline, khung lỗi, TEC lớn nhất, số lần bus-off;
online: độ trễ từng chặng (log tx/rx), e2e qua chuỗi `src`, chỉ số lái xe (va chạm, sai lệch ngang,
thời gian về đích, quãng phanh AEB).

## 4.4 Thí nghiệm thiết kế mạng, vòng hở (SimPy 60 s × 5 seed, trừ khi ghi khác)

| | Biến | Câu hỏi |
|---|---|---|
| E0 | baseline | Baseline có đạt mọi deadline không? (+ online sim2d, CARLA) |
| E1 | bitrate 125/250/500/1000 kbit/s | Bitrate thấp nhất còn đạt? |
| E2 | chu kỳ ×0.5/×1/×2, DLC 4/8 | Cấu hình nào làm chuỗi AEB trễ? |
| E3 | `safety_first`/`naive` × tải 30/60/90 % | Gán ID có quan trọng khi tải cao? |
| E4 | tải tổng hợp 30–110 % | Bus chịu được bao nhiêu tải? |
| E5 | 1 vs 2 bus qua gateway, trễ 0.1/0.5/1 ms, vị trí AEB | Hai bus có giữ được budget AEB? |
| E7 | drop 1/5/10 %, trễ thêm 1–20 ms, xác suất lỗi 0.1–20 % | Chịu được bao nhiêu lỗi? (+ online) |
| E8/E9 | flood, node im lặng, spoof, ID lạ | Bộ phát hiện có bắt được không? |

Tải tổng hợp: frame 8 byte, chu kỳ 10 ms, mỗi message một node, ID chia đều trên các ID trống.

## 4.5 Tiêu chí đánh giá

- **Deadline**: R ≤ D cho mọi ID, cả WCRT và max R mô phỏng; D = T mặc định (giả định, với
  overwrite thì R > T nghĩa là mất instance).
- **Chuỗi AEB**: budget end-to-end `L_max(v) = TTC − v/(2a)` (TTC 1.5 s, a = 6 m/s² lệnh AEB), tinh thần
  FTTI của ISO 26262 và cách chia budget từng chặng của AUTOSAR. Chia 60 % cảm biến/quyết định, 20 %
  mạng, 20 % ECU phanh (giảng viên); phần mạng chia đều 2 chặng CAN; tốc độ thiết kế 60 km/h (chọn).
- **Tải**: tải cao nhất còn đạt mọi deadline.
- **Breaking point**: báo dưới dạng khoảng giữa giá trị đạt cuối và trượt đầu; một seed trượt là trượt.
- **E2E**: baseline 0 lỗi; mọi lỗi tiêm vào phải bị phát hiện; actuator vào trạng thái an toàn sau
  giới hạn watchdog.
- **Gateway và bộ phát hiện**: không có ngưỡng đạt/trượt; báo cáo đánh đổi và TPR/FPR/độ trễ/ROC.

## 4.6 Bộ phát hiện bất thường

- Cửa sổ 100 ms; đặc trưng: tải, số frame mỗi ID, inter-arrival cùng ID, khoảng trống từ frame cuối,
  số ID lạ, lỗi counter/CRC, khung lỗi và queuing delay theo lớp ưu tiên (chỉ SimPy).
- Luật: R1 tải > μ + kσ, R2 số frame một ID lệch > kσ, R3 khoảng trống > 2.5·T, R4 có ID lạ, R5 có lỗi
  E2E; μ, σ học từ dữ liệu bình thường (sàn σ nửa frame vì dữ liệu SimPy tuần hoàn tuyệt đối).
- Đánh giá theo không gian thiết kế của Sharmin và cộng sự (Journal of Computer Security, 2024): IDS
  giám sát thụ động dựa trên luật; mô hình tấn công từng loại (kẻ spoof biết CRC nhưng không theo dõi
  counter); đánh giá bằng mô phỏng và vcan; lưu lượng tự sinh có nhãn; chỉ số TPR theo loại, FPR, độ
  trễ, ROC theo k ∈ {2, 3, 4, 5}. SimPy: học trên E0 seed 1–3, kiểm tra trên E0 seed 4–5 + E8; online:
  học trên một run bình thường, kiểm tra trên 4 run E8.
- Phần vòng kín (4.7) dùng lại các luật này với nhiều cỡ cửa sổ và thêm bản kiểm từng frame.

## 4.7 Mô phỏng vòng kín

- Chín ECU của tầng online chạy nguyên mã trên mô hình bus SimPy (đồng hồ là thời gian mô phỏng, payload DBC +
  E2E thật) và điều khiển xe `sim2d` bước 10 ms.
- Kịch bản: đường thẳng, tốc độ không đổi 10–60 km/h, một xe đứng yên trong làn. Planning bị tắt phản ứng với vật
  cản, nên AEB là lớp duy nhất tránh được va chạm. AEB kích hoạt khi TTC < 1.5 s, phanh 6 m/s².
- Mỗi seed đổi pha các ECU và pha lúc TTC cắt ngưỡng; 30 seed mỗi điểm. Tỉ lệ kèm khoảng tin cậy Wilson 95 %,
  trung bình kèm khoảng t 95 %.
- **Tấn công**: flood ID 0x000; Perception im lặng; chặn AEB_BrakeRequest; bus-off có chủ đích lên node AEB (ý
  tưởng WeepingCAN, Bloom 2021, mô hình hóa bằng lỗi ở mọi lần gửi); chèn AEB giả bám counter; mạo danh AEB
  (chặn bản thật, thay bằng bản giả đúng chu kỳ, counter và CRC). Tấn công bắt đầu 1 ms trước frame quyết định
  của lần phanh đầu tiên.
- **Phản ứng**: ECU phanh tự phanh 6 m/s² khi có cảnh báo. Bộ phát hiện đặt ngay trong ECU phanh, vì khi bus nghẽn
  thì cảnh báo từ nút khác không tới được. Bộ phát hiện coi như tức thời; đo thật mất 0.23 ms mỗi frame (p99).
- **Thời gian xử lý**: p99 của từng ECU đo trong 1 giờ chạy online trên máy tính cá nhân, làm tròn lên ms (Perception 7,
  Planning 4, Control 2, AEB 1, cảm biến 2 ms); một phần N2 nhân các số này với 0–4.

## 4.8 Thời hạn phát hiện

Tại lúc TTC cắt ngưỡng, xe cách vật cản v·TTC. Không va chạm khi tổng trễ tới lúc phanh không vượt
`L_max(v) = TTC − v/(2a)`. Khi không bị tấn công, chuỗi AEB dùng hết L0 (lấy mẫu của xe và của ObjectList, truyền,
chu kỳ và tính toán của AEB). Nếu tấn công chặn đúng frame phanh đầu tiên thì thời gian còn lại để phát hiện là

`D(v) = L_max(v) − L0`.

Tấn công sớm hơn thì bộ phát hiện có thêm thời gian; muộn hơn thì xe đã giảm tốc một phần. Phần `onset` của N2
kiểm tra điều này. Thời hạn thật được tìm bằng chia đôi (sai số 2 ms) trên thời gian phát hiện áp đặt.

| | Quét | Đo |
|---|---|---|
| N1 | 6 tấn công × 10–60 km/h; flood 50–100 % | tỉ lệ và tốc độ va chạm khi không phát hiện |
| N2 | tấn công × tốc độ; lúc bắt đầu; mức phanh; độ dốc phanh; quét mịn 58–60.5 km/h | thời hạn thật so với D(v) |
| N3 | cửa sổ 10–200 ms × k = 2–5; luật từng frame; Binning (Blevins 2021) | độ trễ, va chạm, báo động giả |
| N4 | ID, bitrate, chu kỳ ObjectList, 1/2 bus; chu kỳ 10–50 ms × 55–62 km/h | L0, thời hạn, quy tắc chu kỳ |
| N5 | 4 chính sách phanh theo mức nghi ngờ | va chạm khi bị tấn công; hại của báo động giả |
| ROAD | luật ID lạ, thiếu frame, Binning trên dữ liệu xe thật | phát hiện, báo động giả |
