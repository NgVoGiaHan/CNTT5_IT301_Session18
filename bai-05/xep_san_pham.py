"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã.

    Ý tưởng: chuẩn hóa mã (bỏ khoảng trắng, chữ hoa) rồi kiểm tra lần lượt: dạng mã, mã trùng, tên, giá.
    Chỉ khi cả bốn hợp lệ mới thêm vào cuối list, nên lỗi không làm đổi danh sách.
    Độ phức tạp: O(n) do kiểm tra mã trùng.
    """
    clean_code = str(code).strip().upper()
    digits = clean_code[3:]
    if len(clean_code) != 6 or not clean_code.startswith("DMX") or not (digits.isascii() and digits.isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    if any(product[0] == clean_code for product in products):
        raise ValueError(f"Mã đã có: {clean_code}")
    clean_name = str(name).strip()
    if clean_name == "":
        raise ValueError("Tên sản phẩm không được để trống")
    price_clean = str(price_text).strip()
    if not (price_clean.isascii() and price_clean.isdigit()) or not 10 <= int(price_clean) <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    products.append([clean_code, clean_name, int(price_clean)])
    return clean_code


def comes_first(product_a, product_b):
    """Hàm phụ: True nếu sản phẩm a phải đứng TRƯỚC sản phẩm b (giá thấp hơn; cùng giá thì mã nhỏ hơn)."""
    if product_a[2] != product_b[2]:
        return product_a[2] < product_b[2]
    return product_a[0] < product_b[0]


def selection_sort(items):
    """Hàm phụ: Selection Sort tại chỗ trên items; trả số phép so sánh."""
    comparisons = 0
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            comparisons += 1
            if comes_first(items[j], items[smallest]):
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return comparisons


def bubble_sort(items):
    """Hàm phụ: Bubble Sort có cờ dừng sớm tại chỗ trên items; trả số phép so sánh."""
    comparisons = 0
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for j in range(end):
            comparisons += 1
            if comes_first(items[j + 1], items[j]):
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break
    return comparisons


def insertion_sort(items):
    """Hàm phụ: Insertion Sort tại chỗ trên items; trả số phép so sánh (đếm cả lần so làm vòng dịch dừng)."""
    comparisons = 0
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if comes_first(key, items[j]):
                items[j + 1] = items[j]
                j -= 1
            else:
                break
        items[j + 1] = key
    return comparisons


SORTERS = {"selection": selection_sort, "bubble": bubble_sort, "insertion": insertion_sort}


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products.

    Ý tưởng: chép list rồi để thuật toán đã chọn xếp bản chép và đếm mỗi lần so hai sản phẩm.
    Độ phức tạp: Selection luôn O(n^2) (n(n-1)/2 phép so sánh); Bubble có cờ và Insertion tốt nhất O(n)
    (đã xếp: n - 1 phép so sánh), xấu nhất O(n^2); bộ nhớ phụ O(n) cho bản chép.
    """
    if algorithm not in SORTERS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    items = list(products)
    return items, SORTERS[algorithm](items)


def make_random_products(n, seed=5):
    """Hàm phụ: n sản phẩm ngẫu nhiên [mã, tên, giá] từ random.Random(seed); mã DMX0000... luôn khác nhau."""
    rng = random.Random(seed)
    return [["DMX%04d" % i, "Sản phẩm %d" % i, rng.randint(10, 100000)] for i in range(n)]


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần.

    Ý tưởng: dựng dữ liệu cho mỗi n MỘT lần ngoài phần tính giờ; ba thuật toán đều xếp bản chép của
    cùng dữ liệu đó (sort_products tự chép), và timeit chỉ bấm giờ lời gọi xếp. Độ phức tạp: như ba thuật toán.
    """
    rows = []
    for n in sizes:
        products = make_random_products(n)
        times = []
        for algorithm in ALGORITHMS:
            seconds = timeit.timeit(lambda: sort_products(products, algorithm), number=1)
            times.append(seconds * 1000)
        rows.append((n, times[0], times[1], times[2]))
    return rows
