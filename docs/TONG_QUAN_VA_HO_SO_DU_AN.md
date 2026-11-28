# HỒ SƠ TỔNG QUAN & BÀN GIAO DỰ ÁN KHKT
## Hệ thống đo và cảnh báo độ mặn nước phục vụ nuôi trồng thủy sản bằng khúc xạ laser qua lăng kính hai ngăn vi sai và camera điện thoại

- **Cập nhật lần cuối:** 2026-11-26 (phản ánh đầy đủ toàn bộ quá trình thảo luận từ 2026-11-07 đến 2026-11-26 và trạng thái mã nguồn hiện tại sau Vòng 6 `X0–X7`, commit `76961a7`).
- **Mục đích tài liệu:** Tổng hợp tường tận bối cảnh, cơ sở vật lí, thiết kế phần cứng, tổng quan tài liệu, kiến trúc phần mềm qua 6 vòng kiểm định, những việc đã xong và những việc nhóm cần làm tiếp — dùng để học sinh ôn tập, trao đổi với giáo viên hướng dẫn, hoặc làm **tài liệu bàn giao** cho các phiên làm việc với AI khác.

---

## 0. Quy tắc trung thực & Cách đọc tài liệu này

Mọi thông tin trong tài liệu này được gắn rõ một trong ba mức trạng thái:
1. **[ĐÃ KIỂM CHỨNG TRÊN MÃ / TÍNH TOÁN]:** Đã chạy kiểm chứng trực tiếp bằng mã Python/test trong repo (trên dữ liệu **MÔ PHỎNG**, chưa phải thiết bị thật).
2. **[GIẢ ĐỊNH / LÍ THUYẾT]:** Tính theo định luật Snell, mô hình chiết suất hoặc cấu hình mặc định trong `config.yaml` — **bắt buộc thay bằng số đo thật** khi có thiết bị.
3. **[CHƯA XÁC MINH / VIỆC CỦA NHÓM]:** Thông tin chưa đọc bài gốc (DOI/trang), ngưỡng sinh học chưa có nguồn chính thức, hoặc số liệu thực nghiệm chưa đo.

**Nguyên tắc bắt buộc khi làm việc tiếp với dự án (cho cả học sinh và AI hỗ trợ):**
- **KHÔNG** bịa số liệu thực nghiệm, giá thiết bị, ngưỡng sinh học, số hiệu TCVN/QCVN hay trích dẫn bài báo.
- **KHÔNG** lấy kết quả từ dữ liệu/ảnh **MÔ PHỎNG** để tuyên bố là độ chính xác của thiết bị thật.
- **KHÔNG** nói *"chưa ai làm"* khi chưa kiểm chứng; định vị rõ nguyên lí đã có, đóng góp nằm ở tổ hợp thiết kế vi sai + xử lí ảnh + phần mềm + kiểm chứng thực địa.

---

## 1. Thông tin chung, Thể lệ & Phân công nhóm

- **Đơn vị dự thi & Giáo viên hướng dẫn (theo Phụ lục I & IVa):** Trường THPT Quốc Học Quy Nhơn (Sở GDĐT Tỉnh Gia Lai); GVHD: **Cô Nguyễn Thị Thanh Dung** (Tổ Vật lí - Công nghệ).
- **Tên dự án (đã đăng ký tại Phụ lục I & IVa):**  
  *THIẾT KẾ HỆ THỐNG ĐO VÀ CẢNH BÁO ĐỘ MẶN NƯỚC PHỤC VỤ NUÔI TRỒNG THỦY SẢN BẰNG KHÚC XẠ LASER QUA LĂNG KÍNH HAI NGĂN VI SAI VÀ CAMERA ĐIỆN THOẠI*
- **Lĩnh vực dự thi:**
  - Theo **Phụ lục 1 Quy chế ban hành kèm Thông tư số 84/2026/TT-BGDĐT** (danh mục 16 lĩnh vực): **Mục 12 – Vật lý kỹ thuật** *(ứng dụng vật lý trong thiết kế, đo lường kỹ thuật)*.
  - **Loại & Hình thức:** Kỹ thuật · Tập thể (`02` học sinh).
  - **Mốc thời gian đăng ký:** Thực hiện dự kiến `01/10/2026 – 04/12/2026` *(trước `26/11/2026` chỉ nghiên cứu lí thuyết, lập trình và chạy mô phỏng; giai đoạn thí nghiệm thực tế & thu thập số liệu tại Trường/tại nhà: `26/11/2026 – 01/12/2026` sau khi được phê duyệt `Phụ lục IVa`)*.
- **Quy định thể lệ & tuân thủ cần nhớ:**
  - Dự án tập thể tối đa **2 học sinh** cùng một trường đứng tên thí sinh (mỗi học sinh ký 01 bản cam kết `Phụ lục IVb` cùng cha mẹ/người giám hộ và GVHD); cần ít nhất **1 giáo viên hướng dẫn** có chuyên môn phù hợp và **Kế hoạch nghiên cứu + Phiếu IVa được Hiệu trưởng phê duyệt** trước khi triển khai thí nghiệm có rủi ro.
  - Trên `Phụ lục I` & `IVa` hiện để trống **`☐ Thu thập dữ liệu từ con người`** và **`☐ Thực địa / Làm việc ngoài Trường`**. Do đó, nhóm **không** tiến hành khảo sát/phỏng vấn người dân hay đi thực địa ngoài Trường trừ khi bổ sung thẩm định và xin phê duyệt lại theo quy định.
  - Thời gian nghiên cứu không quá 12 tháng liên tục; không làm đề tài chứa mầm bệnh hoặc hóa chất độc hại.
  - Thang điểm 100: Vấn đề nghiên cứu (10) · Thiết kế & phương pháp (15) · Thực hiện (20) · Sáng tạo (20) · Trình bày & Poster (10) · **Phỏng vấn (25 điểm — mảng lớn nhất)**.
- **Phân vai nhóm hiện tại:**
  - **Học sinh phụ trách Phần mềm (bạn):** Thiết kế thuật toán, giao diện Web, kiểm thử, phân tích dữ liệu CSV/ảnh đồng đội gửi, xuất biểu đồ và bảng số liệu cho báo cáo/poster.
  - **Đồng đội phụ trách Phần cứng & Thí nghiệm:** Mua vật liệu, chế tạo lăng kính hai ngăn & hộp chắn sáng, đo `px_per_mm`, hiệu chuẩn chéo hai nhiệt kế, đo trôi laser, pha mẫu chuẩn NaCl, đo mẫu kiểm chứng tại Trường/tại nhà & đối chiếu khúc xạ kế, ghi sổ thí nghiệm (`Phụ lục V`).
  - **Đồng đội phụ trách Tài liệu, Báo cáo & Người dùng (bạn Khuê):** Tổng quan công trình trước (trích dẫn DOI), tra công thức Quan–Fry gốc, tổng hợp ngưỡng độ mặn có nguồn khuyến ngư/TCVN/QCVN, tổng hợp giá bán và thông số kĩ thuật thực tế của khúc xạ kế trên thị trường, viết báo cáo & dựng poster *(không tự thực hiện phỏng vấn/khảo sát người dân nếu chưa đăng ký thu thập dữ liệu từ con người trong Phụ lục I & IVa)*.
  - *(Lưu ý: Dù phân vai, mọi thí sinh đứng tên dự thi đều phải hiểu toàn bộ vật lí và mã nguồn để trả lời phỏng vấn).*

---

## 2. Lịch sử chọn đề tài & Các quyết định thiết kế quan trọng

1. **Quá trình chọn đề tài (2026-11-07 → 2026-11-09):**
   - Xuất phát từ mục tiêu: lĩnh vực **Vật lí**, thiên hướng **phần mềm**, chi phí thấp, **tính ứng dụng cao cho nông dân/người nuôi thủy sản**.
   - Các hướng đã cân nhắc và để dự phòng: đo lực căng cáp cầu treo bằng video (FFT), đo lưu tốc sông/mương bằng video (LSPIV), gõ nghe độ chín trái cây (FFT), dò rò rỉ đường ống nước bằng 2 điện thoại, đo độ chặt đất bằng gia tốc kế, theo dõi vết nứt tường (DIC), cảnh báo sương muối vi khí hậu, đo điện bằng từ kế điện thoại.
   - **Hướng chốt:** Đo độ mặn nước bằng **khúc xạ laser + lăng kính hai ngăn (vi sai) + camera điện thoại**, nâng cấp vượt lên trên mô hình "1 laser + 1 cốc nước" đơn sơ để giải quyết các điểm yếu thực tế của khúc xạ kế quang học cầm tay (đọc mắt chủ quan, không lưu nhật kí, khó đo nước đục, không tự bù nhiệt và khó theo dõi tốc độ biến đổi độ mặn).
2. **Các quyết định kỹ thuật đã chốt trong quá trình phản biện:**
   - **Bỏ "hai bước sóng laser (đỏ + lục) để tách nhiệt độ" khỏi phần lõi:** Tính toán cho thấy độ nhạy theo $S$ và $T$ ở hai bước sóng chỉ lệch vài %, bài toán giải hệ 2 phương trình bị **điều kiện xấu** (khuếch đại nhiễu mạnh). Giải pháp lõi: **cấu trúc vi sai hai ngăn + đo nhiệt độ bằng hai nhiệt kế đã hiệu chuẩn chéo**.
   - **Tập trung phạm vi vào thủy sản (tôm, cá nước lợ/mặn):** Ngưỡng chịu mặn của lúa (1–4 ‰) và sầu riêng (0,5–1,5 ‰) nằm ở vùng độ mặn rất thấp — ngang hoặc nhỏ hơn mục tiêu sai số ±1 ‰ của khúc xạ kế tự chế (lệch 1 °C đã gây sai ~0,55–0,64 ‰). Do đó **thủy sản** (khoảng tối ưu rộng ~10 ‰) là đối tượng chính; lúa và sầu riêng chỉ ghi là hướng mở rộng kèm hạn chế rõ ràng (và lưu ý ngưỡng lúa cần dùng $EC_w$ của nước tưới, không dùng $EC_e$ của dịch chiết đất).
   - **Không đưa lời khuyên liều lượng nuôi trồng (vôi, khoáng, xả nước) vào app khi chưa có nguồn chuyên môn:** Ứng dụng chỉ hiển thị $S \pm U$, trạng thái an toàn/cảnh báo/sát ranh giới/nguy hiểm (khi có nguồn), **tốc độ biến đổi độ mặn (‰/giờ)** và khuyến nghị liên hệ cán bộ khuyến ngư.
   - **Đặt vấn đề quanh quản lí độ mặn ao nuôi hằng ngày** (mưa làm loãng, nắng làm đặc, triều cường) dựa trên tài liệu khuyến ngư và báo cáo chính thức — tránh viết phóng đại tình trạng xâm nhập mặn ở địa phương khi chưa có số liệu cơ quan chức năng, và **chỉ dùng số liệu khảo sát hộ nuôi nếu đã khai báo & được duyệt mục thu thập dữ liệu từ con người**.

---

## 3. Cơ sở vật lí, Thiết kế phần cứng & Ngân sách sai số lí thuyết

### 3.1. Mô hình quang học Snell chính xác (`core/optics.py`)
- Tia laser chiếu vuông góc vào mặt vào của lăng kính rỗng góc đỉnh $A$ chứa nước (không lệch ở mặt vào). Thành kính/acrylic hai mặt song song không làm đổi góc tia ló.
- Tại mặt ra (nước → không khí):
  $$\sin\theta_{\text{ra}} = n \sin A, \qquad \delta = \theta_{\text{ra}} - A, \qquad \frac{d\delta}{dn} = \frac{\sin A}{\cos\theta_{\text{ra}}}$$
- Phản xạ toàn phần (TIR) xảy ra khi $n\sin A \ge 1$ ($A \gtrsim 48^\circ$ với nước).
- **Hằng số xấp xỉ mặc định [GIẢ ĐỊNH]:** $n_0 \approx 1{,}333$, $\partial n/\partial S \approx 1{,}8\times 10^{-4}\text{ ‰}^{-1}$, $\partial n/\partial T \approx -1{,}1\times 10^{-4}\text{ }^\circ\text{C}^{-1}$ (tại ~25 °C, 650 nm).
- **Bảng độ nhạy lí thuyết tại $n = 1{,}333$, màn cách $D = 1{,}0\text{ m}$ [GIẢ ĐỊNH / LÍ THUYẾT]:**

| Góc đỉnh $A$ | $\theta_{\text{ra}}$ | Góc lệch $\delta$ | $d\delta/dn$ (rad) | Dịch chuyển trên màn mỗi $1\,‰$ | Ghi chú |
| :---: | :---: | :---: | :---: | :---: | :--- |
| $30^\circ$ | $41{,}8^\circ$ | $11{,}8^\circ$ | $0{,}67$ | $\approx 0{,}13\text{ mm}$ | Độ nhạy thấp |
| $35^\circ$ | $49{,}9^\circ$ | $14{,}9^\circ$ | $0{,}89$ | $\approx 0{,}17\text{ mm}$ | Trung bình |
| **$40^\circ$** | **$59{,}0^\circ$** | **$19{,}0^\circ$** | **$1{,}25$** | **$\approx 0{,}25\text{ mm}$** | **Khuyến nghị chính** (~5 px/‰ nếu 0,05 mm/px) |
| $45^\circ$ | $70{,}5^\circ$ | $25{,}5^\circ$ | $2{,}13$ | $\approx 0{,}47\text{ mm}$ | Gần ngưỡng TIR, hao sáng & nhạy lắp đặt |

### 3.2. Thiết kế phần cứng đề xuất [GIẢ ĐỊNH KHỞI ĐIỂM]
- **Lăng kính rỗng hai ngăn (đo vi sai):**
  - Mặt cắt tam giác vuông góc đỉnh $A = 40^\circ$ (cao ~30 mm, đáy ~25 mm), hai ngăn cạnh nhau mỗi ngăn dày ~30 mm, vách ngăn 2 mm, thể tích ~11 mL/ngăn.
  - Ngăn tham chiếu chứa **nước cất $0\,‰$ đóng kín cố định**; ngăn mẫu chứa nước cần đo.
  - Vật liệu: kính lam hoặc acrylic trong 2 mm, dán silicon trên khung giữ góc.
- **Nguồn sáng:** Module **laser vạch (line laser) đỏ 650 nm, công suất $\le 1\text{ mW}$** (an toàn mắt, có GVHD giám sát) chiếu ngang đồng thời qua cả hai ngăn.
- **Đường quang gập & hộp kín:** Đặt gương phẳng mặt trước ở cuối hộp dài **50 cm** phản xạ về màn trắng mờ có in thước mm để đạt đường quang hiệu dụng **$D = 1{,}0\text{ m}$** trong hộp gọn ~**55 × 10 × 10 cm** sơn đen mờ chống ánh sáng ngoài.
- **Đo nhiệt độ:** **Hai nhiệt kế điện tử** (khuyến nghị độ phân giải $\le 0{,}1\,^\circ\text{C}$) đo cả $T_{\text{mẫu}}$ và $T_{\text{tc}}$, đã hiệu chuẩn chéo nhau.

### 3.3. Tại sao phải đo vi sai hai ngăn & kiểm soát $D = T_{\text{mẫu}} - T_{\text{tc}}$?
- **Khử trôi chung:** Tín hiệu đo là $\Delta y = y_{\text{mẫu}} - y_{\text{tc}}$ (px, hoặc quy đổi sang mm qua `px_per_mm`). Mọi dịch chuyển chung của laser, gương, giá đỡ hay tay cầm đều tác động giống nhau lên cả hai vạch nên bị triệt bớt theo hệ số $\kappa = 1 - \sigma(\Delta y)/\sigma_{\text{đơn}}$ (phần còn lọt là $1 - \kappa_{\text{lo}}$, cần đo thật bằng thí nghiệm 2 ngăn nước cất $\ge 20$ phút).
- **Hiệu ứng nhiệt độ [ĐÃ KIỂM CHỨNG LÍ THUYẾT]:**
  - Khi hai ngăn **cùng nhiệt độ** ($D = 0$): đổi 1 °C chỉ gây lệch độ mặn khoảng **~0,03 ‰** (theo Quan–Fry ở $S = 20\,‰, 25\,^\circ\text{C}$), so với **~0,64 ‰** nếu đo tuyệt đối 1 ngăn.
  - Khi hai ngăn **lệch nhiệt độ** ($D \ne 0$): mẫu nóng hơn ngăn tham chiếu $3\,^\circ\text{C}$ gây lệch hệ thống khoảng **$-1{,}7\,‰$**; lệch $8\,^\circ\text{C}$ gây lệch **$-4{,}4\,‰$**. Do đó **bắt buộc đo cả $T_{\text{mẫu}}$ và $T_{\text{tc}}$**, hiệu chuẩn chéo hai nhiệt kế và chờ cân bằng nhiệt.

### 3.4. Công thức chiết suất Quan–Fry (tùy chọn trong `core/optics.py`)
- Công thức không nhân thêm $n_{\text{air}}(\lambda)$:
  $$n(S, T, \lambda) = a_0 + (a_1 + a_2 T + a_3 T^2)S + a_4 T^2 + \frac{a_5 + a_6 S + a_7 T}{\lambda} + \frac{a_8}{\lambda^2} + \frac{a_9}{\lambda^3}$$
- Dải hiệu lực: $T \in [0, 30]\,^\circ\text{C}$, $S \in [0, 35]\,‰$, $\lambda \in [400, 700]\text{ nm}$ (lưu ý ao nuôi mùa nắng vượt $30\,^\circ\text{C}$ sẽ ngoại suy, phải đo trực tiếp bằng dung dịch chuẩn).
- **[CHƯA XÁC MINH]:** 10 hệ số $a_0 \dots a_9$ trong mã do nhóm cung cấp; **nhóm và GVHD bắt buộc đối chiếu trực tiếp bài gốc Quan & Fry (Applied Optics, 1995)** qua công cụ `scripts/kiem_tra_quan_fry.py` (2 người xác nhận độc lập) trước khi đưa vào báo cáo.

---

## 4. Tổng quan công trình liên quan & Điểm cần hoàn thiện tài liệu

Các nhóm giải pháp đã đối chiếu (chi tiết bảng so sánh trong tài liệu của bạn Khuê):
1. **Cảm biến độ mặn smartphone bằng sợi quang (Hussain et al.):** Dùng truyền thẳng Beer–Lambert và hấp thụ sóng suy giảm trên sợi quang uốn chữ U, đèn flash & cảm biến ánh sáng điện thoại. **[CHƯA XÁC MINH]:** Cần đối chiếu toàn văn bài gốc (năm xuất bản, DOI, sai số gốc, có đo vi sai hay không).
2. **Khúc xạ kế quang học cầm tay (analog) & khúc xạ kế số có Bluetooth (ví dụ Anton Paar SmartRef, Laxco):** Cần tách thành 2 cột riêng, ghi **model cụ thể, giá bán thật tại Việt Nam, dải đo, sai số tuyệt đối (‰) và tính năng bù nhiệt tự động (ATC)** thay vì ghi chung "giá thành cao".
3. **Các hệ camera–laser / lăng trụ đo độ dịch chùm tia:** Cần tìm **2–3 bài báo cụ thể có DOI** (từ khóa *laser refraction prism smartphone salinity*, *beam deflection refractometer*) — hiện cột này còn thiếu trích dẫn cụ thể. *(Bài Chen et al. 2025 được nhắc trong nháp cũng cần bổ sung đầy đủ tác giả, tạp chí, DOI).*
4. **Định vị đóng góp của dự án:** Không nói "chưa ai làm". Nhấn vào **tổ hợp**: thiết bị chi phí thấp dễ chế tạo + đo vi sai đồng thời hai ngăn (khác hệ chụp 2 lần nối tiếp) + định tâm Gauss dưới-pixel + kiểm soát chênh nhiệt hai ngăn & hiệu chuẩn chéo nhiệt kế + đánh giá độ đục tương đối + ứng dụng tiếng Việt ghi nhật kí & tốc độ đổi độ mặn + kiểm chứng đối chứng Bland–Altman trên mẫu nước thật.

---

## 5. Ngưỡng độ mặn sinh học & Phạm vi khuyến nghị

- **[CHƯA XÁC MINH NGUỒN]:** Trong `config.yaml`, toàn bộ ngưỡng `nguong_loai` đang cố ý để `null` và `nguon_tham_khao: ""` để tuyệt đối không dùng số liệu chưa có nguồn chính thức.
- Các con số nhóm đã sưu tầm sơ bộ (chưa kiểm chứng nguồn gốc, **chưa được phép đưa vào báo cáo khi thiếu trích dẫn văn bản/trang**):
  - *Tôm sú:* chịu được 3–45 ‰, tối ưu 15–25 ‰ (hoặc 8–20 ‰ tùy giai đoạn — cần tách rõ giai đoạn).
  - *Tôm thẻ chân trắng:* chịu được 2–40 ‰, tối ưu 10–25 ‰.
  - *Các loài cá:* **không được gộp chung** cá tra, cá lóc, cá rô phi (nước ngọt) với cá chẽm, cá nâu (nước lợ) vào một khoảng 5–10 ‰; cá mú, cá giò (> 20 ‰) cần tách riêng nguồn.
  - *Lúa & Sầu riêng:* cần nguồn nước tưới $EC_w$ (không dùng $EC_e$ của đất) và ghi rõ giới hạn độ phân giải ở vùng độ mặn thấp.
- **Nguyên tắc phân loại trong phần mềm (`core/thresholds.py`):** Phân loại theo cả khoảng $[S - U, S + U]$ (trạng thái `SAT_RANH_GIOI` khi khoảng bất định cắt qua ranh giới; `KHONG_DANH_GIA_DUOC` khi ảnh kém chất lượng, thiếu nguồn ngưỡng, ngoài dải hiệu chuẩn hoặc mô hình chưa xác thực thực tế).

---

## 6. Kiến trúc phần mềm & Kết quả 6 vòng hoàn thiện (`T → X`)

### 6.1. Cấu trúc mã nguồn chính
- `config.yaml`: Cấu hình quang học, xử lí ảnh, giới hạn tải lên, hiệu chuẩn, thiết kế thí nghiệm, độ trôi laser, cân bằng nhiệt, chuyển đường chuẩn, so sánh ngân sách sai số và `nguong_loai` (đều `null`).
- `core/`:
  - `optics.py`: Snell chính xác, độ nhạy, Quan–Fry tùy chọn, `ngan_sach_sai_so` (`KetQuaNganSachSaiSo` ưu tiên đọc `data/tham_so_do_duoc.json`).
  - `spot.py`: Khớp Gauss 1D theo cột (Jacobian giải tích), centroid dự phòng, cắt ngoại lai 3σ theo MAD và khớp đường thẳng có trọng số.
  - `measure.py`: Nhận diện HEIC/HEIF/WebP (HTTP 415), chọn kênh laser (`auto|R|G|B|xam|Y`), kiểm bão hòa theo cột trên kênh RGB gốc (phân biệt speckle cục bộ vs bẹt đỉnh rộng), trừ nền hình thái chống gradient, đo đơn khung & đa khung hình, khớp cân bằng nhiệt $\Delta y(t)$.
  - `calibration.py`: Đọc CSV (thiếu cột nguồn → `CHUA_XAC_DINH`), loại dòng `da_loai` & bản sao khi khớp, hồi quy đa thức có $T$ và $D = T_{\text{mẫu}} - T_{\text{tc}}$, chia GroupKFold theo `ma_me_pha`, truyền đầy đủ bất định (gồm sàn phân giải nhiệt kế và thành phần chênh nhiệt còn lại).
  - `nhiet_ke.py`: Hiệu chuẩn chéo hai nhiệt kế (hằng số hoặc tuyến tính theo $T$) kèm sàn độ phân giải $\sigma_{\text{pg}}$.
  - `thang.py` & `ong_kinh.py`: Thang quy đổi `px_per_mm`, đọc EXIF phơi sáng/máy ảnh, hiệu chỉnh méo ống kính bằng bàn cờ.
  - `thresholds.py`, `kiem_tra_thiet_ke.py`, `trang_thai_cau_hinh.py`: Đánh giá loài theo $S \pm U$, kiểm tra thiết kế lưới thí nghiệm & phát hiện bản sao, panel R7 quản lí mọi tham số còn là giả định / đã đo được.
  - Các module thực nghiệm Vòng 6 (`X1–X5`): `thu_du_lieu.py`, `troi_laser.py`, `can_bang_nhiet.py`, `chuyen_duong_chuan.py`, `so_sanh_ngan_sach.py`.
- `sim/synth.py`: Sinh ảnh 2 vạch mô phỏng (có thể bật speckle, méo $k_1$, gradient nền, cong vạch, gamma, JPEG), nhúng chữ kí `SIMULATED` (PNG `tEXt` / JPEG `COM`) và ghi sổ `outputs/so_anh_mo_phong.csv`.
- `app/web_app.py`, `app/static/` (`index.html`, `app.js`, `sw.js`): Giao diện Web 2.5D PWA tiếng Việt gồm **9 Tab**: (1) Đo Nước, (2) Kiểm Tra Loài, (3) Nhật Kí Đo, (4) Hiệu Chuẩn (+ Kiểm tra thiết kế V4 & LOPO/LOBO X4), (5) Mô Phỏng Quang Học & RSS, (6) Đối Chứng Bland–Altman, (7) Thu Dữ Liệu có hướng dẫn, (8) Độ Trôi Laser & $\kappa$, (9) Cân Bằng Nhiệt.
- `scripts/`: Bộ CLI đầy đủ (`xu_ly_thu_muc_anh.py`, `hieu_chuan_cheo_nhiet_ke.py`, `kiem_tra_quan_fry.py`, `kiem_tra_thiet_ke_thi_nghiem.py`, `phan_tich_troi_laser.py`, `phan_tich_can_bang_nhiet_thuc_nghiem.py`, `phan_tich_chuyen_duong_chuan.py`, `so_sanh_ngan_sach_sai_so.py`, `xuat_bao_cao.py`, `dong_goi.py`, `kiem_tra_chap_nhan_vong2..6.py`).

### 6.2. Tiến trình 6 vòng kiểm định & trạng thái hiện tại [ĐÃ KIỂM CHỨNG TRÊN MÔ PHỎNG]

| Vòng | Nội dung chính | Kết quả kiểm thử / nghiệm thu hiện tại (MÔ PHỎNG) |
| :---: | :--- | :--- |
| **Vòng 1 (`T1–T12`)** | Làm sạch CSV mẫu & `config.yaml`, thêm $D$, thang `px_per_mm`, bão hòa theo cột, `SAT_RANH_GIOI`, GroupKFold, đa khung, Quan–Fry, đóng gói | Nền tảng cốt lõi |
| **Vòng 2 (`Q0–Q10`)** | Bất định $\sigma_D$ khi chưa đo $T_{\text{tc}}$, chọn kênh RGB gốc, phân biệt speckle, trừ nền gradient, nhập thư mục ảnh, cân bằng nhiệt, giới hạn tải lên | `kiem_tra_chap_nhan_vong2.py`: **13/13 DAT** |
| **Vòng 3 (`R0–R10`)** | Sửa bất định khi nhập $T_{\text{tc}}$ mà chưa học $D$ (độ phủ 24% → 100%), nối ổn định nhiệt với $\sigma_D$, độ bền 100 seed, panel R7, công cụ Quan–Fry, xuất báo cáo | `kiem_tra_chap_nhan_vong3.py`: **16/17 DAT** *(1 mục `R0_E_giam_RMS_vs_B_khong_bi_chan = KHONG_DAT` 26,6% do sàn nhiễu nhiệt kế ±0,2 °C — giữ nguyên trung thực)* |
| **Vòng 4 (`V0–V7`)** | Nhúng nhãn `SIMULATED` chống gắn `THUC_TE`, hiệu chuẩn chéo 2 nhiệt kế, siết đối chiếu Quan–Fry 2 người, Starlette `TestClient`, kiểm tra thiết kế thí nghiệm, `QUY_TRINH_THU_DU_LIEU.md` | `kiem_tra_chap_nhan_vong4.py`: **18/18 DAT** |
| **Vòng 5 (`W0–W5`)** | Sổ `so_anh_mo_phong.csv` & kiểm EXIF, phát hiện nhân bản dòng, siết định dạng Quan–Fry, sàn độ phân giải nhiệt kế $\sigma_{\text{pg}}$, `dong_goi.bat` / `NOP_BAI.md` | `kiem_tra_chap_nhan_vong5.py`: **10/11 DAT** *(sau X0a khôi phục tiêu chí gốc $\ge 95\%$, mức $0{,}01\,^\circ\text{C}$ đạt `93.2% [90.4–95.3%]` báo thẳng `KHONG_DAT`)* |
| **Vòng 6 (`X0–X7`)** | Sửa X0 (W3, loại bản sao khi khớp, chặn HEIC/WebP `415`), Tab 7 thu dữ liệu (`X1`), độ trôi laser & $\kappa$ (`X2`), cân bằng nhiệt sau đổ mẫu (`X3`), LOPO/LOBO `px` vs `mm` (`X4`), đối chiếu ngân sách thực nghiệm vs lí thuyết (`X5`), tài liệu phỏng vấn `GIAI_THICH_CHO_PHONG_VAN.md` (`X6`), R7 + `--khong-kem-anh` (`X7`) | `kiem_tra_chap_nhan_vong6.py`: **8/8 DAT** · `pytest tests -q`: **170 passed, 1 skipped** (`test_hoi_quy_anh_that` skip do chưa có ảnh thật) · `dong_goi.py --kiem-tra`: **111 tệp, 0,67 MB < 20 MB** |

> **Đánh giá mức sẵn sàng:** Về **công cụ phần mềm** đã đạt mức hoàn thiện rất cao và đủ dùng ngay cho thực nghiệm. Tuy nhiên, **toàn bộ dự án chỉ mới ở giai đoạn tiền thực nghiệm** vì chưa có phần cứng lắp thực tế, chưa có ảnh/dữ liệu đo thật và chưa có đối chứng khúc xạ kế.

---

## 7. Việc CHỈ nhóm làm được & Lộ trình hành động tiếp theo

1. **Thủ tục (làm ngay trước khi thí nghiệm):** Điền đủ thông tin 2 học sinh vào `Phụ lục I` & `Phụ lục IVa` (lĩnh vực **Vật lý kỹ thuật**), lập đủ 2 bản `Phụ lục IVb` (mỗi học sinh 01 bản kèm chữ kí cha mẹ/người giám hộ và GVHD), xin đánh giá độc lập & phê duyệt của Hiệu trưởng trên `Phụ lục IVa` trước khi lắp ghép/đo bằng laser, và chuẩn bị sẵn nhật kí `Phụ lục V` + khai báo AI `Phụ lục VI`.
2. **Tư liệu thực tiễn & so sánh thiết bị (làm sớm, đúng phạm vi đã đăng ký):** Tổng hợp tài liệu khuyến ngư về nhu cầu theo dõi độ mặn ao nuôi (mưa, nắng, triều cường) và bảng thông số + giá bán công khai của khúc xạ kế cầm tay/số để trả lời câu hỏi *"vì sao không dùng khúc xạ kế?"*. *(Lưu ý: `Phụ lục I` và `IVa` hiện không đánh dấu mục thu thập dữ liệu từ con người hay thực địa, nên nhóm không tự đi phỏng vấn hộ dân hoặc ra ngoài Trường thu mẫu nếu chưa bổ sung phê duyệt).*
3. **Chế tạo phần cứng & kiểm tra thử trên điện thoại thật:**
   - Làm lăng kính đơn thử độ trôi laser trước, sau đó làm lăng kính hai ngăn ($A = 40^\circ$) và hộp kín gập gương $D = 1{,}0\text{ m}$.
   - Chạy checklist trong `docs/KIEM_TRA_THU_CONG_TREN_DIEN_THOAI.md` (chú ý trên iPhone chuyển định dạng ảnh sang *Tương thích nhất / JPEG*).
   - Lập bảng chi phí phần cứng so với khúc xạ kế cầm tay & khúc xạ kế số.
4. **Chạy 5 bước thực nghiệm chuẩn (theo `docs/QUY_TRINH_THU_DU_LIEU.md`):**
   - **Bước 1:** Hiệu chuẩn chéo 2 nhiệt kế → `scripts/hieu_chuan_cheo_nhiet_ke.py` (tạo `data/hieu_chuan_nhiet_ke.json`).
   - **Bước 2:** Đo chuỗi độ trôi laser (2 ngăn nước cất, $\ge 60$ ảnh trong $\ge 20$ phút) → Tab 8 hoặc `scripts/phan_tich_troi_laser.py --ap-dung`.
   - **Bước 3:** Đo cân bằng nhiệt hai ngăn sau khi đổ mẫu → Tab 9 hoặc `scripts/phan_tich_can_bang_nhiet_thuc_nghiem.py --ap-dung`.
   - **Bước 4:** Thu dữ liệu hiệu chuẩn NaCl lưới 24 ô ($\ge 2$ mẻ pha, nhiều mức nhiệt độ phủ tới nhiệt độ ao, có thước `px_per_mm`, khóa AE/AF) trên **Tab 7**; kiểm LOPO/LOBO (`X4`) và đối chiếu ngân sách sai số (`X5`).
   - **Bước 5:** Pha các mẫu kiểm chứng độc lập và mẫu tạo độ đục an toàn tại Trường/tại nhà, đo song song với khúc xạ kế chuẩn → phân tích Bland–Altman (**Tab 6**) và xuất báo cáo thật (`scripts/xuat_bao_cao.py --csv data/du_lieu_hieu_chuan_thuc.csv`). *(Nếu muốn lấy mẫu trực tiếp tại ao ngoài Trường, cần xin bổ sung mục thực địa và đơn vị/địa điểm theo quy định).*
5. **Hoàn thiện tài liệu, báo cáo, poster & luyện phỏng vấn:**
   - Điền đủ DOI/trang bài gốc cho bảng tổng quan (Hussain, Chen, camera–laser, khúc xạ kế).
   - Đối chiếu bài gốc Quan & Fry (1995) với 2 người xác nhận độc lập qua `scripts/kiem_tra_quan_fry.py`.
   - Điền ngưỡng sinh học có nguồn chính thức vào `config.yaml`.
   - Đọc kỹ `docs/GIAI_THICH_CHO_PHONG_VAN.md`, tự điền Mục 5 (phần nhóm làm vs AI hỗ trợ) và luyện phỏng vấn trước thầy cô.
   - Đóng gói nộp bài duy nhất bằng `dong_goi.bat` (hoặc `scripts/dong_goi.py --kiem-tra`; thêm `--khong-kem-anh` nếu thư mục ảnh quá lớn).

---

## 8. Những câu hỏi giám khảo dễ hỏi nhất (Phỏng vấn 25 điểm)

1. *Tại sao không mua khúc xạ kế cầm tay vài trăm nghìn mà phải làm thiết bị laser + điện thoại?* (Trả lời bằng bảng chi phí thật so với khúc xạ kế cầm tay/số, khả năng đọc tự động khách quan, lưu nhật kí + tốc độ biến đổi độ mặn, đánh giá độ đục tương đối và đối chứng Bland–Altman.)
2. *Tại sao cần lăng kính hai ngăn (vi sai) và hiệu chuẩn chéo hai nhiệt kế?* (Khử trôi chung laser/rung tay $\kappa$, giảm ảnh hưởng nhiệt độ chung từ ~0,64 ‰/°C xuống ~0,03 ‰/°C; nhưng chênh lệch hai ngăn $D = T_{\text{mẫu}} - T_{\text{tc}}$ vẫn gây lệch ~0,55–0,64 ‰/°C nên phải đo cả hai nhiệt độ và hiệu chuẩn chéo.)
3. *Độ chính xác dưới 0,02 px trên mô phỏng có phải độ chính xác thiết bị thật không?* (Tuyệt đối KHÔNG — chỉ là độ lặp lại thuật toán định tâm trên ảnh mô phỏng; sai số thiết bị thật phụ thuộc nhiệt độ, trôi laser, độ đục, thành phần ion ngoài NaCl và phải đọc từ bảng đối chiếu khúc xạ kế.)
4. *Nước ao thực tế có nhiều ion ngoài NaCl và có tảo/phù sa thì xử lí thế nào?* (Ghi nhận giới hạn "độ mặn tương đương NaCl", đo thêm chỉ số độ đục tương đối từ bề rộng FWHM và đối chứng trực tiếp bằng mẫu nước ao thật.)
5. *Phần nào nhóm tự làm, phần nào dùng AI hỗ trợ?* (Trả lời thẳng thắn theo Mục 5 của `docs/GIAI_THICH_CHO_PHONG_VAN.md` và giải thích được từng công thức vật lí/thuật toán cốt lõi trong `core/`.)

---

## 9. Phụ lục: Lệnh chạy nhanh & Prompt khởi động bàn giao cho AI khác

### 9.1. Lệnh chạy nhanh (Windows PowerShell)
```powershell
# Khởi chạy Web 2.5D (mở http://127.0.0.1:8000)
.\.venv\Scripts\python.exe app/web_app.py

# Chạy toàn bộ kiểm thử tự động
.\.venv\Scripts\python.exe -m pytest tests -q

# Xuất bộ báo cáo & biểu đồ từ dữ liệu hiệu chuẩn thật
.\.venv\Scripts\python.exe scripts/xuat_bao_cao.py --csv data/du_lieu_hieu_chuan_thuc.csv

# Đóng gói file .zip sạch để nộp bài (KHÔNG tự nén cả thư mục)
.\dong_goi.bat
```

### 9.2. Prompt khởi động khi đưa file này cho AI khác
```text
Tôi gửi bạn file docs/TONG_QUAN_VA_HO_SO_DU_AN.md tổng hợp toàn bộ dự án KHKT của nhóm tôi.
Hãy đọc kỹ Mục 0 (quy tắc trung thực: không bịa số liệu, không bịa nguồn/DOI/ngưỡng,
phân biệt rõ dữ liệu mô phỏng với số đo thật). Sau khi đọc xong:
1. Tóm tắt ngắn gọn tình trạng hiện tại của dự án trong tối đa 8 dòng.
2. Nêu tối đa 3 câu hỏi mở quan trọng nhất cần tôi xác nhận (ví dụ: ngày thi, tiến độ phần cứng/thực nghiệm).
3. Hỏi tôi muốn bắt đầu hỗ trợ ở hạng mục nào tiếp theo.
```
