---
description: 🎙️ Phiên âm giọng nói thành văn bản - Sử dụng AI Whisper để xử lý file ghi âm
---

# Transcribe Audio Workflow

Workflow này hướng dẫn cách chuyển đổi các file ghi âm bài thuốc, tư vấn bệnh nhân hoặc ghi chú bằng giọng nói thành văn bản để đưa vào Second Brain.

## 🛠 Cách gọi nhanh (Call Commands)

Bạn có thể yêu cầu Antigravity bằng các câu lệnh:
- "Phiên âm file [tên file]"
- "Chuyển audio thành text từ thư mục ghi-am"
- "/transcribe"

---

## 📋 Quy trình thực hiện

### Bước 1: Chuẩn bị file
- Đảm bảo file ghi âm nằm trong thư mục: `d:\DucNguyenDuong\content-factory\ghi-am\`
- Các định dạng hỗ trợ: `.m4a`, `.mp3`, `.wav`, `.mp4`.

### Bước 2: Chạy lệnh Phiên âm
Bạn có 2 lựa chọn:

**Lựa chọn A: Tự động (Kéo thả)**
- Mở thư mục `d:\DucNguyenDuong\content-factory\`
- Kéo file ghi âm của bạn và thả vào file **`PHIEN-AM.bat`**.

**Lựa chọn B: Yêu cầu Antigravity xử lý**
- Chat với Antigravity: *"Phiên âm giúp tôi file 'Ban ghi moi 8.m4a' trong thư mục ghi-am"*
- Antigravity sẽ tự động kích hoạt script `tools/transcribe.py` (nếu môi trường cho phép) hoặc cung cấp lệnh chính xác để bạn copy-paste.

### Bước 3: Kiểm tra kết quả
- Sau khi chạy xong, một file văn bản mới sẽ xuất hiện cùng tên với file gốc nhưng có đuôi `_transcript.txt`.
- Ví dụ: `Bản ghi Mới 8.m4a` -> `Bản ghi Mới 8_transcript.txt`.

### Bước 4: Đưa vào Second Brain (Phân loại)
Sau khi có văn bản, bạn có thể gọi tiếp workflow xử lý nội dung:
- *"Xử lý file transcript này vào Second Brain"*
- Antigravity sẽ phân tích nội dung thành các **Stories, Concepts, Insights** để lưu vào `01-Atomic/`.

---

## 💡 Lưu ý quan trọng
- **Chất lượng âm thanh:** Micro càng gần người nói, độ chính xác càng cao.
- **Ngôn ngữ:** AI tự động nhận diện tiếng Việt.
- **Thời gian:** File dài 10 phút thường mất khoảng 1-2 phút để xử lý tùy cấu hình máy.
