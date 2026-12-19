# Phân tích mức độ phổ biến và sức hút hiện tại của game Steam

UEH – Cấu trúc và Cơ sở dữ liệu – Nhóm 02  
Giảng viên: TS. Võ Văn Hải  
Mốc bàn giao dữ liệu: 20/12/2026

## Bắt đầu từ đâu?

Hai thành viên làm EDA và ML dùng `data/processed/steam_analysis.csv` (2.000 dòng × 41 cột). Mỗi dòng là một AppID. Bảng giữ nguyên 40 cột của `steam_merged.csv` và bổ sung `review_status`. Chưa cần chạy lại thu thập. Gói cập nhật code dùng kèm thư mục data có sẵn trong repository.

Đoạn đọc mẫu khi mở từ thư mục gốc hoặc notebooks/

```python
from pathlib import Path
import pandas as pd

root = Path.cwd()
if root.name == "notebooks":
    root = root.parent
df = pd.read_csv(root / "data/processed/steam_analysis.csv")
assert df.shape == (2000, 41) and df["AppID"].is_unique
assert df["AppID"].notna().all()
print(df["review_status"].value_counts())
```

## Nguồn và phạm vi

- [Steam Games Dataset của FronkonGames](https://huggingface.co/datasets/FronkonGames/steam-games-dataset). Mốc khảo sát 08/12/2026. Nhật ký ghi 154.221 dòng và 46 cột, trong đó 19 cột được giữ để khảo sát. Bản CSV gốc của nhóm được dẫn trong `data-url.txt`. Bản trên nhánh main của nguồn có thể thay đổi.
- [Steam Web API của Valve](https://partner.steamgames.com/doc/webapi/ISteamUserStats). GetNumberOfCurrentPlayers đo từng AppID ngày 15/12/2026, từ 15:58:25 đến 16:42:56 UTC. Có 2.000 phản hồi thành công, trong đó 1.627 game ghi nhận 0 người chơi. Lỗi API phải giữ thiếu. Không diễn giải một lần đo thành xu hướng hay số người chơi hằng ngày.
- Giữ game phát hành 2021–2025 thuộc ít nhất một nhóm mục tiêu. Loại Playtest/Demo theo tên, giữ giá 0. Lấy 400 AppID riêng biệt cho mỗi nhóm Action, Adventure, RPG, Strategy và Simulation với seed 42. Giữ các nhãn gốc. sample_genre chỉ thể hiện nhóm lấy mẫu. Mẫu không đại diện tỷ trọng thể loại toàn Steam.

## Cài đặt và chạy lại

Tại thư mục gốc, dùng môi trường Python của nhóm. Tệp requirements.txt ghi các phiên bản trong môi trường gốc. Để kiểm tra riêng 00–02 với các phiên bản đã thử trên Python 3.12, xem `docs/kiem_tra_data.md`.

```powershell
python -m pip install -r requirements.txt
python -m jupyter lab
```

Chọn đúng kernel và dùng Restart Kernel and Run All Cells riêng cho từng notebook. Đặt `utils.py` cạnh README.md. Giữ `REBUILD = False`, `COLLECT_API = False` và `EXPORT_UPDATE = False`. Các bảng gốc, checkpoint và API đã có trong repository, trừ games.csv chỉ dùng khi cần tái tạo từ nguồn. Các bảng kiểm tra trong outputs/data_checks được cập nhật khi chạy.

| Tệp | Mục đích và kết quả cần kiểm tra |
|---|---|
| notebooks/00_khoi_dong.ipynb | Đọc nhanh steam_filtered.parquet có sẵn, 2.000 × 35. Nếu chưa có mẫu, chạy 01 trước. |
| notebooks/01_thu_thap.ipynb | Đọc df_raw.parquet và eligible_games.parquet trong data/interim, kiểm tra mẫu và ghi cleaning_log.csv ở mục 9. |
| notebooks/02_thu_thap_api.ipynb | Đọc steam_filtered.csv và data/raw/steam_api.csv, ghép một-một theo AppID, kiểm tra steam_merged.csv, đối chiếu hoặc tạo steam_analysis.csv, xuất kiểm tra ngoại lai và trạng thái theo nhóm. |
| notebooks/03_MachineLearning.py | Code phân lớp và phân cụm. Bản hiện tại tìm steam_merged.csv trong thư mục chạy. Cần đổi đường dẫn và đầu vào khi tiếp nhận bảng mới. |
| notebooks/04_truc_quan.ipynb | Phân tích RQ1–RQ3. Bản hiện tại chạy từ thư mục gốc với steam_merged.csv. Dùng đoạn đọc mẫu ở trên khi cập nhật phân tích. |

## Quy tắc sử dụng dữ liệu

- total_reviews = Positive + Negative. Khi tổng bằng 0, positive_rate để trống. Không thay số đánh giá bằng Recommendations. Estimated owners là khoảng ước tính và không dùng để tính doanh thu.
- Có 1.253 game recorded, 442 zero_unverified và 305 suspected_missing. Nhóm cuối trùng mẫu giá trị mặc định trong [mã thu thập FronkonGames](https://github.com/FronkonGames/Steam-Games-Scraper/blob/main/SteamGamesScraper.py#L385-L418). Chưa xác định được lý do cho từng AppID.
- EDA có thể so sánh kết quả trên 2.000 game, 1.695 game khi bỏ nhóm nghi thiếu và 1.253 game có ghi nhận đánh giá. Ghi đúng mẫu số từng bảng. Giữ cả 2.000 khi mô tả người đang chơi trên toàn mẫu.
- ML cần loại review_status khỏi biến đầu vào dự đoán độ phổ biến vì trạng thái này được tạo từ chính số lượt đánh giá. Cũng loại Positive, Negative, total_reviews và positive_rate khỏi X cho bài toán này. Chọn ngưỡng từ tập huấn luyện. Khi phân cụm với positive_rate, báo rõ số game còn lại.
- Kiểm tra ngoại lai theo từng biến. Với current_players, Q1 và Q3 cùng bằng 0 nên loại mọi giá trị vượt hàng rào IQR sẽ loại cả 373 game đang có người chơi. Giữ nguyên các quan sát, báo trung vị, IQR và tỷ lệ có người chơi. Chi tiết trong notebook 02 mục 8.

## Tệp dùng chung

`utils.py` hiện chứa bốn hàm thuộc phần dữ liệu do Nguyễn Nhật Trường phụ trách. Mỗi thành viên còn lại bổ sung ít nhất hai hàm do mình phụ trách, có docstring ghi tên và được gọi trong phần việc tương ứng. Khi ghép code, giữ các hàm đã có của nhau. Xem WORK_LOG.md để đối chiếu tiến độ và ghi rõ phần có AI hỗ trợ trong Phụ lục B.
