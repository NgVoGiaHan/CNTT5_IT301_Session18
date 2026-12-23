"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


SIZES = [500, 1000, 2000]


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu nhập thì trả None để chương trình dừng êm (không báo lỗi)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def do_view(products):
    """Chức năng 1: menu phụ chọn thuật toán, in danh sách đã xếp giá tăng dần và số phép so sánh."""
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")
    choice = (read_line("Chọn thuật toán (1-3): ") or "").strip()
    if choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        return
    rows, comparisons = sort_products(products, ALGORITHMS[int(choice) - 1])
    for code, name, price in rows:
        print(f"{code} | {name} | {price} nghìn")
    print(f"Số phép so sánh: {comparisons}")


def do_add(products):
    """Chức năng 2: thêm sản phẩm."""
    code = read_line("Mã sản phẩm: ") or ""
    name = read_line("Tên sản phẩm: ") or ""
    price_text = read_line("Giá (nghìn đồng): ") or ""
    print(f"Đã thêm {add_product(products, code, name, price_text)}")


def do_bench():
    """Chức năng 3: đo thời gian ba thuật toán với n = 500, 1000, 2000."""
    print("n | selection (ms) | bubble (ms) | insertion (ms)")
    for n, selection_ms, bubble_ms, insertion_ms in bench(SIZES):
        print(f"{n} | {selection_ms:.1f} | {bubble_ms:.1f} | {insertion_ms:.1f}")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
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
                do_view(products)
            elif choice == "2":
                do_add(products)
            elif choice == "3":
                do_bench()
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
