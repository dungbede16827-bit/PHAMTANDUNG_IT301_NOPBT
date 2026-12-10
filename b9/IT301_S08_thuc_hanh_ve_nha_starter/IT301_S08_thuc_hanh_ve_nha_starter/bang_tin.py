"""Bảng tin thông báo khóa học của Rikkei Learn (bài thực hành về nhà, Session 08).

Thông báo mới nhất đứng đầu (head), cũ nhất đứng cuối (tail).
Chạy thử: python bang_tin.py
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value          # mã thông báo, ví dụ "TB101"
        self.next = next


class NoticeBoard:
    """Danh sách liên kết đơn có head, tail và size (số thông báo đang hiện)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def post(board, notice_id):
    """Insert a new notice at the head in O(1)."""
    node = Node(notice_id, board.head)
    board.head = node
    if board.tail is None:
        board.tail = node
    board.size += 1

def latest(board, k):
    """Return up to k newest notice ids without changing the board."""
    result = []
    current = board.head
    while current is not None and len(result) < k:
        result.append(current.value)
        current = current.next
    return result

def pin(board, notice_id):
    """Move the first matching node to the head, if present."""
    previous = None
    current = board.head
    while current is not None:
        if current.value == notice_id:
            if previous is None:
                return True
            previous.next = current.next
            if current is board.tail:
                board.tail = previous
            current.next = board.head
            board.head = current
            return True
        previous = current
        current = current.next
    return False

def archive_old(board, keep):
    """Keep the first keep notices and return archived ids in board order."""
    if keep >= board.size:
        return []
    if keep == 0:
        removed = []
        current = board.head
        while current is not None:
            removed.append(current.value)
            current = current.next
        board.head = None
        board.tail = None
        board.size = 0
        return removed
    current = board.head
    for _ in range(keep - 1):
        current = current.next
    archived = current.next
    current.next = None
    board.tail = current
    removed = []
    while archived is not None:
        removed.append(archived.value)
        archived = archived.next
    board.size = keep
    return removed



# Phần B: ghi Big-O thời gian dạng "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)"), n là số thông báo trên bảng tin.
ANSWERS = {
    "post": "O(1)",                 # post của em
    "pin_xau_nhat": "O(n)",         # pin của em, trường hợp xấu nhất
    "archive_old": "O(n)",          # archive_old của em, trường hợp xấu nhất
    "list_post_dau": "O(n)",        # nếu lưu bảng tin bằng list Python, tin mới chèn vào đầu bằng insert(0, notice_id)
}


if __name__ == "__main__":
    board = NoticeBoard()
    for nid in ["TB101", "TB102", "TB103", "TB104", "TB105"]:
        post(board, nid)
    print(board.to_text(), "| size:", board.size)
    print("3 tin mới nhất:", latest(board, 3))
    print("ghim TB101:", pin(board, "TB101"), "|", board.to_text(), "| tail:", board.tail.value)
    print("lưu trữ:", archive_old(board, 2), "|", board.to_text(), "| size:", board.size)
