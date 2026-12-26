# 6. Thảo luận

## 6.1 Quy tắc thiết kế rút ra

1. **Chọn chu kỳ message cảm biến từ thời hạn, không từ tải bus.** Chu kỳ T vừa cộng vào L0 vừa quyết định thời
   gian để kết luận frame bị mất (2.5 T kể từ frame cuối). Hai tác động cùng chiều, nên T là tham số có lợi nhất
   để giảm. Quy tắc g·T + T_v + C_P ≤ L_max(v) cho tối đa 37 ms ở 60 km/h; 50 ms ở ngay giới hạn.
2. **Đặt bộ phát hiện và phản ứng trong ECU phanh.** Khi bus nghẽn, cảnh báo từ nút khác không tới được.
3. **Kiểm từng frame, và đòi hơn một lỗi E2E.** Cửa sổ chỉ nên dùng khi độ dài cửa sổ nhỏ hơn hẳn thời hạn.
4. **Phanh khi mất tín hiệu phải đủ mạnh.** Mức 1.6 m/s² hiện có của watchdog không tránh được va chạm từ 20 km/h.
5. **Watchdog phải theo dõi cả đầu vào của AEB,** không chỉ lệnh ga/phanh; flood 90 % cho thấy lỗ hổng này.
6. **Gán ID ưu tiên cho AEB vẫn cần** khi bus chưa bão hòa (flood 84 %: 0/30 so với 14/30), nhưng không giúp gì khi
   bus bão hòa hay khi nút bị chặn.

## 6.2 Độ chính xác không đủ để đánh giá bộ phát hiện cho AEB

Cửa sổ 10 ms và 200 ms cùng phát hiện 30/30 lần, nhưng ở 60 km/h khác nhau từ 0/30 đến 22/30 va chạm. Với chức
năng an toàn, nên báo cáo tỉ lệ kịp thời hạn cạnh TPR và FPR.

## 6.3 Đánh đổi với báo động giả

Phản ứng ở đây là phanh 6 m/s², nên một báo động giả là một lần phanh gấp vô cớ, có thể gây va chạm từ phía sau.
Log vcan0 chỉ giới hạn được dưới khoảng 2.5 lần mỗi giờ, còn trên xe thật (ROAD) luật thiếu frame báo giả 52 đợt mỗi
giờ. Phản ứng theo cấp không gỡ được: phanh nhẹ sớm thì phanh nhầm nhiều hơn, phanh mạnh muộn thì va chạm. Hướng khả
dĩ là phân biệt cả bus ngừng với một nút im, hoặc chỉ phanh mạnh khi trước đó đã thấy vật cản.

## 6.4 Giới hạn

- **Mô hình xe đơn giản**: phanh tác dụng ngay, không trượt, đường thẳng, vật cản đứng yên. Với độ dốc phanh
  30 m/s³, thời hạn ngắn đi khoảng 100 ms và 60 km/h không còn đạt.
- **Thời gian xử lý đo trên máy tính cá nhân**, không phải vi điều khiển ô tô; bộ phát hiện coi như tức thời trong mô phỏng.
- **Planning bị tắt phản ứng với vật cản** để đo riêng AEB. Xe đầy đủ có thêm một lớp phanh, nên tỉ lệ va chạm ở đây
  không phải của xe hoàn chỉnh.
- **Lựa chọn thiết kế**: TTC 1.5 s, a = 6 m/s², tốc độ thiết kế 60 km/h, luật 2.5 T, 2 lỗi trong 6 frame. Thời hạn đổi
  theo các giá trị này.
- **Quét tốc độ thưa**: làm tròn `rel_vx` khiến kết quả không trơn theo tốc độ; mới quét mịn ở 58–60.5 km/h.
- **Lưu lượng**: SimPy tuần hoàn tuyệt đối; log vcan0 có jitter của hệ điều hành nhưng không có phân xử. Dữ liệu xe
  thật chỉ từ một mẫu xe (ROAD) và chỉ thử được luật thời gian, không đo được thời hạn phanh.
- **Tấn công**: bus-off được mô hình hóa bằng lỗi ở mọi lần gửi, không mô phỏng cách kẻ tấn công đồng bộ. Không
  có kẻ tấn công nào biết và né bộ phát hiện.
- **30 seed**: 0/30 vẫn cho phép xác suất va chạm thật tới 11 % (cận trên Wilson 95 %).
- **So sánh với công trình khác** chỉ ở mức phương pháp: Berdich và Groza (2024), Ruan và cộng sự (2026), Ben Othmane và
  cộng sự (2026) dùng xe, kịch bản và mốc tính độ trễ khác, nên không so trực tiếp các con số.

## 6.5 Hướng phát triển

Đo thời gian thực thi trên vi điều khiển và bus CAN vật lý; luật im lặng chịu được lúc cả bus ngừng; xác thực message
(SecOC) cho AEB và ảnh hưởng của nó lên L0; CAN FD để giảm chu kỳ ObjectList mà không tăng tải.

# 7. Kết luận

Thời hạn phát hiện tấn công cho AEB suy ra được từ động học và độ trễ của chuỗi, và mô phỏng vòng kín xác nhận
giá trị tính thiên về an toàn. Ở 60 km/h thời hạn xấu nhất chỉ còn 85 ms, ngắn hơn độ trễ của bộ phát hiện
cửa sổ 100 ms. Kiểm từng frame trong ECU phanh và rút chu kỳ message vật cản xuống 20 ms đáp ứng được thời
hạn này; đổi bitrate, ID hay thêm bus thì không. Mạo danh hoàn hảo vẫn là lỗ hổng, cần xác thực message.
