# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

Quy ước: mọi dữ liệu nhập là chuỗi `str`. Hàm nghiệp vụ (`xep_san_pham.py`) không `input()`/`print()`; khi dữ liệu sai chúng `raise ValueError(thông báo)`, `main.py` bắt lại và in `Lỗi: <thông báo>` nên chương trình không dừng vì lỗi. Mỗi sản phẩm là list `[mã, tên, giá (nghìn đồng)]`; mã được bỏ khoảng trắng và đổi thành chữ hoa (`dmx115` -> `DMX115`). Thứ tự xếp: giá tăng dần, cùng giá thì mã nhỏ hơn trước.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá (`sort_products`) | menu phụ: `1` selection, `2` bubble (có cờ dừng sớm), `3` insertion | Mỗi sản phẩm một dòng `DMX101 \| Quạt đứng \| 690 nghìn`, rồi `Số phép so sánh: 7` (insertion trên 5 sản phẩm mẫu) | Bẫy 1: `DMX101` và `DMX102` cùng 690, `DMX101` trước ở cả ba thuật toán (khóa phụ là mã). Bẫy 2: 100 sản phẩm đã xếp -> 4950 / 99 / 99; xếp ngược -> 4950 / 4950 / 4950; danh sách rỗng -> 0 phép so sánh. Bẫy 5: danh sách gốc giữ nguyên thứ tự nhập. Menu phụ sai (5, chữ, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm (`add_product`) | mã (`str`), tên (`str`), giá (`str`, nghìn đồng) | `Đã thêm DMX115` (mã đã chuẩn hóa) | Bẫy 3: mã sai dạng (`DMX12`, `ABC123`, `DMX12A`, rỗng) -> `Lỗi: Mã phải có dạng DMX và 3 chữ số`; mã trùng (không phân biệt hoa thường) -> `Lỗi: Mã đã có: DMX101`; tên rỗng -> `Lỗi: Tên sản phẩm không được để trống`; giá ngoài khoảng (9, 100001), thập phân (1.5), âm, chữ -> `Lỗi: Giá phải là số nguyên từ 10 đến 100000`. Mọi lỗi không đổi danh sách |
| 3. Đo thời gian (`bench`) | không nhập; n = 500, 1.000, 2.000 | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)`, mỗi n một dòng, số đo làm tròn 1 chữ số thập phân | Bẫy 4: dữ liệu dựng trước khi bấm giờ; mỗi thuật toán xếp **bản chép** nên cả ba cùng đầu vào |
| 4. Thoát | không | `Tạm biệt!` | Lựa chọn menu chính sai (chữ, rỗng, số khác): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và hiện lại menu |

Thứ tự kiểm tra khi thêm sản phẩm: dạng mã, mã trùng, tên, giá (đúng thứ tự các thông báo trong đề).

## 2. Luồng chương trình (cả menu phụ)

```
main():
    products <- make_products()                  # danh sách gốc theo thứ tự nhập
    lặp:
        in menu chính; đọc lựa chọn
        "4": in "Tạm biệt!"; dừng
        thử:
            "1": in menu phụ; đọc "Chọn thuật toán (1-3)"
                 "1","2","3" -> thuật toán ALGORITHMS[số - 1]; khác -> in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."
                 rows, k <- sort_products(products, thuật toán)   # xếp trên BẢN CHÉP
                 in từng sản phẩm "<mã> | <tên> | <giá> nghìn"; in "Số phép so sánh: <k>"
            "2": đọc mã, tên, giá -> add_product -> in "Đã thêm <MÃ>"
            "3": in tiêu đề bảng; với n trong (500, 1000, 2000): in "n | ms selection | ms bubble | ms insertion"
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
        nếu ValueError: in "Lỗi: <thông báo>"       # chương trình KHÔNG dừng

sort_products(products, algorithm):
    nếu algorithm không thuộc {selection, bubble, insertion}: ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    items <- bản chép của products
    k <- chạy thuật toán đã chọn trên items (đếm mỗi lần so hai sản phẩm)
    trả (items, k)

bench(sizes):
    với mỗi n: products <- n sản phẩm ngẫu nhiên (random.Random(5))       # dựng NGOÀI phần tính giờ
               với mỗi thuật toán: ms <- timeit(sort_products(products, thuật toán), 1 lần)
```

Một sản phẩm "đứng trước" sản phẩm kia khi giá thấp hơn, hoặc cùng giá và mã nhỏ hơn (`comes_first`). Số phép so sánh = số lần gọi `comes_first` giữa hai sản phẩm, đặt `comparisons += 1` ngay trên dòng so sánh, và đếm cả lần so làm vòng dịch của insertion dừng.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu `[DMX104 1290, DMX101 690, DMX107 890, DMX102 690, DMX110 2190]` (rút gọn thành mã 3 chữ số cuối để viết: 104, 101, 107, 102, 110). Kết quả đúng của cả ba: `[101 (690), 102 (690), 107 (890), 104 (1290), 110 (2190)]`.

**Selection sort** (tìm sản phẩm đứng đầu của phần chưa xếp rồi đổi chỗ):

| Lượt i | So sánh (j: sản phẩm j đứng trước sản phẩm nhỏ nhất hiện tại?) | Đứng đầu | List sau lượt |
|---|---|---|---|
| 0 | j=1: 101(690) trước 104(1290)? có -> nhỏ nhất = 101. j=2: 107(890) trước 101(690)? không. j=3: 102(690) trước 101(690)? cùng giá, mã 102 > 101, không. j=4: 110 trước 101? không | 101 (4 phép so sánh) | `[101, 104, 107, 102, 110]` |
| 1 | j=2: 107(890) trước 104(1290)? có -> nhỏ nhất = 107. j=3: 102(690) trước 107(890)? có -> nhỏ nhất = 102. j=4: 110 trước 102? không | 102 (3 phép) | `[101, 102, 107, 104, 110]` |
| 2 | j=3: 104(1290) trước 107(890)? không. j=4: 110 trước 107? không | 107 (2 phép, tự đổi chỗ) | `[101, 102, 107, 104, 110]` |
| 3 | j=4: 110(2190) trước 104(1290)? không | 104 (1 phép) | `[101, 102, 107, 104, 110]` |

Tổng 4 + 3 + 2 + 1 = **10** (luôn n(n-1)/2 = 10).

**Bubble sort có cờ dừng sớm** (đổi chỗ cặp kề sai thứ tự; lượt không đổi chỗ thì dừng):

| Lượt | So sánh (sản phẩm sau đứng trước sản phẩm trước?) | List sau lượt | Cờ |
|---|---|---|---|
| 1 (4 phép) | 101(690) trước 104(1290)? có, đổi. 107(890) trước 104? có, đổi. 102(690) trước 104? có, đổi. 110(2190) trước 104? không | `[101, 107, 102, 104, 110]` | `True` |
| 2 (3 phép) | 107(890) trước 101(690)? không. 102(690) trước 107(890)? có, đổi. 104(1290) trước 107(890)? không | `[101, 102, 107, 104, 110]` | `True` |
| 3 (2 phép) | 102(690) trước 101(690)? cùng giá, mã lớn hơn, không. 107(890) trước 102(690)? không | `[101, 102, 107, 104, 110]` | `False` -> dừng |

Tổng 4 + 3 + 2 = **9**.

**Insertion sort** (chèn từng sản phẩm vào phần đã xếp bên trái; lần so làm vòng dịch dừng cũng đếm):

| i | key | So sánh | List sau bước |
|---|---|---|---|
| 1 | 101(690) | 101 trước 104(1290)? có, dịch 104; hết bên trái (1 phép) | `[101, 104, 107, 102, 110]` |
| 2 | 107(890) | 107 trước 104(1290)? có, dịch. 107 trước 101(690)? không, dừng (2 phép) | `[101, 107, 104, 102, 110]` |
| 3 | 102(690) | 102 trước 104? có, dịch. 102 trước 107(890)? có, dịch. 102 trước 101(690)? cùng giá, mã lớn hơn, không, dừng (3 phép) | `[101, 102, 107, 104, 110]` |
| 4 | 110(2190) | 110 trước 104(1290)? không, dừng (1 phép) | `[101, 102, 107, 104, 110]` |

Tổng 1 + 2 + 3 + 1 = **7**.

Kết quả **10 / 9 / 7** (selection / bubble / insertion), khớp với chạy thật và màn hình mẫu (`Số phép so sánh: 7` khi chọn insertion).

## 4. Bảng số đo trên máy của bạn

Python 3.12.3, Linux x86_64, Intel Xeon 2,10 GHz (sandbox, 1 nhân). Dữ liệu: n sản phẩm ngẫu nhiên từ `random.Random(5)`, mỗi cách xếp 1 lần (đo bằng `timeit`, một lần chạy của chức năng 3):

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 9,7 | 13,1 | 5,9 |
| 1.000 | 42,0 | 57,7 | 26,9 |
| 2.000 | 161,7 | 243,5 | 112,2 |

Số phép so sánh tương ứng trên cùng dữ liệu (không đổi giữa các lần chạy):

| n | selection | bubble | insertion |
|---|---|---|---|
| 500 | 124.750 | 124.630 | 59.111 |
| 1.000 | 499.500 | 498.939 | 258.138 |
| 2.000 | 1.999.000 | 1.996.585 | 1.000.551 |

## 5. Nhận xét

**Khi n gấp đôi, thời gian mỗi thuật toán tăng bao nhiêu lần?** Từ 500 lên 1.000 rồi lên 2.000:
- selection: x4,3 rồi x3,9;
- bubble: x4,4 rồi x4,2;
- insertion: x4,6 rồi x4,2.

Cả ba tăng **khoảng 4 lần** mỗi lần n gấp đôi, đúng với độ phức tạp O(n²) trên dữ liệu ngẫu nhiên (n gấp đôi thì n² gấp 4). Số phép so sánh cũng gấp khoảng 4 lần (124.750 -> 499.500 -> 1.999.000 của selection).

**So sánh ba thuật toán trên dữ liệu ngẫu nhiên.** Insertion ít phép so sánh nhất (khoảng một nửa của hai thuật toán còn lại: 1.000.551 so với khoảng 2 triệu ở n = 2.000) và nhanh nhất (112,2 ms). Bubble tuy gần bằng selection về số phép so sánh nhưng chậm nhất (243,5 ms) vì thực hiện rất nhiều lần đổi chỗ; selection mỗi lượt chỉ đổi chỗ một lần. Dữ liệu ngẫu nhiên gần như không cho cờ dừng sớm của bubble cơ hội dừng sớm.

**Vì sao số phép so sánh là thước đo tốt hơn thời gian để so thuật toán?**
1. **Không phụ thuộc máy**: số phép so sánh là một con số xác định của thuật toán với dữ liệu, bất kể máy, phiên bản Python, hay máy đang bận việc khác; thời gian đổi theo từng máy. Ví dụ tại máy soạn đề, bảng mẫu là 13,1 / 53,8 / 206,1 ms cho selection, còn máy này đo 9,7 / 42,0 / 161,7 ms: cùng thuật toán, con số khác.
2. **Lặp lại được, không bị nhiễu**: cùng dữ liệu thì luôn ra cùng số phép so sánh, còn thời gian dao động giữa các lần chạy. Khi đo selection ở n = 500 ba lần liên tiếp, mình thu được 9,7 / 20,1 / 9,6 ms (lần giữa có nhiễu từ hệ thống), trong khi số phép so sánh luôn là 124.750.
3. **Gắn thẳng với công thức**: 4950 / 99 / 99 cho dữ liệu đã xếp và 4950 ở cả ba cho dữ liệu xếp ngược cho thấy ngay thuật toán nào tận dụng được dữ liệu và độ phức tạp là bao nhiêu, điều mà một vài con số mili giây không nói rõ.

Thời gian vẫn hữu ích để biết chi phí thật trên một máy cụ thể (ví dụ nhận ra bubble chậm vì đổi chỗ nhiều dù số phép so sánh gần bằng selection), nên nên dùng **cả hai**: số phép so sánh để so thuật toán, `timeit` để kiểm chứng trên máy thật.
