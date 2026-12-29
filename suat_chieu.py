"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    error_message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError(error_message)
    hour_text = time_text[:2]
    minute_text = time_text[3:]
    if not hour_text.isdecimal() or not minute_text.isdecimal():
        raise ValueError(error_message)
    if int(hour_text) < 8 or int(hour_text) > 23 or int(minute_text) > 59:
        raise ValueError(error_message)
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    show_code = code.strip().upper()
    for show in shows:
        if show[0].upper() == show_code:
            return show
    raise ValueError(f"Không có suất {show_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = code.strip().upper()
    # Mã không được trống và không được trùng
    is_taken = False
    for show in shows:
        if show[0].upper() == show_code:
            is_taken = True
    if show_code == "" or is_taken:
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")

    film_name = film.strip()
    if film_name == "":
        raise ValueError("Tên phim không được để trống")

    show_time = check_time(time_text)

    seats_value = seats_text.strip()
    if not seats_value.isdecimal() or int(seats_value) > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    # Chỉ thêm khi mọi dữ liệu đều hợp lệ
    shows.append([show_code, film_name, show_time, int(seats_value)])
    return show_code


def is_earlier(first_show, second_show):
    """True nếu first_show đứng trước khi xếp theo giờ tăng dần, cùng giờ thì theo mã."""
    if first_show[2] != second_show[2]:
        return first_show[2] < second_show[2]
    return first_show[0] < second_show[0]


def has_more_seats(first_show, second_show):
    """True nếu first_show đứng trước khi xếp theo ghế trống giảm dần, cùng số ghế thì theo mã."""
    if first_show[3] != second_show[3]:
        return first_show[3] > second_show[3]
    return first_show[0] < second_show[0]


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = shows[:]  # bản chép, không đổi lịch gốc
    pass_count = 0
    end_index = len(rows) - 1
    is_swapped = len(rows) > 0
    while is_swapped:
        is_swapped = False
        pass_count += 1
        for index in range(end_index):
            if mode == "gio":
                is_wrong_order = is_earlier(rows[index + 1], rows[index])
            else:
                is_wrong_order = has_more_seats(rows[index + 1], rows[index])
            if is_wrong_order:
                rows[index], rows[index + 1] = rows[index + 1], rows[index]
                is_swapped = True
        end_index -= 1  # phần tử cuối đã đúng chỗ
    return rows, pass_count


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty_value = qty_text.strip()
    if not qty_value.isdecimal() or int(qty_value) < 1 or int(qty_value) > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    quantity = int(qty_value)
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= quantity
    return show[3]
