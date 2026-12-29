# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Lựa chọn xếp (str: `1`, `2`) | Danh sách `mã \| giờ \| phim \| ghế`, suất 0 ghế in `Hết vé`, cuối in `(xếp xong sau <k> lượt)` | Chọn khác 1, 2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| 2. Thêm suất | Mã, tên phim, giờ, số ghế (str, số ghế đổi sang int) | `Đã thêm suất <mã>` | `Lỗi: Mã suất trống hoặc đã có: <mã>`<br>`Lỗi: Tên phim không được để trống`<br>`Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`<br>`Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | Mã suất, số vé (str, số vé đổi sang int) | `Đặt vé thành công. Còn <k> ghế` | `Lỗi: Không có suất <mã>`<br>`Lỗi: Số vé phải từ 1 đến 10`<br>`Lỗi: Suất <mã> chỉ còn <k> ghế` |
| 4. Thoát | Không | `Tạm biệt!` | Menu chính chọn sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Các bẫy dữ liệu

| Bẫy | Cách xử lý |
|---|---|
| Cùng khóa (S1, S5 cùng 42 ghế) | So tiếp theo mã, S1 đứng trước |
| Dừng sớm | Lượt không đổi chỗ thì dừng: lịch đã xếp 1 lượt, lệch một cặp kề 2 lượt |
| Giờ sai | Kiểm tra độ dài 5, dấu `:`, chữ số, khoảng giờ và phút |
| Đặt quá số ghế | Kiểm tra hết rồi mới trừ, lỗi thì số ghế giữ nguyên |
| Không sửa lịch gốc | Xếp trên bản chép `shows[:]`, không dùng `sort()`, `sorted()` |

## 2. Luồng chương trình (cả menu phụ)

```
shows = make_shows()
Lặp:
    In menu chính, nhập choice
    Nếu choice = 1:
        In menu phụ, nhập sort_choice
        Nếu là 1 hoặc 2: xếp bản chép, in danh sách và số lượt
        Ngược lại: báo lựa chọn không hợp lệ
    Nếu choice = 2: nhập mã, tên, giờ, ghế, gọi add_show, in kết quả hoặc lỗi
    Nếu choice = 3: nhập mã, số vé, gọi book, in kết quả hoặc lỗi
    Nếu choice = 4: in "Tạm biệt!", thoát vòng lặp
    Ngược lại: báo lựa chọn không hợp lệ
```

## 3. Hàm so sánh cho hai cách xếp

- Theo giờ `is_earlier(a, b)`: giờ khác nhau thì trả `a[2] < b[2]`, cùng giờ thì trả `a[0] < b[0]`
- Theo ghế `has_more_seats(a, b)`: ghế khác nhau thì trả `a[3] > b[3]`, cùng số ghế thì trả `a[0] < b[0]`
- Giờ dạng HH:MM luôn đủ 5 ký tự nên so sánh chuỗi cho đúng thứ tự thời gian

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

Giải thuật

1. Chép lịch sang `rows`, đặt số lượt = 0
2. Đặt cờ `is_swapped = False`, tăng số lượt
3. Duyệt từng cặp kề trong phần chưa xếp, nếu phần tử sau phải đứng trước thì đổi chỗ và bật cờ
4. Thu hẹp phần chưa xếp 1 phần tử
5. Cờ bật thì quay lại bước 2, cờ tắt thì trả `rows` và số lượt
6. Danh sách rỗng thì trả ngay 0 lượt

Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép lịch, số lượt = 0]
    B --> R{Danh sách rỗng?}
    R -- Đúng --> Z([Trả rows, số lượt])
    R -- Sai --> C[Cờ = False, số lượt + 1, i = 0]
    C --> D{Còn cặp kề?}
    D -- Đúng --> E{Sai thứ tự?}
    E -- Đúng --> F[Đổi chỗ, cờ = True]
    E -- Sai --> G[i + 1]
    F --> G
    G --> D
    D -- Sai --> H[Thu hẹp phần chưa xếp]
    H --> I{Cờ = True?}
    I -- Đúng --> C
    I -- Sai --> Z
```

Chạy tay xếp theo giờ

Ban đầu: S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50

| Lượt | Các lần đổi chỗ | List sau lượt | Cờ |
|---|---|---|---|
| 1 | S1↔S2, S1↔S3, S1↔S4 | S2, S3, S4, S1, S5 | True |
| 2 | S3↔S4 | S2, S4, S3, S1, S5 | True |
| 3 | Không | S2, S4, S3, S1, S5 | False |

Lượt 3 không đổi chỗ nhưng vẫn phải chạy, vì sau lượt 2 cờ còn True nên chương trình chưa biết list đã xếp xong. Chỉ khi duyệt hết một lượt mà không đổi chỗ mới chắc mọi cặp kề đã đúng thứ tự
