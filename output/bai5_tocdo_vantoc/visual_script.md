# Visual Script — Speed and Velocity (`bai5_tocdo_vantoc`)

**Presenter:** Kênh Vật Lí và Cuộc sống
**Theme:** Cyberpunk Physics Laboratory (high-contrast neon green, cyan, and orange accents, floating LaTeX equations, and dynamic particle systems).

---

## [HOOK & SETUP] (0:00 - 1:30)

| Timestamp | Visual Description | On-Screen Text / Graphics | Sound FX / VFX |
|---|---|---|---|
| 0:00 - 0:15 | Presenter stands at a virtual Hanoi street corner. Behind him, a motorbike speedometer moves from 0 to 40 km/h. On the right side, a commercial jet flies through clouds with a holographic compass overlay. | "VISION SPEEDOMETER: 40 km/h"<br>"JET VELOCITY: 200 m/s NORTH" | Sound of motorbike engine acceleration, jet engine whoosh. |
| 0:15 - 0:30 | The speedometer and plane animations freeze. Two big glowing question marks pulse in red. | **Open Loop 1:** Tốc độ vs Vận tốc?<br>**Open Loop 2:** Giá trị khác nhau? | Tension sound effect, alert digital ring. |
| 0:30 - 1:30 | Presenter introduces the channel. A neon green (#00FF88) roadmap slides in showing 6 segments: <br> 1. Tốc độ trung bình <br> 2. Tốc độ tức thời <br> 3. Vận tốc trung bình <br> 4. Vận tốc (tại mỗi thời điểm) <br> 5. Cộng vận tốc cùng phương <br> 6. Cộng vận tốc vuông góc | **ROADMAP**<br>1. Tốc độ trung bình<br>2. Tốc độ tức thời & Tốc kế<br>3. Vận tốc trung bình<br>4. Véctơ vận tốc<br>5. Tổng hợp cùng phương<br>6. Tổng hợp vuông góc | Upbeat synth ambient music track fades in. |

---

## [BODY] (1:30 - 28:00)

### Segment 1: Tốc độ trung bình (1:30 - 6:30)
* **VFX:** A virtual 3D athletic track appears with three lanes: 100m, 200m, 400m.
  - Runners represented by glowing dots race along the lanes.
  - Digital timers show: 9.98s (100m), 19.94s (200m), 43.45s (400m).
* **Mathematical Overlay:**
  - Formula pops up: $v = \frac{s}{t}$ or $v = \frac{\Delta s}{\Delta t}$ in neon green.
  - Calculations display step-by-step:
    - $v_{100} = \frac{100}{9{,}98} \approx 10{,}02\text{ m/s}$
    - $v_{200} = \frac{200}{19{,}94} \approx 10{,}03\text{ m/s}$ (highlighted in gold as the fastest)
    - $v_{400} = \frac{400}{43{,}45} \approx 9{,}21\text{ m/s}$
* **Vietnamese Athlete Table:** Table 5.2 slides in. Running time 11.54s for 100m.
  - $v = \frac{100}{11{,}54} \approx 8{,}67\text{ m/s} \approx 31{,}21\text{ km/h}$ conversion appears with a scale multiplier of $\times 3{,}6$.

### Segment 2: Tốc độ tức thời (6:30 - 11:30)
* **VFX:** Close-up of a motorbike dashboard. The speed indicator needle moves continuously.
  - A timeline of the ride pops up:
    - 7:00: Start ($v = 0$)
    - 7:05: $v_1 = 30\text{ km/h}$
    - 7:15: $v_2 = 45\text{ km/h}$
    - 7:30: School gate ($v_3 = 0$)
* **Math Solution overlay:**
  - $v_{\text{tb}} = \frac{15\text{ km}}{0{,}5\text{ h}} = 30\text{ km/h}$.
  - The instantaneous values at 7:15 ($45\text{ km/h}$) and 7:30 ($0\text{ km/h}$) are labeled in yellow text as "Tốc độ tức thời".

### Segment 3: Vận tốc trung bình (11:30 - 17:30)
* **VFX:** Sơ đồ ngã tư (Figure 5.1). A compass coordinates la bàn overlays Ox (East) and Oy (North).
  - Dot representing motorbike moving North at $30\text{ km/h}$ for 3 minutes ($0.05\text{ h}$).
  - Vector $\vec{d}$ forms along North axis, length $1.5\text{ km}$.
* **ABC Square Path Activity:**
  - Segment $AB = 400\text{ m}$ (East), segment $BC = 300\text{ m}$ (North) are drawn.
  - Red straight vector $\vec{AC}$ shows displacement $d = \sqrt{400^2 + 300^2} = 500\text{ m}$.
  - Speed vs Velocity equations pop up:
    - Tốc độ trung bình: $v_{\text{tb}} = \frac{700\text{ m}}{600\text{ s}} \approx 1{,}17\text{ m/s}$.
    - Vận tốc trung bình: $v = \frac{500\text{ m}}{600\text{ s}} \approx 0{,}83\text{ m/s}$, angle $\theta \approx 37^\circ$ North of East.

### Segment 4: Vận tốc (17:30 - 21:00)
* **VFX:** A curved track appears on the screen.
  - A particle representing a motorbike cruises along the curve.
  - A red vector arrow $\vec{v}_t$ emerges from the particle, pointing along the tangent line.
  - As the particle turns, the arrow rotates in real time to show the changing direction of the velocity vector.
  - The speed value "30 km/h" stays constant, but the vector arrow rotates to highlight that velocity is changing because direction is changing.

### Segment 5: Tổng hợp vận tốc cùng phương (21:00 - 24:30)
* **VFX:** Animation of a train moving along straight tracks ($v_{2,3} = 10\text{ m/s}$).
  - Inside the train, a passenger walks toward the front engine ($v_{1,2} = 1\text{ m/s}$).
  - Resultant vector $\vec{v}_{1,3} = \vec{v}_{1,2} + \vec{v}_{2,3}$ shows $10 + 1 = 11\text{ m/s}$ (glowing green).
  - Passenger turns and walks backward ($v_{1,2} = -1\text{ m/s}$).
  - Resultant vector $\vec{v}_{1,3}$ shows $|1 - 10| = 9\text{ m/s}$ (glowing orange).
* **Ca nô on river simulation:**
  - Water flowing right at $2{,}5\text{ km/h}$. Ca nô engine power speed $21{,}5\text{ km/h}$.
  - Xuôi dòng calculation: $21{,}5 + 2{,}5 = 24\text{ km/h}$.
  - Ngược dòng calculation: $21{,}5 - 2{,}5 = 19\text{ km/h}$.

### Segment 6: Tổng hợp vận tốc vuông góc (24:30 - 28:00)
* **VFX:** A virtual river flowing South at $v_{2,3} = 5\text{ m/s}$.
  - Ca nô aims East across the river at $v_{1,2} = 5\text{ m/s}$.
  - Vector addition triangle forms. The hypotenuse represents the resultant velocity $\vec{v}_{1,3}$.
  - Pythagoras math: $v_{1,3} = \sqrt{5^2 + 5^2} \approx 7{,}07\text{ m/s}$. The angle is labeled as $45^\circ$ East-South.
* **Airplane and Side Wind Simulation:**
  - Jet vector pointing North ($200\text{ m/s}$), wind vector pointing East ($20\text{ m/s}$).
  - Resultant velocity magnitude: $v_{1,3} = \sqrt{200^2 + 20^2} \approx 201\text{ m/s}$.
  - Angle of drift: $\tan \theta = 20/200 = 0.1 \to \theta \approx 5{,}7^\circ$ East of North.
* **Resolution of Hook loops:** The text explaining speedometer (scalar, no direction) vs plane cockpit navigation (vector, absolute direction) is highlighted on screen.

---

## [RECAP & CTA] (28:00 - 29:30)

| Timestamp | Visual Description | On-Screen Text / Graphics | Sound FX / VFX |
|---|---|---|---|
| 28:00 - 28:50 | 4 neon summary cards slide onto the screen: <br> 1. Tốc độ trung bình ($v = s/t$) <br> 2. Tốc độ tức thời (Tốc kế) <br> 3. Vận tốc trung bình ($\vec{v} = \vec{d}/t$) <br> 4. Cộng vận tốc ($\vec{v}_{1,3} = \vec{v}_{1,2} + \vec{v}_{2,3}$) | **TÓM TẮT BÀI HỌC**<br>1. Tốc độ trung bình: Quãng đường / Thời gian<br>2. Tốc độ tức thời: Trị số tốc kế<br>3. Vận tốc trung bình: Độ dịch chuyển / Thời gian<br>4. Công thức cộng vận tốc | Slow ambient synth pad. |
| 28:50 - 29:30 | Outro screen. A preview window of the next video "Đồ thị độ dịch chuyển - thời gian" appears on the right. Subscribe button pulses in red. | **VẬT LÍ VÀ CUỘC SỐNG**<br>Bài tiếp theo: Đồ thị độ dịch chuyển - thời gian | Channel theme outro music. |
