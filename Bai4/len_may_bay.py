"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    import re
    seat = str(text).strip().upper()
    match = re.fullmatch(r"(\d{1,2})([A-F])", seat)
    if match is None:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(match.group(1))
    letter = match.group(2)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter

def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    group_text = str(name).strip().casefold()
    for rank, group in enumerate(GROUPS):
        if group_text == group.casefold():
            return rank
    raise ValueError(
        "Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường"
    )


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket_code = str(ticket).strip().upper()
    import re
    if re.fullmatch(r"VJ\d{4}", ticket_code) is None:
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0].strip().upper() == ticket_code:
            raise ValueError(f"Hành khách đã check-in: {ticket_code}")
    rank = group_rank(group)
    group_name = GROUPS[rank]
    row, letter = parse_seat(seat)
    seat_code = f"{row}{letter}"
    for passenger in passengers:
        old_row, old_letter = parse_seat(passenger[2])
        if old_row == row and old_letter == letter:
            raise ValueError(f"Ghế {seat_code} đã có người")
    passengers.append([ticket_code, group_name, seat_code])
    return ticket_code


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger[:] for passenger in passengers]
    def passenger_key(passenger):
        rank = group_rank(passenger[1])
        row, letter = parse_seat(passenger[2])
        return rank, -row, letter
    for i in range(1, len(result)):
        key_passenger = result[i]
        j = i - 1
        while (
            j >= 0
            and passenger_key(result[j]) > passenger_key(key_passenger)
        ):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key_passenger
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    if k < 1 or k > total:
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    ordered = boarding_order(passengers)
    invited_codes = [ordered[i][0] for i in range(k)]
    invited_set = set(invited_codes)
    remaining = [
        passenger
        for passenger in passengers
        if passenger[0] not in invited_set
    ]
    passengers[:] = remaining
    return invited_codes
