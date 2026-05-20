# 📖 Hướng dẫn Sử dụng — Physics YouTube Content Factory v3.2

> Dành cho người dùng (Th.S Chu Minh)

---

## ✅ Trạng thái hệ thống hiện tại

| Thành phần | Status | Ghi chú |
|---|---|---|
| `knowledge/` | ✅ Sẵn sàng | formulas.md (VL10 đầy đủ), misconceptions (18 entries), vl10/11/12_curriculum.json |
| `config/` | ✅ v3.3 | agent_core.md (file chủ), context_map.json v3.3 (lazy loading), deprecated files → archive/ |
| `input/tasks/` | ✅ 7 task VL10 | 2 completed, 5 pending |
| `analytics/` | ⏳ Chờ dữ liệu | Sẽ kích hoạt sau video đầu tiên lên kênh |
| `learning/` | ✅ Đang hoạt động | 1 proposal approved, learner trigger đã cài |
| `output/` | ✅ 2 video | `mo_ta_chuyen_dong/` (95đ), `chuyen_dong_bien_doi/` (96đ) |
| `logs/` | ✅ Active | `summary.md` — 2 entries đầy đủ |
| `archive/deprecated/` | ✅ Dọn dẹp | agent_v1, prompt_v1, memories_v1 đã lưu trữ |

### 3 Agent trong hệ thống

| Agent | Vai trò | File | Quyền v3.2 |
|---|---|---|---|
| 🎬 Creator | Viết kịch bản | `config/agent_core.md` | Đọc config, xuất output |
| 🔍 Tester | Kiểm duyệt chất lượng | `config/agent_test.md` | Đọc config, chấm điểm |
| 🧠 Learner | Đề xuất cải tiến | `config/learning_agent.md` | ❌ KHÔNG sửa config, chỉ tạo proposal |

---

## 🚀 Cách tạo kịch bản

### Bước 1: Gửi lệnh

```
Chạy task chuyen_dong_bien_doi
```

### Bước 2: Trả lời phỏng vấn (Bước 0)

Hệ thống sẽ hỏi **3 câu bắt buộc**:
1. 🎯 Mục tiêu video
2. 👤 Đối tượng (mới học / ôn tập / chuẩn bị thi?)
3. ⏱️ Thời lượng (gợi ý: 25-30 phút)

> 💡 Nói **"tự làm"** để bỏ qua, chạy thẳng từ task JSON.

### Bước 3: Duyệt dàn ý ⭐ (Bước 2.5 — MỚI v3.2)

Trước khi viết ~4000 từ, AI sẽ trình bày **dàn ý 10-15 dòng** để anh duyệt. Tiết kiệm ~60% token khi cần chỉnh hướng.

> 💡 Nói **"viết luôn"** để bỏ qua bước duyệt dàn ý.

### Bước 4: Hệ thống tự động chạy 9 bước

| Bước | Tên | Mô tả |
|---|---|---|
| 0 | Interview | Phỏng vấn → `creative_brief.md` |
| 1 | Grounding | Đọc task + vl10_curriculum + formulas + misconceptions |
| 2 | Research | Tìm trend, keyword, ví dụ viral |
| 2.5 | Outline Review ⭐ | Duyệt dàn ý trước khi viết |
| 3 | Drafting | Viết kịch bản (25-30 min, 5-7 segments) |
| 4 | Testing | Chấm điểm (≥80% = PASS) |
| 5 | Output | Đóng gói 6 file .md |
| 6 | Analytics | Cập nhật metrics YouTube (nếu có) |
| 7 | Proposal | Learner đề xuất cải tiến (chờ duyệt) |

---

## 📂 Kết quả bạn sẽ nhận được

```
output/dong_luc_hoc/
├── dong_luc_hoc.md        ← Kịch bản 25-30 phút (tên = task_id)
├── visual_script.md       ← Mô tả visual chi tiết từng scene
├── metadata.md            ← Tiêu đề + 5 title variants A/B + keywords
├── thumbnail_prompt.md    ← Prompt AI sinh thumbnail
├── review_report.md       ← Báo cáo kiểm định chất lượng
└── creative_brief.md      ← Brief từ phỏng vấn (nếu có)
```

---

## 📋 7 Video VL10

| # | Task ID | Nội dung | Thời lượng | Status |
|---|---|---|---|---|
| 1 | `mo_dau` | Giới thiệu Vật lí | 25-30 min | ◻ chưa làm |
| 2 | `mo_ta_chuyen_dong` | Mô tả chuyển động | 25-30 min | ✅ (95đ) |
| 3 | `chuyen_dong_bien_doi` | Chuyển động biến đổi | 25-30 min | ✅ (96đ) |
| 4 | `dong_luc_hoc` | Động lực học | 28-35 min | ◻ chưa làm |
| 5 | `cong_nang_luong` | Công, năng lượng, công suất | 25-30 min | ◻ chưa làm |
| 6 | `dong_luong` | Động lượng | 25-30 min | ◻ chưa làm |
| 7 | `chuyen_dong_tron_bien_dang` | CĐ tròn + Biến dạng | 25-30 min | ◻ chưa làm |

---

## ⚙️ Tùy chỉnh nâng cao

| Muốn thay đổi | Sửa file |
|---|---|
| Giọng điệu, phong cách, cấu trúc kịch bản | `config/agent_core.md` → Voice & Personality / Output Format |
| Quy tắc kiểm duyệt | `config/agent_test.md` → Scoring Rubric |
| Câu hỏi phỏng vấn | `config/interview.md` |
| Lộ trình kênh | `config/channel_roadmap.md` |
| Ví dụ mẫu voice/hook | `config/example_script.md` |
| Quy trình Learner/Proposal | `config/learning_agent.md` |
| Lazy loading context | `config/context_map.json` (v3.3) |
| Xem proposals | `learning/proposals/` |
| Bộ công thức | `knowledge/formulas.md` |
| Hiểu lầm cần tránh | `knowledge/misconceptions.md` (18 entries) |
| Khung chương trình | `knowledge/vl10_curriculum.json` |
| File đã lỗi thời | `archive/deprecated/` (agent_v1, prompt_v1, memories_v1) |

---

## 💡 Mẹo

- **Đọc nhanh trạng thái dự án:** `PROJECT_STATE.md` (file tóm tắt cập nhật nhất)
- **Xem trước kết quả mẫu:** đọc `config/example_script.md` (tham khảo Voice & Hook)
- **Nếu kịch bản bị FAIL:** hệ thống tự sửa tối đa 3 lần, bạn không cần làm gì
- **Learner tạo proposal:** kiểm tra `learning/proposals/` → duyệt hoặc từ chối
- **Muốn sửa kịch bản đã xuất:** mở `output/<task_id>/<task_id>.md` rồi yêu cầu sửa cụ thể
- **OCR sách giáo khoa:** dùng prompt trong `config/ocr_prompt.md`
