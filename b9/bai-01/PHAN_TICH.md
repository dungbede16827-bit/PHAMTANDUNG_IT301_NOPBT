# Ph?n t?ch v? thi?t k?: Viettel Post Waiting Line CLI

## 1. Input / Output

| Ch?c n?ng | Input | Output khi th?nh c?ng | Tr??ng h?p bi?n / l?i |
|---|---|---|---|
| Xem h?ng ch? | L?a ch?n `1` | In chu?i t? `head` ??n `None` v? `?ang ch?: n kh?ch`. | H?ng r?ng: `None`, `?ang ch?: 0 kh?ch`. Kh?ng thay ??i h?ng. |
| L?y s? | L?a ch?n `2` | T?ng b? ??m `issued`, n?i `VPnnn` v?o `tail`; in s? m?i v? s? kh?ch ph?a tr??c. | H?ng r?ng v?n n?i node l?m `head = tail`; s? c? kh?ng t?i s? d?ng. |
| G?i kh?ch | L?a ch?n `3` | L?y gi? tr? `head`, x?a node ??u; in l?i m?i. | R?ng: b?t `IndexError` v? in `Kh?ng c?n kh?ch trong h?ng ch?.`; kh?ng d?ng ch??ng tr?nh. X?a node cu?i ??t c? `head`, `tail` th?nh `None`. |
| Tra v? tr? | L?a ch?n `4`, m? s? | Chu?n h?a m?, tra v? tr? 1-based, in v? tr? v? s? kh?ch ph?a tr??c. | `vp003` h?p l? th?nh `VP003`; m? sai d?ng b?o `L?i: S? th? t? ph?i c? d?ng VP v? 3 ch? s?`; m? h?p l? nh?ng v?ng b?o `L?i: Kh?ng c? s? VPxxx trong h?ng ch?`. |
| Kh?ch b? v? | L?a ch?n `5`, m? s? | Chu?n h?a m?, x?a node ??u ti?n kh?p, b?o kh?ch r?i h?ng. | Sai d?ng / kh?ng c? s?: in `L?i: ...`, gi? h?ng nguy?n. X?a `tail` th? l?i tail v? node tr??c; x?a node duy nh?t l?m h?ng r?ng. |
| Tho?t | L?a ch?n `6` | In `B?u c?c ??ng c?a. H?n g?p l?i!` r?i d?ng. | ? |
| L?a ch?n kh?c | Chu?i kh?c `1`?`6` | In `L?a ch?n kh?ng h?p l?, vui l?ng nh?p s? t? 1 ??n 6.` | Ti?p t?c v?ng l?p. |

## 2. Lu?ng ch??ng tr?nh

1. T?o h?ng b?ng `make_line()` (c?p VP001?VP004).
2. In menu, ??c l?a ch?n; x? l? ??ng m?t ch?c n?ng.
3. B?t `ValueError` cho m? nh?p sai / kh?ng t?n t?i; ri?ng g?i kh?ch b?t `IndexError` c?a `remove_first`.
4. L?p l?i sau m?i thao t?c l?i ho?c th?nh c?ng; l?a ch?n 6 k?t th?c.

M? gi?:

```text
line = make_line()
l?p:
    in menu; ??c l?a ch?n
    n?u 1: in to_text v? count
    n?u 2: c?p ticket, in ticket v? count - 1
    n?u 3: th? remove_first; n?u r?ng in th?ng b?o r?ng
    n?u 4: ??c m?; in position; n?u ValueError in L?i
    n?u 5: ??c m?; leave; n?u ValueError in L?i
    n?u 6: in l?i t?m bi?t; d?ng
    n?u kh?c: in th?ng b?o l?a ch?n sai
```

C?c ph??ng th?c nghi?p v? kh?ng ??c input / in output. `WaitingLine` ch? d?ng li?n k?t node; kh?ng l?u h?ng b?ng list Python.

## 3. S? ?? head, tail

K? hi?u `[VPxxx]` l? node v? `None` l? k?t th?c li?n k?t.

Ban ??u:

```text
head                                             tail
  |                                                |
  v                                                v
[VP001] -> [VP002] -> [VP003] -> [VP004] -> None
```

Sau g?i kh?ch VP001 (`remove_first`):

```text
head                                  tail
  |                                     |
  v                                     v
[VP002] -> [VP003] -> [VP004] -> None
```

Sau c?p VP005 (`add_last`):

```text
head                                                       tail
  |                                                          |
  v                                                          v
[VP002] -> [VP003] -> [VP004] -> [VP005] -> None
```

Sau khi kh?ch cu?i VP005 b? v? (`remove`):

```text
head                                  tail
  |                                     |
  v                                     v
[VP002] -> [VP003] -> [VP004] -> None
```

Node VP004 tr? th?nh `tail` v? `tail.next` l? `None`. L?n c?p s? sau n?i node m?i v?o VP004, kh?ng l?m m?t kh?ch m?i.

## 4. Tr??ng h?p bi?n

| Ph??ng th?c | Tr??ng h?p | Tr??c | K?t qu? mong ??i |
|---|---|---|---|
| `remove_first` | R?ng | `head = tail = None` | N?m `IndexError("danh s?ch r?ng, kh?ng c? ph?n t? ?? l?y")`; tr?ng th?i kh?ng ??i. |
| `remove_first` | M?t node | `head = tail = A` | Tr? `A`; `head = tail = None`. |
| `remove_first` | Nhi?u node | `A -> B` | Tr? `A`; head l? B, tail gi? nguy?n. |
| `remove` | R?ng | Kh?ng c? node | Tr? `False`; head/tail v?n None. |
| `remove` | M?t node, tr?ng head v? tail | `A` | Tr? `True`; head/tail th?nh None. |
| `remove` | Tr?ng head | `A -> B` | Tr? `True`; head l? B, tail kh?ng ??i. |
| `remove` | Tr?ng tail | `A -> B` | Tr? `True`; tail l?i v? A, `A.next = None`. |
| `remove` | Kh?ng c? | `A -> B`, x?a X | Tr? `False`; li?n k?t, head, tail kh?ng ??i. |
| `remove` | Tr?ng gi? tr? | `A -> B -> A` | Ch? x?a l?n xu?t hi?n ??u ti?n. |

## 5. Big-O

| Ph??ng th?c | Big-O | L? do |
|---|---|---|
| `add_last` | O(1) | C? `tail`, n?i node tr?c ti?p. |
| `remove_first` | O(1) | D?ch head; ch? c?p nh?t tail n?u v?a r?ng. |
| `count` | O(n) | Duy?t to?n b? node. |
| `find` | O(n) | T?m tuy?n t?nh v? tr? ??u ti?n. |
| `remove` | O(n) | T?m node v? node tr??c; x?a tail kh?ng c?n duy?t l?n hai. |
| `take_ticket` | O(1) | T?ng b? ??m v? g?i `add_last`. |
| `call_next` | O(1) | G?i `remove_first`. |
| `position` | O(n) | Chu?n h?a O(1), r?i `find`. |
| `leave` | O(n) | Chu?n h?a O(1), r?i `remove`. |
| `to_text` | O(n) | Duy?t to?n b? node ?? t?o chu?i. |
