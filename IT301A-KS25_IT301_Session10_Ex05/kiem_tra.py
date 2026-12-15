import subprocess
import sys
import unittest

from thanh_toan import (
    make_queue, LinkedQueue, PaymentQueue, PaymentRequest,
    send_request, process_requests, validate_phone, validate_amount,
    validate_k, benchmark_queue
)


class TestThanhToan(unittest.TestCase):
    def test_du_lieu_mau(self):
        queue = make_queue()
        self.assertEqual(len(queue), 4)
        self.assertEqual(queue.requests[0].code, "YC00001")
        self.assertEqual(queue.requests[-1].code, "YC00004")

    def test_gui_yeu_cau_hop_le(self):
        queue = make_queue()
        ok, message = send_request(queue, "0977123456", 300000)
        self.assertTrue(ok)
        self.assertIn("YC00005", message)
        self.assertEqual(len(queue), 5)

    def test_du_lieu_sai(self):
        queue = make_queue()
        self.assertFalse(send_request(queue, "977123456", 1000)[0])
        self.assertFalse(send_request(queue, "0977123456", 999)[0])
        self.assertFalse(send_request(queue, "0977123456", 50000001)[0])
        self.assertFalse(validate_phone("1234567890"))
        self.assertFalse(validate_amount(1000.5))
        self.assertFalse(validate_k(0))
        self.assertFalse(validate_k("2"))

    def test_xu_ly_dung_thu_tu_va_k_lon(self):
        queue = make_queue()
        processed, error = process_requests(queue, 10)
        self.assertIsNone(error)
        self.assertEqual([item.code for item in processed],
                         ["YC00001", "YC00002", "YC00003", "YC00004"])
        self.assertEqual(len(queue), 0)

    def test_hang_trong_va_k_sai(self):
        queue = PaymentQueue()
        processed, error = process_requests(queue, 2)
        self.assertEqual(processed, [])
        self.assertIn("trống", error)
        processed, error = process_requests(queue, -1)
        self.assertIsNone(processed)
        self.assertIn("số nguyên dương", error)

    def test_linked_queue(self):
        queue = LinkedQueue()
        queue.enqueue("A")
        queue.enqueue("B")
        self.assertEqual(queue.dequeue(), "A")
        self.assertEqual(queue.dequeue(), "B")
        self.assertIsNone(queue.dequeue())
        self.assertTrue(queue.is_empty())
        queue.enqueue("C")
        self.assertEqual(queue.dequeue(), "C")

    def test_benchmark(self):
        rows, list_memory, deque_memory = benchmark_queue((100, 200))
        self.assertEqual([row[0] for row in rows], [100, 200])
        self.assertGreater(list_memory, 0)
        self.assertGreater(deque_memory, 0)

    def test_chay_menu(self):
        # Bao gồm xem, gửi hợp lệ, gửi sai, xử lý k sai, xử lý hàng,
        # menu không hợp lệ và thoát.
        inputs = "\n".join([
            "1",
            "2", "0977123456", "300000",
            "2", "977123456", "1000",
            "2", "0977123456", "999",
            "3", "abc",
            "3", "10",
            "9",
            "5",
            ""
        ])
        result = subprocess.run(
            [sys.executable, "-S", "main.py"],
            input=inputs,
            text=True,
            capture_output=True,
            timeout=30
        )
        output = result.stdout
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("YC00001 | 0901112223 | 150.000đ", output)
        self.assertIn("Đã nhận YC00005: 300.000đ.", output)
        self.assertIn("Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0", output)
        self.assertIn("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000", output)
        self.assertIn("Lỗi: k phải là số nguyên dương", output)
        self.assertIn("Lỗi: Vui lòng chọn chức năng từ 1 đến 5", output)
        self.assertIn("Đã thoát chương trình.", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
