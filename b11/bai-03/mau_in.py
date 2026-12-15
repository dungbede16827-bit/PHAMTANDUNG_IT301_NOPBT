"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Mẫu in chứa biến trong ngoặc như {ten_khach}, [ma_don], (tong_tien). Các cặp ngoặc (), [], {} phải mở, đóng đúng cặp,
đúng thứ tự. Phần nằm giữa hai dấu nháy kép "..." là văn bản in nguyên, ngoặc trong đó không tính.
Kiểm tra dùng LinkedStack (danh sách liên kết, đỉnh ở head); không dùng list Python làm ngăn xếp.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        """Đặt value lên đỉnh."""
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Phần tử ở đỉnh, không lấy ra; rỗng báo IndexError("ngăn xếp rỗng")."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def is_empty(self):
        """True nếu rỗng."""
        return self._size == 0

    def size(self):
        """Số phần tử, không duyệt."""
        return self._size


def check_template(text):
    """Kiểm tra mẫu in (vị trí đếm từ 1 theo ký tự của text). Hợp lệ trả None; không thì trả về thông báo lỗi ĐẦU TIÊN gặp khi đọc
    từ trái sang phải:
      - "Vị trí <p>: dấu '<c>' không có dấu mở"
      - "Vị trí <p>: dấu '<c>' không khớp với '<o>' ở vị trí <q>"
      - hết chuỗi còn nháy kép mở: "Vị trí <q>: dấu nháy kép chưa được đóng"
      - hết chuỗi còn ngoặc mở: "Vị trí <q>: dấu '<o>' chưa được đóng" (ngoặc mở gần cuối nhất)."""
    stack = LinkedStack()
    in_quote = False
    quote_position = None
    opening = {"(": ")", "[": "]", "{": "}"}

    for position, char in enumerate(text, start=1):
        if char == '"':
            if in_quote:
                in_quote = False
                quote_position = None
            else:
                in_quote = True
                quote_position = position
            continue

        # Nội dung trong nháy kép là chữ nguyên văn, không xét ngoặc.
        if in_quote:
            continue

        if char in opening:
            stack.push((char, position))
        elif char in PAIRS:
            if stack.is_empty():
                return f"Vị trí {position}: dấu '{char}' không có dấu mở"
            opening_char, opening_position = stack.peek()
            if opening_char != PAIRS[char]:
                return (f"Vị trí {position}: dấu '{char}' không khớp với "
                        f"'{opening_char}' ở vị trí {opening_position}")
            stack.pop()

    if in_quote:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"
    if not stack.is_empty():
        opening_char, opening_position = stack.peek()
        return f"Vị trí {opening_position}: dấu '{opening_char}' chưa được đóng"
    return None


def is_balanced(text):
    """True nếu check_template(text) không báo lỗi."""
    return check_template(text) is None


def clean(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu; rỗng hoặc dài hơn 200 ký tự báo ValueError("Mẫu in phải có từ 1 đến 200 ký tự")."""
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    """Thêm mẫu hợp lệ vào list templates, trả về mẫu; mẫu lỗi báo ValueError(<thông báo của check_template>)."""
    template = clean(text)
    error = check_template(template)
    if error is not None:
        raise ValueError(error)
    templates.append(template)
    return template


def make_templates():
    """Có sẵn. Các mẫu đang dùng."""
    return ["Khách: {ten_khach} - Đơn [ma_don]", "Tổng tiền: (tong_tien) đồng", 'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}']
