# Nhật ký làm việc – Nhóm 2

## 08/12/2026 – Khởi tạo và khảo sát dữ liệu
- Tạo project PyCharm, thiết lập Git, GitHub và môi trường Python.
- Tải CSV, tạo notebook 01, khảo sát tên cột, kiểu dữ liệu, giá trị thiếu và AppID trùng.
- Ghi nhận 46 cột gốc; không có AppID trùng hoặc thiếu theo kết quả khảo sát.

## 10/12/2026 – Lọc sơ bộ và lưu checkpoint
- Kiểm tra phạm vi 2021–2025 và loại tên khớp Playtest/Demo.
- Khảo sát tổ hợp thể loại mục tiêu.
- Kết quả trên notebook hiện tại: 154.221 dòng × 19 cột được đọc; 62.135 dòng × 25 cột đủ điều kiện sơ bộ.
- Lưu df_raw.parquet (11,77 MiB) và eligible_games.parquet (5,55 MiB), theo số hiển thị trên notebook.
- Vấn đề: biến mất khi tắt kernel; trình xem Parquet của PyCharm chưa hoạt động như mong muốn.
- Tiếp theo: Việt hóa tài liệu, kiểm tra đọc lại Parquet bằng Pandas, thống nhất cách lấy mẫu.

## Mẫu nhật ký bổ sung
Ngày: … | Thành viên: …
- Công việc đã làm: …
- File thay đổi: …
- Kết quả thực tế: …
- Vấn đề và bước tiếp theo: …
