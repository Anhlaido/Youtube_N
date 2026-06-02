# Wiki Dự án: Kênh YouTube "Vật Lí và Cuộc sống"

## 1. Thông tin chung
- **Tên kênh YouTube:** Vật Lí và Cuộc sống
- **Đối tượng khán giả:** Học sinh phổ thông từ lớp 10 đến lớp 12.
- **Mục tiêu cốt lõi:** Giúp học sinh hiểu sâu sắc, cặn kẽ bản chất vật lí và học tập một cách vui vẻ, thoải mái, hoàn toàn không bị áp lực.
- **Xưng hô:** Xưng "mình", gọi khán giả "các bạn".

## 2. Định hướng nội dung (Content Strategy)
- Kênh định hướng truyền đạt kiến thức bám sát chương trình Giáo dục Phổ thông 2018 (lớp 10, 11, 12).
- Mọi khái niệm đều phải gắn với ví dụ thực tế, thí nghiệm tưởng tượng (thought experiments), hoặc các hiện tượng gần gũi trong đời sống.
- **Ngôn ngữ truyền đạt:** Gần gũi, dí dỏm, sử dụng ngôn ngữ của Gen Z, không hàn lâm khô khan nhưng vẫn đảm bảo tính chính xác tuyệt đối về khoa học. Luôn gợi mở sự tò mò.
- **Định dạng video chính:** Video dài 25-30 phút, 5-7 segment, cấu trúc Ascending Value.
- **Niche Identity:** "Cyberpunk Lab" — phong cách visual hiện đại, high-tech, neon accent (#00FF88).

## 3. Cấu trúc Dự án & AI Pipeline
- **Hệ thống AI:** Tự động hóa quá trình sản xuất video (từ kịch bản đến kiểm định chất lượng) - Version 3.5.
- **3 Agent chính:**
  - 🎬 **Creator** (`config/agent_core.md`): Viết kịch bản video.
  - 🔍 **Tester** (`config/agent_test.md`): Chấm điểm và kiểm tra chất lượng (≥ 80% để PASS).
  - 🧠 **Learner** (`config/learning_agent.md`): Phân tích và đề xuất cải tiến — KHÔNG ĐƯỢC sửa config trực tiếp, chỉ tạo Proposal.
- **Quy trình chuẩn:** Interview → Ingestion → Planning → Outline Review → Drafting (3-stage) → Testing → Output → Analytics → Learning.
- **Drafting Protocol:** Viết kịch bản theo 3 stage riêng biệt (mỗi stage ~1500 từ) để tránh token truncation — chi tiết tại `config/drafting_protocol.md`.
- **Lưu trữ trạng thái:** `PROJECT_STATE.md` là single source of truth. AI bắt buộc đọc file này đầu tiên khi mở session mới.

## 4. Tài nguyên Học thuật (Thư mục `knowledge/`)
- `formulas.md`: Hệ thống công thức chuẩn (VL10 complete: kinematics, dynamics, moment).
- `misconceptions.md`: 24 lỗi sai/hiểu lầm phổ biến của học sinh.
- `thuat_ngu.md`: Thuật ngữ chuẩn GDPT 2018 (VD: "Vật lí" với 'i' ngắn).
- `real_world_examples.md`: 50+ ví dụ thực tế Việt Nam (Grab, VinFast, cầu Long Biên...).
- `thi_nghiem.md`: Cơ sở dữ liệu thí nghiệm đơn giản (tại nhà/trường).
- `pop_culture_vn.md`: Tham chiếu văn hóa đại chúng phù hợp học sinh (phim, game, meme 2024-2026).
- `vl10/11/12_curriculum.json`: Yêu cầu cần đạt chuẩn của Bộ GD.
- `textbook/lop10/`: Sách giáo khoa OCR (9 bài, chương I-II hoàn thành, chương III-VI cần OCR thêm).

## 5. Quy tắc Grounding (Bắt buộc khi viết kịch bản)
- 🔒 **Lớp 1 — Kiến thức & Thuật ngữ:** Phải dùng đúng công thức từ `formulas.md`, đúng thuật ngữ từ `thuat_ngu.md`.
- 🔒 **Lớp 2 — Bối cảnh Việt Nam:** Phải dùng ví dụ từ `real_world_examples.md` và `pop_culture_vn.md`. Trừ 5 điểm nếu dùng ví dụ Tây hóa.
- 🔒 **Lớp 3 — Tránh sai lầm:** Phải kiểm tra `misconceptions.md` để không dạy sai.
- 🔓 **Sáng tạo:** Tự do sáng tạo Hook, Re-hook, CTA, và ví dụ thực tế bổ sung.

## 6. Cấu trúc Video
```
[HOOK] → [SETUP] → [BODY: 5-7 Segments + Re-hooks] → [RECAP] → [CTA] → [PRODUCTION NOTES]
```
- Hook: 0-30s, mở ≥ 2 curiosity loops.
- Re-hook: Mỗi 3-5 phút.
- Body: Ascending Value — phần hay nhất ở cuối, đóng curiosity loops.
- CTA: Link → Curiosity Gap → Promise.

## 7. Token Optimization
- `config/context_map.json`: Hệ thống lazy-loading — chỉ load file cần thiết cho từng loại tác vụ.
- `PROJECT_STATE.md` + `agent_core.md` đủ cho 95% công việc viết kịch bản.
- Curriculum: Chỉ load 1 file theo lớp (VL10/11/12), KHÔNG load cả 3.
