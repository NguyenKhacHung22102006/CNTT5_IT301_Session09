"""Kiểm tra dấu ngoặc trong mẫu tin nhắn gửi khách hàng Tiki."""
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

def matches(open_ch, close_ch):
    # True nếu dấu mở open_ch và dấu đóng close_ch là một cặp: (), [] hoặc {}.
    pairs = {"(": ")", "[": "]", "{": "}"}
    return pairs.get(open_ch) == close_ch


def is_balanced(template):
    # True nếu mọi dấu ngoặc trong mẫu tin nhắn mở, đóng đúng cặp và đúng thứ tự lồng nhau.
    stack = []
    for ch in template:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack:
                return False
            top = stack.pop()
            if not matches(top, ch):
                return False
    return not stack


if __name__ == "__main__":
    templates = [
        "Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).",
        "Mã {ma_giam] giảm 10%",
        "Đơn (dự kiến {ngay}",
        "Hoàn tiền) cho đơn {ma_don}",
        "Không có ngoặc",
    ]
    for t in templates:
        print("Hợp lệ" if is_balanced(t) else "Sai ngoặc", "|", t)
