## Bài 32. LỰC HƯỚNG TÂM VÀ GIA TỐC HƯỚNG TÂM

### I. MỤC TIÊU
*Hướng dẫn để HS:*
- Vận dụng được biểu thức gia tốc hướng tâm $a_{\mathrm{ht}} = \frac{v^2}{r} = \omega^2 r$.
- Vận dụng được biểu thức lực hướng tâm $F = m r \omega^2$, $F = \frac{m v^2}{r}$.
- Thảo luận và đề xuất giải pháp an toàn cho một số tình huống chuyển động tròn trong thực tế.

### II. CHUẨN BỊ
- Dụng cụ để chiếu các hình trong bài lên màn ảnh.
- Phiếu kiểm tra nhanh.

### III. THÔNG TIN BỔ SUNG
**Về chương trình:**
Chương trình Vật lí lớp 10 năm 2006, kiến thức về gia tốc hướng tâm được dạy cùng chuyển động tròn đều ở chương “Động học”, kiến thức về lực hướng tâm được dạy ở chương “Động lực học”. Chương trình Vật lí lớp 10 năm 2018, kiến thức về gia tốc hướng tâm và lực hướng tâm được phân phối để dạy cùng chuyển động tròn đều thành một chương độc lập “Chuyển động tròn”, sau khi đã học các kiến thức về động học, động lực học, công, công suất, động lượng. Như vậy, về logic thì việc phân bố này là phù hợp.

**Về kiến thức:**
- **Vectơ gia tốc hướng tâm:**
  Ta có: $\vec{v} = \vec{\omega} \wedge \vec{r} \quad (1)$, $\vec{r}$ là vectơ tia. Để đơn giản, chọn gốc toạ độ trùng với tâm đường tròn. Khi đó $\vec{r}$ là một vectơ bán kính.

  Lấy đạo hàm theo thời gian công thức (1):
  $$\vec{a} = \frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = \frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t} \wedge \vec{r} + \vec{\omega} \wedge \frac{\mathrm{d}\vec{r}}{\mathrm{d}t} \quad (2)$$

  Trong trường hợp chung, vectơ gia tốc có hai thành phần:
  $$\vec{a} = \vec{a}_{\mathrm{t}} + \vec{a}_{\mathrm{n}}$$
  trong đó: $\vec{a}_{\mathrm{t}} = \frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t} \wedge \vec{r} \quad (3)$
  và $\vec{a}_{\mathrm{n}} = \vec{\omega} \wedge \frac{\mathrm{d}\vec{r}}{\mathrm{d}t} = \vec{\omega} \wedge \vec{v} \quad (4)$

  Theo công thức (3) thì $\vec{a}_{\mathrm{t}}$ có phương trùng với tiếp tuyến, tức là trùng với phương của vận tốc $\vec{v}$, có chiều tuỳ theo dấu của giá trị của vectơ $\frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t}$. Thành phần này đặc trưng cho sự biến đổi độ lớn của vận tốc. Thực tế, $\frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t} \wedge \vec{r}$ là vectơ có phương vuông góc với $\vec{r}$ và độ lớn bằng $\beta \cdot r$, trong đó $\beta = \left| \frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t} \right|$ là gia tốc góc. Tích số $\beta \cdot r$ bằng độ biến thiên độ lớn vận tốc.

  Theo công thức (4) thì $\vec{a}_{\mathrm{n}} = \vec{\omega} \wedge \vec{v}$, hay: $\vec{a}_{\mathrm{n}} = \vec{\omega} \wedge (\vec{\omega} \wedge \vec{r}) = (\vec{r} \cdot \vec{\omega})\vec{\omega} - \omega^2\vec{r} = -\omega^2\vec{r}$, (vì $(\vec{r} \cdot \vec{\omega}) = 0$, $\vec{r} \perp \vec{\omega}$).

  Vì vậy, $\vec{a}_{\mathrm{n}}$ hướng theo $\vec{r}$ và ngược chiều với $\vec{r}$, có độ lớn $\left| \vec{a}_{\mathrm{n}} \right| = \omega^2 \cdot r$.

  Đây chính là thành phần hướng tâm của gia tốc $\vec{a}$ của chất điểm.


- **Công thức tính gia tốc hướng tâm:** $a_{\mathrm{ht}} = \frac{v^2}{r}$, với $r$ là bán kính đường tròn. Trong trường hợp chuyển động cong, gia tốc hướng tâm cũng có dạng như vậy.
- **Lực quán tính li tâm:**
  Khi xét các hiện tượng cơ học trong một hệ quy chiếu quay, ta coi rằng mỗi vật khối lượng $m$ đều chịu thêm tác dụng của lực quán tính li tâm $\vec{F}_{\mathrm{qt}} = -m\vec{a}_{\mathrm{ht}}$. Lực quán tính li tâm làm cho mỗi vật gắn với hệ có xu hướng văng ra xa tâm. Khi một vật đứng yên so với hệ quy chiếu quay thì tức là lực quán tính li tâm đã cân bằng với lực hướng tâm tác dụng vào vật. Trong một số sách người ta còn gọi khái niệm “lực li tâm” như là phản lực của lực hướng tâm.

### IV. GỢI Ý TỔ CHỨC CÁC HOẠT ĐỘNG DẠY, HỌC

#### Hoạt động 1. KHỞI ĐỘNG
* **[GV]** Đưa ra hình ảnh Trái Đất chuyển động quanh Mặt Trời và nêu câu hỏi để HS suy nghĩ vào vấn đề của bài học.

#### Hoạt động 2. HƯỚNG DẪN HS TÌM HIỂU KHÁI NIỆM LỰC HƯỚNG TÂM
* **[GV]** Bằng việc tìm hiểu lực tác dụng lên một vật chuyển động tròn qua ví dụ cụ thể để hình thành khái niệm lực hướng tâm.
* **[Trình chiếu]** GV tổ chức cho HS trả lời các câu hỏi 1, 2, 3 trong mục này và đi tới khái niệm lực hướng tâm.
  * **[CH]**
    1. Lực căng dây hướng vào tâm quỹ đạo chuyển động của cái tẩy.
    2. Cái tẩy văng ra theo phương tiếp tuyến với quỹ đạo theo hướng vận tốc tại điểm đó.

#### Hoạt động 3. HƯỚNG DẪN HS TÌM HIỂU GIA TỐC HƯỚNG TÂM
* **[GV]** Trên cơ sở khảo sát sự biến đổi vận tốc $\vec{v}$ của vật khi chuyển động trong thời gian rất ngắn $\Delta t$ trên cung tròn để thấy được khi đó vectơ $\vec{\Delta v} = \vec{v}_2 - \vec{v}_1$ nằm dọc theo bán kính và hướng vào tâm O của quỹ đạo, từ đó suy ra hướng của gia tốc hướng tâm.
  Xét độ dịch chuyển trên cung tròn trong thời gian $\Delta t$ rất nhỏ và sử dụng mối liên hệ $v = \omega \cdot r$, để suy ra công thức tính gia tốc hướng tâm.
* **[Trình chiếu]** Phương và chiều của vectơ gia tốc trong chuyển động tròn đều
  GV tổ chức để HS tìm hiểu mục “Em có biết” để HS xác định vectơ $\vec{\Delta v} = \vec{v}_2 - \vec{v}_1$ khi vật chuyển động trong thời gian rất ngắn $\Delta t$ từ A đến B trên cung tròn (Hình 32.2a SGK). Cho thấy vectơ $\vec{\Delta v}$ nằm dọc theo bán kính và hướng vào tâm O của quỹ đạo.


Từ đó chỉ ra vectơ gia tốc $\vec{a}$ cùng hướng với vectơ $\vec{\Delta v}$ nên nó cũng nằm dọc theo bán kính và hướng vào tâm (Hình 32.2b). Vì vậy, người ta gọi gia tốc trong chuyển động tròn đều là gia tốc hướng tâm, kí hiệu là $\vec{a}_{\mathrm{ht}}$.

**Độ lớn của gia tốc hướng tâm**
GV hướng dẫn để HS xác định độ dịch chuyển trong thời gian $\Delta t$ rất nhỏ là:
$$\overline{AB} = \Delta d = v \cdot \Delta t$$

Xét các tam giác đồng dạng có liên quan đến $\vec{\Delta v}$ và $v$ trong Hình 32.2 SGK để đưa ra biểu thức:
$$\frac{\Delta v}{v} = \frac{v \cdot \Delta t}{r}$$

Sử dụng kiến thức về gia tốc đã có khi học ở phần động học suy ra:
$$a_{\mathrm{ht}} = \frac{\Delta v}{\Delta t} = \frac{v^2}{r}$$

Kết hợp việc sử dụng mối liên hệ $v = \omega \cdot r$, đã học ở bài trước để suy ra công thức tính gia tốc hướng tâm:
$$a_{\mathrm{ht}} = \frac{v^2}{r} = \omega^2 r$$

Để củng cố kiến thức cho HS, GV giao nhiệm vụ cho HS giải ba bài tập trong phần câu hỏi trong SGK của mục này.

* **[CH]**
  1. $$a_{\mathrm{ht}} = \frac{v^2}{r} = \frac{7,57^2}{7000} \approx 0,0082 \text{ km/s}^2$$
  2. $$a_{\mathrm{ht}} = \left( \frac{2\pi}{T} \right)^2 \cdot r = \left( \frac{2\pi}{27,2 \cdot 86400} \right)^2 \cdot 3,84 \cdot 10^8 = 0,00274 \text{ m/s}^2$$
  3. $$a_{\mathrm{ht}} = \left( \frac{2\pi}{T} \right)^2 \cdot r = \left( \frac{2\pi}{3600} \right)^2 \cdot 0,08 \approx 0,0014 \text{ m/s}^2$$

#### Hoạt động 4. HƯỚNG DẪN HS TÌM HIỂU CÔNG THỨC ĐỘ LỚN LỰC HƯỚNG TÂM
* **[GV]** Trên cơ sở đã xây dựng được phương, chiều và công thức tính gia tốc hướng tâm kết hợp với định luật 2 Newton sẽ xác định được lực hướng tâm trong chuyển động tròn đều.
* **[Trình chiếu]** GV hướng dẫn HS vận dụng định luật 2 Newton để xác định lực hướng tâm và nêu một số ví dụ về lực hướng tâm như SGK đã trình bày.
  Để củng cố kiến thức cho HS, GV giao nhiệm vụ cho HS giải hai bài tập trong phần câu hỏi và một hoạt động trong SGK của mục này.


* **[CH]**
  1. 
     a) Từ Hình 32.4 SGK ta có:
     $$\tan\alpha = \frac{F_{\mathrm{ht}}}{P} = \frac{m r \omega^2}{m g} = \frac{\omega^2 l \sin\alpha}{g} \Rightarrow \frac{\sin\alpha}{\cos\alpha} = \frac{\omega^2 l \sin\alpha}{g} \Rightarrow \cos\alpha = \frac{g}{\omega^2 l}$$
     Vì từ $0$ đến $90^\circ$ hàm $\cos\alpha$ nghịch biến, do đó khi $\omega$ tăng thì $\cos\alpha$ giảm và do đó $\alpha$ tăng.

     b) Từ câu a ta có:
     $$\cos\alpha = \frac{g}{\omega^2 l} \Rightarrow \omega = \sqrt{\frac{g}{l \cos\alpha}} = \sqrt{\frac{9,8}{1 \cdot \cos 60^\circ}} = \sqrt{\frac{9,8}{0,75 \cdot \cos 60^\circ}} = 5,1 \text{ rad/s}$$
     *(Lưu ý: Đoạn biểu thức cuối cùng trong ảnh gốc thể hiện giá trị chiều dài dây treo $l = 0,75\text{ m}$)*

  2. 
     a) Lực hướng tâm là lực hấp dẫn giữa Trái Đất và vệ tinh.
     b) $a = \omega^2 (R + h) = \left( \frac{2\pi}{T} \right)^2 (R + h)$.

* **[HĐ]**
  a) Lực hướng tâm là hợp lực của phản lực của mặt đường lên xe và trọng lực.
  b, c) Khi xe ô tô, tàu hoả đi đến đoạn đường cong, phản lực của mặt đường không cân bằng với trọng lực nữa. Hợp lực của hai lực này nằm ngang hướng vào tâm của quỹ đạo, làm ô tô, tàu hoả chuyển động dễ dàng, tránh tai nạn khi bị trượt li tâm khi chuyển động với tốc độ lớn.

### V. GỢI Ý KIỂM TRA, ĐÁNH GIÁ
Có thể sử dụng ngay những câu hỏi và bài tập trong bài học để kiểm tra, đánh giá HS.