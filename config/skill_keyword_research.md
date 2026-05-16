# Skill: YouTube Keyword Research & Trend Analysis

## Mô tả
Kỹ năng chuyên biệt tìm kiếm và phân tích từ khóa trending trên YouTube, Google, TikTok trong lĩnh vực Vật lí THPT. Khác với `web_search_trends` (tìm ví dụ thực tế chung), skill này tập trung 100% vào **SEO và hành vi tìm kiếm của học sinh**.

---

## Khi nào sử dụng
- **Bước 2** (Planning & Research) — trước khi viết kịch bản
- **Bước 5** (Post-processing) — khi sinh `metadata.md`

---

## Quy trình thực hiện

### 1. Phân tích Search Intent (Ý định tìm kiếm)
Với mỗi bài học, xác định học sinh tìm kiếm theo dạng nào:
- **Informational**: "quán tính là gì", "định luật Newton giải thích"
- **Problem-solving**: "bài tập động học lớp 10", "cách giải bài toán F=ma"
- **Curiosity**: "tại sao ngã khi xe phanh", "vật lí trong Marvel"
- **Exam-prep**: "công thức vật lí 10 chương 1", "đề thi vật lí 10"

### 2. Nghiên cứu từ khóa
Tìm kiếm trên các nguồn:
- **YouTube Search Suggest**: gõ từ khóa chính → ghi lại gợi ý tự động
- **Google Trends**: so sánh volume các biến thể từ khóa
- **TikTok/Reels**: hashtag trending liên quan đến vật lí, học tập
- **Đối thủ**: xem video phổ biến nhất của các kênh vật lí Việt Nam (Vật Lý Phổ Thông, Thầy VL, ...)

### 3. Phân loại từ khóa

| Loại | Mô tả | Ví dụ |
|---|---|---|
| **Primary** | Từ khóa chính, volume cao | "quán tính là gì" |
| **Secondary** | Từ khóa bổ trợ, long-tail | "tại sao ngã khi xe phanh gấp vật lí" |
| **Trending** | Đang hot, thời vụ | "vật lí trong Oppenheimer" |
| **Competitor** | Từ khóa đối thủ đang rank | "vật lí 10 bài 5 dễ hiểu" |

### 4. Output Format

Kết quả nghiên cứu từ khóa được tích hợp vào file output `metadata.md`:

**Trong `metadata.md`:**
```
# Metadata — [Tên bài]

## Title Options
1. 🎯 **SEO-first**: [Tiêu đề chứa primary keyword ở đầu]
2. 🔥 **Viral hook**: [Tiêu đề dạng câu hỏi gây tò mò]
3. 😱 **Clickbait có kiểm soát**: [Tiêu đề gây sốc nhưng đúng sự thật]
4. 📚 **Exam-focused**: [Tiêu đề nhắm học sinh ôn thi]
5. 🎬 **Pop culture**: [Tiêu đề liên hệ phim/game/trend]

## SEO Keywords
- **Primary**: [từ khóa chính]
- **Secondary**: [3-5 từ khóa phụ]
- **Trending**: [Từ khóa hot]
- **Tags**: [10-15 tags cho YouTube]
- **Description keywords**: [từ khóa cần nhét vào description]
```

---

## Lưu ý quan trọng
- Ưu tiên từ khóa **tiếng Việt** (vì target audience là học sinh Việt)
- Từ khóa phải **tự nhiên**, không nhồi nhét
- Cập nhật trend theo mùa: đầu năm học (T9), trước thi (T4-5), hè (T6-7)
- Đối chiếu với `key_concepts` và `real_world_hooks` trong task input
