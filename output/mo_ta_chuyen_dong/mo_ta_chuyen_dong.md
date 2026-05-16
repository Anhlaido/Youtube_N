# Kịch bản: Mô tả chuyển động

## Task Info
- **Task ID:** mo_ta_chuyen_dong
- **Nội dung:** Mô tả chuyển động
- **Lớp:** 10 | **Chương:** Động học
- **Thời lượng mục tiêu:** 25-30 phút
- **Tổng số từ:** ~3800 từ (~25-26 phút)
- **Số segments:** 5

---

### [HOOK] (0-30s | ~80 từ)

> Tưởng tượng bạn vừa dốc hết sức chạy thục mạng một vòng quanh sân vận động 400 mét. Bạn quay lại đúng vạch xuất phát, thở hồng hộc, mồ hôi nhễ nhại. Bạn nghĩ mình vừa di chuyển một quãng đường rất dài. Nhưng nếu bạn hỏi một nhà vật lí học, họ sẽ nhìn bạn và nói: "Bạn chẳng di chuyển một chút nào cả!" 
> Tại sao một điều vô lý như vậy lại là nền tảng của toàn bộ chương Động học? 
> **🔓 Open Loop 1:** Không chỉ thế, đến cuối video, mình sẽ chứng minh cho bạn thấy chiếc đồng hồ đo tốc độ trên xe máy của bạn đang... nói dối. 
> **🔓 Open Loop 2:** Và nếu bạn từng bơi qua một con sông có dòng chảy xiết, bạn sẽ hiểu tại sao vật lí lại cứu mạng bạn.

---

### [SETUP] (30s-1:30 | ~140 từ)

> Chào các bạn, mình là Chu Minh. Rất nhiều học sinh lớp 10 khi bước vào chương trình Vật lí mới thường bị shock. Các bạn mang theo những công thức $v = \frac{S}{t}$ từ hồi cấp 2, áp dụng vào bài thi cấp 3 và... nhận điểm 0. Tại sao vậy? Bởi vì cấp 2 chúng ta học về "Tốc độ", còn cấp 3 chúng ta học về "Vận tốc". Hai từ này nghe có vẻ giống nhau, nhưng trong vật lí, nhầm lẫn chúng có thể dẫn đến những sai lầm chết người.
> 
> Hôm nay, chúng ta sẽ đập bỏ những hiểu lầm cũ và xây dựng lại từ đầu. Mình sẽ đi qua **5 phần**: 
> 1. Chuyển động và Hệ quy chiếu
> 2. Sự khác biệt giữa Độ dịch chuyển và Quãng đường
> 3. Tốc độ vs Vận tốc
> 4. Bí kíp đọc vị đồ thị độ dịch chuyển - thời gian (x-t)
> 5. Cách tính vận tốc tổng hợp khi đi ngược dòng.

---

### [BODY] — Ascending Value: cơ bản → nâng cao → bất ngờ nhất (~22-25 phút)

#### Segment 1: Chuyển động là gì? Hệ quy chiếu (3-5 phút | ~650 từ)

Bây giờ, bạn đang làm gì? Chắc hẳn bạn đang ngồi yên trên ghế để xem video này. Lưng tựa vào ghế, mắt nhìn màn hình. Mọi thứ xung quanh bạn đều bất động. 

Nhưng nếu mình nói rằng, ngay lúc này, bạn đang bay trong không gian với vận tốc kinh hoàng lên tới hơn 100.000 km/h thì sao? Nghe giống khoa học viễn tưởng đúng không? Nhưng đó là sự thật. Trái đất đang tự quay quanh trục của nó với vận tốc khoảng 1600 km/h ở xích đạo, và nó đang lao đi trên quỹ đạo quanh Mặt Trời với vận tốc 107.000 km/h. 

Vậy rốt cuộc bạn đang "đứng yên" hay đang "chuyển động với vận tốc 100.000 km/h"? Câu trả lời là: **Cả hai đều đúng.** Nó phụ thuộc hoàn toàn vào góc nhìn. Và trong vật lí, cái "góc nhìn" đó có một cái tên rất học thuật: **Hệ quy chiếu**.

Chuyển động có tính tương đối. Không có một vật nào tuyệt đối đứng yên trong vũ trụ này cả. Khi bạn nói một vật đang di chuyển, bạn PHẢI so sánh nó với một vật khác. Vật khác đó được gọi là **Vật mốc**. 

- Khi bạn ngồi trên ghế, bạn so sánh mình với cái bàn, với căn phòng. Căn phòng gắn chặt với mặt đất. Hệ quy chiếu của bạn là Trái Đất. Trong hệ quy chiếu này, bạn đứng yên. Vận tốc của bạn bằng 0.
- Nhưng nếu lấy Mặt Trời làm vật mốc, gắn một hệ trục tọa độ vào Mặt Trời, thì rõ ràng bạn và cả Trái Đất đang lao đi vun vút. 

Do đó, một Hệ quy chiếu hoàn chỉnh sẽ bao gồm 3 yếu tố:
1. **Một vật mốc** (đứng yên tương đối) và một **Hệ tọa độ** gắn với vật mốc đó để xác định vị trí. (Ví dụ hệ trục Oxy, hoặc trục Ox nếu chỉ chuyển động trên đường thẳng).
2. **Một mốc thời gian** (lúc bắt đầu tính giờ, thường gọi là $t=0$).
3. **Một cái đồng hồ** để đo thời gian trôi qua.

Từ nay về sau, khi làm bất kỳ bài toán vật lí nào, câu thần chú đầu tiên bạn phải ghi nhớ là: "Chọn hệ quy chiếu". Đừng bao giờ làm bài mà quên chọn hệ quy chiếu, chiều dương và mốc thời gian. Mọi sai lầm đều bắt nguồn từ đây.

- 🎬 **Visual**: Cảnh một người ngồi yên trên ghế (camera tĩnh). Đột ngột zoom out cực mạnh ra ngoài không gian, thấy Trái Đất quay và xoay quanh Mặt Trời, hiển thị con số 107,000 km/h chạy điên cuồng.
- ❓ **Engagement**: Theo các bạn, khi hai chiếc xe đua chạy song song nhau cùng vận tốc 300km/h, thì người lái xe này nhìn người lái xe kia thấy thế nào? Hãy comment xuống dưới nhé!
- 🔗 **Bridge**: Hệ quy chiếu giải thích cho việc bạn ở đâu. Nhưng khi bạn bắt đầu di chuyển, một vấn đề lớn xuất hiện. Cái mà bạn gọi là "khoảng cách" thực ra lại có hai bộ mặt.

---

#### 🔄 [RE-HOOK] (~phút 5)

> Quãng đường là mồ hôi công sức của bạn, nhưng độ dịch chuyển thì lạnh lùng hơn nhiều. Sự lạnh lùng này sẽ đánh gục 90% các bạn ở bài kiểm tra tiếp theo nếu không phân biệt được chúng!

---

#### Segment 2: Độ dịch chuyển vs Quãng đường — Sự thật lạnh lùng (4-5 phút | ~700 từ)

Hãy quay lại ví dụ ở đầu video. Bạn chạy thục mạng vòng quanh sân vận động 400m. Chạy hết một vòng, bạn thở dốc, tiêu hao calo, mồ hôi ướt áo. Khoảng cách 400m đó chính là **Quãng đường** (thường ký hiệu là $s$). Quãng đường là tổng chiều dài thực tế của quỹ đạo mà bạn đã vất vả vượt qua. Nó ghi nhận mọi nỗ lực của bạn. Đặc điểm của quãng đường là nó luôn luôn tăng lên theo thời gian khi bạn còn di chuyển, và nó không bao giờ có giá trị âm. Quãng đường là một đại lượng vô hướng (scalar) — nó chỉ có độ lớn.

Nhưng vật lí không quan tâm đến sự mệt mỏi của bạn. Vật lí quan tâm đến kết quả cuối cùng. 

Đại lượng thứ hai được gọi là **Độ dịch chuyển** (thường ký hiệu là $d$ hoặc $\Delta x$). Độ dịch chuyển không quan tâm bạn đã đi lòng vòng ra sao, lắt léo thế nào. Nó chỉ quan tâm đến hai thứ duy nhất: **Vị trí ban đầu** và **Vị trí lúc sau**. 

Độ dịch chuyển là một mũi tên (một vector) nối thẳng từ điểm xuất phát đến điểm kết thúc. Mũi tên này cho biết hai thông tin:
1. Bạn đã đi xa khỏi vị trí ban đầu bao nhiêu mét? (Độ lớn)
2. Bạn đã đi theo hướng nào? (Hướng)

Và đây là sự thật lạnh lùng: Khi bạn chạy hết một vòng 400m, điểm xuất phát và điểm kết thúc của bạn trùng nhau. Mũi tên nối từ điểm đầu đến điểm cuối là một mũi tên có chiều dài bằng 0. Vậy, độ dịch chuyển của bạn là $d = 0$. 

Tưởng tượng bạn có một trục tọa độ Ox.
- Bạn xuất phát ở $x_1 = 2$ m.
- Bạn đi đến $x_2 = 10$ m. 
Quãng đường bạn đi là $8$ m. Độ dịch chuyển là $\Delta x = x_2 - x_1 = 10 - 2 = 8$ m. Lúc này quãng đường và độ dịch chuyển bằng nhau.
- Nhưng, nếu từ $10$ m bạn quay đầu đi về vị trí $x_3 = 6$ m. 
Lúc này, tổng quãng đường bạn đi là: $s = (10 - 2) + (10 - 6) = 8 + 4 = 12$ m.
Tuy nhiên, độ dịch chuyển của bạn từ lúc đầu đến hiện tại chỉ là khoảng cách từ vị trí cuối trừ vị trí đầu: $\Delta x = x_3 - x_1 = 6 - 2 = 4$ m. 

Thấy sự khác biệt chưa? Quãng đường luôn cộng dồn và dương. Nhưng độ dịch chuyển thì khác. Nếu bạn xuất phát ở $x = 0$, đi lùi về phía âm của trục tọa độ đến $x = -5$ m. Độ dịch chuyển của bạn là $\Delta x = -5 - 0 = -5$ m. Độ dịch chuyển có thể âm! 

- 🎬 **Visual**: Split screen. Một bên hiện "Quãng đường": hình người chạy bộ, đường vẽ màu vàng uốn lượn liên tục cộng dồn con số. Bên kia hiện "Độ dịch chuyển": một mũi tên vector tĩnh lạnh lùng nối điểm A và điểm B, bỏ qua mọi nét vẽ ngoằn ngoèo.
- ❓ **Engagement**: Nếu bạn tung một quả bóng lên cao 5m rồi nó rơi trở lại tay bạn. Quãng đường là bao nhiêu? Và độ dịch chuyển là bao nhiêu?
- 🔗 **Bridge**: Việc phân biệt Quãng đường và Độ dịch chuyển không chỉ để giải bài tập cho vui. Nó chính là chìa khóa để giải quyết sự nhầm lẫn lớn nhất trong vật lí: Tốc độ và Vận tốc.

---

#### 🔄 [RE-HOOK] (~phút 10)

> Ở đầu video mình có nói đồng hồ công tơ mét trên xe máy của bạn đang nói dối. Thật ra không phải nó hỏng đâu, mà vì ngôn ngữ đời thường đã dùng sai thuật ngữ vật lí suốt hàng chục năm qua!

---

#### Segment 3: Tốc độ vs Vận tốc — Đóng Open Loop 1 (5-6 phút | ~750 từ)

Khi bạn đi trên cao tốc, biển báo ghi "Giới hạn tốc độ 120 km/h". Khi bạn xem một cuộc đua F1, bình luận viên hét lên: "Chiếc xe đang đạt vận tốc 320 km/h!". Trong đời sống, tốc độ và vận tốc được dùng thay thế cho nhau. Nhưng trong phòng thí nghiệm vật lí, dùng sai hai từ này là một tội ác.

Sự khác biệt cốt lõi đến từ chính quãng đường và độ dịch chuyển.

**Tốc độ (Speed)** là đại lượng đặc trưng cho việc bạn di chuyển nhanh hay chậm. Nó được tính bằng Quãng đường chia cho thời gian.
Công thức: $v_{speed} = \frac{s}{\Delta t}$
Vì quãng đường $s$ luôn dương, nên Tốc độ luôn luôn là một số dương (hoặc bằng 0). Tốc độ không hề mang thông tin về hướng. Khi bạn nhìn xuống mặt đồng hồ xe máy, cây kim chỉ con số 40 km/h. Con số đó không hề cho bạn biết bạn đang đi về phía Bắc, phía Nam hay đang chạy lòng vòng. Nó chỉ báo tốc độ tức thời. Vì vậy, chiếc đồng hồ đó phải được gọi chính xác là "Đồng hồ đo Tốc độ" (Speedometer), chứ không phải là đồng hồ đo vận tốc. Nó nói dối bạn về "hướng đi"!

**Vận tốc (Velocity)** thì phức tạp và đầy đủ thông tin hơn rất nhiều. Vận tốc cho biết bạn đi nhanh cỡ nào VÀ bạn đang đi về hướng nào. Vận tốc được tính bằng Độ dịch chuyển chia cho thời gian.
Công thức: $v = \frac{\Delta x}{\Delta t}$
Vì độ dịch chuyển $\Delta x$ là một vector (có thể âm, dương, bằng 0), nên Vận tốc cũng là một đại lượng vector. Trong chuyển động thẳng, dấu của vận tốc cực kỳ quan trọng:
- Nếu $v > 0$: Bạn đang chuyển động cùng chiều với chiều dương mà bạn đã chọn trên hệ trục.
- Nếu $v < 0$: Bạn đang chuyển động ngược chiều dương. 

Ví dụ số: Bạn chọn chiều dương từ nhà đến trường. Bạn đạp xe từ nhà đến trường cách 2km mất 0.1 giờ. 
$v = \frac{2}{0.1} = 20$ km/h. Vận tốc dương.
Sau đó bạn đi ngược từ trường về nhà. Lúc này độ dịch chuyển của bạn là $\Delta x = x_{nhà} - x_{trường} = 0 - 2 = -2$ km.
$v = \frac{-2}{0.1} = -20$ km/h. Vận tốc âm!
Lúc này, tốc độ của bạn vẫn là 20 km/h, nhưng vận tốc của bạn là -20 km/h.

Vận tốc âm không có nghĩa là bạn đang "đi chậm hơn cả đứng yên". Dấu trừ chỉ đơn thuần là một cái biển báo chỉ hướng: "Ê, thằng này đang đi lùi ngược chiều dương kìa!".

Và quay lại bài toán vòng sân 400m. Vì độ dịch chuyển của bạn bằng 0, nên vận tốc trung bình của bạn sau 1 vòng chạy cũng bằng 0, mặc dù tốc độ trung bình của bạn rất lớn!

- 🎬 **Visual**: Bảng điều khiển xe máy hiển thị "40 km/h" với text "Speedometer (Chỉ đo tốc độ)". Bên cạnh hiện một hệ thống GPS chỉ hướng với vector mũi tên $\vec{v} = 40 km/h$ hướng Đông, với text "Velocity (Đo cả tốc độ và hướng)".
- ❓ **Engagement**: Trong thể thao, khi nhắc đến thành tích chạy 100m của Usain Bolt, đó là tốc độ trung bình hay vận tốc trung bình?
- 🔗 **Bridge**: Những con số và dấu âm dương này đôi khi khó hình dung. Nhưng vật lí có một công cụ ma thuật giúp bạn nhìn thấy mọi thứ trong nháy mắt. Đó là đồ thị.

---

#### 🔄 [RE-HOOK] (~phút 15)

> Rất nhiều bạn học sinh cực kỳ sợ đồ thị. Nhưng tin mình đi, đồ thị x-t không phải là một mớ đường kẻ rối rắm. Nó là một bản đồ kể chuyện, và bạn sắp học cách đọc tiếng Anh của vật lí.

---

#### Segment 4: Đồ thị độ dịch chuyển - thời gian (x-t) (5-6 phút | ~800 từ)

Trong vật lí, chúng ta dùng đồ thị để "chụp hình" chuyển động theo thời gian. Đồ thị độ dịch chuyển - thời gian (đồ thị d-t hoặc x-t) có trục tung là vị trí/độ dịch chuyển ($x$) và trục hoành là thời gian ($t$).

Hãy tưởng tượng một đồ thị x-t có một đường xiên chéo đi lên. Nó kể câu chuyện gì?
- Tại $t=0$, $x = 0$.
- Tại $t=2$ giây, $x = 10$ m.
Đường xiên này có nghĩa là vị trí của vật thay đổi đều đặn theo thời gian. Cứ mỗi giây trôi qua, khoảng cách lại tăng lên. Vật đang chuyển động.

Bây giờ là bí mật lớn nhất của đồ thị x-t: **Độ dốc (Hệ số góc) của đồ thị chính là Vận tốc**.
Bạn hãy nhớ lại công thức toán học tính độ dốc của một đường thẳng đi qua 2 điểm: $m = \frac{y_2 - y_1}{x_2 - x_1}$.
Trong đồ thị x-t, trục y chính là $x$ (vị trí), trục x chính là $t$ (thời gian).
Nên độ dốc là $\frac{\Delta x}{\Delta t}$. Quen không? Đây chính xác là công thức tính vận tốc: $v = \frac{\Delta x}{\Delta t}$!

Hãy áp dụng nó để đọc vị mọi đường nét trên đồ thị:
1. **Đường thẳng xiên đi lên (Độ dốc dương)**: Vận tốc dương ($v > 0$). Vật đang chuyển động cùng chiều dương. Đường càng dốc, độ dốc càng lớn, vận tốc càng lớn → Vật đi càng nhanh.
2. **Đường nằm ngang (Độ dốc bằng 0)**: Giá trị $x$ không đổi theo thời gian. Nghĩa là thời gian trôi qua mà vật vẫn nằm im ở vị trí đó. Độ dốc = 0 $\rightarrow v = 0$. Vật đang đứng yên!
3. **Đường thẳng xiên đi xuống (Độ dốc âm)**: Giá trị $x$ giảm dần theo thời gian. Độ dốc âm $\rightarrow v < 0$. Vật đang chuyển động ngược chiều dương. 

Bài toán kinh điển: Đồ thị gồm 3 đoạn.
- Đoạn 1 từ $t=0$ đến $t=2s$: đường xiên lên từ $x=0$ đến $x=10$. Tính vận tốc: $v = \frac{10 - 0}{2 - 0} = 5$ m/s.
- Đoạn 2 từ $t=2s$ đến $t=4s$: đường nằm ngang ở $x=10$. Vận tốc: $v = 0$. Vật nghỉ ngơi.
- Đoạn 3 từ $t=4s$ đến $t=5s$: đường xiên chúi nhủi xuống từ $x=10$ về $x=0$. Tính vận tốc: $v = \frac{0 - 10}{5 - 4} = -10$ m/s. Vật đi ngược lại với vận tốc rất nhanh!

Nhìn vào đồ thị, bạn không chỉ thấy vật ở đâu, mà còn biết ngay nó đang tiến, đang lùi hay đang ngủ gật. 

- 🎬 **Visual**: Một chiếc ô tô chạy trên đường (ở dưới màn hình), đồng bộ với một điểm vẽ đồ thị x-t ở trên. Xe chạy tới → đồ thị xiên lên. Xe dừng đèn đỏ → đồ thị đi ngang. Xe chạy lùi → đồ thị xiên xuống. Phân tích độ dốc hiển thị bằng tam giác vuông $\Delta x$ và $\Delta t$.
- ❓ **Engagement**: Nếu đường đồ thị x-t là một đường cong parabol (cong vút lên) thì điều gì đang xảy ra với vận tốc của vật? Comment nếu bạn biết đáp án!
- 🔗 **Bridge**: Bạn đã nắm vững vận tốc. Nhưng vũ trụ này không đơn giản. Điều gì xảy ra khi bạn chuyển động trên một thứ... cũng đang chuyển động? Đến lúc giải đáp Open Loop số 2.

---

#### 🔄 [RE-HOOK] (~phút 20)

> Đây là phần lấy điểm 9, điểm 10 trong đề thi. Và cũng là lý do tại sao bơi ngược dòng sông mà không biết tính toán, bạn có thể không bao giờ tới đích.

---

#### Segment 5: Tổng hợp vận tốc — Đóng Open Loop 2 (4-5 phút | ~700 từ)

Trở lại với bài toán dòng sông chảy xiết. Bạn có một chiếc xuồng máy có khả năng chạy với vận tốc 20 km/h trên mặt nước yên lặng. Dòng sông đang chảy với vận tốc 10 km/h. Bạn muốn đi ngược dòng. Vận tốc thực sự của chiếc xuồng so với bờ sông là bao nhiêu?

Lúc này, chúng ta phải sử dụng đến nguyên lý **Tổng hợp vận tốc**. Vận tốc có tính tương đối và phụ thuộc vào hệ quy chiếu. 

Chúng ta có 3 đối tượng ở đây:
1. Chiếc xuồng (Vật chuyển động) - Ký hiệu là vật (1)
2. Dòng nước (Hệ quy chiếu chuyển động) - Ký hiệu là vật (2)
3. Bờ sông (Hệ quy chiếu đứng yên) - Ký hiệu là vật (3)

Công thức cộng vận tốc của Galileo:
$\vec{v}_{13} = \vec{v}_{12} + \vec{v}_{23}$

Nghĩa là: Vận tốc của xuồng so với bờ ($\vec{v}_{13}$) = Vận tốc của xuồng so với nước ($\vec{v}_{12}$) + Vận tốc của nước so với bờ ($\vec{v}_{23}$).

Vì vận tốc là các **vector**, nên việc cộng chúng không giống như cộng số thông thường. Bạn phải xét đến phương và chiều!
- **Trường hợp 1: Chạy xuôi dòng.**
Xuồng chạy cùng chiều với nước. Hai vector $\vec{v}_{12}$ và $\vec{v}_{23}$ cùng chiều.
Cộng vector biến thành cộng độ lớn: $v_{13} = 20 + 10 = 30$ km/h. Bạn bay như một vị thần trên mặt nước!
- **Trường hợp 2: Chạy ngược dòng.**
Bạn chĩa mũi xuồng ngược dòng nước. Vector vận tốc của bạn ngược chiều với vector vận tốc của nước.
Cộng vector lúc này biến thành phép trừ: $v_{13} = v_{xuồng} - v_{nước} = 20 - 10 = 10$ km/h. Bạn đang tiến lên, nhưng rất chậm chạp.
- **Và nếu thảm họa xảy ra:** Dòng nước chảy xiết với vận tốc 30 km/h. Bạn vẫn cố chấp chạy ngược dòng với vận tốc 20 km/h.
Kết quả? $v_{13} = 20 - 30 = -10$ km/h. Dấu trừ xuất hiện! Nghĩa là dù xuồng bạn đang rú ga hướng về phía trước, đối với người đứng trên bờ, chiếc xuồng đang bị đẩy giật lùi về phía sau với vận tốc 10 km/h. 

Đó chính là lý do vì sao bơi trên sông nguy hiểm. Nếu tốc độ bơi của bạn nhỏ hơn vận tốc dòng chảy, dù bạn có nỗ lực cào nước bao nhiêu, bạn vẫn đang lùi dần về phía nguy hiểm theo góc nhìn từ bờ! Nắm vững tổng hợp vận tốc giúp bạn hiểu sự liên kết tuyệt vời của các hệ quy chiếu.

- 🎬 **Visual**: Đồ họa nhìn từ trên xuống (top-down view) chiếc xuồng máy trên sông. Vẽ các vector vận tốc màu xanh lá (xuồng) và màu xanh dương (nước). Vector tổng màu đỏ. Thay đổi độ dài các vector để minh họa cảnh xuôi dòng, ngược dòng, và bị nước đẩy lùi.
- ❓ **Engagement**: Nếu bạn lái xuồng băng ngang qua con sông (vuông góc với dòng chảy), quỹ đạo thực sự của chiếc xuồng nhìn từ bờ sẽ trông như thế nào?

---

### [RECAP] (45s | ~120 từ)

> Quá nhiều kiến thức cho một bài học đúng không? Nhưng chúng ta đã bóc tách từng lớp một. Hãy nhớ kỹ 3 điều sau để không bao giờ mất điểm:
> 1. Chuyển động là tương đối, mọi thứ phụ thuộc vào **Hệ quy chiếu**. Đừng bao giờ quên chọn nó.
> 2. **Quãng đường** là tổng mồ hôi công sức (luôn dương). Còn **Độ dịch chuyển** là vector lạnh lùng nối điểm đầu và cuối (có thể âm, dương, bằng 0). Vận tốc được sinh ra từ Độ dịch chuyển, nên Vận tốc có dấu, còn Tốc độ thì không.
> 3. Trong đồ thị x-t, **độ dốc của đường thẳng chính là Vận tốc**. Đường đi lên là $v>0$, nằm ngang là $v=0$, xiên xuống là $v<0$.

---

### [CTA] (30s | ~80 từ)

> **Link**: Hôm nay chúng ta đã phân tích cực kỳ cặn kẽ thế nào là Vận tốc và sự thay đổi vị trí. 
> **Curiosity Gap**: Nhưng trong đồ thị x-t, mình có nhắc đến một đường parabol cong vút. Khi vận tốc không còn là một con số cố định mà nó thay đổi điên cuồng theo từng giây, vật lí gọi nó là gì?
> **Promise**: Đó chính là "Gia tốc" — khái niệm sẽ làm nổ tung bộ não của bạn trong video tiếp theo: Chuyển động biến đổi đều. Nhớ subscribe và nhấn chuông để không bỏ lỡ nhé! Mình là Chu Minh, hẹn gặp lại!

---

### [PRODUCTION NOTES]

| Timestamp | Visual | Audio | VFX |
|---|---|---|---|
| 0:00-0:30 | Cảnh VĐV mồ hôi nhễ nhại chạy vòng 400m + Biển báo GPS/Đồng hồ xe máy | Nhạc kịch tính, dồn dập | SFX nhịp tim, highlight vector $\Delta x=0$ |
| 0:30-1:30 | Chu Minh nói trước camera, chèn text roadmap | Nhạc nhẹ nhàng | Text pop-up 5 ý chính |
| 1:30-6:00 | Trái đất quay quanh MT + hai xe đua 300km/h | Nhạc sci-fi tò mò | Zoom out cực nhanh ra không gian vũ trụ |
| ~5:00 | Re-hook: Cận cảnh mặt Chu Minh | Giọng nói nhấn mạnh | Glitch effect nhẹ |
| 6:00-11:00 | So sánh người chạy bộ (quãng đường) vs Mũi tên vector (Độ dịch chuyển) | Nhạc tạo nhịp điệu | Split-screen, số đếm cộng dồn liên tục |
| ~10:00 | Re-hook: Bảng đồng hồ xe máy | Giọng thì thầm bí mật | Đèn đỏ nhấp nháy trên đồng hồ xe |
| 11:00-16:00 | Đồng hồ tốc độ (Speedometer) vs Màn hình định vị GPS (Velocity) | Nhạc upbeat | Highlight dấu (-) màu đỏ của vector |
| ~15:00 | Re-hook: Cầm tờ giấy thi có hình đồ thị | Tiếng lật giấy | Phóng to vào một góc đồ thị rối rắm |
| 16:00-21:00 | Animation ô tô chạy tương tác real-time với đồ thị vẽ ra phía trên | Tiếng bút vẽ trên giấy | Tam giác vuông $\Delta x, \Delta t$ chớp nháy |
| ~20:00 | Re-hook: Cảnh nước chảy xiết nguy hiểm | Tiếng nước chảy ầm ầm | Chữ "ĐỀ THI HAY HỎI" màu đỏ glow |
| 21:00-26:00 | Top-down view sông và xuồng. Cộng trừ vector bằng độ dài mũi tên | Nhạc logic/Toán học | Vector gộp lại sinh ra vector tổng màu đỏ |
| 26:00-26:45 | Text bullet points tổng hợp lại 3 ý chính | Nhạc piano êm dịu | Checklist tick mark (✅) xuất hiện |
| 26:45-27:15 | Chu Minh kết thúc + Đồ thị parabol xuất hiện | Nhạc outro sôi động | Subscribe button chớp nháy |
