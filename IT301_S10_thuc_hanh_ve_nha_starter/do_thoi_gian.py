"""So sánh move_all_to_backup cũ (pop đầu list) với cách tuyến tính.

Chạy: python do_thoi_gian.py
Mỗi phép đo chạy một lần trên hàng chờ mới; in thời gian trung vị của 3 lượt.
"""
from collections import deque
from statistics import median
from timeit import repeat


def move_all_ai(waiting):
    queue = list(waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    waiting.clear()
    return moved


def move_all_fixed(waiting):
    moved = list(waiting)
    waiting.clear()
    return moved


def measure(function, n):
    samples = repeat(
        lambda: function(deque(range(n))),
        number=1,
        repeat=3,
    )
    return median(samples) * 1000


if __name__ == "__main__":
    print("n,bản AI (ms),bản sửa (ms),tỉ lệ AI/sửa")
    for size in (25_000, 50_000, 100_000):
        ai_ms = measure(move_all_ai, size)
        fixed_ms = measure(move_all_fixed, size)
        print(f"{size},{ai_ms:.3f},{fixed_ms:.3f},{ai_ms / fixed_ms:.2f}x")
