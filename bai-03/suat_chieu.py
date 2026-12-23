"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng.

    Ý tưởng: bỏ khoảng trắng hai đầu, kiểm tra đúng 5 ký tự dạng HH:MM (hai chữ số, dấu hai chấm, hai chữ số),
    rồi kiểm tra giờ 08 đến 23 và phút 00 đến 59. Độ phức tạp: O(1).
    """
    message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    clean = str(text).strip()
    hours, minutes = clean[:2], clean[3:]
    if len(clean) != 5 or clean[2] != ":":
        raise ValueError(message)
    for part in (hours, minutes):
        if not (part.isascii() and part.isdigit()):
            raise ValueError(message)
    if not (8 <= int(hours) <= 23 and int(minutes) <= 59):
        raise ValueError(message)
    return clean


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError.

    Ý tưởng: chuẩn hóa mã (bỏ khoảng trắng, chữ hoa) rồi duyệt từng suất. Độ phức tạp: O(n).
    """
    clean = str(code).strip().upper()
    for show in shows:
        if show[0] == clean:
            return show
    raise ValueError(f"Không có suất {clean}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất.

    Ý tưởng: kiểm tra lần lượt theo thứ tự nhập (mã, tên phim, giờ, ghế); chỉ khi mọi thứ hợp lệ
    mới thêm vào cuối list, nên lỗi không làm đổi lịch. Độ phức tạp: O(n) do kiểm tra mã trùng.
    """
    clean_code = str(code).strip().upper()
    if clean_code == "" or any(show[0] == clean_code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")
    clean_film = str(film).strip()
    if clean_film == "":
        raise ValueError("Tên phim không được để trống")
    clean_time = check_time(time_text)
    seats_clean = str(seats_text).strip()
    if not (seats_clean.isascii() and seats_clean.isdigit()) or int(seats_clean) > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([clean_code, clean_film, clean_time, int(seats_clean)])
    return clean_code


def comes_first(show_a, show_b, mode):
    """Hàm phụ: True nếu suất a phải đứng TRƯỚC suất b.

    mode "gio": giờ chiếu sớm hơn đứng trước (chuỗi HH:MM so sánh đúng thứ tự giờ vì luôn đủ 5 ký tự);
    mode "ghe": nhiều ghế trống hơn đứng trước. Cùng khóa thì mã nhỏ hơn đứng trước.
    """
    if mode == "gio":
        if show_a[2] != show_b[2]:
            return show_a[2] < show_b[2]
    elif mode == "ghe":
        if show_a[3] != show_b[3]:
            return show_a[3] > show_b[3]
    else:
        raise ValueError(f"Cách xếp không hợp lệ: {mode}")
    return show_a[0] < show_b[0]


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã.

    Ý tưởng: chép list rồi xếp bản chép (lịch gốc giữ nguyên thứ tự nhập). Mỗi lượt đổi chỗ các cặp kề
    nhau sai thứ tự; có cờ swapped: một lượt không đổi chỗ nào thì dừng. Số lượt tính cả lượt cuối
    không đổi chỗ (lượt xác nhận đã xếp), nên lịch đã xếp chạy đúng 1 lượt; list rỗng hoặc 1 suất: 0 lượt.
    Độ phức tạp: tốt nhất O(n) (đã xếp), xấu nhất O(n^2); bộ nhớ phụ O(n) cho bản chép.
    """
    items = list(shows)
    passes = 0
    for end in range(len(items) - 1, 0, -1):
        passes += 1
        swapped = False
        for j in range(end):
            if comes_first(items[j + 1], items[j], mode):
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break
    return items, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại.

    Ý tưởng: kiểm tra số vé, tìm suất, kiểm tra đủ ghế rồi mới trừ ghế, nên mọi lỗi đều không đổi số ghế.
    Độ phức tạp: O(n) do tìm suất theo mã.
    """
    qty_clean = str(qty_text).strip()
    if not (qty_clean.isascii() and qty_clean.isdigit()) or not 1 <= int(qty_clean) <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    show = find_show(shows, code)
    qty = int(qty_clean)
    if show[3] < qty:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
