# Báo cáo Trực quan hóa Dữ liệu Khí hậu & Thủy văn Đa chiều

Dự án này thực hiện tiền xử lý và trực quan hóa ba bộ dữ liệu thực tế (`weather_data.csv`, `global_temp.csv`, `minnesota_weather.csv`) nhằm khám phá các quy luật về thời tiết, khí hậu khu vực và xu hướng nhiệt độ toàn cầu. Dưới đây là giải thích về quy trình xử lý dữ liệu và các insight được rút ra từ 4 biểu đồ.

---

## 1. Cấu trúc Tiền xử lý Dữ liệu (Data Preprocessing)

Để chuyển đổi dữ liệu thô thành định dạng phù hợp cho các thư viện `Seaborn` và `Matplotlib`, các bước tiền xử lý sau đã được áp dụng thông qua `Pandas`:

* **Biểu đồ Heatmap Thời tiết các thành phố (weather_heatmap.png):**
  Dữ liệu ban đầu ở dạng quan trắc hàng ngày. Thuật toán sử dụng `groupby()` để nhóm dữ liệu theo `city` và `month`, sau đó tính giá trị trung bình (`mean`) của nhiệt độ (`avg_temp`). Tiếp theo, hàm `pivot()` được dùng để xoay cấu trúc dữ liệu thành một ma trận hai chiều (dòng là Thành phố, cột là Tháng) và sắp xếp các cột theo đúng thứ tự lịch để vẽ bản đồ nhiệt.

* **Biểu đồ Scatter Thời tiết hàng ngày (weather_scatter.png):**
  Cột lượng mưa (`precip`) chứa các giá trị không phải số (ví dụ: `T` biểu thị lượng mưa vết). Dữ liệu này được ép kiểu sang dạng số học (`to_numeric` với tham số `errors='coerce'`). Các giá trị lỗi (NaN) sinh ra từ việc chuyển đổi này được lấp đầy bằng giá trị `0.0` thông qua hàm `fillna(0.0)`, đảm bảo biểu đồ phân tán không bị mất điểm dữ liệu và hiển thị kích thước một cách chính xác.

* **Biểu đồ Heatmap Dị thường nhiệt độ toàn cầu (global_temp_heatmap.png):**
  Dữ liệu GISTEMP thô chứa các giá trị khuyết được ký hiệu là `***`, do đó bước đầu tiên là thay thế chúng bằng `pd.NA` và chuyển đổi tất cả các cột tháng sang dạng số. Cấu trúc bảng ngang (wide format) được chuyển thành bảng dọc (long format) bằng hàm `melt()`. Sau đó, tên các tháng dạng chữ được ánh xạ thành số (1-12) và `pivot()` ngược lại thành một ma trận dòng là Năm, cột là Tháng số, sẵn sàng cho biểu đồ nhiệt.

* **Biểu đồ Line Lượng mưa Minnesota (minnesota_precip_line.png):**
  Biểu đồ đường yêu cầu một trục thời gian liên tục. Do đó, các cột `year` và `mo` được ghép lại bằng chuỗi và biến đổi thành kiểu đối tượng thời gian (`datetime` dạng YYYY-MM-01) thông qua hàm `to_datetime()`. Việc này giúp trục hoành (`x-axis`) phản ánh chính xác khoảng cách thời gian giữa các điểm dữ liệu liên tiếp.

---

## 2. Insights

Dựa trên 4 biểu đồ được trích xuất (lưu trong thư mục `output_student/`), các insight cốt lõi sau được rút ra:

### 2.1. Bản đồ nhiệt nhiệt độ trung bình thành phố (`weather_heatmap.png`)
**Nhận xét:** Biểu đồ phản ánh rõ rệt sự phân hóa khí hậu theo vĩ độ và bán cầu. Các thành phố ở Bắc bán cầu như Chicago và Bắc Kinh có mùa đông rơi vào khoảng đầu năm, cuối năm và có biên độ nhiệt độ theo mùa rất lớn (chênh lệch mạnh giữa tháng 1 và tháng 7), mang đặc trưng ôn đới/lục địa. Ngược lại, Auckland (Nam bán cầu) cho thấy mùa đông rơi vào khoảng tháng 7-8 nhưng biên độ nhiệt dao động ôn hòa hơn nhiều. Riêng Mumbai mang tính chất khí hậu nhiệt đới, duy trì mức nhiệt độ cao và ổn định xuyên suốt 12 tháng.

### 2.2. Biểu đồ phân tán nhiệt độ, độ ẩm và lượng mưa (`weather_scatter.png`)
**Nhận xét:** Có mối tương quan giữa lượng mưa với nhiệt độ và độ ẩm. Các vòng tròn có kích thước lớn (biểu thị lượng mưa cao) hầu hết hội tụ ở các điểm dữ liệu có độ ẩm tương đối cao (>60%) và nhiệt độ từ trung bình đến cao. Ví dụ, quần thể các điểm của Mumbai (mưa nhiều, nhiệt cao, ẩm cao) phản ánh đặc điểm của mùa mưa. Trong khi đó, nhóm thời tiết lạnh và khô ở Chicago/Bắc Kinh hầu như chỉ xuất hiện lượng mưa không đáng kể.

### 2.3. Bản đồ nhiệt dị thường nhiệt độ toàn cầu (`global_temp_heatmap.png`)
**Nhận xét:** Biểu đồ cung cấp bằng chứng trực quan rõ rệt về hiện tượng ấm lên toàn cầu (Global Warming). Có một sự dịch chuyển xu hướng cực kỳ rõ ràng từ các vùng màu xanh lam (nhiệt độ lạnh hơn trung bình) tập trung ở giai đoạn trước những năm 1940, sang dải màu trung tính từ sau năm 1940, và cuối cùng là sự thống trị của vùng màu đỏ (ấm hơn nhiệt độ trung bình) kể từ những năm 1980 trở đi. Mức dị thường dương vượt quá 1.0 °C xuất hiện dày đặc nhất trong vòng 1-2 thập kỷ trở lại đây, cho thấy gia tốc của biến đổi khí hậu đang tăng nhanh.

### 2.4. Biểu đồ đường lượng mưa tại Minnesota (`minnesota_precip_line.png`)
**Nhận xét:** Lượng mưa tại Minnesota mang tính mùa vụ (seasonality) cao, với các đỉnh biểu đồ lặp lại một cách có quy luật vào các tháng mùa hè (khoảng tháng 6 đến tháng 8 hàng năm), đặc trưng cho kiểu khí hậu lục địa. Khi phân tích biến động vi mô giữa các trạm, Waseca và St. Paul thường ghi nhận những đỉnh điểm lượng mưa nhỉnh hơn so với các khu vực như Morris hoặc Crookston. Ngoài ra, biểu đồ cũng phản ánh độ toàn vẹn của dữ liệu thu thập (như sự thiếu hụt chuỗi số liệu vào năm 1931).