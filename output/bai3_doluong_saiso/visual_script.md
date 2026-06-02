# Visual Script — Practical Measurement Error (`bai3_doluong_saiso`)

**Presenter:** Kênh Vật Lí và Cuộc sống
**Theme:** Cyberpunk Physics Laboratory (high-contrast neon green, cyan, and orange accents, floating math equations, and particle graphics).

---

## [HOOK & SETUP] (0:00 - 1:30)

| Timestamp | Visual Description | On-Screen Text / Graphics | Sound FX / VFX |
|---|---|---|---|
| 0:00 - 0:15 | Presenter stands in center. Background is dark. A giant 3D planet model of Earth appears next to him. A satellite (GPS) is shown orbiting. Zoom in on a wristwatch showing "07:00:00". | "GPS SATELLITE: ORBIT" | Soft electronic hum, digital glitch sound. |
| 0:15 - 0:30 | The satellite's clock ticks forward by exactly $+1.00$ s. On the Earth model below, the navigation map pinpoint flashes and teleports from Hanoi to Thanh Hoa (300 km away). | "ERROR: +1.00 s"<br>"SHIFT: 300 km" | Dramatic bass drop, siren ring, warning flash. |
| 0:30 - 1:30 | Presenter introduces the channel. Dark background with glowing orange roadmap steps sliding in: <br> 1. Direct vs Indirect <br> 2. Systematic vs Random <br> 3. Absolute & Relative <br> 4. Indirect Error Propagation <br> 5. Toy Car Experiment <br> 6. Summary | **ROADMAP**<br>1. Phép đo trực tiếp vs gián tiếp<br>2. Sai số hệ thống vs ngẫu nhiên<br>3. Tính sai số tuyệt đối & tỉ đối<br>4. Sai số phép đo gián tiếp<br>5. Thực hành xe đồ chơi<br>6. Tổng kết | Upbeat electronic music starts fading in. |

---

## [BODY] (1:30 - 27:00)

### Segment 1: Direct vs Indirect (1:30 - 5:30)
* **VFX:** Symmetrical tree diagram showing "MEASUREMENT METHODS" splitting into "Direct" (ruler, scale, thermometer) and "Indirect" (calculating density, speed, gravity).
* **Scene setup:** Toy car running on a table. Icons for a ruler ($s$) and a stopwatch ($t$) float above the car's path.
* **On-screen graphics:** Formulations showing $v = s/t$. When measuring with a scale, a big apple appears on a digital scale showing $150.0$ g with "DIRECT" highlighted in green.

### Segment 2: Systematic vs Random Error (5:30 - 10:30)
* **VFX:** Split screen comparison.
  - Left side (Systematic): A bullseye where all arrows cluster tightly together but far from the center (biased). Infographic of Hubble Space Telescope showing its primary mirror curvature error of $2\ \mu\text{m}$.
  - Right side (Random): A bullseye where arrows are scattered randomly around the center. Zoom in on a ruler scale where the edge of a book lies between $21.4$ cm and $21.5$ cm.
* **Camera action:** Close-up of the presenter holding a ruler and tilting his head to show "Parallax Error" (thị sai).

### Segment 3: Absolute & Relative Error (10:30 - 16:00)
* **On-screen tables:** The 5-run book measurement table appears in neon blue.
* **LaTeX animations:**
  - Formula $\bar{L} = 21.38$ cm slides in with summation animation.
  - Individual absolute errors $\Delta L_i$ appear step-by-step with absolute bars flashing.
  - Final addition: $\Delta L = \overline{\Delta L} + \Delta L_{\text{dc}} = 0.064 + 0.05 = 0.114 \to 0.1$ cm.
  - Boxed equation: $L = 21.4 \pm 0.1$ cm glowing in yellow.
* **Graphics:** An interactive slider bar showing the range $[21.3 \text{ cm} - 21.5 \text{ cm}]$ representing the interval of certainty.

### Segment 4: Indirect Error Propagation (16:00 - 22:00)
* **VFX:** Infographic highlighting:
  - Addition/Subtraction: "Cộng sai số TUYỆT ĐỐI" ($\Delta A = \Delta B + \Delta C$).
  - Multiplication/Division: "Cộng sai số TỈ ĐỐI" ($\delta A = \delta B + \delta C$).
* **Worked Example (Cylinder Density):**
  - A 3D metallic cylinder floats and rotates in space.
  - The measurements $m, d, h$ are highlighted on the cylinder model.
  - Equation $\rho = \frac{4m}{\pi d^2 h}$ glows.
  - Error calculation: $\delta \rho = \delta m + 2\delta d + \delta h$ shows the exponent $2$ multiplying the error of $d$, highlighting the risk of exponential propagation.

### Segment 5: Toy Car Experiment (22:00 - 27:00)
* **On-camera demo:** Presenter at a physics laboratory bench. Runs a red toy car between points A and B. He records the time using a hand-held stopwatch.
* **Infographic:** Animation of human nervous system transmission delay (eye $\to$ brain $\to$ hand) with a timer showing $0.20$ seconds delay.
* **VFX:** Contrast with a Photogate setup. A laser beam (neon green) gets cut by the car, showing the digital timer stopping instantaneously with $0.00$ s delay.

---

## [RECAP & CTA] (27:00 - 29:10)

| Timestamp | Visual Description | On-Screen Text / Graphics | Sound FX / VFX |
|---|---|---|---|
| 27:00 - 28:00 | Infographic summarizing 5 points with icons: <br> 1. Direct/Indirect <br> 2. Systematic/Random <br> 3. Absolute/Relative <br> 4. Propagation <br> 5. Result | **5 TAKEAWAYS**<br>1. Trực tiếp vs Gián tiếp<br>2. Hệ thống vs Ngẫu nhiên<br>3. Tuyệt đối & Tỉ đối<br>4. Cộng dồn sai số<br>5. Cách ghi kết quả | Uplifting synth pads. |
| 28:00 - 28:40 | Interactive 2D graph with "Error Boxes" (chữ nhật sai số) for data points. A line of best fit (red) cuts through all boxes. Host talks about Le Verrier and Neptune. | **DISCOVERY OF NEPTUNE (1846)**<br>"Sai số mở ra chân trời mới" | Orchestral string swell, starfield animation background. |
| 28:40 - 29:10 | Outro card with next video preview (Describing Motion). Subscribe button animates with a click. | **KÊNH VẬT LÍ VÀ CUỘC SỐNG**<br>Next video: Mô tả chuyển động | Channel theme outro music. |
