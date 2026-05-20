# 🚀 SESSION BOOT — Physics YouTube Pipeline v3.2
> **Dành cho AI:** Đọc file này ĐẦU TIÊN. Nó chứa ĐỦ context để trả lời 90% yêu cầu thông thường mà KHÔNG cần nạp thêm file nào.
> Chỉ nạp thêm file khi được chỉ dẫn rõ trong mục "Khi nào cần đọc thêm" bên dưới.
> **Cập nhật:** 2026-05-20 | v3.2

---

## ⚡ QUICK STATUS (Đọc trong 10 giây)

| Hạng mục | Trạng thái |
|---|---|
| **Task hoàn thành** | 2/7 VL10 (`mo_ta_chuyen_dong` ✅ 95đ, `chuyen_dong_bien_doi` ✅ 96đ) |
| **Task tiếp theo** | `dong_luc_hoc` hoặc `mo_dau` — chờ chỉ thị |
| **Proposals** | 1 đã approved (`proposal_2026_05_20_1`) — `learning/proposals/` trống, sẵn sàng nhận mới |
| **File cốt lõi** | `config/agent_core.md` (đọc khi viết kịch bản) |
| **Version** | v3.4 — stable |

---

## 🗺️ BẢN ĐỒ TASK VL10

| Task ID | Nội dung | Status | Score |
|---|---|---|---|
| `mo_dau` | Giới thiệu Vật lí | ⬜ chưa làm | — |
| `mo_ta_chuyen_dong` | Mô tả chuyển động | ✅ hoàn thành | 95 |
| `chuyen_dong_bien_doi` | Chuyển động biến đổi đều (Gia tốc, đồ thị v-t) | ✅ hoàn thành | 96 |
| `dong_luc_hoc` | Động lực học (3 ĐL Newton + phân loại lực, 28-35 min) | ⬜ chưa làm | — |
| `cong_nang_luong` | Công, năng lượng, công suất | ⬜ chưa làm | — |
| `dong_luong` | Động lượng (bảo toàn, xung lực, va chạm) | ⬜ chưa làm | — |
| `chuyen_dong_tron_bien_dang` | CĐ tròn + Biến dạng vật rắn | ⬜ chưa làm | — |

---

## 🤖 LỆnh → HÀNH ĐỘNG (Tra cứu nhanh)

| Người dùng nói | AI làm ngay | File cần nạp thêm |
|---|---|---|
| `"Chạy task <tên>"` | Hỏi 3 câu phỏng vấn (hoặc bỏ qua nếu "tự làm") → pipeline | `agent_core.md` + task JSON + `formulas.md` + `misconceptions.md` + curriculum |
| `"Viết luôn task <tên>"` | Bỏ qua phỏng vấn + dàn ý, viết thẳng | Như trên |
| `"Kiểm tra hệ thống"` | Báo cáo từ file này + task_index.json | `task_index.json` |
| `"Lên kế hoạch"` | Tư vấn từ roadmap | `channel_roadmap.md` + `task_index.json` |
| `"Duyệt proposal"` | Hiện danh sách proposal chờ duyệt | `learning/proposals/` |
| `"Kích hoạt Learner"` | Phân tích task vừa xong, tạo proposal | `learning_agent.md` + `review_report.md` |
| `"OCR sách"` | Chạy pipeline OCR | `ocr_prompt.md` |

---

## 🧠 QUY TẮC VÀNG (Luôn áp dụng, không cần đọc lại)

```
✅ File kịch bản:   output/<task_id>/<task_id>.md  (KHÔNG phải script.md)
✅ Bước 2.5:        LUÔN trình bày dàn ý 10-15 dòng TRƯỚC khi viết 4000 từ
                    (trừ khi user nói "viết luôn")
✅ Learner:         KHÔNG sửa config — chỉ tạo Proposal ở learning/proposals/
✅ Format video:    25-30 phút | 5-7 Segments | Ascending Value | Re-hook mỗi 3-5 phút
✅ Log:             Sau mỗi task → ghi vào logs/summary.md
✅ Deprecated:      agent.md, prompt.md, memories.md → đã archive, KHÔNG đọc
```

---

## 🏗️ KIẾN TRÚC FILE (Tham chiếu nhanh)

```
config/
  agent_core.md       ← Đọc khi viết kịch bản (Role, Pipeline, Format, Constraints)
  agent_test.md       ← Rubric chấm điểm (Tester đọc)
  context_map.json    ← Bản đồ lazy-loading — TỐI ƯU TOKEN
  learning_agent.md   ← Quy trình Learner (chỉ đọc khi cần)
  channel_roadmap.md  ← Chiến lược kênh (chỉ đọc khi lên kế hoạch)
  interview.md        ← Câu hỏi phỏng vấn (Bước 0)
  thumbnail_agent.md  ← Tạo prompt thumbnail
  example_script.md   ← Kịch bản mẫu tham khảo voice/hook

knowledge/
  formulas.md           ← Công thức chuẩn (VL10 đầy đủ: động học, rơi tự do, động lực học, moment) — BỮỘC đọc khi viết kịch bản
  misconceptions.md     ← Hiểu lầm cần tránh (24 entries: VL10 đầy đủ) — BỮỘC đọc khi viết kịch bản
  thuat_ngu.md          ← Thuật ngữ chuẩn CTPT 2018 + ký hiệu + cách viết — BỮỘC đọc khi viết kịch bản
  real_world_examples.md ← Ngân hàng ví dụ thực tế VN (phân loại theo task) — Đọc khi cần ví dụ
  thi_nghiem.md         ← Ngân hàng thí nghiệm đơn giản (nhà/trường) — Đọc khi cần thí nghiệm
  pop_culture_vn.md     ← Ngân hàng pop culture (phim/game/meme) phù hợp học sinh 2024-2026
  vl10_curriculum.json  ← YCCĐ VL10 — đọc khi task thuộc lớp 10
  vl11_curriculum.json  ← YCCĐ VL11 — đọc khi task thuộc lớp 11
  vl12_curriculum.json  ← YCCĐ VL12 — đọc khi task thuộc lớp 12
  wiki.md               ← Thông tin kênh "Vật lí vui" (đọc khi cần định hướng)
  chuyen_de_nang_cao.md ← Nội dung nâng cao (đọc khi task cần chiều sâu)
  nang_luc.json         ← 3 thành phần năng lực CTPT 2018 (xem context_map)
  textbook/lop10/       ← SGK KNTT Vật lí 10 (9 bài, đã OCR) — load theo task qua context_map.textbook_by_task
    bai01_lam_quen_vat_li.md          → task: mo_dau
    bai02_an_toan_phong_thi_nghiem.md → task: mo_dau
    ⚠️ bai03_sai_so_do_luong.md       → THIẾU — cần OCR bổ sung
    bai04_do_dich_chuyen_quang_duong.md → task: mo_ta_chuyen_dong
    bai05_toc_do_van_toc.md           → task: mo_ta_chuyen_dong
    bai06_thuc_hanh_do_toc_do.md      → task: mo_ta_chuyen_dong
    bai07_do_thi_do_dich_chuyen_thoi_gian.md → task: mo_ta_chuyen_dong
    bai08_chuyen_dong_bien_doi_gia_toc.md → task: chuyen_dong_bien_doi
    bai09_chuyen_dong_thang_bien_doi_deu.md → task: chuyen_dong_bien_doi
    bai10_roi_tu_do.md                → task: chuyen_dong_bien_doi
    ⚠️ Chương III-VI                  → THIẾU — cần OCR cho dong_luc_hoc, cong_nang_luong, dong_luong, CĐ tròn

input/
  task_index.json       ← Danh sách 7 task + status
  tasks/<task_id>.json  ← Chi tiết từng task

output/<task_id>/
  <task_id>.md, visual_script.md, metadata.md,
  thumbnail_prompt.md, review_report.md, [creative_brief.md]

learning/
  proposals/  ← Proposal chờ duyệt (Learner tạo, user duyệt)
  approved/   ← Đã duyệt + applied
  rejected/   ← Đã từ chối
  history/    ← Lưu trữ lâu dài

archive/deprecated/   ← agent_v1, prompt_v1, memories_v1 (ĐÃ LỖI THỜI)
logs/summary.md       ← Lịch sử chạy pipeline
```

---

## 💬 CHAT MEMORY — Log Phiên Làm Việc

> **Mục đích:** AI mới đọc phần này là nắm ngay context mà không cần hỏi lại.
> **Quy tắc:** Cập nhật cuối mỗi phiên làm việc TRƯỚC khi kết thúc session.

### [2026-05-20] — Bổ sung knowledge base (phiên này)
- **Việc đã làm:**
  - Phân tích gap: ngôn ngữ, kiến thức VL, dữ liệu còn thiếu
  - Tạo `knowledge/thuat_ngu.md` — thuật ngữ chuẩn CTPT 2018 (5 phần, ký hiệu, cách viết)
  - Tạo `knowledge/real_world_examples.md` — ngân hàng ví dụ VN (50+ ví dụ, phân loại theo task)
  - Tạo `knowledge/thi_nghiem.md` — ngân hàng thí nghiệm (nhà/trường, phân loại WOW factor)
  - Tạo `knowledge/pop_culture_vn.md` — ngân hàng pop culture học sinh 2024-2026
  - Bổ sung `formulas.md`: rơi tự do, ma sát nghỉ, lực căng dây, quy tắc moment đầy đủ
  - Bổ sung `misconceptions.md`: đồ thị v-t/x-t + moment lực (6 entries mới) → tổng 24 entries
  - Cập nhật `context_map.json`: `thuat_ngu.md` vào required, 3 file mới vào load_on_demand
- **Thay đổi quan trọng:** hệ thống có 3 loại ngân hàng mới (ví dụ thực tế / thí nghiệm / pop culture) — AI không cần tự nghĩ ví dụ nữa
- **Next action:** sẵn sàng chạy task `dong_luc_hoc` hoặc `mo_dau`

### [2026-05-05] — Task chuyen_dong_bien_doi
- Thumbnail: Bỏ HTML/JSON, chuyển sang prompt tiếng Anh cho AI Nano Banana
- Wiki: Tạo `knowledge/wiki.md` — thông tin kênh "Vật lí vui"
- Task `chuyen_dong_bien_doi`: PASS, Score 96/100

---

## 📌 KHI NÀO CẦN ĐỌC THÊM FILE?

| Tình huống | File cần nạp thêm | Không nạp |
|---|---|---|
| Viết kịch bản bất kỳ | `agent_core.md` + task JSON + `formulas.md` + `misconceptions.md` + curriculum lớp tương ứng | `channel_roadmap.md`, `learning_agent.md`, `ocr_prompt.md`, `workflow.md` |
| Cần tham khảo giọng văn/hook | `example_script.md` | — |
| Tạo thumbnail | `thumbnail_agent.md` + `output/<task_id>/<task_id>.md` | — |
| Lên kế hoạch kênh | `channel_roadmap.md` + `task_index.json` | `learning_agent.md` |
| Learner phân tích | `learning_agent.md` + `review_report.md` + kịch bản | `channel_roadmap.md` |
| Phỏng vấn trước khi viết | `interview.md` + task JSON | — |

> 💡 **Nguyên tắc tối ưu token:** Chỉ nạp file khi thực sự cần cho task hiện tại. File này + `agent_core.md` = đủ cho 95% công việc viết kịch bản.
