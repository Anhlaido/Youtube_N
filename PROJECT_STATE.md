# 🧠 PROJECT STATE — Physics YouTube Pipeline v3.2

> **Dành cho AI:** Đọc file này ĐẦU TIÊN khi bắt đầu cuộc trò chuyện mới. Chứa đủ context để làm việc mà không cần đọc lại các file config khác.
> **Cập nhật:** Sau mỗi thay đổi quan trọng (task hoàn thành, config thay đổi, quyết định mới).

---

## 1. Snapshot Hiện tại (cập nhật: 2026-05-05)

- **Version hệ thống:** v3.2
- **Task hoàn thành:** 2/7 (`mo_ta_chuyen_dong`, `chuyen_dong_bien_doi`)
- **Task tiếp theo đề xuất:** `dong_luc_hoc` hoặc `mo_dau`
- **File cốt lõi cần đọc khi viết kịch bản:** `config/agent_core.md` (đủ hết, KHÔNG cần đọc thêm `prompt.md` hay `memories.md` — đã deprecated)

---

## 2. Bản đồ Task VL10

| Task ID | Nội dung | Status | Score |
|---|---|---|---|
| `mo_dau` | Giới thiệu Vật lí | ⏳ pending | — |
| `mo_ta_chuyen_dong` | Mô tả chuyển động | ✅ completed | 95 |
| `chuyen_dong_bien_doi` | Chuyển động biến đổi đều (Gia tốc, đồ thị v-t) | ✅ completed | 96 |
| `dong_luc_hoc` | Động lực học (3 ĐL Newton + phân loại lực, 28-35 min) | ⏳ pending | — |
| `cong_nang_luong` | Công, năng lượng, công suất | ⏳ pending | — |
| `dong_luong` | Động lượng (bảo toàn, xung lực, va chạm) | ⏳ pending | — |
| `chuyen_dong_tron_bien_dang` | CĐ tròn + Biến dạng vật rắn (video cuối VL10) | ⏳ pending | — |

---

## 3. Quy tắc Vàng — Luôn nhớ

| Quy tắc | Chi tiết |
|---|---|
| **File kịch bản** | `output/<task_id>/<task_id>.md` (KHÔNG phải `script.md`) |
| **Context tối thiểu khi viết** | `agent_core.md` + task JSON + `formulas.md` + `misconceptions.md` + `vl10_curriculum.json` |
| **KHÔNG nạp** | `channel_roadmap.md`, `learning_agent.md`, `ocr_prompt.md`, `workflow.md` khi viết kịch bản |
| **Bước 2.5** | Luôn trình bày dàn ý 10-15 dòng TRƯỚC khi viết 4000 từ (trừ khi user nói "viết luôn") |
| **Learner** | KHÔNG sửa config — chỉ tạo Proposal tại `learning/proposals/` |
| **Format video** | 25-30 phút, 5-7 Segments, Ascending Value, 2-3 Open Loop, Re-hook mỗi 3-5 phút |
| **Log** | Sau mỗi task → ghi vào `logs/summary.md` |

---

## 4. Kiến trúc Nhanh

```
config/agent_core.md    ← File chủ — đọc trước mọi thứ
config/agent_test.md    ← Rubric chấm điểm (PASS ≥ 80%)
config/context_map.json ← Lazy loading map
knowledge/formulas.md   ← Công thức chuẩn (VL10 đầy đủ, VL11/12 chờ bổ sung)
knowledge/vl10_curriculum.json ← YCCĐ từng bài VL10
input/task_index.json   ← Registry 7 task
logs/summary.md         ← Lịch sử chạy pipeline
```

---

## 5. Lệnh hay dùng

| Người dùng nói | AI làm |
|---|---|
| "Chạy task `<tên>`" | Bước 0 phỏng vấn (hoặc bỏ qua nếu "tự làm") → pipeline 9 bước |
| "Viết luôn" | Bỏ qua Bước 0 và Bước 2.5, chạy thẳng |
| "Kiểm tra hệ thống" | Đọc file này + task_index.json |
| "Lên kế hoạch" | Đọc channel_roadmap.md + task_index.json |
| "Duyệt proposal" | Xem learning/proposals/ → apply vào config |
| "OCR sách" | Dùng ocr_prompt.md |

---

## 6. Bộ nhớ trò chuyện (Chat Memory)

> **Mục đích:** Ghi chú lại các quyết định, ngữ cảnh và lịch sử thảo luận từ các phiên làm việc (chat session) để AI mới đọc vào là hiểu ngay tiến trình hiện tại. Giúp giảm thiểu việc truyền lại context hoặc phải đọc lại các file log dài, tiết kiệm token tối đa.
> **Hướng dẫn (Dành cho AI):** Trước khi kết thúc phiên chat hoặc khi có quyết định mới, AI tự động tóm tắt lại các điểm chính vào mục này.

**Log Chat Gần Nhất (Cập nhật liên tục):**
- **Phiên làm việc [2026-05-05]:** 
  - **Thumbnail:** Chuyển đổi luồng sinh thumbnail. Bỏ file HTML/JSON, thay bằng tạo prompt chi tiết tiếng Anh cho AI Nano Banana (lưu vào `thumbnail_prompt.md`).
  - **Wiki:** Tạo `knowledge/wiki.md` lưu thông tin kênh YouTube "Vật lí vui" (đối tượng lớp 10-12, định hướng học vật lí vui vẻ, không áp lực).
  - **Memory:** Thêm module Chat Memory vào `PROJECT_STATE.md` để lưu context trò chuyện.
  - **Task `chuyen_dong_bien_doi`:** Hoàn thành xuất sắc với Score 96/100. Đã đóng gói đầy đủ `kịch bản`, `visual script`, `metadata`, và `thumbnail prompt`.
- **Next Action / Đang làm dở:** Bắt đầu task tiếp theo: `dong_luc_hoc` (hoặc `mo_dau`). Chờ chỉ thị từ user.
