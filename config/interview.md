# 🎤 Pre-production Interview — Phỏng vấn trước khi tạo kịch bản

> Hệ thống sẽ hỏi người dùng các câu hỏi bên dưới **trước khi bắt đầu viết kịch bản**.
> Không bắt buộc trả lời tất cả — nhưng càng nhiều thông tin, kịch bản càng đúng ý.

---

## Câu hỏi bắt buộc (Phải trả lời)

### 1. 🎯 Mục tiêu video
> Sau khi xem xong, học sinh cần hiểu/làm được gì?

*(Ví dụ: "Hiểu được khái niệm vận tốc, phân biệt được vận tốc và tốc độ, vẽ được đồ thị x-t")*

### 2. 👤 Đối tượng cụ thể
> Video này nhắm vào ai chính xác?

- [ ] Học sinh lớp 10 mới vào (chưa biết gì)
- [ ] Học sinh ôn tập (đã học rồi, cần hệ thống lại)
- [ ] Học sinh chuẩn bị thi (cần trọng tâm, nhanh, gọn)
- [ ] Khác: ___

### 3. ⏱️ Thời lượng mong muốn
> Anh muốn video dài bao nhiêu phút?

*(Gợi ý: 25-30 phút — video dài, chuyên sâu, YouTube ưu tiên đề xuất)*

---

## Câu hỏi tùy chọn (Khuyến khích trả lời)

### 4. 💡 Ý tưởng Hook
> Anh đã có ý tưởng mở đầu chưa? Hoặc muốn bắt đầu bằng gì?

*(Ví dụ: "Mở bằng cảnh tai nạn giao thông", "Bắt đầu bằng câu hỏi về GPS", hoặc "Để AI tự chọn")*

### 5. 🔑 Khái niệm cần nhấn mạnh
> Trong bài này, khái niệm nào quan trọng nhất cần giải thích kỹ?

*(Ví dụ: "Tập trung vào phân biệt vận tốc vs tốc độ, nhiều học sinh nhầm chỗ này")*

### 6. 🚫 Nội dung cần tránh
> Có gì anh KHÔNG muốn xuất hiện trong video?

*(Ví dụ: "Không giải bài tập trong video này", "Không nhắc đến chuyển động tròn", "Tránh ví dụ bạo lực")*

### 7. 🎬 Ý tưởng hình ảnh
> Anh có hình dung về hình ảnh/animation nào cụ thể không?

*(Ví dụ: "Muốn có animation ô tô chạy trên đường", "Dùng clip thật quay xe chạy")*

### 8. 🔗 Liên kết video trước/sau
> Video này nối tiếp video nào? Và video sau sẽ là gì?

*(Giúp tạo cliffhanger/teaser phù hợp ở CTA)*

### 9. 📝 Ghi chú riêng
> Bất kỳ yêu cầu đặc biệt nào khác?

*(Ví dụ: "Nhắc đến đề thi năm ngoái có hỏi bài này", "Thêm phần so sánh với chương trình cũ")*

---

## Cách sử dụng

### Khi người dùng trả lời đầy đủ:
Hệ thống lưu câu trả lời vào **phần `notes` và `user_brief`** trong task JSON, rồi bắt đầu pipeline.

### Khi người dùng trả lời tối thiểu (chỉ 3 câu bắt buộc):
Hệ thống dùng thông tin có sẵn trong task JSON + knowledge để tự bổ sung phần còn lại.

### Khi người dùng nói "tự làm":
Bỏ qua phỏng vấn, chạy pipeline trực tiếp từ task JSON.

---

## Output sau phỏng vấn

Kết quả phỏng vấn được tổng hợp thành `creative_brief.md` trong folder task:

```
# Creative Brief — [Tên bài học]

## Mục tiêu
- [Từ câu 1]

## Đối tượng
- [Từ câu 2]

## Thời lượng
- [Từ câu 3]

## Ý tưởng Hook
- [Từ câu 4 hoặc "AI tự chọn"]

## Trọng tâm
- [Từ câu 5]

## Nội dung cần tránh
- [Từ câu 6]

## Ghi chú hình ảnh
- [Từ câu 7]

## Liên kết video
- Trước: [Từ câu 8]
- Sau: [Từ câu 8]

## Ghi chú đặc biệt
- [Từ câu 9]
```
