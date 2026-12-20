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

## 20/12/2026 – Hoàn thiện dữ liệu và kiểm tra trước khi bàn giao cho EDA và ML

Thành viên thực hiện: Nguyễn Nhật Trường

Bảng bàn giao [steam_analysis.csv](data/processed/steam_analysis.csv) có 2.000 AppID duy nhất, 400 game mỗi nhóm và 41 cột. Nhóm giữ nguyên 40 cột của `steam_merged.csv`, bổ sung `review_status` và sử dụng lại dữ liệu Steam API đã thu ngày 15/12/2026.

### 1. Cập nhật nguồn và kiểm tra quy trình lọc

- Cập nhật [data-url.txt](data-url.txt) và [README.md](README.md) để thống nhất nguồn Steam Games Dataset của FronkonGames trên Hugging Face, đường dẫn Google Drive của nhóm, cách chạy notebook và tệp đầu vào cho EDA, ML.
- Cập nhật notebook 00 để phân biệt mẫu trước khi ghép API với bảng phân tích cuối. Bổ sung mục 9 trong [notebook 01](notebooks/01_thu_thap.ipynb) để tính số dòng giảm theo thứ tự lọc và đối chiếu tập AppID với `eligible_games.parquet`.

| Bước | Trước | Sau | Số dòng giảm |
|---|---:|---:|---:|
| Chuyển đổi và kiểm tra ngày phát hành | 154.221 | 154.221 | 0 |
| Giữ game phát hành năm 2021–2025 | 154.221 | 82.878 | 71.343 |
| Loại tên khớp Playtest hoặc Demo | 82.878 | 74.804 | 8.074 |
| Giữ game thuộc ít nhất một trong năm thể loại mục tiêu | 74.804 | 62.135 | 12.669 |
| Loại dòng thiếu AppID hoặc tên và loại AppID trùng | 62.135 | 62.135 | 0 |
| Lấy mẫu theo hạn ngạch với seed 42 | 62.135 | 2.000 | 60.135 |

Ở bước cuối, 60.135 game đủ điều kiện nhưng nằm ngoài mẫu. Các dòng này không được tính là lỗi dữ liệu. Chi tiết trong [cleaning_log.csv](outputs/data_checks/cleaning_log.csv).

### 2. Kiểm tra 747 game có tổng lượt đánh giá bằng 0

Đối chiếu theo AppID cho thấy `Positive` và `Negative` của cả 2.000 game khớp với `df_raw.parquet`. Trong 747 game có tổng bằng 0 (37,35% mẫu), 740 game thiếu Tags, 85 game có Recommendations lớn hơn 0 và 140 game có người chơi tại thời điểm đo. Các nhóm này có thể trùng nhau.

Tại mục 7 của [notebook 02](notebooks/02_thu_thap_api.ipynb), dùng hàm `classify_reviews()` để tạo biến `review_status`.

| Trạng thái | Tiêu chí | Số game | Tỷ lệ toàn mẫu |
|---|---|---:|---:|
| `recorded` | Tổng lượt đánh giá lớn hơn 0 | 1.253 | 62,65% |
| `zero_unverified` | Tổng bằng 0 và chưa đủ dấu hiệu để xếp vào nhóm nghi thiếu | 442 | 22,10% |
| `suspected_missing` | Tổng bằng 0, owners là 0–0, thiếu Tags và cả năm chỉ số kiểm tra đều bằng 0 | 305 | 15,25% |

Năm chỉ số gồm `Peak CCU`, `Average playtime forever`, `Median playtime forever`, `Discount` và `User score`. Tổ hợp này trùng với các giá trị mặc định trong [mã thu thập của FronkonGames](https://github.com/FronkonGames/Steam-Games-Scraper/blob/main/SteamGamesScraper.py#L385-L418). Chưa đủ căn cứ để xác định nguyên nhân của từng game. Giữ đủ 747 dòng và để trống `positive_rate` vì mẫu số bằng 0. Xem [phân bố trạng thái theo nhóm](outputs/data_checks/reviews_by_genre.csv).

### 3. Kiểm tra ngoại lai

Bổ sung mục 8 trong notebook 02. Hàm `iqr_summary()` đếm các giá trị nằm ngoài khoảng từ Q1 − 1,5 × IQR đến Q3 + 1,5 × IQR, với IQR = Q3 − Q1.

| Biến | Q1 | Q3 | Ngưỡng trên | Số giá trị ngoài khoảng |
|---|---:|---:|---:|---:|
| Price | 0,99 | 7,49 | 17,24 | 113 |
| total_reviews | 0 | 30 | 75 | 331 |
| current_players | 0 | 0 | 0 | 373 |
| Average playtime forever | 0 | 0 | 0 | 313 |
| Median playtime forever | 0 | 0 | 0 | 313 |

Không ghi nhận giá trị âm ở các biến trên. Với `current_players`, IQR bằng 0 nên cả 373 game có người chơi đều vượt ngưỡng trên. Loại các dòng này sẽ khiến mẫu chỉ còn game có 0 người chơi. Nhóm giữ nguyên các quan sát, không cắt ngọn hoặc thay bằng trung bình. Khi phân tích, ưu tiên trung vị, IQR và tỷ lệ có người chơi. Số lượng được đếm riêng theo cột nên không cộng các dòng để suy ra số game ngoại lai. Xem [outlier_summary.csv](outputs/data_checks/outlier_summary.csv).

### 4. Tách hàm và kiểm tra khả năng chạy lại

- Tập trung bốn hàm vào [utils.py](utils.py), bổ sung docstring và nhập hàm vào notebook tương ứng. Notebook 01 sử dụng `extract_target_genres()`. Notebook 02 sử dụng `fetch_current_players()`, `classify_reviews()` và `iqr_summary()`.
- Chạy kiểm tra các notebook 00–02 theo thứ tự ô với kernel IPython mới cho từng notebook trên bản sao dự án. Giữ `REBUILD=False`, `COLLECT_API=False` và `EXPORT_UPDATE=False`. Không gọi lại API. Cả 8 tệp có sẵn trong thư mục data giữ nguyên nội dung sau lần kiểm tra.
- Kiểm tra mẫu 2.000 × 35, bảng API 2.000 × 5, bảng ghép 2.000 × 40 và bảng phân tích 2.000 × 41. Đối chiếu bảng ghép theo AppID và kiểm tra đủ 2.000 phản hồi thành công.
- Đã đưa 9 tệp cập nhật lên nhánh main trong [commit 6c73e00](https://github.com/truon6wf/Nhom02_TieuLuan_CTCSDL/commit/6c73e00). Cả ba notebook đã lưu kết quả chạy và không có ô báo lỗi trong bản đã đẩy. Phạm vi kiểm thử được ghi trong [biên bản kiểm tra dữ liệu](docs/kiem_tra_data.md).

### 5. Việc tiếp theo khi bàn giao

- EDA và ML chuyển sang đọc `data/processed/steam_analysis.csv`. So sánh kết quả theo phạm vi mẫu phù hợp và ghi rõ số quan sát sử dụng. Không dùng `review_status` làm đầu vào dự đoán nhãn tạo từ `total_reviews`.
- Mỗi thành viên tiếp nhận bổ sung các hàm mình phụ trách vào `utils.py`, chạy Restart & Run All trên máy của mình và ghi kết quả vào nhật ký. Việc kiểm thử trên máy thành viên khác và cập nhật kết quả EDA, ML theo bảng mới vẫn chờ xác nhận.

## 20/12/2026 – Tích hợp bốn notebook theo B4 và kiểm tra kết quả

Nguyễn Nhật Trường phụ trách tích hợp và chuẩn bị dữ liệu. Phần EDA kế thừa bài của Nguyễn Tất Lợi, phần mô hình kế thừa bài của Nguyễn Hồng Quân. Bản đối chiếu trước khi sắp xếp là [4bc8f51](https://github.com/truon6wf/Nhom02_TieuLuan_CTCSDL/commit/4bc8f51). Các đường dẫn trong những mục trước phản ánh phiên bản tại thời điểm ghi nhật ký.

### Thay đổi

- Đưa bốn notebook về thư mục gốc. Gộp kiểm tra khởi động vào các bước đọc dữ liệu. Thêm thông tin người phụ trách, mục tiêu, Markdown giải thích từng bước và tóm tắt cuối mỗi notebook.
- 01 chọn 2.000 AppID từ 62.135 game đủ điều kiện và đối chiếu Steam API. Đặt tên nguồn theo ngày, lưu danh sách mẫu vào data/interim/sample_ids.csv.
- 02 xử lý khoảng sở hữu, biến phân tích, ghép theo AppID, kiểm tra ngoại lai và phân loại 747 game có tổng đánh giá bằng 0. Hai bản Parquet phụ trong data/processed được bỏ vì luồng mới sử dụng CSV.
- 03 và 04 cùng đọc steam_analysis.csv. Chuyển hai hàm thống kê của Lợi vào utils.py, nhập lại hai hàm ML của Quân và bỏ phần định nghĩa trùng. Bổ sung so sánh độ nhạy cho RQ2 và lưu biểu đồ HTML dùng ngoại tuyến.
- Đồng bộ README, data-url.txt, requirements.txt và quy tắc bỏ qua CSV gốc khi dùng Git.

### Kết quả chạy thử có AI hỗ trợ

- Chạy từng notebook với kernel mới trên Linux, Python 3.12. Cả 46 ô mã hoàn thành, lần lượt 6, 10, 18 và 12 ô. Dùng bản trích 19 cột và dữ liệu API đã lưu, không truy vấn lại Steam.
- Tạo lại hai thư mục interim và processed từ đầu. Ba bảng steam_filtered.csv, steam_merged.csv và steam_analysis.csv khớp từng byte với bản đối chiếu. Bảng cuối có 2.000 dòng, 41 cột, trong đó 1.253 game có đánh giá, 305 nghi thiếu và 442 chưa xác minh.
- Spearman của RQ2 lần lượt là 0,231, 0,315 và 0,584 cho mẫu 2.000, 1.695 và 1.253 game. P75 của toàn mẫu là 30, còn P75 dùng cho RQ4 là 29 trên tập huấn luyện.
- Với cùng phiên bản thư viện tính toán chính, 9 bảng CSV và 6 hình ML khớp lần chạy mã gốc. Random Forest đạt F1 kiểm tra 0,462. K-Means có silhouette 0,479 với hai cụm 1.024 và 229 game.
- AI hỗ trợ sắp xếp mã, soạn Markdown, kiểm tra độ nhạy, chạy thử và cập nhật tài liệu. Nhóm cần rà soát khi kê khai ở Phụ lục B.
 
- ## 20/12/2026 – Mô hình học máy RQ4–RQ5 và Chương 5

Ngày: 20/12/2026 | Thành viên: Nguyễn Hồng Quân

- Công việc đã làm:
  - Chuyển mã học máy từ tệp `.py` sang notebook `04_mo_hinh.ipynb`, tách ô theo RQ4 và RQ5. Đọc `data/processed/steam_analysis.csv` (2.000 × 41), kiểm tra khóa AppID và kích thước trước khi chạy.
  - RQ4: dùng nhãn `high_popularity` với ngưỡng P75 tính trên tập huấn luyện (29 lượt đánh giá), chia 80/20 với `random_state = 42`. So sánh Dummy, Logistic Regression và Random Forest. Chọn mô hình bằng kiểm định chéo 5 lần trên tập huấn luyện, tập kiểm tra chỉ dùng để đánh giá cuối. Không đưa `review_status`, `Positive`, `Negative`, `total_reviews`, `positive_rate` vào biến đầu vào.
  - RQ4, độ nhạy: loại 305 game `suspected_missing`, giữ nguyên ngưỡng 29, huấn luyện lại và so sánh trên cùng phần kiểm tra còn lại.
  - RQ5: phân cụm trên 1.253 game đủ 5 biến, dùng `log1p` và `StandardScaler`, so sánh K-Means và Ward với k từ 2 đến 6. Kiểm tra độ nhạy khi bỏ `positive_rate` trên cùng 1.253 game và trên 2.000 game.
  - Chuyển `evaluate_classifier()` và `prepare_and_cluster()` vào `utils.py`, nhập lại trong notebook và bỏ phần định nghĩa trùng.
  - Viết bản nháp Chương 5 (Bảng 5.1–5.6, Hình 5.1–5.6), các dòng khai báo AI cho Bảng B.4 và slide thuyết trình phần học máy.
- File thay đổi: [04_mo_hinh.ipynb](04_mo_hinh.ipynb), [utils.py](utils.py), thư mục [outputs/ml/](outputs/ml/) (bảng CSV và hình PNG), Chương 5 trong tiểu luận.
- Kết quả thực tế theo notebook:
  - RQ4: train 1.600 game (397 nhãn cao), test 400 game (106 nhãn cao). Random Forest có F1 kiểm định chéo 0,465; trên test đạt F1 0,462, precision 0,374, recall 0,604, ROC-AUC 0,716. Dummy có F1 0,284 và Logistic Regression có F1 0,440. Precision còn hạn chế nên mô hình chỉ phù hợp để sàng lọc.
  - RQ4, độ nhạy: trên cùng phần kiểm tra còn lại (342 game), F1 của Random Forest đổi từ 0,469 xuống 0,462 sau khi loại nhóm nghi thiếu khỏi tập huấn luyện. Đây là chênh lệch trên một cách chia mẫu.
  - RQ5: K-Means với k = 2 cho silhouette cao nhất (0,479), hai cụm gồm 1.024 và 229 game. Cụm lớn có trung vị 12 đánh giá và 0 người chơi, cụm nhỏ có trung vị 546 đánh giá và 3 người chơi. Với k = 4, silhouette là 0,357 nên không xem k = 4 là tối ưu theo silhouette. Khi bỏ `positive_rate`, k = 2 vẫn cao nhất (0,570 trên 1.253 game, 0,573 trên 2.000 game).
- Vấn đề và bước tiếp theo:
  - Kết quả Random Forest có thể thay đổi nhẹ theo phiên bản thư viện. Một lần chạy thử trên môi trường khác cho F1 kiểm tra 0,445 thay vì 0,462, nên phải ghi số theo lần chạy trên máy của mình vào Chương 5.
  - RQ5 chỉ mô tả 1.253 game đã có đánh giá. 747 game chưa có `positive_rate` không được điền 0.
  - Cần chạy Restart & Run All trong PyCharm trên máy cá nhân, đối chiếu lại các bảng trong Chương 5 và đồng bộ với Chương 4 của Lợi (P75 = 30 ở toàn mẫu, P75 = 29 ở tập huấn luyện RQ4).
  - Có AI hỗ trợ viết mã, soạn Chương 5, slide và nhật ký này. Cần tự rà soát và khai báo ở Phụ lục B (Bảng B.4).


### Còn cần xác nhận

Chạy lại trong PyCharm trên Windows và trên máy thành viên khác. Đối chiếu bản CSV gốc 46 cột của nhóm trước khi đóng gói nộp. Chưa kiểm thử nhánh thu thập trực tuyến mới.

## 20/12/2026 – Kiểm tra lại RQ1–RQ3 và cập nhật Chương 4

Ngày: 20/12/2026 | Thành viên: Nguyễn Tất Lợi

- Công việc đã làm: Chạy lại 19 ô mã theo thứ tự trong một phiên IPython mới. Đọc `data/processed/steam_analysis.csv` (2.000 dòng, 41 cột), giữ nguyên dữ liệu và không gọi lại API. Đối chiếu 1.253 game có đánh giá, 442 game chưa xác minh và 305 game nghi thiếu. Giữ 1.627 lần đo có 0 người chơi.
- Tệp liên quan: [notebook 03](03_eda_truc_quan.ipynb), [utils.py](utils.py), [bảng và hình](outputs/eda/). Thêm bảng độ nhạy theo thể loại và đổi nhãn bốn nhóm theo số người chơi. Cập nhật Chương 4, phần phân công và khai báo AI.
- Kết quả thực tế:
  - RQ1: Action và Adventure có trung vị 5 lượt trên toàn mẫu. Sau khi bỏ 305 game nghi thiếu, hai nhóm này và Simulation cùng có 8 lượt. Trong 1.253 game có đánh giá, Simulation dẫn đầu với 24 lượt. Có 403/577 game phát hành năm 2025 ghi nhận 0 lượt.
  - RQ2: Spearman lần lượt bằng 0,231, 0,315 và 0,584 trên 2.000, 1.695 và 1.253 game. Có 279/494 game trên 30 lượt đánh giá ghi nhận 0 người chơi lúc đo. Trong 158 game có người chơi và tối đa 30 lượt, 140 game ghi nhận 0 lượt.
  - RQ3: Với 788 game có ít nhất 10 đánh giá, hệ số với lượt đánh giá bằng 0,016 (p = 0,656) và với số người chơi bằng 0,075 (p = 0,035). Mối liên hệ đều rất yếu.
- Vấn đề và bước tiếp theo: Chưa xác minh được nguyên nhân của từng giá trị 0 lượt đánh giá. Một lần đo không cho biết xu hướng. Khi ghép báo cáo, giữ ngưỡng mô tả trên 30 lượt ở Chương 4 và ngưỡng huấn luyện trên 29 lượt ở Chương 5.

- Bản chạy ngày 20/12 lưu 7 hình và HTML ngoại tuyến trong gói bàn giao. Các tệp PNG và HTML trên GitHub vẫn là bản trước. Chạy lại notebook 03 để tạo lại.

## Mẫu nhật ký bổ sung
Ngày: … | Thành viên: …
- Công việc đã làm: …
- File thay đổi: …
- Kết quả thực tế: …
- Vấn đề và bước tiếp theo: …
