# Biệt Đội Diệt Gián – Điện Máy Chợ Lớn

Người nhận: Tuấn Anh (đưa game vào App Chợ Lớn).

Game phản xạ một chạm của Điện Máy Chợ Lớn: đập gián, né mèo, cún và bình hoa, hạ 10 trùm. Có 2 chế độ 100 màn (Dễ, Khó) và chế độ Sinh tồn. Game mở **bên trong App Chợ Lớn** dạng webview, người chơi đã đăng nhập sẵn. Hình ảnh tạo bằng ChatGPT.

**Chơi thử:** https://hiepkod2005.github.io/biet-doi-diet-gian-cholon/ (bản test, có Công cụ thử game trong Cài đặt).

## Trong repo này có gì
| File | Dùng để |
|---|---|
| `app/index.html` | **Bản đưa vào App.** Game hoàn chỉnh, 1 file duy nhất (CSS, JS, ảnh, phông nhúng sẵn). Không có nút test. |
| `index.html` | Bản test cho GitHub Pages. Cùng game, có thêm Cài đặt > **Công cụ thử game** (Thử màn 100, Đầy lượt +500 Bánh Vụn, Sang ngày mới, Mở hết màn, Xóa dữ liệu thử). Không đưa lên App. Lưu riêng, không đụng dữ liệu bản thật. |
| `banner/biet-doi-diet-gian-banner-app-750x500.webp` | **Banner thẻ game trên App**, 3:2, nên dùng (~110KB). Có bản `.png` cùng cỡ. |
| `banner/biet-doi-diet-gian-banner-app-1500x1000.png` | Bản @2x của banner. |
| `banner/biet-doi-diet-gian-keyvisual-goc.png` | Ảnh gốc ChatGPT 1536×1024. |
| `icon/` | Icon 192/512px, `apple-touch-icon.png` 180px, ảnh chia sẻ `og-image.jpg` 1200×630. |
| `assets/` | Ảnh WebP và phông WOFF đã nhúng trong game (để đóng gói lại). Ảnh gốc ChatGPT khổ lớn (~15MB) không đưa lên repo, nằm trong gói zip bàn giao. |
| `src/` | Mã nguồn `game.html` và script đóng gói `build.py` (chạy `python3 src/build.py --repo` để tạo lại `app/index.html` và `index.html`). |
| `HUONG-DAN-CHAY-THU.txt` | Cách chạy thử và đưa lên server. |

## Thẻ game trên App (giống các game Chợ Lớn khác)

- Tiêu đề: **Biệt Đội Diệt Gián** · Mô tả gợi ý: "Đập gián, né mèo, hạ Gián Đại Ca!" · Nút: **Chơi ngay**
- Ảnh thẻ: `banner/biet-doi-diet-gian-banner-app-750x500.webp` (3:2). Bấm thẻ mở game toàn màn hình.
- Banner không gắn mốc ngày, dùng được quanh năm. Chữ và nút cách mép từ 40px trở lên (theo khổ 750), App bo góc không mất chữ.

## Luật chơi

### Chung
- Chạm vào gián để đập. Mỗi trận có **3 khiên** (biểu tượng khiên xanh vàng, khác trái tim Mạng ở trang chủ).
- **Mất 1 khiên** khi để gián trốn thoát khỏi sân, hoặc khi đập nhầm mèo, cún, bình hoa. Hết khiên là thua.
- **Không tính giờ.** Màn thường: đập đủ số gián là thắng. Màn trùm: hạ trùm là thắng.
- Sao khi thắng = số khiên còn lại (1–3).
- Lần đầu chơi mỗi chế độ có bảng Cách chơi và bàn tay chỉ con gián đầu tiên. Gián chưa chạy cho tới cú đập đầu. Màn 1 chế độ Dễ chưa có thú cưng.
- Đánh liên tiếp **12 cú** (mỗi cú cách nhau dưới 2 giây) gọi **Mưa Dép**: 5 chiếc dép rơi cách nhau 0,5 giây, mỗi chiếc đánh 1 cú vào 1 gián ngẫu nhiên, không đánh trùm. Mỗi màn 1 lần (Sinh tồn: 30 giây 1 lần).
- Ô đầu thanh thông tin hiện chuỗi đập (×n). Từ ×10 chữ đổi màu báo sắp ra Mưa Dép.

### Ba chế độ
| Chế độ | Mở khi | Nội dung |
|---|---|---|
| Dọn sạch căn nhà · **Dễ** | Có sẵn | 100 màn, 10 khu (mỗi khu 1 nền), cứ 10 màn có 1 trùm |
| Dọn sạch căn nhà · **Khó** | Phá đảo màn 100 chế độ Dễ | 100 màn riêng, tiến độ và sao lưu riêng. Các màn sau phải dùng kỹ năng, vũ khí xịn và hồi khiên mới qua nổi |
| Gián tràn màn hình (Sinh tồn) | Có sẵn | Trụ càng lâu càng tốt, trùm ra mỗi 30 giây, chỉ tính điểm và kỷ lục, không có Xu |

### Thông số màn thường (hàm `levelPlan(n,d)`, `lv()`, `spawn()`)
| | Dễ | Khó |
|---|---|---|
| Số gián cần đập | 12 + phần nguyên(n/6): 12 → 28 | 16 + phần nguyên(n/5): 16 → 35 |
| Gián ra mỗi | max(1,25; 1,75 − 0,005n) giây | max(0,95; 1,35 − 0,004n) giây |
| Tốc độ gián | 0,13 + min(0,1; 0,001n) | 0,15 + min(0,11; 0,0011n) |
| Thú cưng, bình hoa | Từ màn 2, mỗi 5–9 giây | Từ màn 1, mỗi 3,5–6,5 giây |
| Gián mới | Màn 3, 5, 8, 12, 18, 24 (có popup giới thiệu) | Đủ loại từ màn 1 |
| Đàn gián (3 con một lúc) | Từ màn 32 | Từ màn 2 |
| Gián Mẹ (3 máu, chết đẻ 3 gián con) | Từ màn 48 | Từ màn 18 |
| Cúp điện (5 giây tối mỗi 15 giây, chỉ thấy trong vùng đèn pin) | Từ màn 64 | Từ màn 34 |

Khó tính vật cản như Dễ cộng 30 màn (`lv()`). Cúp điện không có ở màn trùm.

### Loại gián
Gián Cỏ (1 cú) · Gián Tốc Độ (chạy nhanh, đổi hướng) · Gián Lì Đòn (3 cú) · Gián Bay (lớn dần rồi bay đi sau 3,4 giây) · Gián Giả Chết (2 cú, nằm im sau cú đầu) · Gián Ninja (lúc mờ không đập trúng) · Gián Gymer (2 cú) · Gián Mẹ · gián con.

### Trùm
| Màn | Trùm | Cơ chế |
|---|---|---|
| 10 | Đại Ca | Còn 40% máu thì gọi đàn em |
| 20 | Đầu Bếp 🍳 | Cứ 5 giây thả 2 gián con |
| 30 | Thợ Lặn 🤿 | Lặn 1,8 giây trong mỗi 5 giây, lúc lặn không đập được |
| 40 | Mộng Du 💤 | 2,6 giây dịch chuyển một lần |
| 50 | Bong Bóng | Bóng che đỡ 3 cú, vỡ xong 7 giây sau phồng lại |
| 60 | Lực Sĩ 💪 | Cứ 6 cú gồng 1,6 giây, lúc gồng không mất máu |
| 70 | Phi Công ✈️ | Bay nhanh hình số 8 |
| 80 | Đua Xe 🏁 | Phóng 0,55 giây rồi dừng 1,3 giây |
| 90 | Quý Tộc 🎩 | 2 mèo vệ sĩ bay quanh, đập nhầm mất khiên, 3 giây sau có mèo mới |
| 100 | Nữ Hoàng Gián | Vật cản dày dần theo máu còn lại |

- Máu trùm: Dễ 15 + 3 × khu (15 → 39), Nữ Hoàng 40. Khó 25 + 5 × khu (25 → 65), Nữ Hoàng 60.
- Đàn em ra mỗi 2,3 giây (Dễ) hoặc 1,15 giây (Khó). Vùng chạm của trùm nhỏ hơn gián thường. Mưa Dép và chổi lông gà không đánh trùm.
- Phụ kiện trùm vẽ bằng emoji trên canvas. 9 trùm đầu dùng chung 1 hình (`boss.webp`), Nữ Hoàng có hình riêng.

### Vũ khí và kỹ năng (mua bằng Bánh Vụn, tiền trong game, không liên quan Xu)
| Món | Loại | Giá | Tác dụng |
|---|---|---|---|
| Dép tổ ong | Đánh tay | Có sẵn | Tầm đánh rộng |
| Dép lào | Đánh tay | 30 | Đánh nhanh, +5 điểm mỗi cú |
| Chổi lông gà | Đánh tay | 60 | Quét cả nhóm quanh chỗ chạm |
| Vợt điện | Kỹ năng | Có sẵn | Hạ tối đa 4 gián thường, trùm mất 1 máu |
| Quạt máy | Kỹ năng | Có sẵn | Gom gián thành hàng, làm chậm 3 giây |
| Máy hút bụi | Kỹ năng | 80 | Hút sạch gián thường ở nửa dưới sân |
| Máy lạnh | Kỹ năng | 120 | Đóng băng cả đàn 4 giây |
| Robot hút bụi | Kỹ năng | 160 | Tự đánh 6 lần trong 3 giây |

Chọn 1 món đánh tay và tối đa 3 kỹ năng, hồi chiêu 12 giây. Bánh Vụn: mỗi cặp gián hạ được 1, thắng màn thêm 5.

### Hỗ trợ hồi khiên
Chế độ theo màn (Dễ và Khó): hết khiên thì hỏi "Dùng 1 Mạng để hồi 1 khiên?". Đồng ý thì dọn sạch gián trên sân, đếm 3 giây rồi đập tiếp. Mỗi ván 1 lần. Nút quay lại lúc đang hỏi = Chịu thua.

## Xu và lượt
- **Xu chỉ nhận, không tiêu.** Ví Xu chỉ để xem. Không ghi tỷ giá.
- Đề xuất: 20 Xu cho lần thắng đầu mỗi màn, cả Dễ và Khó (200 màn, tổng 4.000 Xu). Chơi lại màn đã qua không nhận thêm. Sinh tồn không có Xu. **Số Xu thật do Tuấn Anh chốt.**
- Tối đa **2.000 Xu/ngày/tài khoản**, tính chung mọi game ĐMCL, theo giờ Việt Nam. Phần vượt không cộng, màn kết quả báo rõ.
- **Mạng:** mỗi ván (kể cả Chơi lại, Sinh tồn) trừ 1 Mạng. Hồi khiên trừ 1 Mạng. Mỗi ngày vào game +5, cộng dồn tối đa 10.
- Nhận thêm Mạng (mỗi việc 1 lần/ngày): chia sẻ game +2, ghé fanpage ĐMCL 10 giây +1 (không yêu cầu bấm thích), xem sản phẩm 30 giây +2. Hết Mạng thì hiện bảng nhận thêm kèm "Mai vào game nhận thêm 5 lượt nhé!".

## Màn hình
Trang chủ, Chọn chế độ, Bản đồ (tab Dễ/Khó, màn 1 ở dưới, mở ra cuộn tới màn hiện tại), Kho vũ khí, Sổ gián, Ví Xu, Nhận thêm Mạng, Kỷ lục Sinh tồn, Cài đặt (âm thanh, rung, cách chơi, thoát game), trận đấu, Tạm dừng, Hồi khiên, Kết quả, Phá đảo, Thoát game ("Đi thiệt hả?").
Nút chính trên các màn hình luôn dính đáy, không bị cuộn mất.

## Môi trường chạy
- Mở **bên trong App Chợ Lớn** dạng webview, người chơi đã đăng nhập sẵn: không có màn đăng nhập, không có nhiệm vụ tải App, không có quảng cáo.
- 1 file HTML, ảnh WebP và phông Baloo 2, Nunito (giấy phép SIL OFL) nhúng sẵn. **Không gọi ra mạng.**
- Cần webview hỗ trợ Canvas 2D, WebP, Pointer Events, localStorage, Web Audio, container queries, `dvh`.
- Khung dọc, màn lớn thì rộng tối đa 440px ở giữa. Chừa vùng tai thỏ bằng `env(safe-area-inset-*)`.
- **Khóa trình duyệt ngay từ lúc mở game:** không cuộn/nảy trang, không phóng to, không bôi chọn chữ, vuốt mép không lùi trang.
- Ẩn app (chuyển ứng dụng) đang chơi thì tự tạm dừng, quay lại đếm 3 giây rồi chơi tiếp.
- Lưu bằng `localStorage` key `biet-doi-diet-gian-cholon:v1` (bản test thêm đuôi `-test`). Ván đang chơi lưu mỗi 1,2 giây, mở lại game có nút **Tiếp tục**.

## Việc cần nối với App
| Việc | Bản demo | Bản thật |
|---|---|---|
| Cộng Xu | `award()` trong `finish()` | Server cộng Xu vào ví Chợ Lớn, kiểm tra màn đã nhận chưa và giới hạn 2.000 Xu/ngày (giờ Việt Nam). Không tin điểm hay Xu từ máy |
| Tiến độ | `S.stars` (Dễ: số màn, Khó: `'k'+số màn`), `S.run`, `S.diff` | Lưu theo tài khoản, đổi máy không mất. Tách dữ liệu khi đổi người dùng |
| Mạng | `day()`, `begin()`, `revive()`, `task()` | Server cấp/trừ Mạng, mốc qua ngày theo giờ Việt Nam |
| Chia sẻ +2 | `navigator.share` | Chức năng chia sẻ của App, chia sẻ xong mới cộng |
| Fanpage +1, sản phẩm +2 | Popup đếm ngược 10 / 30 giây | Mở trang thật trong App, đủ thời gian mới cộng |
| Thoát game | `leave()`: gọi `ChoLonApp.close()` nếu có, không thì `history.go(-2)` | Cung cấp `window.ChoLonApp.close()` |
| Nút quay lại / vuốt lùi | Game tự chặn, `window.onGameBack()` xử lý: đóng popup → tạm dừng → về trang chủ → hỏi thoát | iOS: `allowsBackForwardNavigationGestures = false`. Android: chuyển nút Back cho `window.onGameBack()` |

## Đã kiểm tra (18/12/2026, Chrome)
- **26 test luồng chơi đều đạt:** thắng/thua, qua màn, phá đảo Dễ mở Khó, nút Chơi lại / Màn tiếp theo giữ đúng chế độ, hồi khiên, tắt app lúc đang hỏi hồi khiên rồi mở lại, từng cơ chế trùm, Gián Mẹ, Gián Ninja, cúp điện, Mưa Dép 1 lần/màn, giới hạn 2.000 Xu, ngày mới +5 Mạng, hết Mạng, ẩn/hiện app.
- **Bot bấm ngẫu nhiên** khoảng 16.000 thao tác (đập, kỹ năng, tạm dừng, nút quay lại, ẩn/hiện app, bấm nút bất kỳ, mở lại ván lưu, thắng ngay) trên 390×844, 360×640, 800×400: không lỗi, Mạng luôn 0–10, khiên 0–3, Xu ≤ 2.000/ngày, số gián và hiệu ứng trên sân không tăng mãi.
- **Độ mượt** (Chrome giả lập CPU chậm 4 lần, 390×844 @3x): 60 FPS khi chơi ở Dễ, Khó màn 75 (cúp điện), Nữ Hoàng, Sinh tồn. Chỉ khung hình đầu lúc dựng màn mất 100–220ms, khi đó popup giới thiệu đang che.
- **Giao diện:** 23 trạng thái màn hình ở 320×568, 360×640, 360×900, 375×667, 390×844, 412×915, 768×1024, 844×390, 1280×720.
- **Độ khó** (bot tự chơi 8–12 ván mỗi màn): Dễ, bot bấm nhanh (0,45 giây/cú) thắng gần hết, màn 99 khoảng 7/8; bot bấm vừa (0,6 giây/cú) qua đều tới khoảng màn 50. Khó, không dùng kỹ năng thì từ khoảng màn 65 gần như thua; trang bị máy lạnh, robot hút bụi, vợt điện thì màn 85–99 thắng khoảng 4–7/8, thêm hồi khiên thì qua được.

## Cần kiểm tra trên máy thật
- Độ mượt, rung, âm thanh, chia sẻ trên iOS và Android (webview thật).
- Chạm sát mép màn hình, vuốt lùi, nút Back Android, chuyển ứng dụng giữa trận.
- Máy có tai thỏ, thanh điều hướng, phóng chữ hệ thống, màn gập.
- Lưu tiến độ qua ngày, đổi tài khoản.
- Độ khó theo số liệu người chơi thật. Gián Mẹ đang dùng tạm hình Gián Cỏ phóng to, có thể vẽ hình riêng bằng ChatGPT sau.

## Sửa và đóng gói lại
- Sửa `src/game.html` (CSS, JS). Ảnh nằm trong `assets/*.webp`, phông trong `assets/*.woff`.
- Chạy `python3 src/build.py --repo` để nhúng ảnh, phông và tạo lại `app/index.html` (bản App) và `index.html` (bản test). Không có `--repo` thì script tạo `index.html` (bản App) và `demo/ban-test-co-nut-demo.html` như gói zip. Script chỉ dùng thư viện chuẩn của Python.
- Muốn đổi ảnh: thay file `.webp` cùng tên trong `assets/` rồi chạy lại script.

## Lịch sử phiên bản
- **V1–V6:** dựng game, trang chủ, tagline, 10 nền khu, kho vũ khí, Nữ Hoàng màn 100, Cài đặt và Công cụ thử game.
- **V7:** 9 trùm có cơ chế riêng, thêm Đàn gián, Gián Mẹ, Cúp điện, tim trong trận đổi thành khiên, kỷ lục chỉ ở Sinh tồn.
- **V8–V10:** chỉnh nhịp chơi theo góp ý. Bỏ giới hạn giờ, đập đủ gián là thắng, gián trốn mất khiên, Mưa Dép còn 5 chiếc dép mỗi màn 1 lần.
- **V11:** chốt V10 làm chế độ Dễ, thêm chế độ Khó 100 màn và hỗ trợ hồi khiên.
- **V12:** sửa lỗi mở lại ván lúc đang hỏi hồi khiên (khiên thành −1), lỗi Chơi lại sau phá đảo Dễ vào nhầm Khó, Sổ gián chưa tính Gián Mẹ ở Khó. Thanh thông tin chỉ cập nhật chữ thay vì dựng lại cả khối. Dọn JS không còn dùng và 58 quy tắc CSS thừa (so ảnh chụp trước/sau giống hệt).
