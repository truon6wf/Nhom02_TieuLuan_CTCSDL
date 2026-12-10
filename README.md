# Phân tích mức độ phổ biến của trò chơi trên Steam

**UEH – Cấu trúc và Cơ sở dữ liệu – Nhóm 2**  
Giảng viên: TS. Võ Văn Hải

## Phạm vi
Game phát hành 2021–2025; mục tiêu 2.000 AppID duy nhất, 400 game mỗi nhóm Action, Adventure, RPG, Strategy, Simulation. Owners là khoảng ước tính, không phải doanh thu.

## Nguồn dữ liệu
- [FronkonGames](https://huggingface.co/datasets/FronkonGames/steam-games-dataset): đặt bản CSV gốc thống nhất của nhóm tại `data/raw/games.csv`.
- [Steam Web API](https://partner.steamgames.com/doc/webapi/ISteamUserStats): dự kiến thu thập số người chơi hiện tại. Chưa triển khai; cần xác nhận yêu cầu hai nguồn với giảng viên.

## Cài đặt và chạy
Chạy `python -m pip install -r requirements.txt` trong Terminal. Mở `notebooks/01_thu_thap.ipynb`. Chạy từ đầu để tái lập checkpoint; chạy riêng mục 12 để khôi phục checkpoint có sẵn.

## Tiến độ
- [x] Khởi tạo Git và GitHub
- [x] Tải và khảo sát CSV
- [x] Lọc sơ bộ và lưu checkpoint
- [ ] Xác nhận đọc lại checkpoint
- [ ] Lấy mẫu 2.000 game
- [ ] Thu thập API, làm sạch và ghép bảng
- [ ] EDA, học máy và báo cáo
