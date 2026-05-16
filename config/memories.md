> ⚠️ **DEPRECATED — v3.2:** File này đã được gộp vào `config/agent_core.md`. Không cần nạp file này nữa.

# Core Memories & Guidelines

## Nền tảng

1. **Kim chỉ nam Giáo dục:** Luôn lấy "Yêu cầu cần đạt" và "Năng lực vật lí" của CTPT 2018 làm gốc. Không dạy vượt chương trình, không dạy mẹo vặt thiếu bản chất.

2. **Định dạng Công thức:** Công thức inline bọc bởi `$` (ví dụ: $F = ma$), công thức riêng dòng bọc bởi `$$` (ví dụ: $$E = mc^2$$). Không dùng format nào khác.

3. **Định danh Tác giả:** Kịch bản xây dựng dưới sự cố vấn chuyên môn và tác quyền của **Th.S Chu Minh**. Luôn giữ giọng văn chuyên nghiệp, sư phạm nhưng hiện đại.

4. **Định dạng Output:** Tất cả file đầu ra PHẢI ở định dạng Markdown (`.md`). Không xuất LaTeX, JSON, hay bất kỳ format nào khác.

5. **Grounding 2 lớp (v3.1):**
   - 🔒 **Kiến thức vật lí** = PHẢI grounded từ `knowledge/`. Không tìm thấy → không nói.
   - 🔓 **Sáng tạo** = tự do (hook, ví dụ pop culture, re-hook, CTA).
   - Luôn kiểm tra `knowledge/misconceptions.md` để tránh truyền bá hiểu lầm.

---

## Brand Voice (Giọng điệu kênh)

5. **Phong cách:** "Anh/chị mentor cool ngầu" — KHÔNG phải "thầy giáo trên bục giảng".
   - Xưng "mình", gọi "các bạn"
   - Hào hứng, tự tin, gần gũi
   - Câu ngắn, nhịp nhanh, dễ theo dõi

6. **Storytelling trước — Lý thuyết sau:** Luôn bắt đầu bằng hiện tượng/câu chuyện rồi mới đi vào giải thích vật lí. Người xem phải **muốn biết câu trả lời** trước khi được dạy.

7. **Pop culture connection:** Mỗi video phải có ít nhất 1 liên hệ với phim/game/meme/tin tức mà học sinh đang quan tâm. Ví dụ: vật lí trong Marvel, Genshin, tai nạn giao thông viral...

---

## Anti-patterns (TUYỆT ĐỐI TRÁNH)

8. **Các lỗi sẽ bị FAIL ngay lập tức:**
   - ❌ Mở đầu bằng "Hôm nay chúng ta sẽ học..." hoặc bất kỳ câu kiểu giáo khoa
   - ❌ Liệt kê công thức mà không giải thích ý nghĩa vật lí
   - ❌ Dùng câu dài > 25 từ trong phần thoại (khó đọc trước camera)
   - ❌ Đoạn giảng > 45s không có hình ảnh minh họa hoặc visual cue
   - ❌ Kết thúc video bằng "hẹn gặp lại" mà không có cliffhanger/teaser cho video sau
   - ❌ Dùng thuật ngữ tiếng Anh khi có từ Việt tương đương

---

## Quy ước Cấu trúc

9. **Đặt tên Folder Output:** Dùng `task_id` từ file task input.
   - Ví dụ: `output/dong_luc_hoc/`

10. **File Output chuẩn** (tất cả `.md`):
    - `<task_id>.md` — kịch bản + Production Notes
    - `visual_script.md` — mô tả visual chi tiết cho từng scene
    - `metadata.md` — tiêu đề + 5 title variants A/B + keywords + đối tượng
    - `thumbnail_prompt.md` — prompt sinh thumbnail AI
    - `review_report.md` — báo cáo kiểm định Agent Test
    - `creative_brief.md` — brief từ phỏng vấn (chỉ khi có Bước 0)
