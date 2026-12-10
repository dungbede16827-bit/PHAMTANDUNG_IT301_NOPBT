"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post.

Hàng chờ là danh sách liên kết đơn có head (khách được gọi tiếp theo) và tail (khách vừa lấy số).
Mỗi node giữ một số thứ tự dạng "VP001". Không dùng list Python để lưu hàng chờ.
"""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Có sẵn. Chuỗi dạng "VP001 -> VP002 -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        """N?i m?t node v?o cu?i h?ng trong O(1)."""
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def remove_first(self):
        """L?y gi? tr? ??u h?ng; b?o l?i n?u h?ng r?ng."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def count(self):
        """??m node b?ng c?ch duy?t t? head trong O(n)."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        """Tr? v? tr? t? 0 c?a l?n xu?t hi?n ??u ti?n, ho?c None."""
        index = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return index
            index += 1
            current = current.next
        return None

    def remove(self, value):
        """X?a l?n xu?t hi?n ??u ti?n v? gi? ??ng head, tail trong O(n)."""
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                if self.head is None:
                    self.tail = None
                return True
            previous = current
            current = current.next
        return False



def take_ticket(line):
    """C?p m? k? ti?p v? n?i kh?ch v?o cu?i h?ng."""
    line.issued += 1
    value = f"VP{line.issued:03d}"
    line.add_last(value)
    return value


def make_line():
    """Có sẵn. Hàng chờ mẫu: đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    """Chu?n h?a m?; ch? nh?n VP theo sau b?i ??ng ba ch? s? ASCII."""
    value = text.strip().upper()
    if len(value) != 5 or value[:2] != "VP" or not value[2:].isascii() or not value[2:].isdigit():
        raise ValueError("S\u1ed1 th\u1ee9 t\u1ef1 ph\u1ea3i c\u00f3 d\u1ea1ng VP v\u00e0 3 ch\u1eef s\u1ed1")
    return value


def call_next(line):
    """L?y kh?ch ??u h?ng."""
    return line.remove_first()


def position(line, text):
    """Tra v? tr? 1-based c?a m? trong h?ng."""
    value = normalize(text)
    index = line.find(value)
    if index is None:
        raise ValueError(f"Kh\u00f4ng c\u00f3 s\u1ed1 {value} trong h\u00e0ng ch\u1edd")
    return index + 1


def leave(line, text):
    """X?a kh?ch kh?i h?ng v? tr? m? ?? chu?n h?a."""
    value = normalize(text)
    if not line.remove(value):
        raise ValueError(f"Kh\u00f4ng c\u00f3 s\u1ed1 {value} trong h\u00e0ng ch\u1edd")
    return value
