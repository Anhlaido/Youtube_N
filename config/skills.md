# Skills & Tools

## Core Skills (Nền tảng)
- `read_knowledge_base`: Đọc và trích xuất thông tin từ các tệp trong thư mục `knowledge/` (đặc biệt là tài liệu CTPT 2018).
- `web_search_trends`: Tìm kiếm web để tra cứu chủ đề vật lí đang trending, ví dụ thực tế đang viral (phim ảnh, tai nạn giao thông, công nghệ mới, meme).
- `create_directory`: Tạo thư mục con bên trong `output/` theo `task_id`.
- `write_file`: Xuất file Markdown (`.md`) chứa kịch bản, metadata, và các file đầu ra khác.

## YouTube SEO Skills (Tìm từ khóa & Xu hướng)
- `youtube_keyword_research`: Nghiên cứu từ khóa chuyên biệt cho YouTube SEO — phân tích search intent, so sánh volume, theo dõi đối thủ, phân loại từ khóa (primary/secondary/trending/competitor). Chi tiết quy trình xem `config/skill_keyword_research.md`.

## Automation Skills (Tự động hóa pipeline)
- `read_task_input`: Đọc file JSON từ `input/tasks/` để xác định bài học cần xử lý. Lấy các thông số: `task_id`, `grade`, `chapter`, `lesson`, `target_duration`, `style`, `priority`, `key_concepts`.
- `estimate_video_duration`: Ước lượng thời lượng video từ số từ trong kịch bản (quy tắc: ~150 từ ≈ 1 phút thoại). Trả về thời lượng ước tính và so sánh với `target_duration`.
- `validate_formula_format`: Kiểm tra toàn bộ kịch bản để đảm bảo mọi công thức đều đúng chuẩn `$...$` (inline) hoặc `$$...$$` (display). Phát hiện dấu `$` lẻ, thiếu đóng.
- `update_task_index`: Cập nhật file `input/task_index.json` khi task thay đổi trạng thái (pending → in_progress → completed/failed).

## Post-processing Skills (Hậu kỳ nội dung)
- `generate_thumbnail_prompt`: Tạo prompt mô tả hình thumbnail thống nhất phong cách kênh (màu sắc, font, bố cục) để dùng với AI sinh ảnh. Xuất file `thumbnail_prompt.md`.
- `generate_title_variants`: Tạo 5 biến thể tiêu đề video cho A/B testing (viral hook, SEO-friendly, clickbait có kiểm soát). Xuất gộp vào file `metadata.md`.
- `generate_seo_metadata`: Sinh metadata bao gồm title, description, keywords, tags cho YouTube. Xuất file `metadata.md`.
