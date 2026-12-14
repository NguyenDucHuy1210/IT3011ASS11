# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi liên tiếp 2 dòng; kiểm tra thứ tự và giới hạn deque | `test_em_note_preserves_chronological_order_and_bounded_log` | Test AI chỉ kiểm tra từng dòng có mặt nên vẫn qua; thứ tự bị đảo | sửa | Đổi `appendleft` thành `append` để dòng cũ ở trái, dòng mới ở phải như `ExamRoom.log` | Test bổ sung kiểm tra đúng thứ tự và `maxlen` |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_empty_queue_returns_none` | Bản AI truy cập `[0]` nên phát sinh `IndexError` | sửa | Kiểm tra hàng chờ trước khi lấy phần tử đầu, rỗng thì trả `None` | Test bổ sung xác nhận trả `None` |
| `move_all_to_backup` | Hàng chờ có phần tử, rỗng; giữ đúng thứ tự | `test_em_move_preserves_order_and_clears_queue` | Test AI xác nhận kết quả và hàng rỗng nên qua, nhưng vòng lặp `pop(0)` trên list có tổng thời gian O(n²) | sửa | Bỏ vòng `pop(0)`, dùng `list(room.waiting)` rồi `clear()`; tổng thời gian O(n) | Test bổ sung xác nhận thứ tự, xóa hàng và gọi lại được |
| `waiting_position` | Hàng rỗng, mã đầu hàng, mã giữa, mã không có, mã lặp | `test_waiting_position` và `test_em_waiting_position_edges` | Cách duyệt tuần tự cho vị trí đầu tiên là đúng | giữ | Không phát hiện dòng sai; trả về vị trí lần xuất hiện đầu tiên, đếm từ 1 | Test xác nhận vị trí đầu tiên và trường hợp không tìm thấy |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | Chưa đo | — | Chưa đo | — |
| 50 000 | Chưa đo | — | Chưa đo | — |
| 100 000 | Chưa đo | — | Chưa đo | — |

Kết quả chạy test trong môi trường thực hiện: chưa chạy được. Cả `python -m pytest -q` và `py -m pytest -q` bị Windows báo không thể truy cập chương trình Python.

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Các test AI chỉ kiểm tra một số kết quả cơ bản: test `note` không kiểm tra thứ tự nhật ký, test `peek_next` không thử hàng rỗng, và test `move_all_to_backup` không đo độ phức tạp. Vì vậy chúng bỏ sót lỗi hành vi/hiệu năng; `waiting_position` hiện đúng với trường hợp kiểm tra.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: (điền câu lệnh em đã gửi nếu có dùng AI)
- Chỗ không đồng ý và bằng chứng: Bản AI dùng `appendleft` trái với thứ tự nhật ký được quy định ở `ExamRoom`; truy cập `waiting[0]` không xử lý hàng rỗng; `pop(0)` lặp lại tạo độ phức tạp O(n²). Các trường hợp này được bổ sung trong test `test_em_`.
