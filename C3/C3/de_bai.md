## C3. Trang lớp vẽ cuối tuần của nhà văn hóa

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: bộ chọn thẻ, lớp, nhóm bộ chọn, bộ chọn hậu duệ; không định kiểu bằng id (Lesson 03)

**Bối cảnh.** Nhà văn hóa khu Cây Gạo mở lớp vẽ Bút Chì Màu cho thiếu nhi. Phụ huynh hay hỏi lại học phí vì dòng này lẫn giữa các dòng khác. Cô Thảo muốn học phí nổi bật, thanh điều hướng gọn, còn liên kết tới bản nội quy trong bài vẫn trông như liên kết thường để phụ huynh nhận ra.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm lớp `fee` cho ba dòng học phí trong `index.html`; viết các quy tắc trong `css/style.css` đúng bộ chọn ở bảng. Dòng liên hệ có sẵn `id` cho liên kết trong trang, nhưng không chọn nó bằng id.

| Bộ chọn | Hiển thị cần có |
|---|---|
| `h1, h2, h3` (một quy tắc) | Phông Tahoma, dự phòng là họ chung không chân; màu `#22577a` |
| `nav a` | Đậm 700; màu `#22577a`; không gạch chân |
| `.fee` | Đậm 700; màu `#a33d1f` |
| `footer p` | Cỡ 14 px; màu `#555555` |

Tệp phát: `C3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Hai tệp đã sửa. Ngăn Computed:

| Phần tử | Kiểu tính toán |
|---|---|
| Ba dòng học phí | `color: rgb(163, 61, 31)`, `font-weight: 700` |
| Liên kết "bản đầy đủ của nội quy" | Giữ mặc định: `color: rgb(0, 0, 238)`, có gạch chân, `font-weight: 400` |

Lưu ý: số `rgb(0, 0, 238)` là màu liên kết chưa bấm. Sau khi bạn bấm vào liên kết (trình duyệt nhớ là đã xem), nó hiện màu tím mặc định `rgb(85, 26, 139)`; đó là kiểu `:visited` của trình duyệt, không phải lỗi CSS của bạn. Hãy đo màu khi liên kết còn ở trạng thái chưa bấm, hoặc mở trang trong cửa sổ ẩn danh.

**Tự kiểm.** Trong thư mục `C3`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
