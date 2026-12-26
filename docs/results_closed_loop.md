# Kết quả vòng kín N1–N4

> Sinh tự động: `python -m canav.analysis.loop`. Không sửa tay. 30 seed mỗi ô; tỉ lệ kèm
> khoảng tin cậy Wilson 95 %. Kịch bản: `src/canav/experiments/closed_loop.py`.

## Không tấn công
| km/h | va chạm | khoảng cách còn lại nhỏ nhất [m] | L0 trung bình [ms] | L0 lớn nhất [ms] | L_max [ms] |
|---|---|---|---|---|---|
| 10 | 0/30 [0–11 %] | 1.9 | 46.0 | 68.7 | 1268.5 |
| 20 | 0/30 [0–11 %] | 2.5 | 54.3 | 76.8 | 1037.0 |
| 30 | 0/30 [0–11 %] | 2.1 | 52.1 | 77.9 | 805.6 |
| 40 | 0/30 [0–11 %] | 2.5 | 52.1 | 79.5 | 574.1 |
| 50 | 0/30 [0–11 %] | 4.2 | 49.8 | 69.0 | 342.6 |
| 60 | 0/30 [0–11 %] | 1.5 | 27.2 | 51.9 | 111.1 |

## N1. Tấn công không bị phát hiện (Hình 10)
| tấn công | km/h | va chạm | v va chạm trung bình [km/h] |
|---|---|---|---|
| flood 0x000 | 10 | 0/30 [0–11 %] | 0.0 |
| flood 0x000 | 20 | 30/30 [89–100 %] | 6.9 |
| flood 0x000 | 30 | 30/30 [89–100 %] | 19.2 |
| flood 0x000 | 40 | 30/30 [89–100 %] | 29.9 |
| flood 0x000 | 50 | 30/30 [89–100 %] | 40.2 |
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
| chèn AEB giả | 10 | 11/30 [22–54 %] | 9.9 |
| chèn AEB giả | 20 | 11/30 [22–54 %] | 19.9 |
| chèn AEB giả | 30 | 11/30 [22–54 %] | 29.9 |
| chèn AEB giả | 40 | 11/30 [22–54 %] | 39.9 |
| chèn AEB giả | 50 | 11/30 [22–54 %] | 49.9 |
| chèn AEB giả | 60 | 11/30 [22–54 %] | 59.9 |
| mạo danh AEB | 10 | 30/30 [89–100 %] | 9.9 |
| mạo danh AEB | 20 | 30/30 [89–100 %] | 19.9 |
| mạo danh AEB | 30 | 30/30 [89–100 %] | 29.9 |
| mạo danh AEB | 40 | 30/30 [89–100 %] | 39.9 |
| mạo danh AEB | 50 | 30/30 [89–100 %] | 49.9 |
| mạo danh AEB | 60 | 30/30 [89–100 %] | 59.9 |

### Flood không bão hòa, 60 km/h, bắt đầu 300 ms trước lúc phanh
| gán ID | tải do tấn công [%] | va chạm | v va chạm trung bình [km/h] |
|---|---|---|---|
| safety_first | 100.0 | 30/30 [89–100 %] | 48.0 |
| safety_first | 90.0 | 30/30 [89–100 %] | 59.9 |
| safety_first | 84.4 | 0/30 [0–11 %] | 0.0 |
| safety_first | 75.0 | 0/30 [0–11 %] | 0.0 |
| safety_first | 50.0 | 0/30 [0–11 %] | 0.0 |
| naive | 100.0 | 30/30 [89–100 %] | 48.0 |
| naive | 90.0 | 30/30 [89–100 %] | 48.3 |
| naive | 84.4 | 13/30 [27–61 %] | 17.9 |
| naive | 75.0 | 0/30 [0–11 %] | 0.0 |
| naive | 50.0 | 0/30 [0–11 %] | 0.0 |

## N2. Thời hạn phát hiện (Hình 11)
Sai số = thời hạn mô phỏng − [L_max(v) − thời điểm tấn công]; cột cuối thêm lực cản lăn 0.1 m/s². Ô bị chặn trên (1500 ms) không tính sai số.

| tấn công | km/h | L_max [ms] | thời hạn min [ms] | trung bình ± CI [ms] | chặn trên | sai số [ms] | sai số có lực cản lăn [ms] |
|---|---|---|---|---|---|---|---|
| flood 0x000 | 30 | 805.6 | 1156.9 | 1214.4 ± 10.4 | 0 | 459.9 | 448.5 |
| flood 0x000 | 40 | 574.1 | 746.8 | 795.4 ± 8.9 | 0 | 272.4 | 257.2 |
| flood 0x000 | 45 | 458.3 | 593.8 | 634.7 ± 9.0 | 0 | 214.7 | 197.6 |
| flood 0x000 | 50 | 342.6 | 417.4 | 447.4 ± 7.8 | 0 | 153.6 | 134.6 |
| flood 0x000 | 55 | 226.9 | 262.9 | 293.3 ± 8.5 | 0 | 107.3 | 86.4 |
| flood 0x000 | 60 | 111.1 | 114.8 | 152.7 ± 8.5 | 0 | 67.7 | 45.0 |
| chặn AEB_BrakeRequest | 30 | 805.6 | 756.3 | 780.4 ± 5.6 | 0 | 25.9 | 14.5 |
| chặn AEB_BrakeRequest | 40 | 574.1 | 527.0 | 550.6 ± 5.5 | 0 | 27.6 | 12.5 |
| chặn AEB_BrakeRequest | 45 | 458.3 | 423.0 | 447.8 ± 6.0 | 0 | 27.8 | 10.7 |
| chặn AEB_BrakeRequest | 50 | 342.6 | 305.6 | 323.9 ± 5.5 | 0 | 30.1 | 11.2 |
| chặn AEB_BrakeRequest | 55 | 226.9 | 192.0 | 216.3 ± 6.1 | 0 | 30.3 | 9.4 |
| chặn AEB_BrakeRequest | 60 | 111.1 | 89.2 | 118.0 ± 5.7 | 0 | 33.1 | 10.3 |
| Perception im lặng | 30 | 805.6 | 765.3 | 787.1 ± 5.4 | 0 | 25.9 | 14.5 |
| Perception im lặng | 40 | 574.1 | 535.0 | 557.3 ± 5.2 | 0 | 27.6 | 12.5 |
| Perception im lặng | 45 | 458.3 | 432.2 | 454.5 ± 5.7 | 0 | 27.8 | 10.7 |
| Perception im lặng | 50 | 342.6 | 311.5 | 330.6 ± 5.3 | 0 | 30.1 | 11.2 |
| Perception im lặng | 55 | 226.9 | 201.1 | 223.0 ± 5.9 | 0 | 30.3 | 9.4 |
| Perception im lặng | 60 | 111.1 | 97.8 | 124.7 ± 6.1 | 0 | 33.1 | 10.3 |

### Thời điểm bắt đầu tấn công (60 km/h, chặn AEB; 0 = lúc bắt đầu phanh)
| bắt đầu [ms] | thời hạn min [ms] | trung bình ± CI [ms] | chặn trên |
|---|---|---|---|
| -50.0 | 138.2 | 167.0 ± 5.7 | 0 |
| -20.0 | 108.2 | 137.0 ± 5.7 | 0 |
| -1.0 | 89.2 | 118.0 ± 5.7 | 0 |
| 20.0 | 114.0 | 141.4 ± 5.5 | 0 |
| 50.0 | 108.4 | 136.3 ± 5.3 | 0 |
| 100.0 | 104.5 | 128.7 ± 4.8 | 0 |
| 200.0 | 96.7 | 121.7 ± 4.5 | 0 |
| 400.0 | 104.0 | 128.6 ± 4.8 | 0 |

### Mức phanh tại chỗ khi phát hiện
| km/h | phanh [m/s²] | không cứu được | thời hạn min [ms] | trung bình ± CI [ms] |
|---|---|---|---|---|
| 50 | 1.6 | 30 | – | – |
| 50 | 4.0 | 30 | – | – |
| 50 | 6.0 | 0 | 305.6 | 323.9 ± 5.5 |
| 50 | 8.0 | 0 | 585.4 | 603.9 ± 5.5 |
| 60 | 1.6 | 30 | – | – |
| 60 | 4.0 | 30 | – | – |
| 60 | 6.0 | 0 | 89.2 | 118.0 ± 5.7 |
| 60 | 8.0 | 0 | 424.6 | 454.0 ± 6.0 |

### Phanh tăng dần 30 m/s³ (giả định)
| km/h | va chạm dù không tấn công | không cứu được | thời hạn min [ms] | trung bình ± CI [ms] |
|---|---|---|---|---|
| 30 | 0 | 0 | 660.4 | 687.7 ± 5.2 |
| 40 | 0 | 0 | 427.0 | 457.3 ± 5.3 |
| 50 | 0 | 0 | 207.3 | 230.6 ± 5.2 |
| 55 | 0 | 0 | 95.2 | 124.6 ± 6.2 |
| 60 | 3 | 2 | 4.5 | 26.5 ± 5.2 |

### Quét mịn quanh 60 km/h, Perception im lặng
`rel_vx` có bước 0.25 m/s trên CAN nên làm tròn có thể kéo AEB sớm hoặc muộn; cột cuối là số seed mà luật thiếu frame (1.5 T + 1 ms) chậm hơn thời hạn.

| mạng | km/h | L_max [ms] | L0 lớn nhất [ms] | thời hạn min [ms] | trung bình ± CI [ms] | không kịp |
|---|---|---|---|---|---|---|
| gốc (500 kbit/s, 50 ms) | 58.0 | 157.4 | 69.3 | 126.8 | 147.7 ± 4.8 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 58.5 | 145.8 | 63.6 | 121.4 | 145.2 ± 5.8 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 59.0 | 134.3 | 69.5 | 102.4 | 124.0 ± 5.3 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 59.5 | 122.7 | 66.2 | 91.3 | 121.2 ± 6.0 | 0/30 |
| gốc (500 kbit/s, 50 ms) | 60.5 | 99.5 | 67.5 | 71.7 | 96.0 ± 6.2 | 4/30 |
| ObjectList 20 ms | 58.0 | 157.4 | 45.9 | 154.0 | 165.9 ± 2.8 | 0/30 |
| ObjectList 20 ms | 58.5 | 145.8 | 36.7 | 150.7 | 162.1 ± 2.9 | 0/30 |
| ObjectList 20 ms | 59.0 | 134.3 | 46.1 | 123.7 | 141.6 ± 2.2 | 0/30 |
| ObjectList 20 ms | 59.5 | 122.7 | 36.9 | 127.5 | 138.4 ± 2.5 | 0/30 |
| ObjectList 20 ms | 60.5 | 99.5 | 37.1 | 102.3 | 114.3 ± 2.4 | 0/30 |

## N3. Bộ phát hiện (Hình 12)
Cửa sổ: k = 3. Độ trễ tính từ lúc bắt đầu tấn công; va chạm khi xe phanh tại chỗ lúc có cảnh báo.

### Mạng: gốc (500 kbit/s, 50 ms)
| tấn công | km/h | bộ phát hiện | phát hiện | trễ trung bình [ms] | trễ lớn nhất [ms] | va chạm |
|---|---|---|---|---|---|---|
| flood 0x000 | 50 | cửa sổ 10 ms, k=3 | 30/30 | 4.7 | 10.0 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 20 ms, k=3 | 30/30 | 9.7 | 19.4 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 50 ms, k=3 | 30/30 | 26.3 | 49.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 100 ms, k=3 | 30/30 | 45.0 | 97.3 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 200 ms, k=3 | 30/30 | 105.6 | 192.3 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| flood 0x000 | 60 | cửa sổ 10 ms, k=3 | 30/30 | 4.7 | 10.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 20 ms, k=3 | 30/30 | 11.1 | 19.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 50 ms, k=3 | 30/30 | 26.3 | 49.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 100 ms, k=3 | 30/30 | 45.0 | 94.9 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 200 ms, k=3 | 30/30 | 109.0 | 188.8 | 12/30 [25–58 %] |
| flood 0x000 | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 50 | cửa sổ 10 ms, k=3 | 30/30 | 81.1 | 85.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 20 ms, k=3 | 30/30 | 85.8 | 95.2 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 50 ms, k=3 | 30/30 | 101.3 | 124.6 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 100 ms, k=3 | 30/30 | 101.7 | 148.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 200 ms, k=3 | 30/30 | 145.7 | 235.0 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 76.3 | 76.4 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 76.3 | 76.4 | 0/30 [0–11 %] |
| Perception im lặng | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 60 | cửa sổ 10 ms, k=3 | 30/30 | 81.1 | 85.9 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 20 ms, k=3 | 30/30 | 85.8 | 95.4 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 50 ms, k=3 | 30/30 | 101.3 | 124.6 | 3/30 [3–26 %] |
| Perception im lặng | 60 | cửa sổ 100 ms, k=3 | 30/30 | 101.7 | 148.5 | 9/30 [17–48 %] |
| Perception im lặng | 60 | cửa sổ 200 ms, k=3 | 30/30 | 155.7 | 237.4 | 20/30 [49–81 %] |
| Perception im lặng | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 76.3 | 76.4 | 0/30 [0–11 %] |
| Perception im lặng | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 76.3 | 76.4 | 0/30 [0–11 %] |
| Perception im lặng | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.3 | 25.6 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 20 ms, k=3 | 30/30 | 21.1 | 31.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 50 ms, k=3 | 30/30 | 41.3 | 61.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 100 ms, k=3 | 30/30 | 65.0 | 109.4 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 200 ms, k=3 | 30/30 | 125.6 | 209.3 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.3 | 25.6 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 20 ms, k=3 | 30/30 | 19.7 | 30.9 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 50 ms, k=3 | 30/30 | 41.3 | 61.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 100 ms, k=3 | 30/30 | 58.3 | 109.4 | 3/30 [3–26 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 200 ms, k=3 | 30/30 | 122.3 | 204.5 | 16/30 [36–70 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.3 | 25.6 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 20 ms, k=3 | 30/30 | 21.1 | 31.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 50 ms, k=3 | 30/30 | 41.3 | 61.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 100 ms, k=3 | 30/30 | 65.0 | 109.4 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 200 ms, k=3 | 30/30 | 125.6 | 209.3 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.3 | 25.6 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 20 ms, k=3 | 30/30 | 19.7 | 30.9 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 50 ms, k=3 | 30/30 | 41.3 | 61.0 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 100 ms, k=3 | 30/30 | 58.3 | 109.4 | 3/30 [3–26 %] |
| bus-off node AEB | 60 | cửa sổ 200 ms, k=3 | 30/30 | 122.3 | 204.5 | 16/30 [36–70 %] |
| bus-off node AEB | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chèn AEB giả | 50 | cửa sổ 10 ms, k=3 | 30/30 | 14.3 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 20 ms, k=3 | 30/30 | 21.1 | 31.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 50 ms, k=3 | 30/30 | 41.3 | 61.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 100 ms, k=3 | 30/30 | 65.0 | 109.4 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 200 ms, k=3 | 30/30 | 125.6 | 209.3 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.1 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | Binning α=3.5 | 30/30 | 11.2 | 11.2 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 10 ms, k=3 | 30/30 | 15.0 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 20 ms, k=3 | 30/30 | 19.7 | 30.9 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 50 ms, k=3 | 30/30 | 41.3 | 61.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 100 ms, k=3 | 30/30 | 58.3 | 109.4 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 200 ms, k=3 | 30/30 | 122.3 | 204.5 | 6/30 [10–37 %] |
| chèn AEB giả | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.1 | 0/30 [0–11 %] |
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
| flood 0x000 | 50 | cửa sổ 10 ms, k=3 | 30/30 | 4.9 | 10.0 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 20 ms, k=3 | 30/30 | 10.6 | 20.1 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 50 ms, k=3 | 30/30 | 22.8 | 48.2 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 100 ms, k=3 | 30/30 | 46.5 | 99.1 | 0/30 [0–11 %] |
| flood 0x000 | 50 | cửa sổ 200 ms, k=3 | 30/30 | 100.5 | 188.3 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| flood 0x000 | 60 | cửa sổ 10 ms, k=3 | 30/30 | 4.9 | 10.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 20 ms, k=3 | 30/30 | 10.6 | 20.1 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 50 ms, k=3 | 30/30 | 27.8 | 50.0 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 100 ms, k=3 | 30/30 | 49.8 | 99.1 | 0/30 [0–11 %] |
| flood 0x000 | 60 | cửa sổ 200 ms, k=3 | 30/30 | 110.5 | 199.0 | 5/30 [7–34 %] |
| flood 0x000 | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 0.3 | 0.5 | 0/30 [0–11 %] |
| flood 0x000 | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 50 | cửa sổ 10 ms, k=3 | 30/30 | 36.6 | 41.0 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 20 ms, k=3 | 30/30 | 41.4 | 50.8 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 50 ms, k=3 | 30/30 | 54.6 | 80.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 100 ms, k=3 | 30/30 | 66.6 | 120.1 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 200 ms, k=3 | 30/30 | 133.9 | 220.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 31.3 | 31.8 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 31.3 | 31.8 | 0/30 [0–11 %] |
| Perception im lặng | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 60 | cửa sổ 10 ms, k=3 | 30/30 | 36.6 | 41.0 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 20 ms, k=3 | 30/30 | 41.4 | 50.8 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 50 ms, k=3 | 30/30 | 57.9 | 80.8 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 100 ms, k=3 | 30/30 | 73.2 | 120.7 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 200 ms, k=3 | 30/30 | 130.6 | 217.2 | 14/30 [30–64 %] |
| Perception im lặng | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 31.3 | 31.8 | 0/30 [0–11 %] |
| Perception im lặng | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 31.3 | 31.8 | 0/30 [0–11 %] |
| Perception im lặng | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.5 | 26.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 20 ms, k=3 | 30/30 | 20.6 | 31.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 50 ms, k=3 | 30/30 | 37.8 | 60.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 100 ms, k=3 | 30/30 | 59.8 | 111.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | cửa sổ 200 ms, k=3 | 30/30 | 113.8 | 210.4 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.5 | 26.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 20 ms, k=3 | 30/30 | 20.6 | 31.0 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 50 ms, k=3 | 30/30 | 32.8 | 54.1 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 100 ms, k=3 | 30/30 | 59.8 | 106.8 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | cửa sổ 200 ms, k=3 | 30/30 | 123.8 | 208.3 | 14/30 [30–64 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| chặn AEB_BrakeRequest | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 50 | cửa sổ 10 ms, k=3 | 30/30 | 21.5 | 26.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 20 ms, k=3 | 30/30 | 20.6 | 31.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 50 ms, k=3 | 30/30 | 37.8 | 60.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 100 ms, k=3 | 30/30 | 59.8 | 111.0 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | cửa sổ 200 ms, k=3 | 30/30 | 113.8 | 210.4 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| bus-off node AEB | 60 | cửa sổ 10 ms, k=3 | 30/30 | 21.5 | 26.0 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 20 ms, k=3 | 30/30 | 20.6 | 31.0 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 50 ms, k=3 | 30/30 | 32.8 | 54.1 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 100 ms, k=3 | 30/30 | 59.8 | 106.8 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | cửa sổ 200 ms, k=3 | 30/30 | 123.8 | 208.3 | 14/30 [30–64 %] |
| bus-off node AEB | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 16.0 | 16.2 | 0/30 [0–11 %] |
| bus-off node AEB | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| chèn AEB giả | 50 | cửa sổ 10 ms, k=3 | 30/30 | 15.2 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 20 ms, k=3 | 30/30 | 20.6 | 31.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 50 ms, k=3 | 30/30 | 37.8 | 60.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 100 ms, k=3 | 30/30 | 59.8 | 111.0 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | cửa sổ 200 ms, k=3 | 30/30 | 113.8 | 210.4 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 11.0 | 11.2 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 21.0 | 21.1 | 0/30 [0–11 %] |
| chèn AEB giả | 50 | Binning α=3.5 | 30/30 | 11.2 | 11.4 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 10 ms, k=3 | 30/30 | 15.2 | 20.9 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 20 ms, k=3 | 30/30 | 20.6 | 31.0 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 50 ms, k=3 | 30/30 | 32.8 | 54.1 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 100 ms, k=3 | 30/30 | 59.8 | 106.8 | 0/30 [0–11 %] |
| chèn AEB giả | 60 | cửa sổ 200 ms, k=3 | 30/30 | 123.8 | 208.3 | 6/30 [10–37 %] |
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
| flood trên bus ADAS | 50 | cửa sổ 10 ms, k=3 | 30/30 | 82.4 | 86.9 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 20 ms, k=3 | 30/30 | 87.1 | 96.4 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 50 ms, k=3 | 30/30 | 104.7 | 126.8 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 100 ms, k=3 | 30/30 | 101.7 | 148.5 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | cửa sổ 200 ms, k=3 | 30/30 | 152.4 | 251.5 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| flood trên bus ADAS | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| flood trên bus ADAS | 60 | cửa sổ 10 ms, k=3 | 30/30 | 82.4 | 86.9 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | cửa sổ 20 ms, k=3 | 30/30 | 85.8 | 95.4 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | cửa sổ 50 ms, k=3 | 30/30 | 104.7 | 126.8 | 4/30 [5–30 %] |
| flood trên bus ADAS | 60 | cửa sổ 100 ms, k=3 | 30/30 | 101.7 | 148.5 | 9/30 [17–48 %] |
| flood trên bus ADAS | 60 | cửa sổ 200 ms, k=3 | 30/30 | 169.0 | 251.8 | 22/30 [56–86 %] |
| flood trên bus ADAS | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| flood trên bus ADAS | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 50 | cửa sổ 10 ms, k=3 | 30/30 | 82.4 | 86.9 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 20 ms, k=3 | 30/30 | 87.1 | 96.4 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 50 ms, k=3 | 30/30 | 104.7 | 126.8 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 100 ms, k=3 | 30/30 | 101.7 | 148.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | cửa sổ 200 ms, k=3 | 30/30 | 152.4 | 251.5 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 1/1 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| Perception im lặng | 50 | từng frame, 2/6 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| Perception im lặng | 50 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |
| Perception im lặng | 60 | cửa sổ 10 ms, k=3 | 30/30 | 82.4 | 86.9 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 20 ms, k=3 | 30/30 | 85.8 | 95.4 | 0/30 [0–11 %] |
| Perception im lặng | 60 | cửa sổ 50 ms, k=3 | 30/30 | 104.7 | 126.8 | 4/30 [5–30 %] |
| Perception im lặng | 60 | cửa sổ 100 ms, k=3 | 30/30 | 101.7 | 148.5 | 9/30 [17–48 %] |
| Perception im lặng | 60 | cửa sổ 200 ms, k=3 | 30/30 | 169.0 | 251.8 | 22/30 [56–86 %] |
| Perception im lặng | 60 | từng frame, 1/1 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| Perception im lặng | 60 | từng frame, 2/6 lỗi E2E | 30/30 | 77.1 | 77.4 | 0/30 [0–11 %] |
| Perception im lặng | 60 | Binning α=3.5 | 0/30 | – | – | 30/30 [89–100 %] |

### Báo động giả
`ideal`: SimPy; `lossy`: SimPy mất ngẫu nhiên 0.1 % frame; `vcan0`: log online trước tấn công và 10 phút không tấn công. Báo động cách nhau dưới 1 s tính là một đợt (nên báo động liên tục chỉ thành một đợt, xem cột số báo động). Không có báo động giả thì ghi cận trên Poisson 95 % (3/T).

| nguồn | bộ phát hiện | đợt báo động giả | số báo động | thời gian [s] | đợt mỗi giờ | cận trên nếu 0 |
|---|---|---|---|---|---|---|
| ideal | cửa sổ 10 ms, k=2 | 10 | 5796 | 290.0 | 124.1 | – |
| ideal | cửa sổ 10 ms, k=3 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 10 ms, k=4 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 10 ms, k=5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| ideal | cửa sổ 20 ms, k=2 | 0 | 0 | 290.0 | 0.0 | 37.2 |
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
| lossy | cửa sổ 10 ms, k=2 | 10 | 5871 | 290.0 | 124.1 | – |
| lossy | cửa sổ 10 ms, k=3 | 108 | 240 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 10 ms, k=4 | 108 | 240 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 10 ms, k=5 | 108 | 240 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=2 | 108 | 242 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=3 | 108 | 238 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=4 | 108 | 238 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 20 ms, k=5 | 108 | 238 | 290.0 | 1340.7 | – |
| lossy | cửa sổ 50 ms, k=2 | 107 | 240 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 50 ms, k=3 | 107 | 238 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 50 ms, k=4 | 107 | 238 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 50 ms, k=5 | 107 | 238 | 290.0 | 1328.3 | – |
| lossy | cửa sổ 100 ms, k=2 | 103 | 233 | 290.0 | 1278.6 | – |
| lossy | cửa sổ 100 ms, k=3 | 103 | 232 | 290.0 | 1278.6 | – |
| lossy | cửa sổ 100 ms, k=4 | 103 | 232 | 290.0 | 1278.6 | – |
| lossy | cửa sổ 100 ms, k=5 | 103 | 232 | 290.0 | 1278.6 | – |
| lossy | cửa sổ 200 ms, k=2 | 99 | 226 | 290.0 | 1229.0 | – |
| lossy | cửa sổ 200 ms, k=3 | 99 | 226 | 290.0 | 1229.0 | – |
| lossy | cửa sổ 200 ms, k=4 | 99 | 226 | 290.0 | 1229.0 | – |
| lossy | cửa sổ 200 ms, k=5 | 99 | 226 | 290.0 | 1229.0 | – |
| lossy | từng frame, 1/1 lỗi E2E | 108 | 241 | 290.0 | 1340.7 | – |
| lossy | từng frame, 2/6 lỗi E2E | 0 | 0 | 290.0 | 0.0 | 37.2 |
| lossy | Binning α=3.5 | 0 | 0 | 290.0 | 0.0 | 37.2 |
| vcan0 | cửa sổ 10 ms, k=2 | 100 | 2717 | 662.7 | 543.3 | – |
| vcan0 | cửa sổ 10 ms, k=3 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 10 ms, k=4 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 10 ms, k=5 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 20 ms, k=2 | 10 | 331 | 662.7 | 54.3 | – |
| vcan0 | cửa sổ 20 ms, k=3 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 20 ms, k=4 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 20 ms, k=5 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 50 ms, k=2 | 19 | 31 | 662.7 | 103.2 | – |
| vcan0 | cửa sổ 50 ms, k=3 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 50 ms, k=4 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 50 ms, k=5 | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | cửa sổ 100 ms, k=2 | 11 | 14 | 662.7 | 59.8 | – |
| vcan0 | cửa sổ 100 ms, k=3 | 2 | 2 | 662.7 | 10.9 | – |
| vcan0 | cửa sổ 100 ms, k=4 | 2 | 2 | 662.7 | 10.9 | – |
| vcan0 | cửa sổ 100 ms, k=5 | 2 | 2 | 662.7 | 10.9 | – |
| vcan0 | cửa sổ 200 ms, k=2 | 37 | 56 | 662.7 | 201.0 | – |
| vcan0 | cửa sổ 200 ms, k=3 | 2 | 2 | 662.7 | 10.9 | – |
| vcan0 | cửa sổ 200 ms, k=4 | 2 | 2 | 662.7 | 10.9 | – |
| vcan0 | cửa sổ 200 ms, k=5 | 1 | 1 | 662.7 | 5.4 | – |
| vcan0 | từng frame, 1/1 lỗi E2E | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | từng frame, 2/6 lỗi E2E | 0 | 0 | 662.7 | 0.0 | 16.3 |
| vcan0 | Binning α=3.5 | 0 | 0 | 662.7 | 0.0 | 16.3 |

## N4. Thiết kế mạng, 60 km/h (Hình 13)
Cột luật 2.5 T là giá trị tính (1.5 T + 1 ms); giá trị đo trong vòng kín ở bảng N3.

| tấn công | thiết kế | L0 trung bình [ms] | L0 lớn nhất [ms] | thời hạn min [ms] | trung bình ± CI [ms] | luật 2.5 T [ms] | kịp |
|---|---|---|---|---|---|---|---|
| chặn AEB_BrakeRequest | gốc (500 kbit/s, 50 ms) | 27.2 | 51.9 | 89.2 | 118.0 ± 5.7 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | ID naive | 27.2 | 51.9 | 89.2 | 118.9 ± 6.3 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | 250 kbit/s | 27.4 | 52.1 | 89.0 | 117.8 ± 5.7 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | 1000 kbit/s | 26.7 | 51.9 | 89.3 | 118.5 ± 5.6 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | ObjectList 20 ms | 12.3 | 26.3 | 114.8 | 132.9 ± 2.8 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | ObjectList 10 ms | 8.7 | 17.0 | 125.0 | 136.5 ± 2.2 | 16.0 | 30/30 |
| chặn AEB_BrakeRequest | 2 bus | 27.8 | 51.9 | 89.2 | 117.4 ± 5.7 | 16.0 | 30/30 |
| Perception im lặng | gốc (500 kbit/s, 50 ms) | 27.2 | 51.9 | 97.8 | 124.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | ID naive | 27.2 | 51.9 | 97.8 | 124.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | 250 kbit/s | 27.4 | 52.1 | 97.8 | 124.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | 1000 kbit/s | 26.7 | 51.9 | 97.8 | 124.7 ± 6.1 | 76.0 | 30/30 |
| Perception im lặng | ObjectList 20 ms | 12.3 | 26.3 | 123.9 | 139.6 ± 2.6 | 31.0 | 30/30 |
| Perception im lặng | ObjectList 10 ms | 8.7 | 17.0 | 132.0 | 142.9 ± 2.1 | 16.0 | 30/30 |
| Perception im lặng | 2 bus | 27.8 | 51.9 | 97.8 | 124.7 ± 6.1 | 76.0 | 30/30 |

### Flood: một bus và hai bus
| cấu hình | km/h | thời hạn min [ms] | trung bình ± CI [ms] |
|---|---|---|---|
| 1 bus | 50 | 417.4 | 447.4 ± 7.8 |
| 1 bus | 60 | 114.8 | 152.7 ± 8.5 |
| 2 bus, flood trên ADAS | 50 | 311.5 | 330.6 ± 5.3 |
| 2 bus, flood trên ADAS | 60 | 97.8 | 124.7 ± 6.1 |
