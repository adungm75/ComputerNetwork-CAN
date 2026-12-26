# Kết quả vòng kín N1–N5

> Sinh tự động: `python -m canav.analysis.loop`. Không sửa tay. 30 seed mỗi ô; tỉ lệ kèm
> khoảng tin cậy Wilson 95 %. Kịch bản: `src/canav/experiments/closed_loop.py`.

## Không tấn công
| km/h | va chạm | khoảng cách còn lại nhỏ nhất [m] | L0 trung bình [ms] | L0 lớn nhất [ms] | L_max [ms] |
|---|---|---|---|---|---|
| 10 | 0/30 [0–11 %] | 2.3 | 52.3 | 78.0 | 1268.5 |
| 20 | 0/30 [0–11 %] | 2.5 | 60.6 | 86.3 | 1037.0 |
| 30 | 0/30 [0–11 %] | 3.6 | 58.4 | 84.0 | 805.6 |
| 40 | 0/30 [0–11 %] | 5.7 | 58.4 | 85.8 | 574.1 |
| 50 | 0/30 [0–11 %] | 4.1 | 56.1 | 77.4 | 342.6 |
| 60 | 0/30 [0–11 %] | 1.4 | 33.5 | 61.3 | 111.1 |

## N1. Tấn công không bị phát hiện (Hình 10)
| tấn công | km/h | va chạm | v va chạm trung bình [km/h] |
|---|---|---|---|
| flood 0x000 | 10 | 0/30 [0–11 %] | 0.0 |
| flood 0x000 | 20 | 30/30 [89–100 %] | 7.0 |
| flood 0x000 | 30 | 30/30 [89–100 %] | 19.3 |
| flood 0x000 | 40 | 30/30 [89–100 %] | 29.9 |
| flood 0x000 | 50 | 30/30 [89–100 %] | 40.3 |
| flood 0x000 | 60 | 30/30 [89–100 %] | 50.3 |
| Perception im lặng | 10 | 30/30 [89–100 %] | 9.9 |
| Perception im lặng | 20 | 30/30 [89–100 %] | 19.9 |
| Perception im lặng | 30 | 30/30 [89–100 %] | 29.9 |
| Perception im lặng | 40 | 30/30 [89–100 %] | 39.9 |
| Perception im lặng | 50 | 30/30 [89–100 %] | 49.9 |
| Perception im lặng | 60 | 30/30 [89–100 %] | 59.9 |
| chặn AEB_BrakeRequest | 10 | 30/30 [89–100 %] | 9.9 |
| chặn AEB_BrakeRequest | 20 | 30/30 [89–100 %] | 19.9 |
| chặn AEB_BrakeRequest | 30 | 30/30 [89–100 %] | 29.9 |
| chặn AEB_BrakeRequest | 40 | 30/30 [89–100 %] | 39.9 |
| chặn AEB_BrakeRequest | 50 | 30/30 [89–100 %] | 49.9 |
| chặn AEB_BrakeRequest | 60 | 30/30 [89–100 %] | 59.9 |
| bus-off node AEB | 10 | 30/30 [89–100 %] | 9.9 |
| bus-off node AEB | 20 | 30/30 [89–100 %] | 19.9 |
| bus-off node AEB | 30 | 30/30 [89–100 %] | 29.9 |
| bus-off node AEB | 40 | 30/30 [89–100 %] | 39.9 |
| bus-off node AEB | 50 | 30/30 [89–100 %] | 49.9 |
| bus-off node AEB | 60 | 30/30 [89–100 %] | 59.9 |
| chèn AEB giả | 10 | 16/30 [36–70 %] | 9.8 |
| chèn AEB giả | 20 | 16/30 [36–70 %] | 19.8 |
| chèn AEB giả | 30 | 16/30 [36–70 %] | 29.8 |
| chèn AEB giả | 40 | 16/30 [36–70 %] | 39.8 |
| chèn AEB giả | 50 | 17/30 [39–73 %] | 47.7 |
| chèn AEB giả | 60 | 17/30 [39–73 %] | 58.0 |
| mạo danh AEB | 10 | 30/30 [89–100 %] | 9.9 |
| mạo danh AEB | 20 | 30/30 [89–100 %] | 19.9 |
| mạo danh AEB | 30 | 30/30 [89–100 %] | 29.9 |
| mạo danh AEB | 40 | 30/30 [89–100 %] | 39.9 |
| mạo danh AEB | 50 | 30/30 [89–100 %] | 49.9 |
| mạo danh AEB | 60 | 30/30 [89–100 %] | 59.9 |

### Flood không bão hòa, 60 km/h, bắt đầu 300 ms trước lúc phanh
| gán ID | tải do tấn công [%] | va chạm | v va chạm trung bình [km/h] |
|---|---|---|---|
| safety_first | 100.0 | 30/30 [89–100 %] | 48.1 |
| safety_first | 90.0 | 30/30 [89–100 %] | 59.9 |
| safety_first | 84.4 | 0/30 [0–11 %] | 0.0 |
| safety_first | 75.0 | 0/30 [0–11 %] | 0.0 |
| safety_first | 50.0 | 0/30 [0–11 %] | 0.0 |
| naive | 100.0 | 30/30 [89–100 %] | 48.1 |
| naive | 90.0 | 30/30 [89–100 %] | 48.4 |
| naive | 84.4 | 14/30 [30–64 %] | 19.3 |
| naive | 75.0 | 0/30 [0–11 %] | 0.0 |
| naive | 50.0 | 0/30 [0–11 %] | 0.0 |

## N2. Thời hạn phát hiện (Hình 11)
Sai số = thời hạn mô phỏng − [L_max(v) − thời điểm tấn công]; cột cuối thêm lực cản lăn 0.1 m/s². Ô bị chặn trên (1500 ms) không tính sai số.

| tấn công | km/h | L_max [ms] | thời hạn min [ms] | trung bình ± CI [ms] | chặn trên | sai số [ms] | sai số có lực cản lăn [ms] |
|---|---|---|---|---|---|---|---|
| flood 0x000 | 30 | 805.6 | 1148.3 | 1204.3 ± 9.7 | 0 | 456.1 | 444.7 |
| flood 0x000 | 40 | 574.1 | 738.1 | 787.0 ± 8.0 | 0 | 270.3 | 255.1 |
| flood 0x000 | 45 | 458.3 | 589.0 | 626.7 ± 8.5 | 0 | 213.0 | 195.9 |
| flood 0x000 | 50 | 342.6 | 408.0 | 440.1 ± 7.3 | 0 | 152.6 | 133.7 |
| flood 0x000 | 55 | 226.9 | 245.1 | 285.0 ± 8.4 | 0 | 105.3 | 84.4 |
| flood 0x000 | 60 | 111.1 | 104.8 | 144.7 ± 9.2 | 0 | 66.1 | 43.3 |
| chặn AEB_BrakeRequest | 30 | 805.6 | 748.9 | 774.1 ± 5.4 | 0 | 25.9 | 14.5 |
| chặn AEB_BrakeRequest | 40 | 574.1 | 518.2 | 544.3 ± 5.1 | 0 | 27.6 | 12.5 |
| chặn AEB_BrakeRequest | 45 | 458.3 | 419.5 | 441.4 ± 5.5 | 0 | 27.7 | 10.7 |
| chặn AEB_BrakeRequest | 50 | 342.6 | 295.7 | 317.6 ± 5.2 | 0 | 30.1 | 11.2 |
| chặn AEB_BrakeRequest | 55 | 226.9 | 185.2 | 210.0 ± 5.9 | 0 | 30.3 | 9.4 |
| chặn AEB_BrakeRequest | 60 | 111.1 | 84.8 | 111.7 ± 6.5 | 0 | 33.1 | 10.3 |
| Perception im lặng | 30 | 805.6 | 758.3 | 780.1 ± 5.4 | 0 | 25.9 | 14.5 |
| Perception im lặng | 40 | 574.1 | 528.0 | 550.3 ± 5.2 | 0 | 27.6 | 12.5 |
| Perception im lặng | 45 | 458.3 | 425.2 | 447.5 ± 5.7 | 0 | 27.7 | 10.7 |
| Perception im lặng | 50 | 342.6 | 304.5 | 323.6 ± 5.3 | 0 | 30.1 | 11.2 |
| Perception im lặng | 55 | 226.9 | 194.1 | 216.0 ± 5.9 | 0 | 30.3 | 9.4 |
| Perception im lặng | 60 | 111.1 | 90.8 | 117.7 ± 6.1 | 0 | 33.1 | 10.3 |

### Thời điểm bắt đầu tấn công (60 km/h, chặn AEB; 0 = lúc bắt đầu phanh)
| bắt đầu [ms] | thời hạn min [ms] | trung bình ± CI [ms] | chặn trên |
|---|---|---|---|
| -50.0 | 133.8 | 160.7 ± 6.5 | 0 |
| -20.0 | 103.8 | 130.7 ± 6.5 | 0 |
| -1.0 | 84.8 | 111.7 ± 6.5 | 0 |
| 20.0 | 104.2 | 134.7 ± 6.1 | 0 |
| 50.0 | 103.3 | 129.3 ± 5.4 | 0 |
| 100.0 | 93.9 | 121.5 ± 5.1 | 0 |
| 200.0 | 93.8 | 115.6 ± 4.4 | 0 |
| 400.0 | 96.7 | 123.0 ± 4.9 | 0 |

### Mức phanh tại chỗ khi phát hiện
| km/h | phanh [m/s²] | không cứu được | thời hạn min [ms] | trung bình ± CI [ms] |
|---|---|---|---|---|
| 50 | 1.6 | 30 | – | – |
| 50 | 4.0 | 30 | – | – |
| 50 | 6.0 | 0 | 295.7 | 317.6 ± 5.2 |
| 50 | 8.0 | 0 | 575.6 | 597.9 ± 5.1 |
| 60 | 1.6 | 30 | – | – |
| 60 | 4.0 | 30 | – | – |
| 60 | 6.0 | 0 | 84.8 | 111.7 ± 6.5 |
| 60 | 8.0 | 0 | 414.6 | 447.7 ± 6.7 |

### Phanh tăng dần 30 m/s³ (giả định)
| km/h | va chạm dù không tấn công | không cứu được | thời hạn min [ms] | trung bình ± CI [ms] |
|---|---|---|---|---|
| 30 | 0 | 0 | 650.4 | 681.4 ± 5.0 |
| 40 | 0 | 0 | 427.0 | 450.9 ± 4.7 |
| 50 | 0 | 0 | 205.7 | 224.3 ± 4.8 |
| 55 | 0 | 0 | 85.2 | 118.3 ± 6.0 |
| 60 | 6 | 6 | 1.3 | 24.0 ± 5.6 |

### Quét mịn quanh 60 km/h, Perception im lặng
`rel_vx` có bước 0.25 m/s trên CAN nên làm tròn có thể kéo AEB sớm hoặc muộn; cột cuối là số seed mà luật thiếu frame (1.5 T + 1 ms) chậm hơn thời hạn.

| mạng | km/h | L_max [ms] | L0 lớn nhất [ms] | thời hạn min [ms] | trung bình ± CI [ms] | không kịp |
|---|---|---|---|---|---|---|
| gốc (500 kbit/s, 50 ms) | 58.0 | 157.4 | 77.6 | 119.8 | 140.7 ± 4.8 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 58.5 | 145.8 | 71.5 | 114.4 | 138.2 ± 5.8 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 59.0 | 134.3 | 77.8 | 95.4 | 117.0 ± 5.3 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 59.5 | 122.7 | 76.2 | 84.3 | 114.1 ± 6.0 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 60.5 | 99.5 | 76.4 | 64.7 | 89.0 ± 6.2 | 7/30 |
| ObjectList 20 ms | 58.0 | 157.4 | 51.5 | 147.0 | 158.9 ± 2.8 | 0/30 |
| ObjectList 20 ms | 58.5 | 145.8 | 41.9 | 143.7 | 155.2 ± 2.9 | 0/30 |
| ObjectList 20 ms | 59.0 | 134.3 | 53.9 | 116.7 | 134.6 ± 2.2 | 0/30 |
| ObjectList 20 ms | 59.5 | 122.7 | 42.1 | 120.5 | 131.4 ± 2.5 | 0/30 |
| ObjectList 20 ms | 60.5 | 99.5 | 42.4 | 95.3 | 107.3 ± 2.4 | 0/30 |

## N3. Bộ phát hiện (Hình 12)
Cửa sổ: k = 3. Độ trễ tính từ lúc bắt đầu tấn công; va chạm khi xe phanh tại chỗ lúc có cảnh báo.

### Mạng: gốc (500 kbit/s, 50 ms)
| tấn công | km/h | bộ phát hiện | phát hiện | trễ trung bình [ms] | trễ lớn nhất [ms] | va chạm |
|---|---|---|---|---|---|---|
| flood 0x000 | 50 | cửa sổ 10 ms, k=3 | 30/30 | 4.7 | 9.9 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 20 ms, k=3 | 30/30 | 10.1 | 19.4 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 50 ms, k=3 | 30/30 | 28.3 | 50.0 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 100 ms, k=3 | 30/30 | 55.3 | 99.4 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 200 ms, k=3 | 30/30 | 106.0 | 194.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.4 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.4 | 0/30 [0–11 %] |
| flood 0x000 | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| flood 0x000 | 60 | cửa sổ 10 ms, k=3 | 30/30 | 4.7 | 9.9 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 20 ms, k=3 | 30/30 | 10.1 | 19.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 50 ms, k=3 | 30/30 | 28.3 | 50.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 100 ms, k=3 | 30/30 | 52.0 | 99.4 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 200 ms, k=3 | 30/30 | 109.3 | 194.5 | 13/30 [27–61 %] |
| flood 0x000 | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.4 | 0/30 [0–11 %] |
| flood 0x000 | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.4 | 0/30 [0–11 %] |
| flood 0x000 | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 50 | cửa sổ 10 ms, k=3 | 30/30 | 80.4 | 86.2 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 20 ms, k=3 | 30/30 | 86.1 | 96.0 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 50 ms, k=3 | 30/30 | 99.3 | 123.6 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 100 ms, k=3 | 30/30 | 101.3 | 147.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 200 ms, k=3 | 30/30 | 145.4 | 244.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 76.3 | 76.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 76.3 | 76.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 60 | cửa sổ 10 ms, k=3 | 30/30 | 80.4 | 86.2 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 20 ms, k=3 | 30/30 | 84.8 | 96.0 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 50 ms, k=3 | 30/30 | 99.3 | 123.6 | 4/30 [5–30 %] |
| Perception im lặng | 60 | cửa sổ 100 ms, k=3 | 30/30 | 101.3 | 147.9 | 11/30 [22–54 %] |
| Perception im lặng | 60 | cửa sổ 200 ms, k=3 | 30/30 | 162.0 | 244.8 | 22/30 [56–86 %] |
| Perception im lặng | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 76.3 | 76.5 | 0/30 [0–11 %] |
| Perception im lặng | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 76.3 | 76.5 | 0/30 [0–11 %] |
| Perception im lặng | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.3 | 25.6 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 20 ms, k=3 | 30/30 | 21.4 | 31.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 50 ms, k=3 | 30/30 | 36.6 | 58.9 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 100 ms, k=3 | 30/30 | 65.3 | 108.3 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 200 ms, k=3 | 30/30 | 119.3 | 209.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.4 | 25.6 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 20 ms, k=3 | 30/30 | 20.8 | 30.8 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 50 ms, k=3 | 30/30 | 36.6 | 58.9 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 100 ms, k=3 | 30/30 | 55.3 | 108.3 | 4/30 [5–30 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 200 ms, k=3 | 30/30 | 116.0 | 200.4 | 16/30 [36–70 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.3 | 25.6 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 20 ms, k=3 | 30/30 | 21.4 | 31.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 50 ms, k=3 | 30/30 | 36.6 | 58.9 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 100 ms, k=3 | 30/30 | 65.3 | 108.3 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 200 ms, k=3 | 30/30 | 119.3 | 209.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.4 | 25.6 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 20 ms, k=3 | 30/30 | 20.8 | 30.8 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 50 ms, k=3 | 30/30 | 36.6 | 58.9 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 100 ms, k=3 | 30/30 | 55.3 | 108.3 | 4/30 [5–30 %] |
| bus-off node AEB | 60 | cửa sổ 200 ms, k=3 | 30/30 | 116.0 | 200.4 | 16/30 [36–70 %] |
| bus-off node AEB | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.3 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chèn AEB giả | 50 | cửa sổ 10 ms, k=3 | 30/30 | 15.0 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 20 ms, k=3 | 30/30 | 21.4 | 31.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 50 ms, k=3 | 30/30 | 36.6 | 58.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 100 ms, k=3 | 30/30 | 65.3 | 108.3 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 200 ms, k=3 | 30/30 | 119.3 | 209.2 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | Binning α=3.5 | 30/30 | 11.2 | 11.2 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 10 ms, k=3 | 30/30 | 15.0 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 20 ms, k=3 | 30/30 | 20.8 | 30.8 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 50 ms, k=3 | 30/30 | 36.6 | 58.9 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 100 ms, k=3 | 30/30 | 55.3 | 108.3 | 2/30 [2–21 %] |
| chèn AEB giả | 60 | cửa sổ 200 ms, k=3 | 30/30 | 116.0 | 200.4 | 8/30 [14–44 %] |
| chèn AEB giả | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | Binning α=3.5 | 30/30 | 11.2 | 11.2 | 0/30 [0–11 %] |
| mạo danh AEB | 50 | cửa sổ 10 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 20 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 50 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 100 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 200 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | từng frame, 1/1 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | từng frame, 2/6 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 10 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 20 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 50 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 100 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 200 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | từng frame, 1/1 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | từng frame, 2/6 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |

### Mạng: ObjectList 20 ms
| tấn công | km/h | bộ phát hiện | phát hiện | trễ trung bình [ms] | trễ lớn nhất [ms] | va chạm |
|---|---|---|---|---|---|---|
| flood 0x000 | 50 | cửa sổ 10 ms, k=3 | 30/30 | 4.8 | 10.0 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 20 ms, k=3 | 30/30 | 8.9 | 19.9 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 50 ms, k=3 | 30/30 | 30.8 | 50.4 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 100 ms, k=3 | 30/30 | 49.5 | 100.2 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 200 ms, k=3 | 30/30 | 93.5 | 188.1 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| flood 0x000 | 60 | cửa sổ 10 ms, k=3 | 30/30 | 4.8 | 10.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 20 ms, k=3 | 30/30 | 8.9 | 19.9 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 50 ms, k=3 | 30/30 | 22.4 | 45.8 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 100 ms, k=3 | 30/30 | 49.5 | 96.8 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 200 ms, k=3 | 30/30 | 110.1 | 193.3 | 6/30 [10–37 %] |
| flood 0x000 | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 50 | cửa sổ 10 ms, k=3 | 30/30 | 36.6 | 41.2 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 20 ms, k=3 | 30/30 | 40.4 | 51.0 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 50 ms, k=3 | 30/30 | 55.9 | 80.7 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 100 ms, k=3 | 30/30 | 69.6 | 120.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 200 ms, k=3 | 30/30 | 126.9 | 213.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 31.3 | 31.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 31.3 | 31.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 60 | cửa sổ 10 ms, k=3 | 30/30 | 36.6 | 41.2 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 20 ms, k=3 | 30/30 | 40.4 | 51.0 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 50 ms, k=3 | 30/30 | 59.2 | 80.0 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 100 ms, k=3 | 30/30 | 66.2 | 113.7 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 200 ms, k=3 | 30/30 | 123.6 | 210.2 | 14/30 [30–64 %] |
| Perception im lặng | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 31.3 | 31.5 | 0/30 [0–11 %] |
| Perception im lặng | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 31.3 | 31.5 | 0/30 [0–11 %] |
| Perception im lặng | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.2 | 25.5 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 20 ms, k=3 | 30/30 | 22.2 | 30.8 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 50 ms, k=3 | 30/30 | 37.4 | 60.9 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 100 ms, k=3 | 30/30 | 59.5 | 110.9 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 200 ms, k=3 | 30/30 | 120.1 | 208.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.2 | 25.5 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 20 ms, k=3 | 30/30 | 22.2 | 30.8 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 50 ms, k=3 | 30/30 | 32.4 | 61.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 100 ms, k=3 | 30/30 | 59.5 | 103.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 200 ms, k=3 | 30/30 | 116.8 | 208.1 | 14/30 [30–64 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.2 | 25.5 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 20 ms, k=3 | 30/30 | 22.2 | 30.8 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 50 ms, k=3 | 30/30 | 37.4 | 60.9 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 100 ms, k=3 | 30/30 | 59.5 | 110.9 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 200 ms, k=3 | 30/30 | 120.1 | 208.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.2 | 25.5 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 20 ms, k=3 | 30/30 | 22.2 | 30.8 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 50 ms, k=3 | 30/30 | 32.4 | 61.0 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 100 ms, k=3 | 30/30 | 59.5 | 103.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 200 ms, k=3 | 30/30 | 116.8 | 208.1 | 14/30 [30–64 %] |
| bus-off node AEB | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chèn AEB giả | 50 | cửa sổ 10 ms, k=3 | 30/30 | 15.2 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 20 ms, k=3 | 30/30 | 22.2 | 30.8 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 50 ms, k=3 | 30/30 | 37.4 | 60.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 100 ms, k=3 | 30/30 | 59.5 | 110.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 200 ms, k=3 | 30/30 | 120.1 | 208.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.2 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | Binning α=3.5 | 30/30 | 11.2 | 11.4 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 10 ms, k=3 | 30/30 | 15.2 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 20 ms, k=3 | 30/30 | 22.2 | 30.8 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 50 ms, k=3 | 30/30 | 32.4 | 61.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 100 ms, k=3 | 30/30 | 59.5 | 103.2 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 200 ms, k=3 | 30/30 | 116.8 | 208.1 | 8/30 [14–44 %] |
| chèn AEB giả | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.2 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | Binning α=3.5 | 30/30 | 11.2 | 11.4 | 0/30 [0–11 %] |
| mạo danh AEB | 50 | cửa sổ 10 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 20 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 50 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 100 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | cửa sổ 200 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | từng frame, 1/1 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | từng frame, 2/6 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 10 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 20 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 50 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 100 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | cửa sổ 200 ms, k=3 | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | từng frame, 1/1 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | từng frame, 2/6 lỗi E2E | 0/30 | – | – | 30/30 [89–100 %] |
| mạo danh AEB | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |

### Mạng: 2 bus
| tấn công | km/h | bộ phát hiện | phát hiện | trễ trung bình [ms] | trễ lớn nhất [ms] | va chạm |
|---|---|---|---|---|---|---|
| flood trên bus ADAS | 50 | cửa sổ 10 ms, k=3 | 30/30 | 81.1 | 86.3 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 20 ms, k=3 | 30/30 | 86.8 | 96.6 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 50 ms, k=3 | 30/30 | 99.3 | 123.6 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 100 ms, k=3 | 30/30 | 101.3 | 147.9 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 200 ms, k=3 | 30/30 | 145.4 | 244.5 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 77.0 | 77.3 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 77.0 | 77.3 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| flood trên bus ADAS | 60 | cửa sổ 10 ms, k=3 | 30/30 | 81.1 | 86.3 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | cửa sổ 20 ms, k=3 | 30/30 | 84.8 | 96.0 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | cửa sổ 50 ms, k=3 | 30/30 | 99.3 | 123.6 | 4/30 [5–30 %] |
| flood trên bus ADAS | 60 | cửa sổ 100 ms, k=3 | 30/30 | 101.3 | 147.9 | 11/30 [22–54 %] |
| flood trên bus ADAS | 60 | cửa sổ 200 ms, k=3 | 30/30 | 162.0 | 244.8 | 22/30 [56–86 %] |
| flood trên bus ADAS | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 77.0 | 77.3 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 77.0 | 77.3 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 50 | cửa sổ 10 ms, k=3 | 30/30 | 81.1 | 86.3 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 20 ms, k=3 | 30/30 | 86.8 | 96.6 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 50 ms, k=3 | 30/30 | 99.3 | 123.6 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 100 ms, k=3 | 30/30 | 101.3 | 147.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 200 ms, k=3 | 30/30 | 145.4 | 244.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 77.1 | 77.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 77.1 | 77.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 60 | cửa sổ 10 ms, k=3 | 30/30 | 81.1 | 86.3 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 20 ms, k=3 | 30/30 | 84.8 | 96.0 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 50 ms, k=3 | 30/30 | 99.3 | 123.6 | 4/30 [5–30 %] |
| Perception im lặng | 60 | cửa sổ 100 ms, k=3 | 30/30 | 101.3 | 147.9 | 11/30 [22–54 %] |
| Perception im lặng | 60 | cửa sổ 200 ms, k=3 | 30/30 | 162.0 | 244.8 | 22/30 [56–86 %] |
| Perception im lặng | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 77.1 | 77.5 | 0/30 [0–11 %] |
| Perception im lặng | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 77.1 | 77.5 | 0/30 [0–11 %] |
| Perception im lặng | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |

### Báo động giả
`ideal`: SimPy; `lossy`: SimPy mất ngẫu nhiên 0.1 % frame; `vcan0`: log online trước tấn công và các log không tấn công dài 10 phút và 1 giờ. Báo động cách nhau dưới 1 s tính là một đợt (nên báo động liên tục chỉ thành một đợt, xem cột số báo động). Không có báo động giả thì ghi cận trên Poisson 95 % (3/T).

| nguồn | bộ phát hiện | đợt báo động giả | số báo động | thời gian [s] | đợt mỗi giờ | cận trên nếu 0 |
|---|---|---|---|---|---|---|
| ideal | cửa sổ 10 ms, k=2 | 5 | 2029 | 290.0 | 62.1 | – |
| ideal | cửa sổ 10 ms, k=3 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 10 ms, k=4 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 10 ms, k=5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 20 ms, k=2 | 1 | 290 | 290.0 | 12.4 | – |
| ideal | cửa sổ 20 ms, k=3 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 20 ms, k=4 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 20 ms, k=5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 50 ms, k=2 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 50 ms, k=3 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 50 ms, k=4 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 50 ms, k=5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 100 ms, k=2 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 100 ms, k=3 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 100 ms, k=4 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 100 ms, k=5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 200 ms, k=2 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 200 ms, k=3 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 200 ms, k=4 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 200 ms, k=5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | từng frame, 1/1 lỗi E2E | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | từng frame, 2/6 lỗi E2E | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | Binning α=3.5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| lossy | cửa sổ 10 ms, k=2 | 57 | 2205 | 290.0 | 707.6 | – |
| lossy | cửa sổ 10 ms, k=3 | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 10 ms, k=4 | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 10 ms, k=5 | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=2 | 99 | 527 | 290.0 | 1229.0 | – |
| lossy | cửa sổ 20 ms, k=3 | 108 | 243 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=4 | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=5 | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 50 ms, k=2 | 107 | 239 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 50 ms, k=3 | 107 | 239 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 50 ms, k=4 | 107 | 239 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 50 ms, k=5 | 107 | 239 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 100 ms, k=2 | 105 | 236 | 290.0 | 1303.4 | – |
| lossy | cửa sổ 100 ms, k=3 | 105 | 236 | 290.0 | 1303.4 | – |
| lossy | cửa sổ 100 ms, k=4 | 105 | 236 | 290.0 | 1303.4 | – |
| lossy | cửa sổ 100 ms, k=5 | 105 | 236 | 290.0 | 1303.4 | – |
| lossy | cửa sổ 200 ms, k=2 | 96 | 227 | 290.0 | 1191.7 | – |
| lossy | cửa sổ 200 ms, k=3 | 96 | 227 | 290.0 | 1191.7 | – |
| lossy | cửa sổ 200 ms, k=4 | 96 | 227 | 290.0 | 1191.7 | – |
| lossy | cửa sổ 200 ms, k=5 | 96 | 227 | 290.0 | 1191.7 | – |
| lossy | từng frame, 1/1 lỗi E2E | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | từng frame, 2/6 lỗi E2E | 0 | 0 | 290.0 | 0.0 | 37.2 |
| lossy | Binning α=3.5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| vcan0 | cửa sổ 10 ms, k=2 | 259 | 29778 | 4258.4 | 219.0 | – |
| vcan0 | cửa sổ 10 ms, k=3 | 1 | 1 | 4258.4 | 0.8 | – |
| vcan0 | cửa sổ 10 ms, k=4 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 10 ms, k=5 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 20 ms, k=2 | 154 | 582 | 4258.4 | 130.2 | – |
| vcan0 | cửa sổ 20 ms, k=3 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 20 ms, k=4 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 20 ms, k=5 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 50 ms, k=2 | 1071 | 4295 | 4258.4 | 905.4 | – |
| vcan0 | cửa sổ 50 ms, k=3 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 50 ms, k=4 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 50 ms, k=5 | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | cửa sổ 100 ms, k=2 | 54 | 57 | 4258.4 | 45.7 | – |
| vcan0 | cửa sổ 100 ms, k=3 | 29 | 29 | 4258.4 | 24.5 | – |
| vcan0 | cửa sổ 100 ms, k=4 | 29 | 29 | 4258.4 | 24.5 | – |
| vcan0 | cửa sổ 100 ms, k=5 | 11 | 11 | 4258.4 | 9.3 | – |
| vcan0 | cửa sổ 200 ms, k=2 | 138 | 193 | 4258.4 | 116.7 | – |
| vcan0 | cửa sổ 200 ms, k=3 | 24 | 24 | 4258.4 | 20.3 | – |
| vcan0 | cửa sổ 200 ms, k=4 | 23 | 23 | 4258.4 | 19.4 | – |
| vcan0 | cửa sổ 200 ms, k=5 | 22 | 22 | 4258.4 | 18.6 | – |
| vcan0 | từng frame, 1/1 lỗi E2E | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | từng frame, 2/6 lỗi E2E | 0 | 0 | 4258.4 | 0.0 | 2.5 |
| vcan0 | Binning α=3.5 | 0 | 0 | 4258.4 | 0.0 | 2.5 |

## N4. Thiết kế mạng, 60 km/h (Hình 13)
Cột luật 2.5 T là giá trị tính (1.5 T + 1 ms); giá trị đo trong vòng kín ở bảng N3.

| tấn công | thiết kế | L0 trung bình [ms] | L0 lớn nhất [ms] | thời hạn min [ms] | trung bình ± CI [ms] | luật 2.5 T [ms] | kịp |
|---|---|---|---|---|---|---|---|
| chặn AEB_BrakeRequest | gốc (500 kbit/s, 50 ms) | 33.5 | 61.3 | 84.8 | 111.7 ± 6.5 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | ID naive | 33.7 | 61.3 | 84.8 | 114.2 ± 8.0 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | 250 kbit/s | 34.1 | 61.5 | 84.6 | 111.0 ± 6.3 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | 1000 kbit/s | 33.0 | 61.2 | 84.9 | 112.2 ± 6.6 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | ObjectList 20 ms | 19.3 | 32.0 | 109.2 | 125.9 ± 2.5 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | ObjectList 10 ms | 17.0 | 26.1 | 115.0 | 128.2 ± 2.3 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | 2 bus | 34.5 | 61.3 | 84.8 | 110.7 ± 6.2 | 16.0 | 30/30 |
| Perception im lặng | gốc (500 kbit/s, 50 ms) | 33.5 | 61.3 | 90.8 | 117.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | ID naive | 33.7 | 61.3 | 90.8 | 117.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | 250 kbit/s | 34.1 | 61.5 | 90.8 | 117.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | 1000 kbit/s | 33.0 | 61.2 | 90.8 | 117.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | ObjectList 20 ms | 19.3 | 32.0 | 116.9 | 132.6 ± 2.6 | 31.0 | 30/30 |
| Perception im lặng | ObjectList 10 ms | 17.0 | 26.1 | 125.0 | 135.9 ± 2.1 | 16.0 | 30/30 |
| Perception im lặng | 2 bus | 34.5 | 61.3 | 90.8 | 117.7 ± 6.1 | 76.0 | 30/30 |

### Flood: một bus và hai bus
| cấu hình | km/h | thời hạn min [ms] | trung bình ± CI [ms] |
|---|---|---|---|
| 1 bus | 50 | 408.0 | 440.1 ± 7.3 |
| 1 bus | 60 | 104.8 | 144.7 ± 9.2 |
| 2 bus, flood trên ADAS | 50 | 304.5 | 323.6 ± 5.3 |
| 2 bus, flood trên ADAS | 60 | 90.8 | 117.7 ± 6.1 |

## Thời gian xử lý đo được
Tiến trình Python trên máy tính cá nhân, `vcan0`, 1 giờ (`scripts/measure_exec.py`), không phải vi điều khiển ô tô. Mô phỏng dùng p99 của `cycle` làm tròn lên ms.

| process | part | n | p50_us | p99_us | p99.9_us | max_us |
|---|---|---|---|---|---|---|
| ChassisSensors | cycle | 359464 | 1017.0 | 1358.1 | 1839.0 | 10353.8 |
| ChassisSensors | late | 359464 | 133.2 | 191.4 | 1740.8 | 8866.9 |
| GNSS | cycle | 35948 | 1149.1 | 1724.2 | 2170.8 | 4833.8 |
| GNSS | late | 35948 | 261.6 | 290.6 | 1345.7 | 8382.0 |
| Perception | cycle | 71890 | 3885.5 | 6016.7 | 9539.9 | 19326.3 |
| Perception | late | 71890 | 139.6 | 229.3 | 1569.8 | 7710.2 |
| Planning | cycle | 71894 | 1992.5 | 3134.1 | 5277.1 | 12218.2 |
| Planning | late | 71894 | 226.4 | 262.4 | 754.9 | 4711.8 |
| Planning | rx | 1401863 | 237.1 | 369.5 | 506.3 | 15940.3 |
| Control | cycle | 359446 | 838.7 | 1119.7 | 1493.4 | 6672.1 |
| Control | late | 359446 | 130.5 | 209.0 | 1726.1 | 7734.9 |
| Control | rx | 862665 | 220.5 | 369.9 | 489.3 | 9985.5 |
| AEB | cycle | 359476 | 452.2 | 652.5 | 1003.1 | 5446.2 |
| AEB | late | 359476 | 135.0 | 397.1 | 1752.1 | 11166.8 |
| AEB | rx | 575105 | 241.1 | 383.1 | 502.3 | 7814.2 |
| SteeringActuator | cycle | 359444 | 13.3 | 20.7 | 47.3 | 1917.5 |
| SteeringActuator | late | 359444 | 165.2 | 241.8 | 2323.5 | 7351.1 |
| SteeringActuator | rx | 359444 | 431.9 | 581.6 | 782.8 | 5639.6 |
| ThrottleBrakeActuator | cycle | 359450 | 13.4 | 18.1 | 32.6 | 385.1 |
| ThrottleBrakeActuator | late | 359450 | 144.9 | 182.9 | 1214.3 | 8431.7 |
| ThrottleBrakeActuator | rx | 718892 | 313.2 | 473.5 | 616.3 | 5545.7 |
| BodyHMI | cycle | 35946 | 1105.9 | 1779.4 | 2231.7 | 5463.1 |
| BodyHMI | late | 35946 | 180.1 | 296.9 | 1927.1 | 13408.3 |
| detector | frame | 2659938 | 96.1 | 173.5 | 200.4 | 9160.5 |
| detector | overdue | 2659938 | 30.0 | 58.9 | 80.4 | 6057.1 |

### Thời hạn theo tốc độ xử lý (N2 phần `exec`, 60 km/h)
| tấn công | hệ số thời gian xử lý | L0 lớn nhất [ms] | thời hạn min [ms] | trung bình ± CI [ms] | sai số [ms] |
|---|---|---|---|---|---|
| chặn AEB_BrakeRequest | 0.0 | 50.9 | 90.2 | 119.0 ± 5.7 | 33.1 |
| chặn AEB_BrakeRequest | 1.0 | 61.3 | 84.8 | 111.7 ± 6.5 | 33.1 |
| chặn AEB_BrakeRequest | 2.0 | 68.2 | 74.1 | 103.4 ± 6.4 | 33.1 |
| chặn AEB_BrakeRequest | 4.0 | 84.3 | 61.8 | 87.1 ± 6.0 | 33.1 |
| Perception im lặng | 0.0 | 50.9 | 97.8 | 124.7 ± 6.1 | 33.1 |
| Perception im lặng | 1.0 | 61.3 | 90.8 | 117.7 ± 6.1 | 33.1 |
| Perception im lặng | 2.0 | 68.2 | 83.8 | 110.7 ± 6.1 | 33.1 |
| Perception im lặng | 4.0 | 84.3 | 69.8 | 96.8 ± 6.1 | 33.1 |

### Quy tắc chu kỳ: g·T + T_v + C_P ≤ L_max(v) (N4 phần `period`)
Biên ≥ 0: quy tắc cho phép. `Không kịp`: số seed mà luật thiếu frame chậm hơn thời hạn.

| chu kỳ ObjectList [ms] | km/h | biên của quy tắc [ms] | thời hạn min [ms] | va chạm dù không tấn công | không kịp |
|---|---|---|---|---|---|
| 10.0 | 55 | 184.9 | 233.8 | 0 | 0/30 |
| 10.0 | 58 | 115.4 | 154.1 | 0 | 0/30 |
| 10.0 | 60 | 69.1 | 125.0 | 0 | 0/30 |
| 10.0 | 61 | 46.0 | 104.3 | 0 | 0/30 |
| 10.0 | 62 | 22.8 | 74.1 | 0 | 0/30 |
| 20.0 | 55 | 159.9 | 224.6 | 0 | 0/30 |
| 20.0 | 58 | 90.4 | 147.0 | 0 | 0/30 |
| 20.0 | 60 | 44.1 | 116.9 | 0 | 0/30 |
| 20.0 | 61 | 21.0 | 94.5 | 0 | 0/30 |
| 20.0 | 62 | -2.2 | 64.0 | 0 | 0/30 |
| 30.0 | 55 | 134.9 | 214.7 | 0 | 0/30 |
| 30.0 | 58 | 65.4 | 135.1 | 0 | 0/30 |
| 30.0 | 60 | 19.1 | 104.5 | 0 | 0/30 |
| 30.0 | 61 | -4.0 | 84.8 | 0 | 0/30 |
| 30.0 | 62 | -27.2 | 55.3 | 0 | 0/30 |
| 40.0 | 55 | 109.9 | 204.7 | 0 | 0/30 |
| 40.0 | 58 | 40.4 | 129.3 | 0 | 0/30 |
| 40.0 | 60 | -5.9 | 94.1 | 0 | 0/30 |
| 40.0 | 61 | -29.0 | 74.0 | 0 | 0/30 |
| 40.0 | 62 | -52.2 | 46.5 | 0 | 13/30 |
| 50.0 | 55 | 84.9 | 194.1 | 0 | 0/30 |
| 50.0 | 58 | 15.4 | 119.8 | 0 | 0/30 |
| 50.0 | 60 | -30.9 | 90.8 | 0 | 0/30 |
| 50.0 | 61 | -54.0 | 65.8 | 0 | 6/30 |
| 50.0 | 62 | -77.2 | 37.3 | 0 | 21/30 |

## N5. Phanh theo cấp
Mức và chính sách: `config/experiments/N5_graded.yaml`.

| chính sách | tấn công | km/h | phanh đầu tiên chậm nhất [ms] | va chạm | v va chạm trung bình [km/h] | khoảng cách nhỏ nhất [m] |
|---|---|---|---|---|---|---|
| full@confirm | flood 0x000 | 50 | 0.4 | 0/30 [0–11 %] | 0.0 | 4.1 |
| full@suspect | flood 0x000 | 50 | 0.4 | 0/30 [0–11 %] | 0.0 | 4.1 |
| light@suspect+full@confirm | flood 0x000 | 50 | 0.4 | 0/30 [0–11 %] | 0.0 | 4.1 |
| light@confirm+full@persist | flood 0x000 | 50 | 0.4 | 0/30 [0–11 %] | 0.0 | 4.1 |
| full@confirm | flood 0x000 | 60 | 0.4 | 0/30 [0–11 %] | 0.0 | 1.4 |
| full@suspect | flood 0x000 | 60 | 0.4 | 0/30 [0–11 %] | 0.0 | 1.4 |
| light@suspect+full@confirm | flood 0x000 | 60 | 0.4 | 0/30 [0–11 %] | 0.0 | 1.4 |
| light@confirm+full@persist | flood 0x000 | 60 | 0.4 | 0/30 [0–11 %] | 0.0 | 1.4 |
| full@confirm | Perception im lặng | 50 | 76.5 | 0/30 [0–11 %] | 0.0 | 3.1 |
| full@suspect | Perception im lặng | 50 | 26.5 | 0/30 [0–11 %] | 0.0 | 3.8 |
| light@suspect+full@confirm | Perception im lặng | 50 | 26.5 | 0/30 [0–11 %] | 0.0 | 3.3 |
| light@confirm+full@persist | Perception im lặng | 50 | 76.5 | 0/30 [0–11 %] | 0.0 | 2.2 |
| full@confirm | Perception im lặng | 60 | 76.5 | 0/30 [0–11 %] | 0.0 | 0.3 |
| full@suspect | Perception im lặng | 60 | 26.5 | 0/30 [0–11 %] | 0.0 | 1.1 |
| light@suspect+full@confirm | Perception im lặng | 60 | 26.5 | 0/30 [0–11 %] | 0.0 | 0.6 |
| light@confirm+full@persist | Perception im lặng | 60 | 76.5 | 29/30 [83–99 %] | 7.5 | 0.0 |
| full@confirm | chặn AEB_BrakeRequest | 50 | 16.3 | 0/30 [0–11 %] | 0.0 | 3.9 |
| full@suspect | chặn AEB_BrakeRequest | 50 | 6.3 | 0/30 [0–11 %] | 0.0 | 4.1 |
| light@suspect+full@confirm | chặn AEB_BrakeRequest | 50 | 6.3 | 0/30 [0–11 %] | 0.0 | 4.0 |
| light@confirm+full@persist | chặn AEB_BrakeRequest | 50 | 16.3 | 0/30 [0–11 %] | 0.0 | 3.7 |
| full@confirm | chặn AEB_BrakeRequest | 60 | 16.3 | 0/30 [0–11 %] | 0.0 | 1.1 |
| full@suspect | chặn AEB_BrakeRequest | 60 | 6.3 | 0/30 [0–11 %] | 0.0 | 1.2 |
| light@suspect+full@confirm | chặn AEB_BrakeRequest | 60 | 6.3 | 0/30 [0–11 %] | 0.0 | 1.1 |
| light@confirm+full@persist | chặn AEB_BrakeRequest | 60 | 16.3 | 0/30 [0–11 %] | 0.0 | 0.8 |
| full@confirm | bus-off node AEB | 50 | 16.3 | 0/30 [0–11 %] | 0.0 | 3.9 |
| full@suspect | bus-off node AEB | 50 | 6.3 | 0/30 [0–11 %] | 0.0 | 4.1 |
| light@suspect+full@confirm | bus-off node AEB | 50 | 6.3 | 0/30 [0–11 %] | 0.0 | 4.0 |
| light@confirm+full@persist | bus-off node AEB | 50 | 16.3 | 0/30 [0–11 %] | 0.0 | 3.7 |
| full@confirm | bus-off node AEB | 60 | 16.3 | 0/30 [0–11 %] | 0.0 | 1.1 |
| full@suspect | bus-off node AEB | 60 | 6.3 | 0/30 [0–11 %] | 0.0 | 1.2 |
| light@suspect+full@confirm | bus-off node AEB | 60 | 6.3 | 0/30 [0–11 %] | 0.0 | 1.1 |
| light@confirm+full@persist | bus-off node AEB | 60 | 16.3 | 0/30 [0–11 %] | 0.0 | 0.8 |
| full@confirm | chèn AEB giả | 50 | 21.0 | 0/30 [0–11 %] | 0.0 | 3.8 |
| full@suspect | chèn AEB giả | 50 | 11.0 | 0/30 [0–11 %] | 0.0 | 3.9 |
| light@suspect+full@confirm | chèn AEB giả | 50 | 11.0 | 0/30 [0–11 %] | 0.0 | 3.8 |
| light@confirm+full@persist | chèn AEB giả | 50 | 21.0 | 16/30 [36–70 %] | 37.2 | 0.0 |
| full@confirm | chèn AEB giả | 60 | 21.0 | 0/30 [0–11 %] | 0.0 | 1.1 |
| full@suspect | chèn AEB giả | 60 | 11.0 | 0/30 [0–11 %] | 0.0 | 1.3 |
| light@suspect+full@confirm | chèn AEB giả | 60 | 11.0 | 0/30 [0–11 %] | 0.0 | 1.2 |
| light@confirm+full@persist | chèn AEB giả | 60 | 21.0 | 17/30 [39–73 %] | 45.5 | 0.0 |

### Báo động giả khi mất frame ngẫu nhiên, 50 km/h
| chính sách | mất frame [%] | thời gian [s] | lần phanh | lần phanh mạnh | thời gian phanh [%] | giảm tốc lớn nhất, trung bình các run [km/h] | giảm tốc lớn nhất [km/h] |
|---|---|---|---|---|---|---|---|
| full@confirm | 0.1 | 290.0 | 0 | 0 | 0.0 | 0.0 | 0.0 |
| full@suspect | 0.1 | 290.0 | 168 | 168 | 35.9 | 48.0 | 50.0 |
| light@suspect+full@confirm | 0.1 | 290.0 | 168 | 0 | 35.9 | 14.6 | 29.7 |
| light@confirm+full@persist | 0.1 | 290.0 | 0 | 0 | 0.0 | 0.0 | 0.0 |
| full@confirm | 1.0 | 290.0 | 95 | 95 | 18.2 | 29.1 | 50.0 |
| full@suspect | 1.0 | 290.0 | 66 | 66 | 97.6 | 50.0 | 50.0 |
| light@suspect+full@confirm | 1.0 | 290.0 | 66 | 95 | 97.6 | 50.0 | 50.0 |
| light@confirm+full@persist | 1.0 | 290.0 | 95 | 0 | 18.2 | 6.8 | 9.8 |

### Báo động trên log vcan0 không tấn công
| mức | số lần | thời gian [s] | mỗi giờ | cận trên nếu 0 |
|---|---|---|---|---|
| suspect | 44 | 4191.4 | 37.8 | – |
| confirm | 0 | 4191.4 | 0.0 | 2.6 |
| persist | 0 | 4191.4 | 0.0 | 2.6 |
