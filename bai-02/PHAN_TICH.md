# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

`matches("{", "]")` trong mã hiện tại trả `True`, vì `{` thuộc chuỗi mở và `]` thuộc chuỗi đóng.
Sửa bằng bảng cặp hoặc ba điều kiện đúng:

```python
pairs = {"(": ")", "[": "]", "{": "}"}
return pairs.get(open_ch) == close_ch
```

## 2. Chạy tay mẫu thiếu dấu đóng

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| `(` | `["("]` |
| `{` | `["(", "{"]` |
| `}` | `["("]` |
| hết chuỗi | `["("]` |

Hết chuỗi ngăn xếp còn `["("]`; hàm cũ không kiểm tra ngăn xếp nên trả `True`. Sau khi sửa, kết thúc chuỗi còn phần tử thì trả `False`.

## 3. Chạy tay mẫu đóng thừa; cách sửa

Chuỗi bắt đầu bằng dấu đóng `)` khi ngăn xếp rỗng. Dòng `top = stack.pop()` trong vòng lặp sẽ gọi `pop` trên danh sách rỗng và gây `IndexError`.
Cần kiểm tra `if not stack` trước `pop`, rồi trả `False`.
## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | `pop` lấy dấu mở, rồi `matches(top, ch)` |
| Đóng thừa | kiểm tra `if not stack` trước `pop` |
| Mở thừa | sau vòng lặp, `return not stack` |

## 5. Số lần push, pop; Big-O

Với chuỗi dài n ký tự:

- Mỗi dấu mở có thể được `push` một lần, tối đa n lần.
- Mỗi dấu đóng hợp lệ có thể làm `pop` một lần, tối đa n lần.
- Thời gian: `O(n)`.
- Bộ nhớ phụ: `O(n)` trong trường hợp chuỗi chỉ toàn dấu mở.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `""` | `True` | `True` |
| `"([)]"` | `False` | `False` |
| `")("` | `False` | `False` |
| `"({[x]})"` | `True` | `True` |
| `"((("` | `False` | `False` |

Chỉ đếm số dấu mở và đóng không đủ, vì `"([)]"` có đủ số lượng nhưng thứ tự/lồng nhau sai.
