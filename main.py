"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def print_shows(rows):
    """In danh sách suất chiếu."""
    for show in rows:
        if show[3] == 0:
            seats_label = "Hết vé"
        else:
            seats_label = f"{show[3]} ghế trống"
        print(f"{show[0]} | {show[2]} | {show[1]} | {seats_label}")


def view_shows(shows):
    """Chức năng 1: menu phụ, xếp và in lịch."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    sort_choice = input("Xếp theo (1-2): ").strip()
    if sort_choice == "1":
        mode = "gio"
    elif sort_choice == "2":
        mode = "ghe"
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return
    rows, pass_count = sort_shows(shows, mode)
    print_shows(rows)
    print(f"(xếp xong sau {pass_count} lượt)")


def input_show(shows):
    """Chức năng 2: nhập và thêm suất."""
    code = input("Mã suất: ")
    film = input("Tên phim: ")
    time_text = input("Giờ chiếu (HH:MM): ")
    seats_text = input("Số ghế trống: ")
    try:
        show_code = add_show(shows, code, film, time_text, seats_text)
        print(f"Đã thêm suất {show_code}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def input_booking(shows):
    """Chức năng 3: nhập và đặt vé."""
    code = input("Mã suất: ")
    qty_text = input("Số vé: ")
    try:
        seats_left = book(shows, code, qty_text)
        print(f"Đặt vé thành công. Còn {seats_left} ghế")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            view_shows(shows)
        elif choice == "2":
            input_show(shows)
        elif choice == "3":
            input_booking(shows)
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
