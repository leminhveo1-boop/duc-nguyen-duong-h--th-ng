# 🎙️ Hướng Dẫn Sử Dụng Công Cụ Phiên Âm

Công cụ này giúp anh/chị tự động chuyển đổi file ghi âm giọng nói (.mp3, .m4a, .wav...) thành văn bản chữ bằng AI Whisper của OpenAI, chạy hoàn toàn trên máy tính cá nhân, miễn phí.

---

## Cách Sử Dụng (Siêu đơn giản)

### Cách 1: Kéo - Thả (Khuyến nghị)

1. Mở thư mục `content-factory-main/`
2. Tìm file **`PHIEN-AM.bat`** (có biểu tượng bánh răng ⚙️)
3. **Kéo file ghi âm** (mp3, m4a...) **thả vào đè lên file `PHIEN-AM.bat`**
4. Một cửa sổ đen sẽ hiện ra, chờ vài phút
5. File `.txt` chứa nội dung chữ sẽ tự động xuất hiện **cùng thư mục** với file ghi âm gốc

### Cách 2: Dùng dòng lệnh

```powershell
# Từ thư mục content-factory-main
.\tools\transcribe.bat "đường_dẫn_file_ghi_âm.mp3"
```

---

## Lưu Ý Quan Trọng

| Mục | Chi tiết |
|-----|----------|
| **Lần đầu chạy** | Mất thêm ~5 phút để tải mô hình AI (~460MB). Các lần sau không cần tải lại |
| **Tốc độ** | File 1 phút ghi âm ≈ 1-2 phút xử lý trên CPU thông thường |
| **Ngôn ngữ** | Hỗ trợ tiếng Việt cực tốt |
| **Định dạng** | mp3, m4a, wav, ogg, flac... |
| **Kết quả** | File `[tên_gốc]_transcript.txt` cùng thư mục với file audio |

---

## Khắc Phục Lỗi

- **"Không tìm thấy Python"** → Chạy lại `tools\install.ps1` hoặc cài Python qua `winget install Python.Python.3.11`
- **Cửa sổ đen tắt ngay** → Kiểm tra file ghi âm có tồn tại không, thử kéo thả lại
- **Kết quả không chính xác** → Chất lượng ghi âm kém (nhiều tạp âm). Thử ghi âm ở nơi yên tĩnh hơn
