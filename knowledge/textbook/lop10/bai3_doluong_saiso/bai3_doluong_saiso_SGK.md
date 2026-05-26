# Bài 3: THỰC HÀNH TÍNH SAI SỐ TRONG PHÉP ĐO. GHI KẾT QUẢ ĐO

> **[CH]** Không một phép đo nào có thể cho ta giá trị đúng của đại lượng cần đo, mọi phép đo đều có sai số. Làm thế nào để xác định được các sai số này? Nguyên nhân gây ra các sai số là gì và cách khắc phục như thế nào?

---

## I. PHÉP ĐO TRỰC TIẾP VÀ PHÉP ĐO GIÁN TIẾP

- Đo trực tiếp một đại lượng bằng dụng cụ đo, kết quả được đọc trực tiếp trên dụng cụ đo được gọi là *phép đo trực tiếp*.
- Đo một đại lượng không trực tiếp mà thông qua công thức liên hệ với các đại lượng có thể đo trực tiếp gọi là *phép đo gián tiếp*.

---

### **[?]**
Em hãy lập phương án đo tốc độ chuyển động của chiếc xe ô tô đồ chơi chỉ dùng thước; đồng hồ bấm giây và trả lời các câu hỏi sau:
- a) Để đo tốc độ chuyển động của chiếc xe cần đo những đại lượng nào?
- b) Xác định tốc độ chuyển động của xe theo công thức nào?
- c) Phép đo nào là phép đo trực tiếp? Tại sao?
- d) Phép đo nào là phép đo gián tiếp? Tại sao?

---

## II. SAI SỐ PHÉP ĐO

### 1. Phân loại sai số
#### a) Sai số hệ thống
Khi sử dụng dụng cụ đo để đo các đại lượng vật lí luôn có sự sai lệch do đặc điểm và cấu tạo của dụng cụ gây ra.  
Sự sai lệch này gọi là sai số dụng cụ hoặc sai số hệ thống.  
Sai số hệ thống có nguyên nhân khách quan (do dụng cụ), nguyên nhân chủ quan do người đo (cần loại bỏ).

#### b) Sai số ngẫu nhiên
Khi lặp lại các phép đo, ta nhận được các giá trị khác nhau, sự sai lệch này không có nguyên nhân rõ ràng nên gọi là sai số ngẫu nhiên, có thể do thao tác đo không chuẩn, điều kiện làm thí nghiệm không ổn định hoặc hạn chế về giác quan,...  
Để khắc phục người ta thường tiến hành thí nghiệm nhiều lần và tính sai số.

---

> **[LƯU Ý]** (Bên phải)
> Sai số gây bởi dụng cụ sử dụng đo thường lấy bằng một nửa độ chia nhỏ nhất trên dụng cụ (ví dụ thước đo chiều dài có độ chia nhỏ nhất là $1 \text{ mm}$ thì sai số dụng cụ là $0,5 \text{ mm}$), hoặc được ghi trực tiếp trên dụng cụ do nhà sản xuất xác định.

<div style="text-align: right;">Trang 17</div>

---

### Trang 18

<div style="text-align: left;">CHƯƠNG I – MỞ ĐẦU</div>

### 2. Cách xác định sai số phép đo
- Sai số ngẫu nhiên tuyệt đối của từng lần đo là trị tuyệt đối của hiệu số giữa giá trị trung bình các lần đo và giá trị của mỗi lần đo của phép đo trực tiếp.
  $$\Delta A_1 = |\bar{A} - A_1|; \quad \Delta A_2 = |\bar{A} - A_2|; \quad \dots; \quad \Delta A_n = |\bar{A} - A_n| \quad (3.1)^{[1]}$$
  Trong đó:
  $$\bar{A} = \frac{A_1 + A_2 + \dots + A_n}{n}$$
- Sai số ngẫu nhiên tuyệt đối trung bình của $n$ lần đo được tính theo công thức:
  $$\overline{\Delta A} = \frac{\Delta A_1 + \Delta A_2 + \dots + \Delta A_n}{n} \quad (3.2)$$
- Sai số tuyệt đối của phép đo là tổng sai số ngẫu nhiên và sai số dụng cụ:
  $$\Delta A = \overline{\Delta A} + \Delta A_{\text{dc}}$$
- Sai số tỉ đối của phép đo là tỉ lệ phần trăm giữa sai số tuyệt đối và giá trị trung bình của đại lượng đo, cho biết mức độ chính xác của phép đo.
  $$\delta A^{[2]} = \frac{\Delta A}{\bar{A}} \cdot 100\% \quad (3.3)$$

### 3. Cách xác định sai số phép đo gián tiếp
Để xác định sai số của phép đo gián tiếp, vận dụng quy tắc sau:
- Sai số tuyệt đối của một tổng hay hiệu bằng tổng các sai số tuyệt đối của các số hằng.
  $$A = B + C$$
  $$\Delta A = \Delta B + \Delta C$$
- Sai số tỉ đối của một tích hay thương thì bằng tổng các sai số tỉ đối của các thừa số.
  $$A = B \cdot C$$
  $$\delta A = \delta B + \delta C$$
- Từ sai số tỉ đối, có thể sử dụng công thức (3.3) để tính được sai số tuyệt đối.

*Ví dụ 1:* Đo quãng đường $s$ từ A đến C bằng tổng quãng đường $s_1$ từ A đến B và $s_2$ từ B đến C.  
Sai số tuyệt đối: $\Delta s = \Delta s_1 + \Delta s_2$

*Ví dụ 2:* Đo tốc độ theo công thức $v = \frac{s}{t}$, sai số phép đo là:
$$\delta v = \frac{\Delta s}{\bar{s}} \cdot 100\% + \frac{\Delta t}{\bar{t}} \cdot 100\%$$
$$\Delta v = \delta v \cdot \bar{v}$$

### 4. Cách ghi kết quả đo
- Kết quả đo đại lượng A được ghi dưới dạng một khoảng giá trị:
  $$(\bar{A} - \Delta A) \le A \le (\bar{A} + \Delta A) \quad \text{hoặc} \quad A = \bar{A} \pm \Delta A$$
  Trong đó:
  - $\Delta A$ là sai số tuyệt đối thường viết đến số chữ số có nghĩa tới đơn vị của độ chia nhỏ nhất (ĐCNN) trên dụng cụ đo.
  - Giá trị trung bình $\bar{A}$ được viết đến bậc thập phân tương ứng với $\Delta A$.
- Quy tắc làm tròn số:
  - Nếu chữ số ở hàng bỏ đi nhỏ hơn $5$ thì chữ số bên trái vẫn giữ nguyên.
  - Nếu chữ số hàng bỏ đi lớn hơn hoặc bằng $5$ thì chữ số bên trái tăng thêm một đơn vị.

---

### **[EM CÓ BIẾT?]** (Bên phải)
Cách xác định sai số tỉ đối của một tích hay một thương khi các đại lượng có luỹ thừa:  
Ví dụ: Nếu $A = B \cdot \sqrt{C}$ thì $\delta A = \delta B + \frac{1}{2}\delta C$.

---

*Chú thích ở cuối trang:*  
$^{[1], [2]}$ Kí hiệu $\Delta$, $\delta$ đều đọc là "đen-ta".

<div style="text-align: right;">Trang 18</div>

---

### Trang 19

<div style="text-align: left;">CHƯƠNG I – MỞ ĐẦU</div>

---

> **[THỰC HÀNH]**
> Dùng một thước có ĐCNN là $1 \text{ mm}$ và một đồng hồ đo thời gian có ĐCNN $0,01 \text{ s}$ để đo $5$ lần thời gian chuyển động của chiếc xe đồ chơi chạy bằng pin từ điểm A ($v_{\text{A}} = 0$) đến điểm B (Hình 3.1). Ghi các giá trị vào Bảng 3.1 và trả lời các câu hỏi.
> 
> **Bảng 3.1**
> 
> | $n$ | $s \text{ (m)}$ | $\Delta s \text{ (m)}$ | $t \text{ (s)}$ | $\Delta t \text{ (s)}$ |
| :---: | :---: | :---: | :---: | :---: |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| **Trung bình** | $\bar{s} = \dots$ | $\overline{\Delta s} = \dots$ | $\bar{t} = \dots$ | $\overline{\Delta t} = \dots$ |
> 
> *(Hình 3.1. Thí nghiệm đo tốc độ xe đồ chơi)*
> 
> - a) Nguyên nhân nào gây ra sự sai khác giữa các lần đo?
> - b) Tính sai số tuyệt đối của phép đo $s, t$ và điền vào Bảng 3.1.
> - c) Viết kết quả đo:  
>   $s = \dots \pm \dots$ ; $t = \dots \pm \dots$
> - d) Tính sai số tỉ đối:  
>   $$\delta t = \frac{\Delta t}{\bar{t}} \cdot 100\% = \dots; \quad \delta s = \frac{\Delta s}{\bar{s}} \cdot 100\% = \dots$$  
>   $$\delta v = \dots; \quad \Delta v = \dots$$

---

### **[EM ĐÃ HỌC]**
- Có hai loại phép đo là phép đo trực tiếp và phép đo gián tiếp.
- Hai loại sai số gồm sai số dụng cụ và sai số ngẫu nhiên.
- Cách ghi kết quả đo: $A = \bar{A} \pm \Delta A$ với $\Delta A = \overline{\Delta A} + \Delta A_{\text{dc}}$.

---

### **[EM CÓ THỂ]**
1. Giải thích được tại sao để đo một đại lượng chính xác người ta cần lặp lại phép đo nhiều lần và tính sai số.
2. Tính được sai số tuyệt đối, sai số tỉ đối của phép đo trực tiếp và phép đo gián tiếp.

---

### **[EM CÓ BIẾT?]**
Sai số và kết quả của phép đo có thể biểu diễn bằng đồ thị. Phương pháp đồ thị cho phép tìm quy luật sự phụ thuộc của đại lượng $y$ vào đại lượng $x$. Khi sử dụng đồ thị cần chú ý cách biểu diễn các giá trị có sai số:

Mỗi giá trị có được từ thực nghiệm đều có sai số: $\pm\Delta x$ và $\pm\Delta y$. Do đó trên đồ thị, mỗi giá trị sẽ được biểu diễn bằng một điểm nằm trong ô chữ nhật có cạnh là $2\Delta x$ và $2\Delta y$.

*(Hình 3.2. Biểu diễn sai số bằng đồ thị)*

<div style="text-align: right;">Trang 19</div>