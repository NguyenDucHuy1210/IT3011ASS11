from thanh_toan import (
    make_queue, money, view_queue, send_request,
    process_requests, benchmark_queue
)


def print_menu():
    print("\n===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def read_integer(message):
    try:
        return int(input(message).strip())
    except ValueError:
        return None


def main():
    queue = make_queue()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for line in view_queue(queue):
                print(line)
            print(f"Đang chờ: {len(queue)} yêu cầu")

        elif choice == "2":
            phone = input("Số điện thoại: ").strip()
            raw_amount = input("Số tiền: ").strip()
            try:
                amount = int(raw_amount)
            except ValueError:
                amount = None

            if amount is None:
                print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000")
            else:
                success, message = send_request(queue, phone, amount)
                print(message)

        elif choice == "3":
            raw_k = input("Số yêu cầu cần xử lý (k): ").strip()
            try:
                k = int(raw_k)
            except ValueError:
                k = None

            processed, error = process_requests(queue, k)
            if error:
                print(error)
            else:
                for request in processed:
                    print(f"Đã xử lý {request.code} | {request.phone} | {money(request.amount)}")
                print(f"Đã xử lý: {len(processed)} yêu cầu")

        elif choice == "4":
            rows, list_memory, deque_memory = benchmark_queue()
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, list_ms, linked_ms, deque_ms in rows:
                print(f"{n} | {list_ms:.1f} | {linked_ms:.1f} | {deque_ms:.1f}")
            print(f"80000 phần tử: list {list_memory} byte, deque {deque_memory} byte")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()
