
# PHÂN TÍCH - IT301 Session 01 Ex01

## 1. Phân tích lỗi trong mã nguồn cũ

### Lỗi 1: Bỏ qua đơn cuối cùng

Điều kiện cũ:

```python
while i < len(orders) - 1:
```

Với danh sách có 4 đơn, `len(orders) = 4`.

Điều kiện trở thành:

```python
while i < 3:
```

Do đó, biến `i` chỉ nhận các giá trị:

- i = 0
- i = 1
- i = 2

Đơn ở vị trí 3, mã DH1004, không bao giờ được xét.

Cách sửa:

```python
while i < len(orders):
```

### Lỗi 2: Vòng lặp vô hạn khi gặp đơn đã hủy

Danh sách tuần trước:

| Vị trí | Mã đơn | Trạng thái |
|---|---|---|
| 0 | DH0901 | Đã giao |
| 1 | DH0902 | Đã hủy |
| 2 | DH0903 | Đang giao |

Khi tìm DH0903, điều kiện ban đầu cho phép `i = 0` và `i = 1`.

Bảng chạy tay:

| Lượt | i | checked | Đơn đang xét | Kết quả |
|---|---:|---:|---|---|
| 1 | 0 | 0 | DH0901 | Tăng checked, không khớp, tăng i |
| 2 | 1 | 1 | DH0902 | Gặp đơn đã hủy, chạy continue |
| 3 | 1 | 1 | DH0902 | Tiếp tục gặp đơn đã hủy |
| 4 | 1 | 1 | DH0902 | Tiếp tục gặp đơn đã hủy |

Từ lượt thứ 2 trở đi, `i` luôn bằng 1.

Nguyên nhân là lệnh `continue` bỏ qua những câu lệnh còn lại trong vòng lặp, bao gồm:

```python
i += 1
```

Vì vậy, điều kiện vòng lặp luôn đúng và chương trình không bao giờ dừng.

Cách sửa: Không sử dụng `continue` trước lệnh tăng `i`. Đưa việc kiểm tra trạng thái vào câu lệnh `if` và đặt `i += 1` ở cuối vòng lặp.

### Lỗi 3: Trả về -1 khi không tìm thấy

Mã nguồn cũ:

```python
return -1, checked
```

Quy ước của hệ thống là không tìm thấy phải trả về `None`.

Cách sửa:

```python
return None, checked
```

## 2. Đơn đã hủy có được tính vào checked không?

Trong mã nguồn cũ, đơn đã hủy không được cộng vào `checked` vì lệnh `continue` được thực hiện trước:

```python
checked += 1
```

Tuy nhiên, đề bài quy định mỗi đơn được đọc đều tính là một đơn đã xét, kể cả đơn đã hủy.

Vì vậy, phải đặt:

```python
checked += 1
```

ngay khi bắt đầu xét mỗi đơn.

## 3. Xử lý đơn đã hủy

Khi tìm DH0902, đơn này có vị trí 1 nhưng trạng thái là "Đã hủy".

Theo quy tắc nghiệp vụ, đơn đã hủy được coi như không tồn tại.

Kết quả đúng:

```python
(None, 3)
```

Không được trả về `(1, 2)` hoặc `(1, 3)` vì nhân viên không được phép tìm thấy đơn đã hủy.

## 4. Số đơn đã xét và độ phức tạp

Gọi n là số đơn trong danh sách.

### Trường hợp tốt nhất

Mã cần tìm nằm ở vị trí đầu tiên và đơn không bị hủy.

Số đơn đã xét: 1.

Độ phức tạp thời gian: O(1).

### Trường hợp xấu nhất

Xảy ra khi:

- Mã cần tìm nằm ở đơn cuối cùng.
- Mã cần tìm không tồn tại.
- Mã cần tìm thuộc một đơn đã hủy ở cuối danh sách.

Số đơn đã xét: n.

Độ phức tạp thời gian: O(n).

Danh sách rỗng có n = 0, số đơn đã xét bằng 0.

## 5. Ba bộ dữ liệu kiểm tra cơ bản

### Trường hợp 1: Tìm thấy mã đơn

Dữ liệu:

```python
orders = [
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"},
    {"code": "DH1003", "status": "Chờ lấy hàng"}
]

find_order(orders, "DH1002")
```

Kết quả mong đợi:

```python
(1, 2)
```

### Trường hợp 2: Không tìm thấy mã đơn

Dữ liệu:

```python
orders = [
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"},
    {"code": "DH1003", "status": "Chờ lấy hàng"}
]

find_order(orders, "DH9999")
```

Kết quả mong đợi:

```python
(None, 3)
```

### Trường hợp 3: Danh sách rỗng

Dữ liệu:

```python
find_order([], "DH1001")
```

Kết quả mong đợi:

```python
(None, 0)
```

Ba trường hợp trên giúp kiểm tra hàm tìm kiếm có kết quả đúng và kết thúc bình thường.

## 6. Kết luận

Đã sửa các lỗi:

- Sửa điều kiện vòng lặp để xét cả đơn cuối cùng.
- Loại bỏ lỗi vòng lặp vô hạn khi gặp đơn đã hủy.
- Đảm bảo biến i luôn tăng sau mỗi lượt lặp.
- Tính cả đơn đã hủy vào checked.
- Trả về None khi không tìm thấy mã đơn.
- Đảm bảo danh sách rỗng trả về (None, 0).

Hàm tìm kiếm tuần tự có độ phức tạp thời gian O(n), trường hợp tốt nhất O(1) và trường hợp xấu nhất O(n).
