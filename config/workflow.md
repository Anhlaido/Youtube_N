# Execution Workflow

**Bước 0: Phỏng vấn Pre-production (Interview)**
- Hệ thống hỏi người dùng theo bộ câu hỏi trong `config/interview.md`.
- 3 câu bắt buộc: mục tiêu video, đối tượng, thời lượng.
- 6 câu tùy chọn: hook, trọng tâm, nội dung tránh, hình ảnh, liên kết, ghi chú.
- Tổng hợp câu trả lời → lưu `creative_brief.md` vào folder output của task.
- Nếu người dùng nói "tự làm" → bỏ qua, chạy từ Bước 1.

**Bước 1: Nạp Dữ liệu & Grounding (Ingestion)**
- Agent đọc task input (`read_task_input`) + `creative_brief.md` (nếu có).
- 🔒 **Grounding bắt buộc**: đọc `knowledge/formulas.md` và `knowledge/misconceptions.md`.
- 🔒 **Curriculum**: đọc đúng file theo `grade` của task:
  - Lớp 10 → `knowledge/vl10_curriculum.json`
  - Lớp 11 → `knowledge/vl11_curriculum.json`
  - Lớp 12 → `knowledge/vl12_curriculum.json`
  - Trích đúng mục khớp với `task_id` để lấy `yeu_cau_can_dat`.
- Xác định "Yêu cầu cần đạt" + công thức + hiểu lầm cần tránh.
- Cập nhật `task_index.json`: status → `in_progress`.

**Bước 2: Lên Kế hoạch & Nghiên cứu (Planning & Research)**
- Agent sử dụng `web_search_trends` tìm ví dụ thực tế, trend, meme liên quan.
- Agent lập dàn ý video theo cấu trúc: Hook (Open Loop) → Setup (road map) → Body (Ascending Value + Re-hooks) → Recap → CTA (Link-Curiosity-Promise).
- Đối chiếu `target_duration` và `style` từ task input.

**Bước 2.5: Duyệt dàn ý (Outline Review) ⭐ MỚI**
- Agent trình bày **dàn ý tóm tắt 10-15 dòng** trước khi viết chi tiết:
  - Hook: [Ý tưởng mở đầu]
  - Open Loop 1 & 2: [Câu hỏi sẽ đặt ra]
  - Segment 1-5: [Tên segment + ý chính 1 dòng]
  - Segment kết (Payoff): [Ý bất ngờ nhất / đóng Open Loop]
  - CTA: [Teaser video tiếp theo]
- **Chờ người dùng phản hồi:**
  - Nếu người dùng **đồng ý** → tiến hành Bước 3 (viết ~4000 từ)
  - Nếu người dùng **chỉnh sửa** → cập nhật dàn ý → xác nhận lại → Bước 3
  - Nếu người dùng nói **"tự làm"** hoặc **"viết luôn"** → bỏ qua Bước 2.5
- 💡 **Lợi ích:** Tiết kiệm ~60% token khi cần thay đổi hướng — tốt hơn nhiều so với sửa 4000 từ đã viết.

**Bước 3: Viết Nháp (Drafting)**
- Agent viết kịch bản chi tiết theo Output Format trong `agent_core.md` và lưu nháp.
- Tự kiểm tra bằng `estimate_video_duration` → đảm bảo khớp target.
- Tự kiểm tra bằng `validate_formula_format` → đảm bảo `$...$` / `$$...$$` đúng chuẩn.

**Bước 4: Kiểm định (Testing & Feedback)**
- Chuyển bản nháp cho Agent Test.
- Agent Test chấm theo Scoring Rubric (xem `agent_test.md`).
- Agent Test xuất Review Report theo format chuẩn.
- Nếu **FAIL** (< 80%):
  - Ghi log lỗi vào `logs/`.
  - Lưu bản fail (đặt tên `script_draft_v{n}.md`).
  - Trả lại Agent Creator kèm danh sách Issues → sửa lại.
  - Tối đa 3 iterations.
- Nếu **PASS** (≥ 80%): Chuyển Bước 5.

**Bước 5: Đóng gói & Post-processing (Output Generation)**
- Agent tạo folder `output/<task_id>/` (ví dụ: `output/dong_luc_hoc/`).
- Sinh và lưu các file (tất cả `.md`):
  - `<task_id>.md` — kịch bản hoàn chỉnh + Production Notes
  - `visual_script.md` — mô tả visual cho từng scene
  - `metadata.md` — tiêu đề + 5 title variants A/B + keywords + đối tượng
  - `thumbnail_prompt.md` — prompt mô tả thumbnail cho AI sinh ảnh
  - `review_report.md` — báo cáo kiểm định của Agent Test
  - `creative_brief.md` — brief từ phỏng vấn (nếu có)
- Cập nhật `task_index.json`: status → `completed`, ghi score.
- Ghi log kết quả vào `logs/`.

**Bước 6: Analytics Update (nếu có dữ liệu)**
- Nếu video đã đăng và có dữ liệu YouTube: cập nhật `analytics/video_metrics.json`.
- Learner đọc analytics để phân tích retention, CTR, watch time.

**Bước 7: Learning → Proposal (Đề xuất cải tiến)**
- Learning Agent đọc `review_report.md` + `analytics/` → rút bài học.
- So sánh script cuối cùng với `example_script.md` → phát hiện pattern mới.
- Tạo proposal tại `learning/proposals/` (KHÔNG sửa config trực tiếp).
- Người dùng duyệt proposal → hệ thống apply vào config.
- Mỗi 10 task: xuất báo cáo tổng hợp.
