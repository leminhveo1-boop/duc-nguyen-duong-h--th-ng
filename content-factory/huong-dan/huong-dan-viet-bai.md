# ✍️ Hướng Dẫn Quy Trình Viết Bài — Content Factory

Hệ thống Content Factory của Đức Nguyên Đường sử dụng pipeline 7 bước (phases) để tạo ra bài viết chuẩn viral, đúng giọng văn thương hiệu.

---

## Tổng Quan Pipeline

```
Bước 1 → Bước 2 → Bước 3 → Bước 4 → Bước 5 → Bước 6 → Bước 7
  Ý TƯỞNG   NGHIÊN CỨU   HOOK    CẤU TRÚC   VIẾT BÀI     QA     HOÀN THIỆN
```

---

## Chi Tiết Từng Bước

### Bước 1: Ý Tưởng (Idea Curation)
- Xác định chủ đề từ 5 trụ cột nội dung (content pillars)
- Tìm góc nhìn độc đáo (contrarian angle)
- Kiểm tra: không trùng chủ đề 3 bài liên tiếp

### Bước 2: Nghiên Cứu (Research & Insight)
- Thu thập 2+ nghiên cứu, 1+ chuyên gia, 5+ con số cụ thể
- Quét Obsidian vault tìm câu chuyện/insight liên quan
- ⛔ KHÔNG ĐƯỢC BỊA câu chuyện nếu vault không có

### Bước 3: Hook (Câu mở đầu hút)
- Chọn 1 trong 15 công thức hook
- Viết 3 phiên bản, chấm điểm ≥ 8/10
- Kiểm tra: không trùng công thức 3 bài gần nhất

### Bước 4: Cấu Trúc (Structure Design)
- Thiết kế 5 phần: Hook → Story → Deep Dive → Framework → Closing
- Phân bổ cảm xúc: đồng cảm → căng thẳng → insight → hành động → hy vọng
- Chọn 1/6 dạng closing (luân phiên mỗi 3 bài)

### Bước 5: Viết Bài (Writing)
- Áp dụng Voice DNA của Đức Nguyên Đường
- Tuân thủ Anti-AI Patterns (không dùng câu cụt, không lặp cấu trúc...)
- Bắt buộc có: Killer Statements, Concrete Imagery, Reader Engagement
- Độ dài: 1200-1800 từ

### Bước 6: Kiểm Tra Chất Lượng (QA)
- Chấm điểm 120 điểm (Voice DNA 30 + Anti-AI 20 + Content 50 + Poetic 20)
- PASS ≥ 95 điểm → Bước 7
- REVISE 80-94 → Quay lại Bước 5 (tối đa 3 lần)
- FAIL < 80 → Quay lại Bước 1/2

### Bước 7: Hoàn Thiện (Polish & Format)
- Kiểm tra format, xuống dòng, in đậm
- Ghi log sản xuất
- → **BÀI VIẾT HOÀN CHỈNH, SẴN SÀNG ĐĂNG**

---

## Cách Yêu Cầu Viết Bài

Khi chat với AI, anh/chị chỉ cần cung cấp:

1. **Chủ đề:** Ví dụ "Mất ngủ ở người trung niên"
2. **Đối tượng:** Ví dụ "Chị em phụ nữ 35-55 tuổi"
3. **Nỗi đau chính:** Ví dụ "Uống thuốc tây mãi không khỏi, sợ phụ thuộc"
4. **Tư liệu gốc (nếu có):** File ghi âm, ghi chú bệnh nhân...

AI sẽ tự động chạy pipeline 7 bước và tạo ra bài viết chuẩn.

---

## Files Quan Trọng

| File | Vị trí | Chức năng |
|------|--------|-----------|
| Voice DNA | `02-content-factory/personas/duc-nguyen-duong/voice-dna.yaml` | Giọng văn thương hiệu |
| Content Pillars | `02-content-factory/personas/duc-nguyen-duong/content-pillars.yaml` | 5 trụ cột nội dung |
| Pipeline | `02-content-factory/engine/pipeline.md` | Chi tiết 7 bước |
| Workflow | `02-content-factory/workflows/content-post.md` | Quy trình đầy đủ nhất |
| Hook Samples | `02-content-factory/samples/hook-samples.md` | Mẫu câu hook |
