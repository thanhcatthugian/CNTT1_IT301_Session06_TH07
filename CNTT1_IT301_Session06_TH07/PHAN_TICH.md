# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi lượt tham gia (`add_turn`) | Mã người dùng (`str`, ép kiểu sang `int` từ `0` đến `999999`) | `Đã ghi lượt của <mã 6 chữ số>. Tổng <số lượt> lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` (khi nhập chữ, rỗng, số âm hoặc `> 999999`) |
| 2. Danh sách người chơi (`unique_v1` / `unique_v2`) | Chọn giải pháp `1` hoặc `2` (`str` $\rightarrow$ `int`) | `<số người> người chơi: <danh sách mã 6 chữ số cách nhau bởi ", ">` | `Lựa chọn không hợp lệ.` (khi nhập chữ hoặc số khác `1`, `2`) |
| 3. Số lượt của một người (`count_turns`) | Mã người dùng (`str`, ép kiểu sang `int` từ `0` đến `999999`) | `<mã 6 chữ số> đã lắc <số lượt> lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` (khi nhập chữ, rỗng hoặc ngoài khoảng `0..999999`) |
| 4. Đo so sánh hai giải pháp (`benchmark`) | Không yêu cầu nhập thêm (chạy trên `SIZES = (2000, 4000, 8000)`) | Bảng gồm `n | giải pháp 1 (ms) | giải pháp 2 (ms)` | Không có (dữ liệu tự sinh bằng `make_big_turns(n)`) |
| 5. Thoát | Chọn `5` ở menu chính (`str` $\rightarrow$ `int`) | `Đã khóa minigame. Tạm biệt!` | Khi nhập lựa chọn menu ngoài `1..5` hoặc nhập chữ: `Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
1. **Khởi tạo dữ liệu:** Gọi `turns = make_turns()` một lần duy nhất trước vòng lặp để lấy danh sách 8 lượt mẫu ban đầu và duy trì trạng thái cập nhật xuyên suốt phiên chạy.
2. **Vòng lặp menu (`while True`):** Hiển thị 5 chức năng của minigame Shopee Lắc Xu và nhận lựa chọn từ bàn phím qua `input()`.
3. **Điều hướng và bắt lỗi:**
   - Chuyển lựa chọn sang `int` và dùng `match decision:` gọi hàm xử lý tương ứng (`new_join`, `versions`, `own_plays`, `check_benchmark`).
   - Bọc thao tác ép kiểu và kiểm tra điều kiện trong `try...except ValueError` để in thông báo lỗi rõ ràng mà không làm sập chương trình.
4. **Kết thúc:** Khi người dùng chọn `5`, in câu thông báo khóa minigame và dùng `break` thoát khỏi vòng lặp.
## 3. Hai giải pháp

1. **Khởi tạo dữ liệu:** Gọi `turns = make_turns()` một lần duy nhất trước vòng lặp để lấy danh sách 8 lượt mẫu ban đầu và duy trì trạng thái cập nhật xuyên suốt phiên chạy.
2. **Vòng lặp menu (`while True`):** Hiển thị 5 chức năng của minigame Shopee Lắc Xu và nhận lựa chọn từ bàn phím qua `input()`.
3. **Điều hướng và bắt lỗi:**
   - Chuyển lựa chọn sang `int` và dùng `match decision:` gọi hàm xử lý tương ứng (`new_join`, `versions`, `own_plays`, `check_benchmark`).
   - Bọc thao tác ép kiểu và kiểm tra điều kiện trong `try...except ValueError` để in thông báo lỗi rõ ràng mà không làm sập chương trình.
4. **Kết thúc:** Khi người dùng chọn `5`, in câu thông báo khóa minigame và dùng `break` thoát khỏi vòng lặp.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ — chậm đi rất nhanh khi `n` tăng gấp đôi (thời gian tăng khoảng 4 lần) | $O(n \log n)$ — nhanh hơn rõ rệt khi `n` lớn; xử lý 300.000 lượt dưới 1 giây |
| Bộ nhớ phụ (getsizeof) | Chỉ cấp phát 1 `list` đầu ra `lst` kích thước $k$ người chơi duy nhất ($O(k)$) | Cần thêm `sorted_lst` chứa $n$ tuple `(mã, index)` và `lst` chứa $k$ tuple ($O(n)$) |
| Độ dễ đọc | Rất ngắn gọn (5 dòng), logic trực quan dễ hiểu ngay | Dài hơn, cần hiểu cách ghép tuple `(mã, index)` và đảo `(index, mã)` để giữ thứ tự gốc |
| Dễ bảo trì | Dễ sửa đổi nhưng khó tối ưu thêm nếu giữ cấu trúc `list` thuần | Tách bạch rõ 3 bước (gắn chỉ số – lọc trùng – khôi phục thứ tự), dễ kiểm thử độc lập |
| Phù hợp đợt 12.12 | Không phù hợp (lượng lượt lắc xu lớn sẽ gây treo/quá thời gian phản hồi) | Phù hợp (đáp ứng tốt lưu lượng hàng trăm nghìn lượt tham gia trong thời gian ngắn) |

Phiên bản Python, máy đo: Python 3.11, Win 10

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 44.277| 3.946|
| 4.000 | 147.872| 32.578|
| 8.000 | 666.234| 28.77|

Lựa chọn và lý do:Chọn **Giải pháp 2 (`unique_v2`)** cho hệ thống thực tế vì trong các sự kiện cao điểm như đợt sale 12.12, số lượt lắc xu tăng lên hàng trăm nghìn lượt; thuật toán $O(n \log n)$ đảm bảo thời gian xử lý dưới 1 giây trong khi vẫn giữ đúng thứ tự người chơi và tuân thủ ràng buộc không dùng `dict`, `set`.
