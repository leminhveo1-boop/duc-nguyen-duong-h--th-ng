# 🌐 Global Transcription Instructions (Quy tắc phiên âm chung)

Đây là các quy tắc "Global" được áp dụng cho toàn bộ dự án **Đức Nguyên Đường** khi xử lý âm thanh sang văn bản.

## 1. Hệ thống lưu trữ đồng bộ
Mọi bản ghi âm sau khi xử lý qua AI sẽ được lưu tự động vào 3 nơi:
- **00-Inbox/**: Nơi tiếp nhận hồ sơ bệnh nhân mới.
- **01-Atomic/Stories/**: Tự động tạo bản phác thảo câu chuyện để khai thác nội dung.
- **01-Atomic/Data-Points/**: Lưu trữ bản phiên âm gốc như một điểm dữ liệu Global để làm giàu kiến thức cho Second Brain.

## 2. Tiêu chuẩn AI (Engine)
- **Model**: Whisper `large` (Mô hình lớn nhất để đạt độ chính xác tối ưu cho thuật ngữ Y học cổ truyền).
- **Ngôn ngữ**: Tiếng Việt (`vi`).
- **Xử lý FFmpeg**: Sử dụng cấu hình FFmpeg hệ thống để lọc nhiễu.

## 3. Metadata chuẩn hóa
Mỗi tệp phiên âm phải bao gồm các thông tin:
- `patient_name`: Trích xuất từ tên file hoặc note liên kết.
- `date` & `time`: Lấy từ timestamp của file ghi âm.
- `tags`: `#transcript`, `#raw-data`.

## 4. Cách vận hành
- Anh có thể kéo thả file âm thanh vào `PHIEN-AM.bat` trong folder `content-factory`.
- Script sẽ tự động nhận diện nếu file âm thanh đã được nhúng (embed) vào một note Obsidian nào đó để cập nhật nội dung vào đúng note đó.
