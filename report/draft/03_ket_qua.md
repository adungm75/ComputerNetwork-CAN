# 5. Kết quả

> Số vòng kín (5.2–5.5) lấy từ `docs/results_closed_loop.md`, số thiết kế mạng (5.1) từ `docs/results.md`; cả hai
> sinh tự động. Khi chạy lại thí nghiệm, cập nhật chương này theo hai file đó.

## 5.1 Mạng khi không bị tấn công

- Điểm vận hành: 500 kbit/s, tải 17.58 %, mọi deadline đạt; kiểm chứng mô hình ở mục 4.2.
- **Bitrate (E1, Hình 1)**: thấp nhất còn đạt mọi deadline là 250 kbit/s. Ở 125 kbit/s ObjectList_5..7 có WCRT
  17.5–19.7 ms, vượt D = 11.1 ms.
- **Tải (E4, Hình 3)**: cao nhất còn đạt mọi deadline trong dải quét là 50 %. Lớp ưu tiên thấp bắt đầu bị ghi đè từ 90 %.
- **Gán ID (E3, Hình 4)**: đặt AEB ở 0x600 thay vì 0x010 làm WCRT tăng từ 0.46 lên 10.02 ms ở 90 % tải, trượt
  deadline 10 ms.
- **Hai bus (E5, Hình 5)**: trễ gateway 0.1–1 ms không làm chuỗi AEB trượt.
- **Vòng kín**: 0/30 va chạm ở mỗi tốc độ 10–60 km/h. L0 (từ lúc TTC cắt ngưỡng tới lúc phanh) lớn nhất
  52–80 ms tùy tốc độ.

## 5.2 RQ1: tấn công không bị phát hiện (N1, Hình 10)

- Chặn AEB_BrakeRequest, bus-off node AEB, mạo danh AEB và Perception im lặng đều gây va chạm ở 30/30 lần, ở mọi tốc
  độ, với tốc độ va chạm gần bằng tốc độ chạy (59.9 km/h ở 60 km/h).
- Flood 100 % nhẹ hơn: 0/30 ở 10 km/h; từ 20 km/h là 30/30, va chạm ở 50.3 km/h khi chạy 60 km/h. Lý do: flood chặn cả
  lệnh ga/phanh, nên watchdog có sẵn của ECU phanh kích hoạt và phanh nhẹ 1.6 m/s².
- **Flood 90 % nguy hiểm hơn flood 100 %** với gán ID `safety_first`: va chạm ở 59.9 so với 48.0 km/h (flood bắt đầu
  300 ms trước lúc phanh). Lệnh ga/phanh (ID thấp) vẫn qua nên watchdog im lặng, còn ObjectList (ID cao hơn) bị
  bỏ đói nên AEB không thấy vật cản.
- Flood 84 %: `safety_first` 0/30, `naive` 13/30 va chạm. Từ 75 % trở xuống cả hai cách gán ID đều 0/30.
- Chèn AEB giả: 11/30 va chạm ở mọi tốc độ; kết quả do pha giữa các ECU quyết định.

## 5.3 RQ2: thời hạn phát hiện (N2, Hình 11)

- Khi AEB bị chặn, thời hạn xấu nhất / trung bình: 527 / 551 ms ở 40 km/h, 306 / 324 ms ở 50 km/h, 192 / 216 ms ở
  55 km/h và 89 / 118 ms ở 60 km/h.
- Công thức `D(v) = L_max(v) − L0` luôn thiên về an toàn: ở 360/360 trường hợp (chặn AEB và Perception im lặng,
  30–60 km/h) thời hạn mô phỏng dài hơn 20–38 ms. Khoảng hai phần ba độ lệch ở 60 km/h đến từ lực cản lăn
  0.1 m/s² mà công thức bỏ qua.
- Với flood, thời hạn dài hơn (447 ms trung bình ở 50 km/h, 153 ms ở 60 km/h) nhờ watchdog đã phanh nhẹ.
- Thời điểm tấn công ngay trước lần phanh đầu tiên là xấu nhất trong 8 thời điểm đã thử (−50 đến +400 ms).
- **Mức phanh khi phát hiện**: 1.6 và 4 m/s² không cứu được trường hợp nào ở 50 và 60 km/h, dù phát hiện ngay.
  8 m/s² nới thời hạn xấu nhất ở 60 km/h từ 89 lên 425 ms.
- **Phanh tăng dần 30 m/s³** (giả định): thời hạn xấu nhất còn 207 ms ở 50 km/h và 95 ms ở 55 km/h. Ở 60 km/h, 3/30
  lần va chạm **ngay cả khi không bị tấn công**: với giả định này, cấu hình AEB hiện tại không đủ cho 60 km/h.

## 5.4 RQ3: bộ phát hiện (N3, Hình 12)

Ở 50 km/h, mọi phương pháp phát hiện được tấn công đều kịp. Khác biệt xuất hiện ở 60 km/h (mạng gốc, k = 3):

| Bộ phát hiện | flood | chặn AEB | Perception im lặng |
|---|---|---|---|
| từng frame (2/6) | 0/30 | 0/30 | 0/30 |
| cửa sổ 10 và 20 ms | 0/30 | 0/30 | 0/30 |
| cửa sổ 50 ms | 0/30 | 0/30 | 3/30 |
| cửa sổ 100 ms | 0/30 | 3/30 | 9/30 |
| cửa sổ 200 ms | 12/30 | 16/30 | 20/30 |
| Binning (Blevins 2021) | 30/30 | 30/30 | 30/30 |

*Số lần va chạm. Khoảng tin cậy Wilson 95 % ở `report/tables/N3_detectors.csv`.*

- Mọi cỡ cửa sổ đều phát hiện 30/30 lần ở ba tấn công này: **cùng tỉ lệ phát hiện 100 % nhưng kết quả an toàn khác
  nhau**.
- Luật từng frame phát hiện chậm nhất sau 0.5 ms (flood), 16.2 ms (chặn AEB) và 76.4 ms (Perception im lặng). Số
  cuối bị chu kỳ 50 ms của ObjectList quyết định, vì phải chờ 2.5 chu kỳ mới kết luận là mất.
- Binning chỉ nhắm frame bị chèn: bắt chèn AEB giả sau 11.2 ms, và không báo gì khi frame bị mất. Đây là giới hạn
  phạm vi của phương pháp, không phải lỗi cài đặt.
- **Mạo danh AEB** (đúng ID, chu kỳ, counter, CRC): không phương pháp nào phát hiện, 30/30 va chạm.
- **Báo động giả**: khi mất ngẫu nhiên 0.1 % frame, các bộ phát hiện coi mỗi lỗi counter là tấn công (cửa sổ k = 3,
  từng frame 1/1) báo giả 99–108 đợt trong 290 s; đòi 2 lỗi trong 6 frame thì còn 0. Trên 663 s log vcan0: từng
  frame 0, cửa sổ 100 ms 2 báo động. Không có báo động trong 663 s chỉ chứng minh được dưới khoảng 16 lần mỗi
  giờ (95 %), chưa đủ để cho phép phanh gấp tự động.

## 5.5 RQ4: thiết kế mạng (N4, Hình 13)

60 km/h, Perception im lặng:

| Thiết kế | Tải | L0 lớn nhất | Thời hạn xấu nhất | Luật thiếu frame cần |
|---|---|---|---|---|
| gốc: 500 kbit/s, ObjectList 50 ms | 17.6 % | 51.9 ms | 97.8 ms | 76 ms |
| 250 kbit/s | 35.2 % | 52.1 ms | 97.8 ms | 76 ms |
| 1000 kbit/s | 8.8 % | 51.9 ms | 97.8 ms | 76 ms |
| gán ID `naive` | 17.6 % | 51.9 ms | 97.8 ms | 76 ms |
| 2 bus qua gateway | – | 51.9 ms | 97.8 ms | 76 ms |
| ObjectList 20 ms | 24.9 % | 26.3 ms | 123.9 ms | 31 ms |
| ObjectList 10 ms | 37.0 % | 17.0 ms | 132.0 ms | 16 ms |

- **Bitrate, gán ID và số bus gần như không đổi thời hạn**, vì L0 do lấy mẫu quyết định, không do truyền.
- **Chu kỳ ObjectList là đòn bẩy chính**: 20 ms tăng thời hạn xấu nhất từ 97.8 lên 123.9 ms và giảm thời gian phát
  hiện từ 76 xuống 31 ms, tức biên tăng từ khoảng 22 lên 93 ms. Mọi WCRT vẫn dưới chu kỳ.
- **Mạng gốc ở ngay giới hạn.** `rel_vx` có bước 0.25 m/s nên làm tròn dời lúc AEB kích hoạt, và 60 km/h là một tốc độ
  có lợi. Ở 60.5 km/h, thời hạn xấu nhất của mạng gốc còn 71.7 ms và luật thiếu frame không kịp ở 4/30 seed; với
  ObjectList 20 ms là 102.3 ms và 0/30.
- **Hai bus không tự bảo vệ được AEB.** Flood trên bus ADAS không sang bus chassis nhưng vẫn chặn ObjectList. ECU
  phanh không thấy frame lạ, chỉ thấy thiếu ObjectList, nên luật từng frame cần 77 ms thay vì 0.5 ms.

## 5.6 Minh họa trên CARLA (Hình 14)

Cùng tình huống ở 50 km/h trên một đoạn thẳng của Town02, mỗi màn 5 lần: A không tấn công, dừng cách 4.4–5.0 m; B flood,
không phát hiện, va chạm ở 40.7–41.0 km/h; C flood, phát hiện từng frame sau 0.27–0.35 ms, dừng cách 6.1–6.6 m. Cả 15
lần đúng kịch bản. Tốc độ va chạm màn B gần với sim2d (40.2 km/h). Phanh của xe CARLA đã được hiệu chỉnh nên đây
là minh họa, không phải kiểm chứng độc lập.

## 5.7 Kết quả phụ

- **Lỗi và mất frame (E7, Hình 6)**: bus-off xuất hiện khi xác suất lỗi khung ở giữa 10 và 12 %. Online, khi Control im
  lặng, actuator vào trạng thái an toàn sau 30.4–32.8 ms.
- **Gateway UDP (Hình 9)**: batch 1 cho p50 0.26 ms, p99 0.81 ms; không mất gói.
- **Bộ phát hiện cửa sổ 100 ms trên vcan0 (E8/E9, Hình 7, 8)**: TPR ≥ 0.99, trễ 52–61 ms với k = 3.
