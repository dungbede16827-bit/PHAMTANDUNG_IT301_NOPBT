"""Ba hàm tiện ích cho bảng tin, do trợ lý AI viết (Phần C, Mức AI: AI-2).

AI nhắn kèm: "Đã viết xong ba hàm, chạy test_ai_bang_tin.py đều xanh."
"""
from bang_tin import NoticeBoard


def remove_all(board, notice_id):
    """X?a m?i th?ng b?o c? m? notice_id; c?p nh?t head, tail v? size."""
    removed = 0
    previous = None
    current = board.head
    while current is not None:
        if current.value == notice_id:
            if previous is None:
                board.head = current.next
            else:
                previous.next = current.next
            if current is board.tail:
                board.tail = previous
            board.size -= 1
            removed += 1
        else:
            previous = current
        current = current.next

    if board.head is None:
        board.tail = None
    return removed


def count_with_prefix(board, prefix):
    """Đếm số thông báo có mã bắt đầu bằng prefix (ví dụ "KT" cho thông báo kiểm tra)."""
    total = 0
    current = board.head
    while current is not None:
        if current.value.startswith(prefix):
            total += 1
        current = current.next
    return total


def oldest(board):
    """Trả mã thông báo cũ nhất (ở tail) trong O(1); bảng tin rỗng thì trả None."""
    if board.tail is None:
        return None
    return board.tail.value


if __name__ == "__main__":
    print(NoticeBoard().to_text())
