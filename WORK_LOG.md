# Nhật ký làm việc – Nhóm 2

## 08/12/2026 – Khởi tạo và khảo sát dữ liệu
- Tạo project PyCharm, thiết lập Git, GitHub và môi trường Python.
- Tải CSV, tạo notebook 01, khảo sát tên cột, kiểu dữ liệu, giá trị thiếu và AppID trùng.
- Ghi nhận 46 cột gốc; không có AppID trùng hoặc thiếu theo kết quả khảo sát.

## 10/12/2026 – Hoàn thiện xử lý và lấy mẫu dữ liệu nguồn thứ nhất

**Thành viên thực hiện:** [Họ và tên]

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

## Mẫu nhật ký bổ sung
Ngày: … | Thành viên: …
- Công việc đã làm: …
- File thay đổi: …
- Kết quả thực tế: …
- Vấn đề và bước tiếp theo: …
