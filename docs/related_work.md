# Khảo sát tài liệu 2020–2026

Cập nhật 2026-12-27. Mức đọc: **[A]** đã đọc nội dung (toàn văn hoặc phần lớn), **[B]** mới đọc tóm tắt
hoặc trích đoạn tìm kiếm, cần đọc toàn văn trước khi trích số liệu. Thông tin xuất bản đã đối chiếu
Crossref, trừ các mục ghi "preprint" hoặc "SBRC".

## Vòng kín CAN và an toàn xe
| Bài | Mức | Nội dung | Áp dụng vào dự án |
|---|---|---|---|
| Ruan, Zhao, Yang, Cheng, Chen, Rasmussen, *Assessing Safety of Adaptive Cruise Control Systems Under CAN Denial-of-Service Attacks*, IEEE TMC 25(11), 2026, [10.1109/tmc.2026.3712178](https://doi.org/10.1109/tmc.2026.3712178) ([bản tác giả](https://www.cs.ox.ac.uk/publications/publication16822-abstract.html)) | A | OpenPilot + CARLA, CAN ảo phân xử theo lô (không mô hình thời gian bit), chỉ DoS, chỉ ACC. Trễ cảm biến tối đa để ổn định: 6.4 s khi xe trước chạy đều. SaferCAN chỉ cảnh báo, không phanh; độ trễ báo động đo so với lúc TTC thật cắt ngưỡng 0.75 s, **không phải** so với lúc tấn công bắt đầu | Gần nhất về nền tảng. Khác: ở đây xét AEB, 6 kiểu tấn công, thời hạn tính từ lúc tấn công, có phanh và thiết kế mạng. Không so trực tiếp con số ~50 ms của họ với độ trễ ở N3 |
| Berdich, Groza, *Cyberattacks on Adaptive Cruise Controls and Emergency Braking Systems*, IEEE Trans. Reliability 73(2), 2024, [10.1109/tr.2024.3373810](https://doi.org/10.1109/tr.2024.3373810) ([bản tác giả](https://www.aut.upt.ro/~bgroza/Papers/acc_aeb_security.pdf)) | A (phần lớn) | Mô hình Simulink của **AEB** và ACC; replay, fuzzing, DoS (tín hiệu đứng yên 100–500 ms) với xác suất tấn công 0.05–0.5; tốc độ va chạm và mức thương tích theo ISO 26262; suy ra **tỉ lệ** phát hiện cần có. Bước mô phỏng 100 ms, không mô hình phân xử | Đã đánh giá AEB dưới tấn công CAN trước dự án, nên N1 không phải cái đầu tiên. Khác: họ đặt mục tiêu cho tỉ lệ phát hiện, ở đây cho **thời gian** phát hiện |
| Ben Othmane, Konapalli, Mareedu, *Extending Adaptive Cruise Control with Machine Learning Intrusion Detection Systems*, preprint 2026, [arXiv:2603.01173](https://arxiv.org/abs/2603.01173) | A (phần định lý và mô phỏng) | IDS báo thì ACC chuyển sang phanh khẩn cấp. Định lý: tránh được va chạm nếu trễ phát hiện không vượt thời gian phản ứng h trong khoảng cách an toàn, giả định IDS chính xác tuyệt đối | **Đã có điều kiện về trễ phát hiện để tránh va chạm**, cho ACC và chèn tốc độ giả. Khác: ở đây là AEB (dư địa còn lại nhỏ hơn nhiều), tính cả độ trễ của chuỗi CAN, bộ phát hiện thật và thiết kế mạng |
| Sharma, Qiu, Srivastava, *Cloud Is Closer Than It Appears*, preprint 2026, [arXiv:2605.00005](https://arxiv.org/abs/2605.00005) | A | Suy luận trên đám mây cho phanh khẩn cấp, CARLA; điều kiện an toàn τ_det + τ_nw + τ_inf < s/v0 − v0/(2a) | **Cùng dạng công thức L_max**, nên công thức không phải đóng góp của dự án. Không xét CAN, tấn công hay thời gian phát hiện tấn công |
| Luz, Ventura, Campelo, *Yes, CARLA CAN*, SBRC 2026, [10.5753/sbrc_estendido.2026.23250](https://doi.org/10.5753/sbrc_estendido.2026.23250) | B | CARLA + CAN ảo, IDS theo chu kỳ | So sánh nền tảng |
| Gautham và cộng sự, *STPA-driven Multilevel Runtime Monitoring*, preprint 2022, [arXiv:2204.08999](https://arxiv.org/abs/2204.08999) | A | Trễ gói CAN tới AEB làm TTC tính muộn; giám sát ở tầng mạng phát hiện sớm hơn tầng chức năng. Không cho số liệu trễ CAN | Cơ sở cho thí nghiệm tấn công lên AEB; N1–N4 bổ sung phần định lượng |

## Độ trễ đầu cuối
| Bài | Mức | Nội dung | Áp dụng |
|---|---|---|---|
| Günzel và cộng sự, *Compositional Timing Analysis of Asynchronized Distributed Cause-Effect Chains*, ACM TECS 22(4), 2023, [10.1145/3587036](https://doi.org/10.1145/3587036) (bản hội nghị RTAS 2021: A) | B | Định nghĩa maximum reaction time và maximum data age, các ECU không đồng bộ nối qua CAN | Bài báo trích bản hội nghị RTAS 2021 ([10.1109/rtas52030.2021.00012](https://doi.org/10.1109/rtas52030.2021.00012)) vì chỉ đọc được bản đó. Đã áp dụng ở `analysis/chain.py` cho E0 và E7, thay e2e "origin mới nhất" |
| Günzel và cộng sự, *End-To-End Latency of Cause-Effect Chains: A Tutorial*, ACM TECS, 2024, [10.1145/3703630](https://doi.org/10.1145/3703630) | A (phần định nghĩa) | Bài hướng dẫn tổng hợp | Nguồn trích định nghĩa |

## Phân tích thời gian đáp ứng CAN
| Bài | Mức | Nội dung | Áp dụng |
|---|---|---|---|
| Ikumapayi và cộng sự, *CANASTA*, IEEE TVT, 2023, [10.1109/tvt.2023.3258746](https://doi.org/10.1109/tvt.2023.3258746) | A (phần phân tích CAN cổ điển, bản tác giả) | Phân tích thời gian đáp ứng cho CAN/CAN FD/CAN XL có xác thực; **có trích Davis 2007** (theo Crossref) | Nguồn hiện đại cho phương pháp WCRT |
| Berisa, luận án licentiate, Mälardalen University, 2024 | A (phần liên quan) | Mở rộng phân tích sang CAN FD/XL; nêu nền tảng là Tindell, sửa bởi Davis và cộng sự 2007 | Như trên |
| Chung, Lee, *A Cross-Validated DSPN and WCRT Framework*, Electronics 15(11), 2026, [10.3390/electronics15112486](https://doi.org/10.3390/electronics15112486) | A (phần lớn) | Mô phỏng + WCRT, 500 kbit/s, tải 35.9 %; bỏ qua lỗi, truyền lại, stuffing thay đổi, gateway | Rất gần phần E0 của dự án: E0 đơn thuần không còn là điểm mới. Dự án có thêm lỗi, bus-off, stuffing, gateway, vòng kín |

## Tấn công và phát hiện
| Bài | Mức | Nội dung | Áp dụng |
|---|---|---|---|
| Moriano và cộng sự, *Evaluating lightweight unsupervised online IDS for masquerade attacks in CAN*, JISA, 2026, [10.1016/j.jisa.2026.104392](https://doi.org/10.1016/j.jisa.2026.104392) (bản arXiv) | A | 4 IDS trên ROAD, quét độ dài/bước cửa sổ; AUC trung bình cao nhất 0.73 | Đã dùng: tấn công masquerade (N1, N3) và cách quét cửa sổ (N3). Chưa cài 4 IDS của bài |
| Verma và cộng sự, *ROAD dataset*, PLOS ONE, 2024, [10.1371/journal.pone.0296879](https://doi.org/10.1371/journal.pone.0296879) | A (mục 4, phần mô tả ROAD) | Dữ liệu CAN một xe thật có tấn công; mạo danh là mô phỏng; ID hiếm bị thay bằng `0xFFF` | Đã dùng để đo báo động giả và phát hiện (`experiments/road.py`) |
| Blevins, Moriano, Bridges và cộng sự, *Time-Based CAN Intrusion Detection Benchmark*, AutoSec 2021, [10.14722/autosec.2021.23013](https://doi.org/10.14722/autosec.2021.23013) | A (bản arXiv 2101.05781) | 4 phương pháp dựa trên thời gian, trên ROAD. Tốt nhất: Binning, báo động khi 6 frame cuối của một ID đến trong thời gian ngắn hơn α·μ; α = 3.5 cho F1 ~99.0 % | Baseline trong N3. Chỉ nhắm frame bị chèn, không nhắm frame bị mất |
| Bloom, *WeepingCAN*, AutoSec 2021, [10.14722/autosec.2021.23002](https://doi.org/10.14722/autosec.2021.23002) | A | Bus-off tàng hình, thành công > 75 % | Kịch bản bus-off có chủ đích `busoff_aeb` (N1, N3), mô hình hóa bằng lỗi ở mọi lần gửi |
| Jeong và cộng sự, *X-CANIDS*, IEEE TVT, 2024, [10.1109/tvt.2023.3327275](https://doi.org/10.1109/tvt.2023.3327275) | A (phần độ trễ) | IDS theo tín hiệu; từ lúc tấn công tới cảnh báo 38.25–73.25 ms trên Jetson AGX Xavier, chưa tính số cửa sổ cần để vượt ngưỡng; tác giả nói quá lâu để phản ứng kịp | Mốc so sánh thời gian phát hiện |
| Subaşı, Mercimek, Electronics 15(9), 2026, [10.3390/electronics15091788](https://doi.org/10.3390/electronics15091788) | A (phần độ trễ và kết luận) | IDS theo luật thời gian/toàn vẹn, trễ < 2 ms tính từ lúc **vi phạm luật** (không phải lúc bắt đầu tấn công) | Mốc so sánh cho luật từng frame |
| Ghadi và cộng sự, khảo sát IDS học máy, JBCS 32:1, 2026, [10.5753/jbcs.2026.6140](https://doi.org/10.5753/jbcs.2026.6140) | A (một phần) | Trễ và chi phí tính toán ít được báo cáo hơn độ chính xác | Lập luận cho câu hỏi nghiên cứu |

## Quy trình thử AEB
| Tài liệu | Mức | Nội dung | Áp dụng |
|---|---|---|---|
| Euro NCAP, *Test Protocol – AEB Car-to-Car systems*, v4.3.1, 02/2024, [PDF](https://cdn.euroncap.com/cars/assets/euro_ncap_aeb_c2c_test_protocol_v431_532926aad1.pdf) | A (mục 8.2.2.1) | Kịch bản xe đứng yên (CCRs): AEB thử ở 10–50 km/h khi kết hợp cảnh báo FCW, 10–80 km/h khi chỉ có AEB, bước 5 km/h | Dải 10–60 km/h của N1–N4 nằm trong dải thử của hệ chỉ có AEB; 60 km/h không phải tốc độ cao nhất |

## Khoảng trống (theo các tìm kiếm trên, chưa phải khảo sát hệ thống)
Từng phần đã có người làm: AEB dưới tấn công CAN (Berdich và Groza 2024), vòng kín có phân xử (Ruan và cộng sự 2026),
điều kiện về trễ phát hiện cho ACC (Ben Othmane và cộng sự 2026), công thức L_max (Sharma và cộng sự 2026). Chưa thấy
bài nào kết hợp: thời hạn phát hiện cho **AEB** trừ đi độ trễ của chuỗi CAN, tìm thời hạn thật trong vòng kín có phân
xử, đo bộ phát hiện theo thời hạn đó, và **chọn thiết kế mạng** (ID, bitrate, chu kỳ, số bus) từ nó. Một bài ECMS 2026
về đồng mô phỏng AEB xuất hiện trong tìm kiếm trước đây nhưng không tìm lại được, nên không trích dẫn.

## Tài liệu cũ
- Đã bỏ: ngưỡng tải 50 % (CiA) và 70 % (J1939/CANopen) ở E4 — quy tắc kinh nghiệm, chưa kiểm chứng nguồn.
- Còn dùng, chỉ làm công cụ kiểm chứng: công thức WCRT của Davis và cộng sự (2007) (chưa đọc được bản tạp chí; đã đối
  chiếu công thức (55 + 10s) bit và ví dụ A/B/C với slide của tác giả và với CANASTA); nguồn chính khi viết là
  CANASTA (2023) và Berisa (2024). Với ma trận baseline ở 500/250/125 kbit/s, công thức chỉ
  xét một instance cho cùng kết quả ở mọi ID; ở ví dụ A/B/C nó cho 3.0 ms trong khi mô phỏng SimPy đạt
  3.5 ms, tức là công thức đơn giản không an toàn trong trường hợp tổng quát.
