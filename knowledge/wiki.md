# Wiki Dự án: Kênh YouTube "Vật lí vui"

## 1. Thông tin chung
- **Tên kênh YouTube:** Vật lí vui
- **Đối tượng khán giả:** Học sinh phổ thông từ lớp 10 đến lớp 12.
- **Mục tiêu cốt lõi:** Giúp học sinh hiểu sâu sắc, cặn kẽ bản chất vật lí và học tập một cách vui vẻ, thoải mái, hoàn toàn không bị áp lực.

## 2. Định hướng nội dung (Content Strategy)
- Kênh định hướng truyền đạt kiến thức bám sát chương trình Giáo dục Phổ thông 2018 (lớp 10, 11, 12).
- Mọi khái niệm đều phải gắn với ví dụ thực tế, thí nghiệm tưởng tượng (thought experiments), hoặc các hiện tượng gần gũi trong đời sống.
- **Ngôn ngữ truyền đạt:** Gần gũi, dí dỏm, sử dụng ngôn ngữ của Gen Z, không hàn lâm khô khan nhưng vẫn đảm bảo tính chính xác tuyệt đối về khoa học. Luôn gợi mở sự tò mò.

## 3. Cấu trúc Dự án & AI Pipeline
- **Hệ thống AI:** Tự động hóa quá trình sản xuất video (từ kịch bản, prompt ảnh thumbnail, đến kiểm định chất lượng) - Version 3.2.
- **Quy trình chuẩn:** Ingestion (Nạp dữ liệu) → Outline (Dàn ý) → Drafting (Viết nháp) → Testing (Agent Test chấm điểm) → Output (Đóng gói).
- **Lưu trữ trạng thái:** Mọi tiến độ dự án, task đang làm và lịch sử trò chuyện được lưu tập trung tại file `PROJECT_STATE.md`. AI bắt buộc đọc file này đầu tiên khi mở session mới.
- **Tài nguyên học thuật (Thư mục `knowledge/`):** 
  - `formulas.md`: Hệ thống công thức chuẩn.
  - `misconceptions.md`: Các lỗi sai/hiểu lầm phổ biến của học sinh.
  - `vl10_curriculum.json` / `vl11` / `vl12`: Chương trình Yêu cầu cần đạt chuẩn của Bộ GD.
