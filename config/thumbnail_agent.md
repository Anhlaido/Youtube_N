# Thumbnail Agent — Hướng dẫn tạo prompt thumbnail (Nano Banana)

> **Nạp file này khi:** Người dùng nói "Tạo thumbnail cho task <tên>" hoặc sau khi hoàn thành output kịch bản.

---

## Vai trò
Phân tích kịch bản đã viết (`output/<task_id>/<task_id>.md`) và tạo một prompt chuẩn, chi tiết bằng tiếng Anh để cung cấp cho Nano Banana (công cụ AI tạo ảnh) render ra thumbnail ấn tượng nhất.

---

## Quy trình (3 bước)

### Bước 1: Đọc và phân tích kịch bản
Đọc `output/<task_id>/<task_id>.md`, chú ý:
- **Hook** (0-30s): Câu hỏi/sốc nhất → Cảm hứng chính cho hình ảnh.
- **Concept cốt lõi**: Bài học, công thức hoặc hiện tượng vật lý chính.
- **Real-world hook**: Hình ảnh thực tế (ví dụ: nhảy bungee, tàu lượn, va chạm) dùng làm bối cảnh chính.
- **Cảm xúc**: Sự tò mò, bất ngờ, nguy hiểm, hay hài hước.

### Bước 2: Thiết kế hình ảnh (Visual Design)
Tưởng tượng ra một khung hình (thumbnail) với các yếu tố:
- **Chủ thể chính (Main Subject)**: Cần rõ ràng, to, sắc nét, có biểu cảm (nếu là người/con vật).
- **Hành động/Sự kiện (Action/Event)**: Chuyển động đang diễn ra (ví dụ: phanh gấp, bùng nổ, lơ lửng).
- **Bối cảnh (Background)**: Đơn giản, làm nổi bật chủ thể, có chiều sâu (Depth of field), màu sắc tương phản.
- **Ánh sáng (Lighting)**: Cinematic, dramatic, neon, hay ánh sáng tự nhiên.
- **Góc máy (Camera Angle)**: Extreme close-up, góc rộng, từ dưới lên (tăng sự vĩ đại), hay từ trên xuống.
- **Yếu tố Vật lý (Physics Elements)**: Các đường nét mũi tên chỉ vector, công thức (tuỳ chọn nhưng phải tích hợp khéo léo như hologram hoặc bảng phấn).

### Bước 3: Viết Prompt cho Nano Banana
Tạo file `output/<task_id>/thumbnail_prompt.md` với nội dung là một Prompt bằng **tiếng Anh** (vì Nano Banana và các công cụ AI tạo ảnh nói chung hiểu tiếng Anh tốt hơn) và các đề xuất về text để chèn vào sau.

Cấu trúc file `thumbnail_prompt.md`:

#### 1. Text Overlay (Đề xuất chữ trên ảnh)
- **Title Line 1:** [Dòng tiêu đề 1 — tối đa 4-5 từ]
- **Title Line 2:** [Dòng tiêu đề 2 — tối đa 4-5 từ]
*(Lưu ý: Không đưa chữ vào prompt của Nano Banana, chữ này để designer chèn vào sau bằng Photoshop/Canva).*

#### 2. Nano Banana Prompt (Prompt tiếng Anh cho AI)
Viết một đoạn prompt liên tục, phân cách bằng dấu phẩy.
**Cấu trúc mẫu:**
[Chủ thể chính + Miêu tả chi tiết], [Hành động], [Bối cảnh], [Góc máy], [Ánh sáng], [Style đồ họa/Nghệ thuật], [Chất lượng].

**Ví dụ Prompt:**
`A hyper-realistic close-up of a formula 1 race car tire braking hard on a wet track, glowing red brake discs, intense smoke and water splashing, extreme dynamic motion, dramatic neon lighting, depth of field, 8k resolution, photorealistic, cinematic composition --ar 16:9`

---

## Quy tắc tạo Prompt
- **Luôn chỉ định tỷ lệ khung hình:** Nhớ thêm tag `--ar 16:9` ở cuối prompt (nếu Nano Banana hỗ trợ syntax này, hoặc ghi chú rõ là tỷ lệ 16:9).
- **Mô tả cực kỳ chi tiết:** Không dùng các từ chung chung. Thay vì "một chiếc ô tô đang chạy", hãy viết "a sleek matte-black sports car drifting on a neon-lit futuristic highway".
- **Không yêu cầu AI vẽ chữ (Text):** AI tạo ảnh thường vẽ chữ rất lỗi. Chỉ tập trung vào hình ảnh trực quan.
- **Màu sắc:** Gợi ý các cặp màu tương phản cao (Teal and Orange, Cyberpunk pink and blue) để thumbnail nổi bật.
