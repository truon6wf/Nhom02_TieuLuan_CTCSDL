# Nhật ký làm việc – Nhóm 2

## 08/12/2026 – Khởi tạo và khảo sát dữ liệu

Thành viên thực hiện: Nguyễn Nhật Trường

- Tạo project PyCharm, thiết lập Git, GitHub và môi trường Python.
- Tải CSV, tạo notebook 01, khảo sát tên cột, kiểu dữ liệu, giá trị thiếu và AppID trùng.
- Ghi nhận 46 cột gốc; không có AppID trùng hoặc thiếu theo kết quả khảo sát.

## 10/12/2026 – Hoàn thiện xử lý và lấy mẫu dữ liệu nguồn thứ nhất

Thành viên thực hiện: Nguyễn Nhật Trường

### 1. Công việc thực hiện

- Khôi phục dữ liệu trung gian từ tệp Parquet để tiếp tục làm việc mà không cần chạy lại toàn bộ notebook.
- Việt hóa tiêu đề, chú thích code và nội dung giải thích trong notebook.
- Khắc phục vấn đề hiển thị dữ liệu Parquet bằng Pandas.
- Kiểm tra lại các điều kiện lọc và tính duy nhất của AppID.
- Xử lý biến Estimated owners bằng cách giữ nguyên khoảng ước tính và tách thành cận dưới, cận trên.
- Đánh dấu riêng các bản ghi có khoảng owners bằng 0 - 0.
- Tính tổng lượt đánh giá (total_reviews) và tỷ lệ đánh giá tích cực (positive_rate).
- Tạo biến phân biệt game có giá bằng 0 và game trả phí.
- Mã hóa các thể loại bằng biến nhị phân, đồng thời giữ nguyên thông tin game đa thể loại.
- Lấy mẫu ngẫu nhiên theo hạn ngạch thể loại với random_state = 42.
- Kiểm định chất lượng bộ mẫu và xuất dữ liệu.

### 2. Kết quả thực hiện

- Dữ liệu gốc: 154.221 dòng, 46 cột.
- Dữ liệu khảo sát: 154.221 dòng, 19 cột.
- Dữ liệu đủ điều kiện sơ bộ: 62.135 dòng, 25 cột.
- Quy mô mẫu mục tiêu: 2.000 game.

| Nhóm lấy mẫu | Số game mục tiêu |
|---|---:|
| Action | 400 |
| Adventure | 400 |
| RPG | 400 |
| Strategy | 400 |
| Simulation | 400 |
| Tổng cộng | 2.000 |

**Kết quả kiểm định thực tế:**

- Số dòng: 2000.
- Số cột: 35.


### 3. Vấn đề phát sinh và cách khắc phục

| Vấn đề | Cách xử lý |
|---|---|
| Biến DataFrame bị mất khi khởi động lại máy | Lưu dữ liệu trung gian bằng Parquet |
| PyCharm không hiển thị trực tiếp tệp Parquet | Sử dụng Pandas để đọc và hiển thị |
| Một số kết quả Series không hiển thị trong notebook | Chuyển Series thành DataFrame hoặc sử dụng print() |
| Estimated owners có dạng khoảng | Giữ khoảng gốc, tách cận dưới và cận trên |
| Reviews có tỷ lệ thiếu cao | Sử dụng Positive và Negative để tạo biến phân tích |

### 4. Tệp kết quả

- `notebooks/01_thu_thap.ipynb`
- `data/interim/df_raw.parquet`
- `data/interim/eligible_games.parquet`
- `data/processed/steam_filtered.csv`
- `data/processed/steam_filtered.parquet`

### 5. Công việc tiếp theo

- Chia sẻ bộ dữ liệu mẫu và notebook cho các thành viên.
- Thảo luận và thống nhất lại phương án thu thập nguồn dữ liệu thứ hai.
- Chưa triển khai API, ghép dữ liệu (Merge) và Machine Learning trong giai đoạn này.

## 15/12/2026 – Thu thập và tích hợp nguồn dữ liệu thứ hai

Thành viên thực hiện: Nguyễn Nhật Trường

### Công việc thực hiện

- Khôi phục workspace từ GitHub trên laptop.
- Thiết lập và kiểm tra môi trường Python.
- Khôi phục bộ mẫu 2.000 game đã xử lý.
- Tìm hiểu Steam Web API và phương thức GetNumberOfCurrentPlayers.
- Xây dựng hàm Python thu thập dữ liệu theo AppID.
- Thử nghiệm API trên 20 game.
- Thu thập dữ liệu API và lưu kết quả trong quá trình thực hiện.
- Kiểm tra tỷ lệ thành công, dữ liệu thiếu và trạng thái phản hồi.
- Tích hợp hai nguồn dữ liệu bằng phương pháp Left Join theo AppID.
- Kiểm định và xuất bộ dữ liệu tích hợp.

### Kết quả thực tế

- Quy mô mẫu nguồn thứ nhất: 2.000 game.
- Số game thử nghiệm API: 20 game.
- Số game thử nghiệm thành công: 20/20 game (100%).
- Số AppID đã thu thập: 2.000 AppID duy nhất.
- Tỷ lệ thu thập thành công: 2.000/2.000 (100%).
- Số game thiếu dữ liệu API: 0 game.
- Kích thước dữ liệu sau khi ghép: 2.000 dòng × 40 cột.
- AppID trùng sau khi ghép: 0.

### Tệp bàn giao

- notebooks/02_thu_thap_api.ipynb
- data/raw/steam_api.csv
- data/processed/steam_merged.csv
- data/processed/steam_merged.parquet

### Công việc tiếp theo

- Bàn giao dữ liệu cho các thành viên còn lại.
- Kiểm tra và làm sạch dữ liệu sau khi tích hợp.
- Phân tích khám phá dữ liệu (EDA).
- Trực quan hóa dữ liệu.
- Xây dựng và đánh giá mô hình Machine Learning.

### Hạn chế

Dữ liệu current_players phản ánh số người đang chơi tại từng thời điểm thu thập, không đại diện cho tổng số người sở hữu hoặc doanh thu của trò chơi.

## 19/12/2026 – Phân tích khám phá và trực quan hóa dữ liệu Steam

Ngày: 19/12/2026 | Thành viên: Nguyễn Tất Lợi

- Công việc đã làm: Kiểm tra 2.000 AppID duy nhất (400 game mỗi thể loại), so sánh các thể loại và phân tích mối liên hệ giữa lượt đánh giá, số người đang chơi và tỷ lệ đánh giá tích cực cho RQ1–RQ3.
- File thay đổi: [notebooks/04_truc_quan.ipynb](notebooks/04_truc_quan.ipynb).
- Kết quả thực tế theo notebook:
  - RQ1: Action và Adventure có trung vị lượt đánh giá cao nhất (5). Simulation và Strategy có tỷ lệ game có người đang chơi cao nhất (21,8%).
  - RQ2: Lượt đánh giá và số người đang chơi có tương quan Spearman ρ = 0,23 trên toàn mẫu. Trong nhóm nhiều đánh giá, 56,5% game không có người chơi tại thời điểm đo.
  - RQ3: Tương quan giữa tỷ lệ đánh giá tích cực và tổng lượt đánh giá rất yếu (|ρ| < 0,1) ở cả hai ngưỡng tối thiểu 10 và 50 lượt đánh giá.
- Vấn đề và bước tiếp theo: Đối chiếu 747 game có tổng lượt đánh giá bằng 0 với dữ liệu nguồn trước khi làm sạch. Trong số này, 85 game có lượt đề xuất và 140 game có người đang chơi. Số người chơi chỉ phản ánh thời điểm thu thập ngày 15/12/2026.

## 20/12/2026 – Cập nhật thông tin nguồn và kiểm tra 747 game có tổng lượt đánh giá bằng 0

Thành viên thực hiện: Nguyễn Nhật Trường

### Công việc thực hiện

- Cập nhật `data-url.txt` để thống nhất với README về nguồn Steam Games Dataset của FronkonGames trên Hugging Face và ghi rõ đường dẫn đến bản dữ liệu nhóm lưu trên Google Drive.
- Đối chiếu `Positive` và `Negative` của 2.000 AppID với bảng khảo sát `df_raw.parquet`. Các giá trị khớp với dữ liệu trước khi ghép API.
- Bổ sung hàm `classify_reviews()` tại mục 7 của `notebooks/02_thu_thap_api.ipynb` để tạo biến `review_status`.
- Giữ nguyên dữ liệu API ngày 15/12/2026 và 40 cột của `steam_merged.csv`. Xuất riêng `data/processed/steam_analysis.csv` gồm 2.000 AppID duy nhất và 41 cột.

### Kết quả kiểm tra

Trong 2.000 game, có 747 game (37,35%) có tổng lượt đánh giá bằng 0. Nhóm phân loại như sau.

| Trạng thái | Cách xác định | Số game |
|---|---|---:|
| `recorded` | Tổng lượt đánh giá lớn hơn 0 | 1.253 |
| `zero_unverified` | Tổng bằng 0 và chưa đủ dấu hiệu để xếp vào nhóm nghi thiếu dữ liệu | 442 |
| `suspected_missing` | Tổng bằng 0, khoảng owners là 0–0, thiếu Tags và cả 5 chỉ số kiểm tra đều bằng 0 | 305 |

Năm chỉ số kiểm tra gồm `Peak CCU`, `Average playtime forever`, `Median playtime forever`, `Discount` và `User score`. Các dấu hiệu này trùng với giá trị mặc định trong [mã thu thập của FronkonGames](https://github.com/FronkonGames/Steam-Games-Scraper/blob/main/SteamGamesScraper.py#L385-L418). Chưa đủ căn cứ để kết luận cả 305 game đều thiếu dữ liệu.

### Công việc tiếp theo

- Bàn giao bảng mới cho các thành viên phụ trách EDA và Machine Learning để kiểm tra mức độ thay đổi của kết quả theo cách xử lý các game có tổng lượt đánh giá bằng 0.

## Mẫu nhật ký bổ sung
Ngày: … | Thành viên: …
- Công việc đã làm: …
- File thay đổi: …
- Kết quả thực tế: …
- Vấn đề và bước tiếp theo: …
