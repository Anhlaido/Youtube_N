# 📐 Công thức Vật lí chuẩn — Ground Truth v2.0

> File này là **nguồn sự thật duy nhất** cho mọi công thức trong kịch bản.
> Agent Creator PHẢI trích dẫn từ đây. Agent Tester PHẢI đối chiếu với đây.
> Cập nhật bởi: Kênh Vật Lí và Cuộc sống

---

## Lớp 10

### Động học

| Công thức | Ý nghĩa | Điều kiện áp dụng |
|---|---|---|
| $v = \frac{\Delta x}{\Delta t}$ | Vận tốc trung bình = độ dịch chuyển / thời gian | Chuyển động thẳng |
| $\bar{v} = \frac{s}{\Delta t}$ | Tốc độ trung bình = quãng đường / thời gian | Mọi chuyển động |
| $a = \frac{\Delta v}{\Delta t} = \frac{v - v_0}{t}$ | Gia tốc trung bình | Chuyển động thẳng biến đổi đều |
| $v = v_0 + at$ | Vận tốc tức thời theo thời gian | Chuyển động thẳng biến đổi đều |
| $x = x_0 + v_0 t + \frac{1}{2}at^2$ | Phương trình chuyển động | Chuyển động thẳng biến đổi đều |
| $v^2 - v_0^2 = 2a \Delta x$ | Liên hệ vận tốc và quãng đường | Chuyển động thẳng biến đổi đều |
| $\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$ | Công thức cộng vận tốc (tổng hợp vận tốc) | Hệ quy chiếu chuyển động |

### Rơi tự do (trường hợp riêng: $v_0 = 0$, $a = g$, hướng xuống)

| Công thức | Ý nghĩa | Điều kiện |
|---|---|---|
| $v = gt$ | Vận tốc khi rơi | Buả không vận tốc đầu |
| $h = \frac{1}{2}gt^2$ | Độ cao rơi sau thời gian $t$ | Buả không vận tốc đầu |
| $v^2 = 2gh$ | Vận tốc khi rơi được độ cao $h$ | Buả không vận tốc đầu |
| $g \approx 9{,}8 \approx 10 \text{ m/s}^2$ | Gia tốc rơi tự do | Gần mặt Trái Đất, bỏ qua lực cản không khí |

### Chuyển động tròn đều

| Công thức | Ý nghĩa | Điều kiện áp dụng |
|---|---|---|
| $1 \text{ rad} = \frac{180°}{\pi} \approx 57.3°$ | Định nghĩa Radian | — |
| $\omega = \frac{\Delta \varphi}{\Delta t} = \frac{2\pi}{T} = 2\pi f$ | Tốc độ góc | CĐ tròn đều |
| $v = \omega r$ | Liên hệ tốc độ dài và tốc độ góc | CĐ tròn đều |
| $a_{ht} = \frac{v^2}{r} = \omega^2 r$ | Gia tốc hướng tâm | CĐ tròn đều |
| $F_{ht} = m a_{ht} = \frac{mv^2}{r}$ | Lực hướng tâm (vai trò, không phải lực riêng) | CĐ tròn đều |

### Động lực học

| Công thức | Ý nghĩa | Điều kiện áp dụng |
|---|---|---|
| $\vec{F} = m\vec{a}$ | Định luật II Newton | Hệ quy chiếu quán tính |
| $F_{ms\ trượt} = \mu_t \cdot N$ | Lực ma sát trượt | Vật đang trượt trên bề mặt |
| $F_{ms\ nghỉ} \leq \mu_n \cdot N$ | Lực ma sát nghỉ (củc đại) | Vật đứng yên — $\mu_n > \mu_t$ |
| $P = mg$ | Trọng lực (gần mặt đất) | $g \approx 9{,}8 \approx 10 \text{ m/s}^2$ |
| $T = mg + ma$ | Lực căng dây (thang máy đi lên) | $a > 0$: nặng hơn; $a < 0$: nhẹ hơn |
| $M = F \cdot d$ | Moment lực | $d$ = cánh tay đòn (khoảng cách vuông góc từ giá lực đến trục quay) |
| $\sum M_{thuận} = \sum M_{nghịch}$ | Quy tắc đòn bẩy / cân bằng moment | Vật rắn cân bằng quay |
| $\sum \vec{F} = \vec{0}$ | Điều kiện cân bằng tịnh tiến | Vật rắn không chuyển động tịnh tiến |

### Biến dạng vật rắn

| Công thức | Ý nghĩa | Điều kiện áp dụng |
|---|---|---|
| $F = k \Delta l$ | Định luật Hooke | Trong giới hạn đàn hồi |
| $k$ | Độ cứng của lò xo (N/m) | Đặc trưng của lò xo |
| $\Delta l = l - l_0$ | Độ biến dạng | $l_0$: chiều dài tự nhiên |

### Công, Năng lượng, Công suất

| Công thức | Ý nghĩa | Điều kiện áp dụng |
|---|---|---|
| $A = Fs\cos\alpha$ | Công cơ học | Lực không đổi, $\alpha$ = góc giữa $\vec{F}$ và $\vec{s}$ |
| $P = \frac{A}{t} = Fv$ | Công suất | — |
| $W_đ = \frac{1}{2}mv^2$ | Động năng | — |
| $W_t = mgh$ | Thế năng trọng trường | Gần mặt đất, chọn mốc $h=0$ |
| $W_{đh} = \frac{1}{2}k(\Delta l)^2$ | Thế năng đàn hồi lò xo | Trong giới hạn đàn hồi |
| $W = W_đ + W_t = const$ | Bảo toàn cơ năng | Chỉ có lực thế tác dụng (không ma sát) |
| $H = \frac{A_{ich}}{A_{tp}} \times 100\%$ | Hiệu suất | $A_{ich}$: công có ích, $A_{tp}$: công toàn phần |

### Động lượng

| Công thức | Ý nghĩa | Điều kiện áp dụng |
|---|---|---|
| $\vec{p} = m\vec{v}$ | Động lượng (vector) | — |
| $\vec{J} = \vec{F} \Delta t = \Delta \vec{p}$ | Xung lượng = biến thiên động lượng | — |
| $\sum \vec{p}_{trước} = \sum \vec{p}_{sau}$ | Bảo toàn động lượng | Hệ kín (không có ngoại lực) |

---

## Lớp 11

*(Bổ sung khi tạo task VL11)*

---

## Lớp 12

*(Bổ sung khi tạo task VL12)*
