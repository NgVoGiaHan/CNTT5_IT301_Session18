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


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu nhập thì trả None để chương trình dừng êm (không báo lỗi)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def show_row(show):
    """Một dòng in của suất: mã | giờ | phim | số ghế trống (0 ghế thì Hết vé)."""
    seats = "Hết vé" if show[3] == 0 else f"{show[3]} ghế trống"
    return f"{show[0]} | {show[2]} | {show[1]} | {seats}"


def do_view(shows):
    """Chức năng 1: menu phụ chọn cách xếp, in lịch (bản đã xếp) và số lượt."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    choice = (read_line("Xếp theo (1-2): ") or "").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return
    rows, passes = sort_shows(shows, "gio" if choice == "1" else "ghe")
    for show in rows:
        print(show_row(show))
    print(f"(xếp xong sau {passes} lượt)")


def do_add(shows):
    """Chức năng 2: thêm suất chiếu."""
    code = read_line("Mã suất: ") or ""
    film = read_line("Tên phim: ") or ""
    time_text = read_line("Giờ chiếu (HH:MM): ") or ""
    seats_text = read_line("Số ghế trống: ") or ""
    print(f"Đã thêm suất {add_show(shows, code, film, time_text, seats_text)}")


def do_book(shows):
    """Chức năng 3: đặt vé."""
    code = read_line("Mã suất: ") or ""
    qty_text = read_line("Số vé: ") or ""
    print(f"Đặt vé thành công. Còn {book(shows, code, qty_text)} ghế")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-4): ")
        if choice is None:
            break
        choice = choice.strip()
        if choice == "4":
            print("Tạm biệt!")
            break
        try:
            if choice == "1":
                do_view(shows)
            elif choice == "2":
                do_add(shows)
            elif choice == "3":
                do_book(shows)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
