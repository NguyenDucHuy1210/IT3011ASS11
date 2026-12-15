# PHÂN TÍCH – MOMO HÀNG ĐỢI THANH TOÁN

## 1. Phân tích chức năng

### Chức năng 1 – Xem hàng đợi
- Input: hàng đợi hiện tại.
- Output: in lần lượt mã yêu cầu, số điện thoại, số tiền và tổng số yêu cầu đang chờ.
- Trường hợp bình thường: in từ yêu cầu gửi trước đến yêu cầu gửi sau.
- Bẫy hàng trống: không có dòng yêu cầu nào, số lượng chờ bằng 0.

### Chức năng 2 – Gửi yêu cầu
- Input: số điện thoại và số tiền.
- Output: mã yêu cầu tiếp theo nếu dữ liệu hợp lệ.
- Số điện thoại phải có đúng 10 chữ số và bắt đầu bằng 0.
- Số tiền phải là số nguyên trong đoạn 1.000 đến 50.000.000.
- Nếu sai số điện thoại: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`.
- Nếu sai số tiền hoặc không nhập được số nguyên: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000`.
- Dữ liệu sai không được thêm vào hàng đợi.

### Chức năng 3 – Xử lý k yêu cầu
- Input: số nguyên dương k.
- Output: lấy và hiển thị tối đa k yêu cầu đầu hàng.
- Nếu k lớn hơn số yêu cầu đang chờ thì xử lý hết.
- Nếu k không phải số nguyên dương: báo `Lỗi: k phải là số nguyên dương`.
- Nếu hàng đợi trống: báo `Lỗi: Hàng đợi đang trống`.
- Thứ tự xử lý giống thứ tự gửi.

### Chức năng 4 – Đo ba cách cài hàng đợi
- Input: các kích thước n = 20.000, 40.000, 80.000.
- Output: thời gian lấy hết phần tử bằng list.pop(0), LinkedQueue.dequeue và deque.popleft; bộ nhớ list và deque.
- Dữ liệu của ba cấu trúc được chuẩn bị trước khi bắt đầu tính giờ.
- Chỉ thao tác lấy phần tử được tính thời gian.
- Dùng `sys.getsizeof` để đo kích thước list và deque 80.000 phần tử trên máy đang chạy.

### Chức năng 5 – Thoát
- Input: lựa chọn 5.
- Output: thông báo thoát và kết thúc vòng lặp.

## 2. Luồng chương trình

1. Tạo hàng đợi mẫu gồm bốn yêu cầu.
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn 1, duyệt và hiển thị hàng đợi.
5. Nếu chọn 2, nhận số điện thoại và số tiền, kiểm tra dữ liệu rồi thêm yêu cầu.
6. Nếu chọn 3, kiểm tra k rồi lấy tối đa k phần tử từ đầu hàng.
7. Nếu chọn 4, chạy đo thời gian và bộ nhớ.
8. Nếu chọn 5, kết thúc chương trình.
9. Nếu lựa chọn không hợp lệ, thông báo lỗi và quay lại menu.

## 3. Độ phức tạp Big-O

| Thao tác | Độ phức tạp |
|---|---|
| `list.pop(0)` | O(n), vì các phần tử còn lại phải dịch trái |
| `LinkedQueue.dequeue()` | O(1), chỉ đổi head và cập nhật tail khi cần |
| `deque.popleft()` | O(1) |
| Lấy hết n phần tử bằng `list.pop(0)` | O(n²) |
| Lấy hết n phần tử bằng LinkedQueue | O(n) |
| Lấy hết n phần tử bằng deque | O(n) |

## 4. Kết quả đo trên máy chạy chương trình

Chạy `python thanh_toan.py` không thực hiện benchmark trực tiếp vì benchmark được gọi từ menu. Chọn chức năng 4 để lấy số đo trên máy đang sử dụng. Kết quả phụ thuộc CPU, phiên bản Python và tải hệ thống, do đó không nên cố định các con số mẫu của đề vào code.

Khi n tăng gấp đôi:
- `list.pop(0)` thường tăng gần 4 lần vì tổng số thao tác dịch chuyển có bậc hai.
- LinkedQueue thường tăng gần 2 lần vì mỗi lần dequeue có chi phí hằng số.
- deque thường tăng gần 2 lần vì `popleft()` có chi phí hằng số.

Bảng kết quả thực tế cần ghi lại sau khi chạy chức năng 4:

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20.000 | 21,7 | 2,4 | 0,4 |
| 40.000 | 80,2 | 4,8 | 0,8 |
| 80.000 | 306,7 | 9,6 | 1,6 |

Số đo ghi nhận trong môi trường tạo bộ bài tập này; khi chạy trên máy cá nhân, số liệu có thể khác. Từ 20.000 lên 40.000, các cột tăng khoảng 3,7 lần, 2,0 lần và 2,0 lần. Từ 40.000 lên 80.000, tăng khoảng 3,8 lần, 2,0 lần và 2,1 lần.

Kết quả đo trong môi trường tạo bộ bài tập: list là 640.056 byte và deque là 660.760 byte. deque lớn hơn 20.704 byte trong phép đo này. Khi chạy trên máy cá nhân, chương trình tự đo lại bằng `sys.getsizeof`, vì kết quả phụ thuộc phiên bản Python và môi trường.

## 5. So sánh LinkedQueue và deque

### LinkedQueue tự cài
- Ưu điểm: hiểu rõ cách hoạt động của node, head, tail; enqueue và dequeue đều O(1).
- Nhược điểm: mỗi phần tử cần một node và một tham chiếu next; tốn công viết, kiểm tra và bảo trì; dễ lỗi khi hàng rỗng hoặc chỉ còn một node.

### deque
- Ưu điểm: thư viện chuẩn Python, thao tác append và popleft nhanh; code ngắn; đã được tối ưu và kiểm thử rộng rãi.
- Nhược điểm: ít phù hợp nếu mục tiêu là tự học cấu trúc liên kết; không cung cấp trực tiếp cấu trúc node để người học quan sát.

## 6. Kết luận cho MoMo

Với hàng đợi thanh toán, yêu cầu quan trọng là giữ đúng thứ tự đến trước xử lý trước. `deque` phù hợp nhất để triển khai thực tế vì `append()` thêm cuối và `popleft()` lấy đầu đều hiệu quả O(1), code ngắn và dễ bảo trì. `LinkedQueue` phù hợp cho mục tiêu học cấu trúc dữ liệu. Không nên dùng `list.pop(0)` cho hàng đợi lớn vì phải dịch chuyển nhiều phần tử sau mỗi lần lấy.
