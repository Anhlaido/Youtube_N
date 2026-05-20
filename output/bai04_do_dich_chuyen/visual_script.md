# Visual Script — Bài 4: Độ Dịch Chuyển và Quãng Đường
**Mục đích:** Hướng dẫn editor cắt, ghép và tạo motion graphics từng scene

---

## HOOK (0:00 – 0:30)

**Scene 1A** | 0:00 – 0:08
- 📱 Màn hình điện thoại: app Grab đang chỉ đường, số "3,2 km" hiển thị to
- Camera slow-zoom vào con số
- Text pop-up: **"3,2 km?"**

**Scene 1B** | 0:08 – 0:18
- Cut sang: cửa nhà, người vừa bước xuống xe, đứng NGAY trước nhà
- Text overlay: **"...nhưng nhà mình ở ĐÂY?"**
- Dấu chấm hỏi lớn, nền tối

**Scene 1C** | 0:18 – 0:30
- Th.S Chu Minh on-camera: đặt câu hỏi Open Loop
- Lower third: "Open Loop 1: Sai lầm 90% học sinh | Open Loop 2: GPS vs Odometer"

---

## SETUP (0:30 – 1:30)

**Scene 2A** | 0:30 – 1:00
- Th.S Chu Minh giới thiệu, roadmap 5 chặng
- Infographic xuất hiện từng mục theo lời nói:
  1. Vật ở đâu?
  2. Quãng đường
  3. Độ dịch chuyển
  4. 5 tình huống kinh điển
  5. Tổng hợp

**Scene 2B** | 1:00 – 1:30
- Timelapse ngắn: học sinh đang học bài, có vẻ confused
- Text: **"Sau video này, bạn sẽ không nhầm nữa!"**

---

## SEGMENT 1: Hệ tọa độ & Vị trí (1:30 – 6:30)

**Scene 3A** | 1:30 – 2:30
- Animation: Google Maps khởi động, locate điểm xanh
- Zoom ra: điểm xanh = người dùng, xung quanh là đường phố
- Text: **"Maps xác định TỌAI ĐỘ của bạn"**

**Scene 3B** | 2:30 – 4:00
- Animation hệ tọa độ Oxy:
  - Điểm O xuất hiện (gốc tọa độ)
  - Trục Ox nằm ngang (nhãn: Đông ←→ Tây)
  - Trục Oy thẳng đứng (nhãn: Bắc ↑↓ Nam)
  - Điểm A xuất hiện tại x=+200m, chú thích màu xanh
  - Điểm B xuất hiện tại x=-300m, chú thích màu đỏ
- Voice: giải thích dấu + và −

**Scene 3C** | 4:00 – 6:00
- Infographic "Hệ quy chiếu = 3 thành phần":
  - Hộp 1: 📍 Hệ tọa độ
  - Hộp 2: ⏰ Mốc thời gian
  - Hộp 3: ⏱️ Đồng hồ
  - Mũi tên nối 3 hộp → nhãn: **HỆ QUY CHIẾU**

**Scene 3D** | 6:00 – 6:30
- Engagement: text câu hỏi trên màn hình
- Hiệu ứng comment box xuất hiện

---

## SEGMENT 2: Quãng đường (6:30 – 9:30)

**Scene 4A** | 6:30 – 7:30
- Text definition: **"Quãng đường $s$ = độ dài quỹ đạo"**
- Animation: quỹ đạo cong màu đỏ vẽ dần dần trên màn hình
- Label $s$ với đơn vị "m"

**Scene 4B** | 7:30 – 8:30
- Infographic "3 tính chất của Quãng đường":
  - ✓ $s \geq 0$ (icon cộng)
  - ✓ Vô hướng (icon tròn = không có mũi tên)
  - ✓ Phụ thuộc đường đi (icon đường ngoằn ngoèo)

**Scene 4C** | 8:30 – 9:30
- Hình 4.6 SGK (mô phỏng): Siêu thị A → Bưu điện B
- 3 đường đi màu khác nhau: Đỏ (xe máy, dài), Xanh lá (người đi bộ), Vàng (ô tô)
- Đo độ dài từng đường, label rõ ràng
- Text kết luận: **"Cùng điểm đầu, cùng điểm cuối — $s$ khác nhau!"**

---

## SEGMENT 3: Độ dịch chuyển (9:30 – 15:30)

**Scene 5A** | 9:30 – 11:00
- Animation: Nhà → Trường (đi), Trường → Nhà (về)
- Odometer tăng: 0 → 3.2 km → 6.4 km
- Flash text: **"Vị trí cuối = nhà = điểm xuất phát"**
- Text lớn: **"Độ dịch chuyển = 0 km"**

**Scene 5B** | 11:00 – 12:30
- Definition box:
  > **Độ dịch chuyển $\vec{d}$**  
  > = Đại lượng cho biết **độ dài + hướng**  
  > của sự thay đổi vị trí từ điểm đầu → điểm cuối

- Animation mũi tên xanh từ A → B (to, rõ nét)
- Công thức: $\vec{d} = \overrightarrow{AB}$

**Scene 5C** | 12:30 – 14:00
- Bài tập bạn A đi học:
  - Trục số: N(0) — X(400m) — S(800m) — T(1200m)
  - Từng đoạn đi xuất hiện theo animation
  - Mũi tên đỏ cho quãng đường (toàn bộ đường đi)
  - Mũi tên xanh cho độ dịch chuyển (từ N thẳng đến T)

**Scene 5D** | 14:00 – 15:30
- Bảng so sánh animation:

| Chuyển động | $s$ | $d$ |
|---|---|---|
| X → S | 400 m | 400 m |
| Cả chuyến | 2.800 m | 1.200 m |

- Highlight dòng 2, text: **"$s \neq d$ khi đổi chiều!"**

---

## SEGMENT 4: 5 Tình huống (15:30 – 21:30)

Mỗi tình huống: 1 slide animation ~1 phút

**TH1** — Nền xanh nhạt, mũi tên thẳng A→B
**TH2** — Nền vàng, đường A→B→C với B ở giữa
**TH3** — Nền cam, vòng tròn sân vận động
**TH4** — Nền xanh dương, sông + tam giác Pythagore
**TH5** — Nền tím, đường L-shape + cạnh huyền

**Scene đặc biệt — Sai lầm 90%** | 20:00 – 21:30
- Màn hình đôi:
  - Trái: "❌ Bài làm sai: $d = 1 + 1 = 2$ km"
  - Phải: "✅ Bài làm đúng: $d = 0$ km"
- Animation: vòng tròn đỏ gạch bên trái, dấu tick xanh bên phải
- SFX: sound effect "buzzer" và "ding"

---

## SEGMENT 5: Tổng hợp (21:30 – 25:30)

**Scene 7A** | 21:30 – 22:30
- Grid game pixel: nhân vật di chuyển 4 ô phải, 3 ô lên
- Mũi tên đỏ theo quỹ đạo (4+3=7 ô)
- Mũi tên xanh từ đầu đến cuối (đường thẳng = 5 ô)
- Pythagore: $\sqrt{4^2 + 3^2} = 5$

**Scene 7B** | 22:30 – 24:00
- Bài tập A→B→C (tam giác vuông cân):
  - Vẽ tam giác dần dần
  - Ghi số liệu từng bước tính
  - Bảng so sánh hai người xuất hiện

**Scene 7C** | 24:00 – 25:30
- Màn hình đôi: Odometer vs GPS
- Trái: đồng hồ odometer trên xe, tăng số
- Phải: GPS hiển thị tọa độ, mũi tên thẳng
- Text: **"Odometer = $s$ | GPS → $\vec{d}$"**

---

## RECAP + CTA (25:30 – 26:20)

**Scene 8A** | 25:30 – 26:00
- 3 bullet points xuất hiện lần lượt (sau mỗi câu nói)
- Font to, màu nổi bật trên nền tối

**Scene 8B** | 26:00 – 26:20
- Th.S Chu Minh on-camera
- Subscribe button animation góc dưới phải
- Preview thumbnail Bài 5 ở góc trên phải
