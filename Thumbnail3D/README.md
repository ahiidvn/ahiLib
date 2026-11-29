# Thumbnail3D – thư viện nền cho Thumbnail Studio Light Pro

Ứng dụng đọc `manifest.json` từ:
https://cdn.jsdelivr.net/gh/ahiidvn/ahiLib@main/Thumbnail3D/

Thêm hoặc thay ảnh nền:
1. Tạo ảnh theo `prompts-200.json` (ID T001 đến T200, mỗi ID một ý tưởng riêng).
2. Lưu ảnh gốc vào `source/` với tên đúng ID, ví dụ `source/T003.png`.
3. Chạy `python build_library.py` (cần Pillow). Lệnh này tạo `bg/`, `thumbs/` và `manifest.json`.
4. Commit cả thư mục lên `ahiidvn/ahiLib`. jsDelivr có thể lưu cache tới 12 giờ; dùng purge.jsdelivr.net nếu cần cập nhật ngay.

Thư mục `source/` không bắt buộc phải đưa lên GitHub.
