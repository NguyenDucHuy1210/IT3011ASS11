from collections import deque
from dataclasses import dataclass
import sys
import time


@dataclass
class PaymentRequest:
    code: str
    phone: str
    amount: int


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def dequeue(self):
        if self.head is None:
            return None
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        return value

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self.size

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


class PaymentQueue:
    def __init__(self):
        self.requests = deque()

    def enqueue(self, request):
        self.requests.append(request)

    def dequeue(self):
        if not self.requests:
            return None
        return self.requests.popleft()

    def __len__(self):
        return len(self.requests)

    def is_empty(self):
        return len(self.requests) == 0


def money(amount):
    return f"{amount:,.0f}".replace(",", ".") + "đ"


def make_queue():
    queue = PaymentQueue()
    samples = [
        ("0901112223", 150000),
        ("0934556677", 2500000),
        ("0987001122", 45000),
        ("0909090909", 800000),
    ]
    for index, item in enumerate(samples, start=1):
        queue.enqueue(PaymentRequest(f"YC{index:05d}", item[0], item[1]))
    return queue


def validate_phone(phone):
    return (
        isinstance(phone, str)
        and len(phone) == 10
        and phone.isdigit()
        and phone[0] == "0"
    )


def validate_amount(amount):
    return type(amount) is int and 1000 <= amount <= 50000000


def validate_k(k):
    return type(k) is int and k > 0


def format_request(request):
    return f"{request.code} | {request.phone} | {money(request.amount)}"


def view_queue(queue):
    return [format_request(request) for request in queue.requests]


def send_request(queue, phone, amount):
    if not validate_phone(phone):
        return False, "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
    if not validate_amount(amount):
        return False, "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000"

    next_number = 1
    for request in queue.requests:
        number = int(request.code[2:])
        if number >= next_number:
            next_number = number + 1

    request = PaymentRequest(f"YC{next_number:05d}", phone, amount)
    queue.enqueue(request)
    return True, f"Đã nhận {request.code}: {money(amount)}."


def process_requests(queue, k):
    if not validate_k(k):
        return None, "Lỗi: k phải là số nguyên dương"

    processed = []
    if queue.is_empty():
        return processed, "Lỗi: Hàng đợi đang trống"

    for _ in range(k):
        request = queue.dequeue()
        if request is None:
            break
        processed.append(request)

    return processed, None


def benchmark_queue(sizes=(20000, 40000, 80000)):
    """Chỉ tính thời gian lấy hết phần tử; tạo dữ liệu nằm ngoài vùng đo."""
    rows = []
    for n in sizes:
        values = list(range(n))

        list_queue = values.copy()
        linked_queue = LinkedQueue()
        deque_queue = deque(values)

        for value in values:
            linked_queue.enqueue(value)

        start = time.perf_counter()
        while list_queue:
            list_queue.pop(0)
        list_ms = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        while not linked_queue.is_empty():
            linked_queue.dequeue()
        linked_ms = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        while deque_queue:
            deque_queue.popleft()
        deque_ms = (time.perf_counter() - start) * 1000

        rows.append((n, list_ms, linked_ms, deque_ms))

    # Tạo hai cấu trúc 80.000 phần tử trước khi đo bộ nhớ.
    values = list(range(80000))
    list_memory = sys.getsizeof(values)
    deque_memory = sys.getsizeof(deque(values))
    return rows, list_memory, deque_memory
