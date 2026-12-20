# Nhóm 02 – Phân tích mức độ phổ biến và sức hút hiện tại của game Steam

UEH · Cấu trúc và Cơ sở dữ liệu · Giảng viên TS. Võ Văn Hải

Nhóm so sánh mức phổ biến tích lũy qua lượt đánh giá với số người chơi tại thời điểm đo. Mẫu gồm 400 game mỗi nhóm Action, Adventure, RPG, Strategy và Simulation. Mỗi AppID chỉ xuất hiện một lần. Tỷ trọng các nhóm trong mẫu không đại diện cho toàn bộ Steam.

Có thể xem ngay [EDA](03_eda_truc_quan.ipynb) và [mô hình](04_mo_hinh.ipynb) với kết quả đã lưu. Cả hai dùng [steam_analysis.csv](data/processed/steam_analysis.csv). Để tạo lại từ đầu, chạy lần lượt 01 đến 04.

## Chạy trên Windows

Mở dự án bằng PyCharm và mở PowerShell ngay trong thư mục chứa utils.py. Dùng Python 3.12 64-bit và Internet để cài thư viện lần đầu.

Nếu đã có .venv Python 3.12, bỏ qua dòng đầu.

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m jupyter lab

Mở từng notebook theo thứ tự dưới đây. Chọn kernel Python của môi trường vừa cài, chọn Kernel → Restart Kernel and Run All Cells, chờ chạy xong rồi lưu. Giữ COLLECT_API = False. Các bước mặc định chạy ngoại tuyến. Chạy lại sẽ ghi lại bảng và biểu đồ trong thư mục dự án.

| Thứ tự | Phụ trách | Đọc và tạo kết quả |
|---|---|---|
| [01_thu_thap.ipynb](01_thu_thap.ipynb) | Nguyễn Nhật Trường | Từ 154.221 dòng, xác định 62.135 ứng viên rồi chọn 2.000 AppID để đối chiếu nguồn API. Ghi data/interim/. |
| [02_lam_sach.ipynb](02_lam_sach.ipynb) | Nguyễn Nhật Trường | Chuẩn hóa, kiểm tra, ghép hai nguồn. Ghi data/processed/steam_analysis.csv và outputs/data_checks/. |
| [03_eda_truc_quan.ipynb](03_eda_truc_quan.ipynb) | Nguyễn Tất Lợi | RQ1–RQ3. Đọc bảng phân tích, ghi outputs/eda/. Mở chart3_rq2_scatter.html bằng trình duyệt để tra từng game. |
| [04_mo_hinh.ipynb](04_mo_hinh.ipynb) | Nguyễn Hồng Quân | RQ4–RQ5. Đọc cùng bảng phân tích, ghi outputs/ml/. Không cần chạy 03 trước 04. |

## Dữ liệu và cách kiểm tra

- FronkonGames, Steam Games Dataset, https://huggingface.co/datasets/FronkonGames/steam-games-dataset . Tệp fronkongames_19cot_2026-12-08.parquet là bản trích df_raw.parquet của nhóm, giữ đủ dòng nhưng chỉ có 19 trong 46 cột. Ngày nguồn lấy theo WORK_LOG. CSV gốc của nhóm được dẫn tại https://drive.google.com/drive/folders/1sQGsFm81FyQ271tKFFqES-twmgjpFf3E?usp=sharing . Nếu bổ sung, đặt tên data/raw/games_2026-12-08.csv và giữ bản Parquet để đối chiếu. Không lấy phiên bản mới thay cho bản cũ.
- Valve, Steam Web API, GetNumberOfCurrentPlayers. Tệp steam_api_2026-12-15.csv giữ nguyên thông tin 2.000 lượt đo ngày 15/12/2026 UTC. Trong đó 1.627 lượt đo ghi nhận 0 người chơi. Một lần đo không đại diện cho hoạt động cả ngày.
- Sau 02 phải có 2.000 dòng, 41 cột, 400 game mỗi nhóm. Có 1.253 game có đánh giá, 305 nghi thiếu và 442 chưa xác minh. Không thay tỷ lệ trống bằng 0%.
- RQ2 dùng P75 toàn mẫu bằng 30. RQ4 dùng P75 huấn luyện bằng 29. Cả hai dùng dấu lớn hơn. Mốc kiểm tra với seed 42 là F1 Random Forest 0,462 và silhouette K-Means 0,479. Khi đổi môi trường cần đối chiếu lại số liệu.
- Đã chạy trên Linux, Python 3.12, với các phiên bản thư viện tính toán chính trong requirements.txt. Chưa thử trực tiếp trên Windows.

## Đọc kết quả

| Câu hỏi | Kết quả trên mẫu |
|---|---|
| RQ1 · Thể loại | Action và Adventure có trung vị 5 đánh giá. Strategy và Simulation có 21,8% game có người chơi tại lúc đo. |
| RQ2 · Đánh giá và người chơi | Spearman bằng 0,231 trên toàn mẫu, 0,315 khi bỏ 305 game nghi thiếu và 0,584 trên 1.253 game có đánh giá. |
| RQ3 · Tỷ lệ tích cực | Trong 788 game có ít nhất 10 đánh giá, tương quan với lượt đánh giá là 0,016 và với số người chơi là 0,075. |
| RQ4 · Phân loại | Random Forest có F1 trung bình 0,465 khi kiểm định chéo 5 phần. Trên 400 game kiểm tra, precision chỉ đạt 0,374. |
| RQ5 · Phân cụm | K-Means chia 1.253 game có đủ dữ liệu thành hai cụm 1.024 và 229 game. |

Tổng đánh giá bằng Positive cộng Negative. Không thay thế bằng Recommendations. Nhãn nghi thiếu là dấu hiệu cần kiểm tra, chưa xác định được nguyên nhân cho từng game. Số người chơi có IQR bằng 0 nên loại mọi ngoại lai theo IQR sẽ loại cả 373 game có người chơi. Nhóm giữ các giá trị hợp lệ.

## Đối chiếu tệp

- [Nguồn dữ liệu](data-url.txt) và [nhật ký nhóm](WORK_LOG.md).
- [Kiểm tra dữ liệu](outputs/data_checks/), [kết quả EDA](outputs/eda/) và [kết quả mô hình](outputs/ml/).
- [utils.py](utils.py) chứa bốn hàm dữ liệu của Nguyễn Nhật Trường, hai hàm thống kê của Nguyễn Tất Lợi và hai hàm mô hình của Nguyễn Hồng Quân. Khi sửa, giữ nguyên tên và tham số mà các notebook khác sử dụng.
