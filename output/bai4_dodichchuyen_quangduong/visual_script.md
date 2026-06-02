# Visual Script — Displacement and Distance Traveled (`bai4_dodichchuyen_quangduong`)

**Presenter:** Kênh Vật Lí và Cuộc sống
**Theme:** Cyberpunk Physics Laboratory (high-contrast neon green, cyan, and orange accents, floating LaTeX equations, and dynamic particle systems).

---

## [HOOK & SETUP] (0:00 - 1:30)

| Timestamp | Visual Description | On-Screen Text / Graphics | Sound FX / VFX |
|---|---|---|---|
| 0:00 - 0:15 | Presenter stands at a virtual coffee shop corner. Next to him, a floating smartphone screen displays a navigation map. A coffee shop icon is just across the street ($200\text{ m}$ away), but a winding route line stretches out to $1\text{ km}$. | "KHOẢNG CÁCH THẲNG: 200 m"<br>"QUÃNG ĐƯỜNG ĐI BỘ: 1 km" | Sound of street traffic, phone digital chimes. |
| 0:15 - 0:30 | The phone screen zooms out, and a bright red route line flashes rapidly, highlighting the winding roads. | "TẠI SAO LẠI KHÁC NHAU?" | Glitch transition sound, alert ring. |
| 0:30 - 1:30 | Presenter introduces the channel. A neon green (#00FF88) roadmap slides in showing 6 segments: <br> 1. Định vị vật trong không gian <br> 2. Mốc thời gian & Khoảng thời gian <br> 3. Vectơ Độ dịch chuyển <br> 4. Quãng đường vs Độ dịch chuyển <br> 5. Tổng hợp độ dịch chuyển <br> 6. Thực hành bản đồ dân dụng | **ROADMAP**<br>1. Định vị & Hệ tọa độ Oxy<br>2. Mốc & Khoảng thời gian<br>3. Vectơ Độ dịch chuyển<br>4. Quãng đường vs Độ dịch chuyển<br>5. Tổng hợp độ dịch chuyển<br>6. Thực hành bản đồ & Bài tập | Modern upbeat electronic track fades in. |

---

## [BODY] (1:30 - 28:00)

### Segment 1: Xác định vị trí và Hệ tọa độ (1:30 - 6:00)
* **VFX:** An animated Cartesian coordinate grid Oxy appears on screen. The scale is displayed as $1\text{ cm} \to 10\text{ m}$.
  - Point A at $(1, 2)$ pulses with neon green light and coordinates $A(10\text{ m}; 20\text{ m})$.
  - Point B at $(-1, 2)$ pulses with neon orange light and coordinates $B(-10\text{ m}; 20\text{ m})$.
* **Geographical Map overlay:**
  - A la compass overlay matches the Oxy grid.
  - Ox maps to East, Oy maps to North.
  - A dot represents a location A at $45^\circ$ East-North, with vector $OA = 2\text{ cm}$ indicating $20\text{ m}$ away under a $1:1000$ scale.
* **On-screen map activity:** A map of Vietnam pops up showing the location of Hanoi and Haiphong, with a straight line connecting them ($120\text{ km}$ East-East-North).

### Segment 2: Thời điểm và Khoảng thời gian (6:00 - 10:30)
* **VFX:** A timeline axis is drawn horizontally.
  - Mốc thời gian $t_0 = 8\text{ h}$ (vạch 0) and final time $t_n = 10\text{ h}$ (vạch 2) are marked.
  - The interval between them is highlighted in orange with the formula: $\Delta t = t_n - t_0 = 2\text{ h}$.
* **Car on Axis Simulation:**
  - Figure 4.3 from the textbook is simulated. A car rides along a straight coordinate line.
  - Gốc O is the starting position at $t_0 = 8\text{ h}$.
  - Every hour, the car advances $40\text{ km}$.
  - The coordinates update in real time: at $t = 11\text{ h}$, $\Delta t = 3\text{ h}$, the car reaches coordinate $x = 120\text{ km}$.

### Segment 3: Độ dịch chuyển là gì? (10:30 - 15:30)
* **VFX:** A car starting at intersection O. Four different direction arrows (North, South, East, West) grow from O.
* **Vector Definition:**
  - The vector symbol $\vec{d}$ is shown in neon green.
  - Three bullet points animate: Gốc (Start position), Hướng (Direction), Độ dài (Magnitude).
* **Grid Vector Representation:**
  - Figure 4.4 from the textbook. A red arrow representing vector $\vec{d}$ is drawn from O to B (North direction). Scale: $1\text{ cm} \to 50\text{ m}$. Length: $2\text{ cm} \to d = 100\text{ m}$.
  - Axis $Ox$ displacement: $d = x_2 - x_1$ formula with $x_1 = 20\text{ m}$ and $x_2 = 100\text{ m}$ yielding $d = 80\text{ m}$ is demonstrated step-by-step.

### Segment 4: Quãng đường vs Độ dịch chuyển — Debunk hiểu lầm (15:30 - 21:00)
* **VFX:** Figure 4.6 of the textbook.
  - Supermarket A and Post Office B. Three paths shown in different colors: Motorcycle (winding, $500\text{ m}$), Pedestrian (straight, $200\text{ m}$), Car (outer loop, $800\text{ m}$).
  - A straight red vector $\vec{d}$ is overlaid, identical for all three paths.
* **Friend A's Walking Simulation:**
  - Straight coordinate line showing Home ($0\text{ m}$), Gas Station ($+400\text{ m}$), Supermarket ($+800\text{ m}$), and School ($-1200\text{ m}$).
  - The dot representing Friend A walks: Home $\to$ Supermarket $\to$ Home $\to$ School.
  - Equations slide in: $s = 800 + 800 + 1200 = 2800\text{ m}$; $d = x_{\text{cuối}} - x_{\text{đầu}} = -1200\text{ m}$.
* **Infographic:** A comparison table comparing $s$ (scalar, always $\geq 0$) and $d$ (vector, can be positive/negative/0).

### Segment 5: Tổng hợp độ dịch chuyển (21:00 - 25:00)
* **VFX:** A cyclist goes from A to B (East, $4\text{ km}$), then rẽ trái to C (North, $4\text{ km}$).
  - A vector diagram is drawn forming a right-angled isosceles triangle ABC.
  - The hypotenuse AC glows.
  - Pythagore calculation formula pops up: $d = \sqrt{4^2 + 4^2} \approx 5.7\text{ km}$.
  - Comparison table slides in showing $s_1 = 8\text{ km}$ vs. $d_1 = 5.7\text{ km}$.

### Segment 6: Thực hành bản đồ và Bài tập thực tế (25:00 - 28:00)
* **Car Path Exercise:**
  - Coordinates show a car moving $6\text{ km}$ West (negative x), $4\text{ km}$ South (negative y), and $3\text{ km}$ East (positive x).
  - Final position plotted at $(-3, -4)$.
  - Vector $\vec{d}$ connects $(0,0)$ to $(-3, -4)$. Magnitude calculation: $d = \sqrt{(-3)^2 + (-4)^2} = 5\text{ km}$. Angle calculation: $\tan \alpha = 4/3 \to \alpha \approx 53^\circ$ (South of West).
* **Swimmer Crossing River Exercise:**
  - River simulation with blue water flowing South.
  - Swimmer starts at West bank, swims East across the $50\text{ m}$ wide river while being drifted $50\text{ m}$ South.
  - Resultant vector $\vec{d}$ magnitude: $d = \sqrt{50^2 + 50^2} \approx 70.7\text{ m}$ at a $45^\circ$ East-South angle.
* **Google Maps Activity:** A smartphone screen showing a real journey in Hanoi from Hoàn Kiếm to Ba Đình, indicating straight displacement vs. road distance.

---

## [RECAP & CTA] (28:00 - 29:30)

| Timestamp | Visual Description | On-Screen Text / Graphics | Sound FX / VFX |
|---|---|---|---|
| 28:00 - 28:50 | 4 neon summary cards slide onto the screen: <br> 1. Hệ toạ độ Oxy <br> 2. Thời điểm vs Khoảng thời gian <br> 3. Quãng đường (s) <br> 4. Độ dịch chuyển (d) | **TÓM TẮT BÀI HỌC**<br>1. Hệ toạ độ Oxy<br>2. Phân biệt Thời điểm & Khoảng thời gian<br>3. Quãng đường s (luôn dương)<br>4. Độ dịch chuyển d (vectơ điểm đầu - cuối) | Slow ambient synth pad. |
| 28:50 - 29:30 | Outro screen. A preview window of the next video "Tốc độ và Vận tốc" appears on the right. Subscribe button pulses in red. | **VẬT LÍ VÀ CUỘC SỐNG**<br>Bài tiếp theo: Tốc độ và Vận tốc | Channel theme outro music. |
