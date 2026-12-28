"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            if not passengers:
                print("Không còn khách chờ")
                continue
            ordered = boarding_order(passengers)
            print("\n===== THỨ TỰ LÊN MÁY BAY =====")
            for index, passenger in enumerate(ordered, start=1):
                ticket, group, seat = passenger
                print(f"{index}. {ticket} | {group} | Ghế {seat}")
        elif choice == "2":
            ticket = input("Nhập mã vé: ")
            group = input(
                "Nhập nhóm (Hỗ trợ đặc biệt/SkyBoss/Thường): "
            )
            seat = input("Nhập ghế: ")
            try:
                ticket_code = check_in(
                    passengers,
                    ticket,
                    group,
                    seat
                )
                print(f"Check-in thành công: {ticket_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            if not passengers:
                print("Không còn khách chờ")
                continue
            k_text = input(
                f"Nhập số khách cần mời (1-{len(passengers)}): "
            )
            try:
                invited_codes = board(passengers, k_text)
                print("Mời lên máy bay: " + ", ".join(invited_codes))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1-4.")


if __name__ == "__main__":
    main()
