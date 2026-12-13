# Phân tích lỗi: hàng yêu cầu hỗ trợ dùng deque

## 1. Chạy tay kịch bản (mã hiện tại)

| Thao tác | waiting (trái → phải) | Trả về |
|---|---|---|
| Khởi tạo | `deque([])` | |
| `add(YC01)` | `deque(['YC01'])` | |
| `add(YC02)` | `deque(['YC01', 'YC02'])` | |
| `add(YC03)` | `deque(['YC01', 'YC02', 'YC03'])` | |
| `add_urgent(GAP1)` (mã cũ dùng `append`) | `deque(['YC01', 'YC02', 'YC03', 'GAP1'])` | |
| `serve()` lần 1 | `deque(['YC01', 'YC02', 'YC03'])` | `GAP1` |
| `serve()` lần 2 | `deque(['YC01', 'YC02'])` | `YC03` |
| `serve()` lần 3 | `deque(['YC01'])` | `YC02` |

ADT đang hoạt động: ngăn xếp (mã cũ dùng `append` rồi `pop`), không phải hàng đợi.

## 2. Vì sao GAP1 vẫn ra đầu tiên

GAP1 không thực sự nằm đầu; nó được thêm vào cuối bằng `append`, nhưng `serve` dùng `pop` nên lấy phần tử cuối và trả GAP1 trước. Sau đó, hàng lấy YC03, YC02, tức đảo thứ tự. Nếu thêm yêu cầu thường sau GAP1, mã mới nhất ở cuối sẽ được phục vụ trước GAP1.

## 3. Sửa serve, add_urgent; hai yêu cầu gấp

`add_urgent` dùng `appendleft`: G1 được đưa lên đầu, G2 thêm sau đó bằng `appendleft` thì G2 đứng trước G1. `serve` dùng `popleft`, nên hai yêu cầu gấp được phục vụ theo thứ tự mới nhất trước: `G2, G1`.
Đúng đặc tả: nhiều yêu cầu gấp luôn đứng trước yêu cầu thường, và yêu cầu gấp đến sau đứng trước yêu cầu gấp đến trước.

## 4. Hàng rỗng

`serve` kiểm tra `if not self.waiting` trước `popleft` và trả `None`. Không ghi `None` vào `recent`, vì danh sách gần nhất chỉ chứa yêu cầu thực sự đã được phục vụ.

## 5. recent với maxlen

`recent` dùng `appendleft`; `deque(maxlen=3)` sẽ tự bỏ phần tử ở **bên phải** khi thêm phần tử thứ tư. Danh sách mới nhất trước nên không cần đảo. Nếu dùng `append`, phần tử mới nhất sẽ ở bên phải và `recent_list` phải dùng `reversed(self.recent)` rồi chuyển thành danh sách.

## 6. Bộ dữ liệu thử

| Chuỗi thao tác | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: `serve()` | `None`, `recent_list() == []` | Đúng |
| Chỉ có yêu cầu gấp: `add_urgent("G1")`; `serve()` | `G1`, `recent_list() == ["G1"]` | Đúng |
| Phục vụ 5 lượt: thêm A, B, C, D, E rồi gọi `serve()` 5 lần | `[A, B, C, D, E]`; gần nhất `["E", "D", "C"]` | Đúng |
| Xen kẽ: thêm A, B; G1; `serve()` hai lượt; thêm C; `serve()` hai lượt | `G1, A, B, C`; gần nhất `["C", "B", "A"]` | Đúng |

## 7. Big-O

| Thao tác | Thời gian |
|---|---|
| `add(code)` | `O(1)` |
| `add_urgent(code)` | `O(1)` |
| `serve()` | `O(1)` |
| `recent_list()` | `O(1)` hiện thực trả tối đa 3 phần tử, có thể xem là `O(1)` |
