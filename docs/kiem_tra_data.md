> Biên bản lịch sử trước khi chuyển sang B4. Xem [README hiện hành](../README.md) để chạy lại dự án.

# Biên bản kiểm tra dữ liệu ngày 20/12/2026

Bản cập nhật dùng với commit 43d507e4c57102fb998cfdae7153b2206811d3fe của truon6wf/Nhom02_TieuLuan_CTCSDL. Chỉ chép các tệp trong gói vào đúng đường dẫn của bản sao dự án. So sánh các thay đổi cục bộ trước khi thay tệp trùng tên. Không cần chép lại thư mục data.

## Kiểm tra đã thực hiện

- Chạy các ô code theo thứ tự bằng kernel IPython mới cho mỗi notebook, với dữ liệu lưu trong GitHub. Notebook 00 có 1 ô code, 01 có 9 và 02 có 8. Đã kiểm tra từ thư mục gốc và notebooks/. Các notebook trong gói có kết quả lưu lại.
- Chạy riêng 17 ô code notebook 04 gốc từ thư mục gốc, dùng steam_merged.csv, tạo 7 CSV, 6 PNG và 1 HTML. Không đưa các file EDA vào gói cập nhật dữ liệu.
- Môi trường Linux, Python 3.12.16. Đã dùng kernel trong tiến trình do môi trường chặn kết nối socket của Jupyter. Chưa xác minh giao diện PyCharm, máy Windows khác, toàn bộ requirements.txt, chạy từ games.csv hoặc huấn luyện ML. Không gọi API.
- Bộ thư viện chính đã thử cho 00–02 trên Python 3.12 trong môi trường có IPython. Chọn kernel của môi trường cài các gói này khi kiểm tra riêng.

```powershell
python -m pip install pandas==2.2.3 numpy==2.3.5 pyarrow==26.0.1 requests==2.34.2 ipykernel==7.4.0 nbformat==5.11.1
```

## Đối chiếu đầu ra

1. Nhật ký lọc theo thứ tự có 154.221 → 82.878 → 74.804 → 62.135 dòng. Không mất dòng ở bước loại trùng và thiếu tên/khóa trong 62.135 dòng. Lấy mẫu 2.000 là bước chọn theo hạn ngạch.
2. Mẫu 2.000 × 35, bảng API 2.000 × 5, bảng ghép 2.000 × 40 và bảng phân tích 2.000 × 41. Cả 8 file trong data giữ nguyên từng byte sau khi chạy.
3. Không có số âm ở các trường số đã kiểm tra. Có 113 game giá trên 17,24 và 331 game trên 75 lượt đánh giá. Đây là số vượt hàng rào 1,5 IQR theo từng cột. Một game có thể nằm trong cả hai nhóm. Không sử dụng tổng của các cột để đếm số game ngoại lai.
4. Với current_players, 373 giá trị dương đều vượt ngưỡng 0. API trả thành công và phân phối tập trung ở 0. Giữ cả 2.000 quan sát để tránh loại toàn bộ nhóm đang hoạt động. Hai cột thời lượng cũng có IQR bằng 0, mỗi cột có 313 giá trị vượt ngưỡng. Không cắt ngọn hoặc thay bằng trung bình. Đây là kiểm tra tính hợp lệ cơ bản, chưa xác minh từng quan sát cực trị với nguồn ngoài.
5. Các kết quả tái lập nằm trong outputs/data_checks. Khi thử trên máy khác, đối chiếu cả ba CSV và kiểm tra git status để phát hiện thay đổi ngoài ý muốn trong data.

## Khi bàn giao

Người nhận thử Restart & Run All cho từng notebook bằng đúng interpreter. Nếu có lỗi khác biệt dữ liệu, kiểm tra phiên bản repository, file đầu vào và thư viện trước khi sửa. Không bật thu thập mới để giải quyết sai khác. Ghi lại kết quả thử của người nhận sau khi họ thực hiện. Với Phụ lục B, ghi việc AI hỗ trợ tách hàm, viết kiểm tra IQR và nhật ký, cập nhật README và chạy thử. Tách riêng phần tự kiểm tra của từng thành viên.
