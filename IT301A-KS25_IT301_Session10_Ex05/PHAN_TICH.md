# Phân tích lỗi: chồng phiếu xuất kho cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần push; head sau lần pop đầu

Sau khi gọi `push("PX01")`, `push("PX02")`, `push("PX03")`:

```text
head
 |
PX03 -> PX02 -> PX01 -> None     (_size = 3)
```

* **Sau lần `pop()` đầu tiên của mã hiện tại:** Vì `pop()` chỉ đọc `value = self.head.value` rồi trả về ngay mà không dời `self.head` (cũng không giảm `self._size`), nên `self.head` **vẫn trỏ tới nút `PX03`**.
* **Vì sao lần `pop()` tiếp theo vẫn ra `PX03`?** Do `self.head` chưa bị chuyển sang nút thứ hai (`PX02`), mọi lần `pop()` sau đó đều đọc lại đúng `self.head.value` là `"PX03"`, và `_size` vẫn giữ nguyên là `3`.

## 2. Sửa pop; thứ tự các dòng

```python
def pop(self):
    if self.head is None:
        raise IndexError("ngăn xếp rỗng")
    value = self.head.value
    self.head = self.head.next
    self._size -= 1
    return value
```

* **Các dòng thêm vào và thứ tự:**
  1. Kiểm tra rỗng (`if self.head is None: raise IndexError("ngăn xếp rỗng")`).
  2. Đọc giá trị ở đỉnh: `value = self.head.value`.
  3. Chuyển đỉnh sang nút tiếp theo: `self.head = self.head.next`.
  4. Giảm số lượng phiếu: `self._size -= 1`.
  5. Trả về `value`.
* **Nếu đổi thứ tự "đọc giá trị" và "chuyển `head`":** Nếu chuyển `self.head = self.head.next` trước rồi mới đọc `self.head.value`, hàm sẽ đọc nhầm giá trị của nút đứng sau (`PX02`), hoặc gây lỗi `AttributeError: 'NoneType' object has no attribute 'value'` khi lấy nút cuối cùng (lúc đó `self.head` đã trở thành `None`).

## 3. Nút PX03 cũ sau khi sửa

* Sau khi `self.head` chuyển sang `PX02`, **không còn bất kỳ biến hay con trỏ nào khác trong `SlipStack` tham chiếu tới nút `PX03` cũ nữa**.
* Bộ quản lý bộ nhớ (*garbage collector* / đếm tham chiếu) của Python sẽ tự động thu hồi vùng nhớ của nút `PX03` cũ đó.

## 4. peek trả None

* **Vì sao `peek()` trả `None` là sai đặc tả?** Đặc tả quy định rõ khi ngăn xếp rỗng, cả `pop()` và `peek()` đều phải báo **`IndexError("ngăn xếp rỗng")`**.
* **Tình huống `None` gây lỗi ở màn hình quầy:** Nếu giao diện quầy gọi `code = slips.peek()` rồi nối chuỗi hiển thị `"Phiếu tiếp theo: " + code` hoặc chuẩn hóa `code.strip()`, khi chồng rỗng giá trị `None` sẽ gây sập ứng dụng với `TypeError` / `AttributeError`, hoặc hiển thị nhầm `"trên cùng: None"` làm nhân viên tưởng có phiếu mã `"None"`.

## 5. Big-O; vì sao cần _size

| Thao tác | Big-O | Giải thích |
|---|---|---|
| `push` | $O(1)$ | Tạo nút mới trỏ vào `head` cũ và cập nhật `head`, tăng `_size` |
| `pop` | $O(1)$ | Đọc `head.value`, chuyển `head = head.next`, giảm `_size` |
| `peek` | $O(1)$ | Chỉ đọc `head.value` |
| `size` | $O(1)$ | Trả về trực tiếp giá trị thuộc tính `self._size` |

* **Vì sao cần `_size` thay vì đếm nút?** Nếu không lưu `_size`, mỗi lần gọi `size()` để cập nhật màn hình quầy sẽ phải duyệt từ `head` tới `None` tốn $O(n)$, làm chậm hệ thống khi chồng phiếu lớn; dùng `_size` giúp `size()` luôn đạt $O(1)$.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Chồng 1 phiếu: `s = make("PX01"); s.pop()` | Trả `"PX01"`, `s.is_empty() == True`, `s.size() == 0` | `"PX01"`, `True`, `0` (đạt) |
| `pop` trên chồng rỗng: `SlipStack().pop()` | Ném `IndexError("ngăn xếp rỗng")` | Ném đúng `IndexError("ngăn xếp rỗng")` (đạt) |
| `push` sau khi `pop` hết: `s = make("PX01"); s.pop(); s.push("PX09")` | `s.peek() == "PX09"`, `s.size() == 1`, `s.is_empty() == False` | `"PX09"`, `1`, `False` (đạt) |
| `peek` hai lần liên tiếp: `s = make("PX01", "PX02"); s.peek(); s.peek()` | Cả hai lần trả `"PX02"`, `s.size() == 2` (không làm mất phiếu) | `"PX02"`, `"PX02"`, `2` (đạt) |

## 7. So sánh SlipStack với ArrayStack (list, đỉnh ở cuối)

| Tiêu chí | `SlipStack` (chuỗi nút, đỉnh ở `head`) | `ArrayStack` (`list` Python, đỉnh ở cuối) |
|---|---|---|
| **Big-O `push` / `pop`** | $O(1)$ **tuyệt đối** trong mọi trường hợp | $O(1)$ **khấu hao** (đôi lúc tốn $O(n)$ khi mảng động cấp phát gấp đôi và sao chép) |
| **Big-O `peek` / `size`** | $O(1)$ | $O(1)$ |
| **Bộ nhớ thêm** | Mỗi phần tử là một `Node` tốn thêm **1 con trỏ `next`** (và phần đầu đối tượng `Node`), nhưng cấp phát vừa đúng $n$ nút, không dư ô trống | Không cần con trỏ `next` cho từng phần tử, lưu liên tiếp nên gọn hơn trên mỗi phần tử; nhưng thường dư ô đệm trống (`capacity - size`) sau khi gấp đôi |
