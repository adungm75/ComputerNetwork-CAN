# Thiết kế mạng CAN cho xe tự hành theo ràng buộc an toàn của phanh khẩn cấp: thời hạn phát hiện bất thường và kiểm chứng vòng kín

> Bản nháp bài báo. Số liệu vòng kín: `docs/results_closed_loop.md`; thiết kế mạng: `docs/results.md`.
> Cả hai file sinh tự động. Tài liệu và mức đã đọc: `docs/related_work.md`.

## Tóm tắt

Bài này xác định phải phát hiện một cuộc tấn công trên bus CAN trong bao lâu để phanh khẩn cấp (AEB) vẫn tránh
được va chạm, và thiết kế mạng thế nào để kịp thời hạn đó. Chúng tôi cho chính mã ECU của một mạng CAN 10 nút
chạy trên mô hình bus có phân xử, nối vòng kín với một xe mô phỏng. Không có phát hiện, cả năm kiểu tấn công
chặn được lệnh hoặc dữ liệu AEB đều gây va chạm ở 30/30 lần chạy từ 20 km/h trở lên. Thời hạn phát hiện bằng
giới hạn động học trừ độ trễ của chuỗi AEB; thời hạn tìm được trong mô phỏng luôn dài hơn giá trị tính (2250/2250
trường hợp, dư ít nhất 20 ms). Thời hạn xấu nhất giảm từ 296 ms ở 50 km/h xuống 85 ms ở
60 km/h. Bộ phát hiện cửa sổ 100 ms phát hiện đủ mọi lần nhưng vẫn để xảy ra va chạm ở 4/30 đến 11/30 lần tại
60 km/h khi AEB bị chặn hoặc Perception im lặng; ở cùng tốc độ, luật kiểm từng frame không để xảy ra va chạm
nào với các tấn công nó phát hiện được. Đổi bitrate hay
gán ID gần như không nới thời hạn, còn rút chu kỳ message vật cản từ 50 xuống 20 ms vừa nới thời hạn vừa rút
thời gian phát hiện, với giá là tải bus tăng từ 17.6 lên 24.9 %. Trên 2.63 giờ dữ liệu xe
thật, luật báo mất frame báo động giả 52 đợt mỗi giờ, và phanh theo cấp không gỡ được mâu thuẫn này. Mạo danh hoàn hảo không bị phương pháp nào ở đây
phát hiện và cần xác thực message.

## 1. Giới thiệu

Phanh khẩn cấp tự động (AEB) của xe trong bài này là một chuỗi qua bus CAN: Perception gửi danh sách vật
cản, AEB tính thời gian tới va chạm (TTC), rồi gửi yêu cầu phanh tới ECU phanh. CAN không xác thực nút gửi,
nên một nút bị chiếm quyền có thể làm nghẽn bus, chặn hoặc giả mạo frame. Nghiên cứu phát hiện xâm nhập
trên CAN thường báo cáo độ chính xác, ít khi báo cáo độ trễ (khảo sát Ghadi và cộng sự 2026). Với AEB, phát
hiện đúng mà muộn thì xe vẫn va chạm. Câu hỏi thiết kế vì vậy là: **phải phát hiện trong bao lâu, và mạng
phải được thiết kế ra sao để kịp?**

Câu hỏi nghiên cứu:

- **RQ1.** Tấn công trên CAN làm giảm khả năng tránh va chạm của AEB thế nào theo tốc độ?
- **RQ2.** Phải phát hiện trong bao lâu? Thời hạn tính từ động học có khớp mô phỏng vòng kín không?
- **RQ3.** Bộ phát hiện nào kịp thời hạn, và báo động giả bao nhiêu?
- **RQ4.** Lựa chọn thiết kế mạng nào nới được thời hạn?

Đóng góp:

1. Thời hạn phát hiện cho AEB, `D(v) = L_max(v) − L0`, với L0 là độ trễ của chuỗi AEB qua CAN khi tấn công bắt đầu,
   và kiểm chứng bằng cách tìm thời hạn thật trong mô phỏng vòng kín có phân xử bus.
2. Đánh giá bộ phát hiện bằng câu hỏi có kịp thời hạn đó không, trên sáu kiểu tấn công, thay vì chỉ bằng độ chính
   xác.
3. Quy tắc thiết kế mạng rút ra từ thời hạn: chu kỳ message cảm biến là tham số quyết định; bitrate, gán ID và số bus
   gần như không ảnh hưởng.

Những phần **không** phải đóng góp: công thức `L_max(v) = TTC − v/(2a)` (cùng dạng ở Sharma và cộng sự 2026); việc
đánh giá AEB dưới tấn công CAN (Berdich và Groza 2024); và ý tưởng trễ phát hiện phải bị chặn để phanh còn kịp, đã
được chứng minh cho ACC (Ben Othmane và cộng sự 2026).

## 2. Nghiên cứu liên quan

- **An toàn xe khi CAN bị tấn công.** Berdich và Groza (2024) chèn replay, fuzzing và DoS vào mô hình Simulink của
  AEB và ACC, đo tốc độ va chạm và suy ra **tỉ lệ** phát hiện cần có; mô hình có bước 100 ms và không có phân xử bus.
  Ruan và cộng sự (2026) nối OpenPilot, CARLA và CAN ảo có phân xử để xét ACC dưới DoS, rồi đề xuất bộ giám sát cảnh
  báo sớm; bộ này không phanh và độ trễ của nó tính theo lúc TTC cắt ngưỡng, không theo lúc tấn công bắt đầu.
  Gautham và cộng sự (2022) chỉ ra trễ gói CAN làm AEB tính TTC muộn, nhưng không cho số liệu trễ trên CAN.
- **Trễ phát hiện và tránh va chạm.** Ben Othmane và cộng sự (2026) cho ACC chuyển sang phanh khẩn cấp khi IDS báo, và
  chứng minh tránh được va chạm nếu trễ phát hiện không vượt thời gian phản ứng đã tính trong khoảng cách an toàn, với
  giả định IDS chính xác tuyệt đối. AEB khác ở chỗ nó là lớp phanh cuối: phần dư chỉ còn L_max − L0 (dưới 0.1 s trong
  trường hợp xấu nhất ở 60 km/h), nên độ trễ của mạng và của bộ phát hiện phải được tính cụ thể.
- **Phát hiện xâm nhập theo thời gian.** Blevins và cộng sự (2021) so bốn phương pháp trên dữ liệu ROAD; tốt nhất
  là Binning (F1 khoảng 99 %). Moriano và cộng sự (2026) khảo sát độ dài cửa sổ. Jeong và cộng sự (X-CANIDS,
  2024) báo cáo trễ xấu nhất 73.25 ms; Subaşı và Mercimek (2026) thường dưới 2 ms. Các mốc này chưa được đặt
  cạnh một thời hạn an toàn.
- **Phân tích thời gian CAN.** Thời gian đáp ứng xấu nhất tính theo CANASTA (Ikumapayi và cộng sự 2023) và
  Berisa (2024), dựa trên Davis và cộng sự (2007); chỉ dùng để kiểm chứng mô hình bus. Kết hợp mô phỏng với
  WCRT đã có ở Chung và Lee (2026).
