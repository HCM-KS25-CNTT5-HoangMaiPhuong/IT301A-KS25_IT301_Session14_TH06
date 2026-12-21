# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Chọn `1` | Danh sách dạng `SRM0101 x2, TONER22 x1` theo thứ tự thêm khóa. | Giỏ rỗng in `Giỏ hàng trống.`. |
| 2. Thêm sản phẩm | Chuỗi `SKU xSỐ`, SKU gồm 4–10 chữ cái ASCII hoặc chữ số, số lượng 1–50. | `srm0101 x3` cộng 3 vào SKU `SRM0101` tại vị trí cũ và in `Giỏ có SRM0101 x5.`. SKU mới đứng cuối. | Dòng rỗng, thiếu `x`, SKU ngắn hoặc có ký tự lạ, lượng 0, 51 hay thập phân đều báo `Dòng sản phẩm sai dạng: <dòng>`. Tổng vượt 50 báo `Mỗi sản phẩm tối đa 50 cái: <SKU>` và giữ nguyên lượng cũ. |
| 3. Bỏ sản phẩm | SKU, ví dụ ` toner22 `. | Xóa toàn bộ mục `TONER22` và in số lượng đã bỏ. | SKU vắng mặt báo `Giỏ không có <SKU>`. |
| 4. Dán nhiều dòng | Các dòng `SKU xSỐ` phân cách bằng `;`. | In số dòng đã gộp và số SKU trong giỏ. SKU mới vào theo thứ tự xuất hiện lần đầu trong lô. | Dòng sai, dòng rỗng hoặc tổng của một SKU vượt 50 đều hủy cả lô. Lỗi đầu tiên được hiển thị. |
| 5. Đo bộ nhớ | Chọn `5`. Dữ liệu đo có 1.000, 10.000 và 100.000 SKU khác nhau. | In bảng số byte của các vùng chứa list, set và dict. | Các cỡ mẫu được ấn định trong chương trình. |
| 6. Thoát | Chọn `6`. | In `Đã lưu giỏ hàng. Tạm biệt!` theo kịch bản đề rồi thoát. | Giỏ thuộc phiên CLI hiện tại. Kịch bản dùng dữ liệu mẫu mỗi lần chạy. |

Lựa chọn ngoài `1`–`6` có thông báo riêng và quay lại menu. Khi hàm nghiệp vụ báo lỗi, menu in thông báo kèm tiền tố `Lỗi:` và tiếp tục nhận lệnh.

## 2. Luồng chương trình

1. Tạo dict giỏ mẫu với hai SKU và in menu.
2. Đọc lựa chọn. Đối với thao tác sửa giỏ, đọc chuỗi nhập và gọi hàm nghiệp vụ. Chuẩn hóa SKU về chữ hoa trước khi tra khóa. Đọc kết quả trả về để in thông báo.
3. Với lô nhiều dòng, tách theo dấu chấm phẩy. Đọc từng dòng và tính số lượng sau khi cộng bằng dict tạm. Dòng lặp lấy số lượng đã tính trong dict tạm, hoặc lấy số lượng hiện tại của giỏ nếu đây là lần đầu SKU xuất hiện trong lô. Nếu tất cả dòng hợp lệ, cập nhật giỏ một lần.
4. Quay lại menu sau mỗi thao tác. Lựa chọn `6` kết thúc vòng lặp.

## 3. Số đo bộ nhớ trên máy của bạn

Đo trên Windows 64 bit với Python 3.13.7 bằng `sys.getsizeof`. Mỗi dòng dùng cùng nhóm SKU. Số byte chỉ tính bản thân vùng chứa. Các đối tượng chuỗi SKU và giá trị được tham chiếu không nằm trong phép đo.

| n | list (byte) | set (byte) | dict (byte) | set / list | dict / list |
|---:|---:|---:|---:|---:|---:|
| 1.000 | 8.856 | 32.984 | 26.032 | 3,72 lần | 2,94 lần |
| 10.000 | 85.176 | 524.504 | 207.616 | 6,16 lần | 2,44 lần |
| 100.000 | 800.984 | 4.194.520 | 3.844.864 | 5,24 lần | 4,80 lần |

## 4. Dict so với list các cặp

Với `n` SKU hiện có, list các cặp cần dò tối đa `n` vị trí để tìm SKU trùng rồi mới ghi số lượng. Mỗi lần thêm có thời gian O(n) trong trường hợp xấu. Dict lấy và ghi theo khóa trong O(1) trung bình, tính riêng thao tác trên vùng chứa. Python giữ thứ tự chèn khóa và cập nhật khóa cũ tại chỗ. Nếu xóa một SKU rồi thêm lại, lần chèn mới đặt SKU ở cuối.

Đọc dòng thêm tốn O(L) để xử lý chuỗi dài `L`. Xem giỏ duyệt O(n) mục. Với `m` dòng dán, tính tổng tốn O(m) trung bình sau khi đọc dữ liệu và cần dict tạm với O(u) mục cho `u` SKU khác nhau trong lô.

## 5. Đánh đổi bộ nhớ và tốc độ

Ở cỡ 100.000 SKU, dict của phép đo chiếm thêm 3.043.880 byte so với list. Khoản bộ nhớ này hợp lý với giỏ sỉ thường xuyên cập nhật vì bỏ được lượt dò toàn bộ giỏ. Set cũng tra SKU nhanh nhưng chỉ lưu sự hiện diện. Dict lưu luôn số lượng và thứ tự cần để in giỏ.

Một lần đo 100.000 lượt thêm trên 20.000 SKU mất khoảng 0,102 giây trên môi trường thử nghiệm. Bộ kiểm tra gốc `python kiem_tra.py` đạt 5/5 mục, gồm kiểm tra thời gian dưới 2 giây và kịch bản CLI.
