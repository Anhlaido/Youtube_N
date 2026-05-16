# Visual Script: Mô tả chuyển động

> Bản mô tả chi tiết các phân cảnh cần dựng hình bằng phần mềm Manim (hoặc After Effects) dành cho editor.

---

## 1. Intro Hook (0:00 - 0:30)
- **Asset**: Model nhân vật 3D/2D người chạy bộ.
- **Action**: Người chạy chạy quanh một track hình bầu dục (sân 400m).
- **VFX**: Một vector mũi tên xuất hiện từ điểm bắt đầu nối thẳng đến điểm hiện tại của người chạy. Mũi tên dài ra khi người chạy ra xa, và ngắn lại khi người chạy quay về. Khi người chạy chạm vạch đích, mũi tên biến mất, nổ tung thành số **"0"** màu đỏ khổng lồ giữa màn hình.

## 2. Hệ quy chiếu vũ trụ (1:30 - 6:00)
- **Asset**: Trái đất, Mặt trời.
- **Action 1**: Camera tĩnh đặt trong một căn phòng, có Th.S Chu Minh đang ngồi. Zoom out cực nhanh xuyên qua mái nhà, ra ngoài bầu khí quyển.
- **Action 2**: Focus vào Trái Đất đang quay. Text hiện lên: "1.600 km/h". Tiếp tục zoom out thấy Mặt Trời. Quỹ đạo quay hiện lên. Text: "107.000 km/h".
- **VFX**: Grid hệ tọa độ (x, y, z) xuất hiện chớp nhoáng gắn vào ghế, rồi chuyển sang gắn vào Mặt trời để thấy sự thay đổi "Hệ quy chiếu".

## 3. Split-screen: Quãng đường vs Độ dịch chuyển (6:00 - 11:00)
- **Asset**: Bản đồ mê cung từ điểm A đến B.
- **Action (Left side)**: Quãng đường. Một chấm tròn di chuyển men theo đường đi rắc rối. Đường đi được tô màu vàng. Một bộ đếm số "Distance = X mét" liên tục nhảy số tăng dần.
- **Action (Right side)**: Độ dịch chuyển. Một vector mũi tên màu xanh dương nối thẳng từ A đến B, xuyên qua các bức tường. Text hiện "Displacement = $\Delta x$" đứng im không đổi.

## 4. Tốc độ kế vs GPS (11:00 - 16:00)
- **Asset**: Bảng đồng hồ xe máy (Speedometer) và Màn hình bản đồ GPS.
- **Action**: Xe máy chạy qua chạy lại trên bản đồ. Đồng hồ tốc độ chỉ báo kim nhảy (40km/h), không thay đổi dù xe rẽ trái hay phải. Ngược lại, bản đồ GPS hiển thị một vector vận tốc. Khi xe quay đầu, vector tự động lộn ngược 180 độ và đổi màu thành Đỏ (âm). 
- **Text**: $v = 40$ km/h (Màu xanh) $\rightarrow$ quay đầu $\rightarrow v = -40$ km/h (Màu đỏ).

## 5. Bản đồ Đồ thị x-t (16:00 - 21:00)
- **Asset**: Trục tọa độ x-t (full screen).
- **Action**: Khởi tạo đồ thị trống. Dưới đáy màn hình là hình một chiếc ô tô nhỏ đang đi trên đường thẳng (trục x).
  - Ô tô chạy đều tới trước $\rightarrow$ đồ thị tự động vẽ một đường xiên lên.
  - Ô tô phanh lại, đứng im $\rightarrow$ đồ thị vẽ một đường nằm ngang.
  - Ô tô cài số lùi, lùi lại $\rightarrow$ đồ thị vẽ đường xiên đi xuống.
- **VFX Toán học**: Dùng chức năng của Manim vẽ một tam giác vuông nhỏ bám theo đường đồ thị. Cạnh dọc là $\Delta x$, cạnh ngang là $\Delta t$. Ghi chú công thức độ dốc $m = \frac{\Delta x}{\Delta t}$ hiện rõ nhấp nháy.

## 6. Tổng hợp vector xuồng trên sông (21:00 - 26:00)
- **Asset**: Bờ sông, Dòng nước (với texture chảy), Xuồng máy.
- **Action**:
  - Xuất hiện vector xanh lá (Xuồng = 20) và xanh dương (Nước = 10).
  - Đặt hai vector nối đuôi nhau $\rightarrow$ gộp thành vector đỏ (Tổng = 30) kéo dài.
  - Sau đó, lật vector xuồng quay ngược lại. Đặt nối đuôi. Vector tổng lúc này bị thu ngắn chỉ còn 10.
  - Cuối cùng, kéo dài vector nước lên 30. Vector tổng bị âm và chuyển hướng chảy ngược ra phía sau.
- **VFX**: Hiệu ứng chuyển động nước mạnh lên khi vector nước dài ra. Text công thức thay đổi real-time tương ứng với độ dài mũi tên.
