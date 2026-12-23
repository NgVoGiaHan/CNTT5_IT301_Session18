# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

Quy ước: mọi dữ liệu nhập là chuỗi `str`. Hàm nghiệp vụ (`suat_chieu.py`) không `input()`/`print()`; khi dữ liệu sai chúng `raise ValueError(thông báo)`, `main.py` bắt lại và in `Lỗi: <thông báo>` nên chương trình không dừng vì lỗi. Mỗi suất là list `[mã, tên phim, giờ HH:MM, số ghế trống]`; mã được bỏ khoảng trắng và đổi thành chữ hoa (`s6` -> `S6`).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu (`sort_shows`) | menu phụ: `1` (theo giờ) hoặc `2` (theo ghế trống) | Mỗi suất một dòng `S2 \| 09:15 \| Lật Mặt 8 \| 120 ghế trống`, suất 0 ghế in `Hết vé`; cuối danh sách `(xếp xong sau 3 lượt)` | Bẫy 1: `S1` và `S5` cùng 42 ghế, `S1` đứng trước (cùng khóa thì theo mã). Bẫy 2: lịch đã xếp chạy 1 lượt, lệch một cặp kề nhau chạy 2 lượt. Bẫy 5: xem hai cách liên tiếp, lịch gốc vẫn theo thứ tự nhập. Menu phụ sai (3, chữ, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| 2. Thêm suất (`add_show`) | mã (`str`), tên phim (`str`), giờ `HH:MM` (`str`), số ghế (`str`) | `Đã thêm suất S6` (mã đã chuẩn hóa) | Mã rỗng hoặc trùng (không phân biệt hoa thường) -> `Lỗi: Mã suất trống hoặc đã có: S1`. Tên rỗng -> `Lỗi: Tên phim không được để trống`. Bẫy 3: giờ `07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ -> `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`. Ghế ngoài 0 đến 200, thập phân, âm, chữ -> `Lỗi: Số ghế phải là số nguyên từ 0 đến 200`. Mọi lỗi không thêm gì vào lịch |
| 3. Đặt vé (`book`) | mã suất (`str`), số vé (`str`) | `Đặt vé thành công. Còn 0 ghế` (số ghế còn lại) | Bẫy 4: đặt quá số ghế / suất hết vé -> `Lỗi: Suất S3 chỉ còn 0 ghế`; số vé 0, 11, chữ -> `Lỗi: Số vé phải từ 1 đến 10`; mã không có -> `Lỗi: Không có suất S9`. Mọi lỗi không đổi số ghế |
| 4. Thoát | không | `Tạm biệt!` | Lựa chọn menu chính sai (chữ, rỗng, số khác): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và hiện lại menu |

Thứ tự kiểm tra khi thêm suất: mã, tên phim, giờ, số ghế (đúng thứ tự `main.py` hỏi). Khi đặt vé: số vé trước, rồi mã suất, rồi số ghế còn lại.

## 2. Luồng chương trình (cả menu phụ)

```
main():
    shows <- make_shows()                       # lịch gốc, theo thứ tự nhập
    lặp:
        in menu chính; đọc lựa chọn
        "4": in "Tạm biệt!"; dừng
        thử:
            "1": in menu phụ; đọc "Xếp theo (1-2)"
                 "1" -> mode "gio"; "2" -> mode "ghe"; khác -> in "Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
                 rows, passes <- sort_shows(shows, mode)      # xếp trên BẢN CHÉP
                 in từng suất; in "(xếp xong sau <passes> lượt)"
            "2": đọc mã, tên phim, giờ, số ghế -> add_show -> in "Đã thêm suất <MÃ>"
            "3": đọc mã, số vé -> book -> in "Đặt vé thành công. Còn <k> ghế"
            khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
        nếu ValueError: in "Lỗi: <thông báo>"       # chương trình KHÔNG dừng
```

`shows` chỉ bị đổi bởi `add_show` (thêm cuối) và `book` (trừ ghế); `sort_shows` chỉ đọc nó.

## 3. Hàm so sánh cho hai cách xếp

Hàm `comes_first(a, b, mode)` trả `True` khi suất a phải đứng **trước** suất b:

| mode | a đứng trước b khi | Cùng khóa |
|---|---|---|
| `"gio"` (giờ chiếu tăng dần) | `a.giờ < b.giờ` | `a.mã < b.mã` |
| `"ghe"` (ghế trống giảm dần) | `a.ghế > b.ghế` | `a.mã < b.mã` |

Vì giờ luôn có dạng `HH:MM` đủ 5 ký tự (`check_time` bảo đảm), so sánh chuỗi cho đúng thứ tự giờ (`"09:15" < "10:45" < "14:00"`). Hai suất khác mã nên hai suất luôn có thứ tự rõ ràng (không bao giờ "bằng nhau"), nhờ vậy kết quả xếp là duy nhất. Ví dụ bẫy 1: `S1` và `S5` cùng 42 ghế, khóa phụ là mã nên `S1` đứng trước `S5`. Lưu ý: mã được so như chuỗi, nên `S10` đứng trước `S2` khi cùng khóa (đề không yêu cầu so theo số).

Bubble sort hoán đổi cặp kề nhau `(items[j], items[j+1])` khi `comes_first(items[j+1], items[j], mode)` (suất sau phải đứng trước suất trước), và chỉ hoán đổi khi **chặt** (không đổi chỗ hai suất không có thứ tự).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

**Giải thuật từng bước:**
- B1: Chép `shows` thành `items` (lịch gốc không bị đổi); `passes = 0`.
- B2: Với `end` chạy từ `len(items) - 1` giảm dần đến 1 (phần đuôi từ `end + 1` trở đi đã đúng chỗ): tăng `passes` lên 1 (một lượt mới bắt đầu) và đặt cờ `swapped = False`.
- B3: Với j từ 0 đến `end - 1`: nếu `comes_first(items[j+1], items[j], mode)` thì đổi chỗ `items[j]` và `items[j+1]` và đặt `swapped = True`.
- B4: Hết lượt, nếu `swapped` vẫn là `False` thì **dừng sớm** (lịch đã xếp).
- B5: Trả `(items, passes)`. List rỗng hoặc một suất: không vào vòng lặp nào, `passes = 0`.

**Lưu đồ:**

```mermaid
flowchart TD
    S([Bắt đầu]) --> C[items = bản chép của shows; passes = 0; end = len - 1]
    C --> E{end >= 1?}
    E -- không --> R([Trả items, passes])
    E -- có --> P[passes = passes + 1; swapped = False; j = 0]
    P --> J{j < end?}
    J -- có --> K{comes_first của items j+1 và items j?}
    K -- có --> X[Đổi chỗ items j và items j+1; swapped = True] --> N[j = j + 1]
    K -- không --> N
    N --> J
    J -- không --> F{swapped?}
    F -- không --> R
    F -- có --> D[end = end - 1] --> E
```

**Chạy tay xếp theo giờ trên 5 suất mẫu** `[S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50]`:

| Lượt | Các phép so sánh (S sau đứng trước S trước?) | List sau lượt | Cờ `swapped` |
|---|---|---|---|
| 1 (end = 4) | S2 09:15 trước S1 19:30? **có**, đổi. S3 14:00 trước S1? **có**, đổi. S4 10:45 trước S1? **có**, đổi. S5 21:50 trước S1 19:30? không | `[S2, S3, S4, S1, S5]` | `True` |
| 2 (end = 3) | S3 14:00 trước S2 09:15? không. S4 10:45 trước S3 14:00? **có**, đổi. S1 19:30 trước S3 14:00? không | `[S2, S4, S3, S1, S5]` | `True` |
| 3 (end = 2) | S4 10:45 trước S2 09:15? không. S3 14:00 trước S4 10:45? không | `[S2, S4, S3, S1, S5]` | `False` -> **dừng** |

Kết quả `[S2 09:15, S4 10:45, S3 14:00, S1 19:30, S5 21:50]`, **3 lượt** (đúng màn hình mẫu `(xếp xong sau 3 lượt)`), tổng 4 + 3 + 2 = 9 phép so sánh.

**Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy?** Sau lượt 2 list đã đúng thứ tự, nhưng thuật toán không có cách nào biết điều đó nếu không kiểm tra: nó chỉ biết "đã xếp" khi chạy hết một lượt mà không phải đổi chỗ cặp nào. Lượt 3 chính là lượt xác nhận đó (cờ vẫn `False`), nên được tính vào số lượt. Vì thế lịch đã xếp sẵn vẫn chạy đúng **1 lượt** (một lượt xác nhận, bẫy 2), còn lịch lệch một cặp kề nhau chạy **2 lượt** (một lượt đổi chỗ, một lượt xác nhận), và độ phức tạp là O(n) khi lịch đã xếp hoặc gần xếp (xấu nhất O(n²)).
