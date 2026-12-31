"""Chương trình menu dòng lệnh xem khung giờ đông chuyến của Be. Chạy: python main.py"""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Có sẵn. Khung bắt đầu ở giờ start, dài k giờ -> "17h-19h" (giờ đầu và giờ cuối của khung)."""
    return "%dh-%dh" % (start, start + k - 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    trips = make_trips()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Xem số chuyến từng giờ
            for hour in range(len(trips)):
                print("%dh: %d chuyến" % (hour, trips[hour]))
            print("Có %d giờ" % len(trips))
        elif choice == "2":
            # Khung giờ đông nhất
            try:
                k = check_window(input("Số giờ của khung: "), len(trips))
                result = busiest(trips, k)
                print("Đông nhất: %s, %d chuyến" % (span(result[0], k), result[1]))
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "3":
            # Khung giờ vắng nhất
            try:
                k = check_window(input("Số giờ của khung: "), len(trips))
                result = quietest(trips, k)
                print("Vắng nhất: %s, %d chuyến" % (span(result[0], k), result[1]))
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "4":
            # Trung bình trượt
            try:
                k = check_window(input("Số giờ của khung: "), len(trips))
                avg_list = moving_average(trips, k)
                values = " ".join("%.1f" % value for value in avg_list)
                print("Trung bình trượt %d giờ (%d khung): %s" % (k, len(avg_list), values))
            except ValueError as error:
                print("Lỗi:", error)
        elif choice == "5":
            # Thoát chương trình
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
