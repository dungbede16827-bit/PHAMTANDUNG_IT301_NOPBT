class Book:
    def __init__ (self, id, name,author,publisher):
        self._id = id
        self._name = name 
        self._author = author
        self._publisher = publisher

class HashFunctionBook:
    def init_(self, capacity):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self , key):
        value = 0 
        for ch in key :
            value = value * 31 + ord(ch)
        return value % self._capacity

    def put_id(self, book : Book) :
        bucket = self._buckets[self._index(book._id)]

        for b in bucket:
            if b._id == book._id:
                b = book
        bucket.append(book)
        self._size += 1

    def get_id(self, id):
        bucket = self._buckets[self._index(id)]
        for b in bucket:
            if b._id == id:
                return b
        return None
    def put_name(self, book : Book) :
        bucket = self._buckets[self._index(book._name)]

        for b in bucket:
            if b._name == book._name:
                b = book
        bucket.append(book)
        self._size += 1

    def get_name(self, name):
        result = []
        bucket = self._buckets[self._index(name)]
        for b in bucket:
            if b._name == name:
                result.append(b)
        return result
b1 = Book("b01", "Lap trinh 1", "Author 1", "Publisher 1")
b2 = Book("b01", "Lap trinh 2", "Author 2", "Publisher 2")
b3 = Book("b01", "Lap trinh 1", "Author 1", "Publisher 3")
b4 = Book("b01", "Lap trình 1", "Author 2", "Publisher 4")
b5 = Book("b01", "Lap trình 1", "Author 1", "Publisher 5")

list_search_by_name = HashFunctionBook(10)
list_search_by_name.put_name(b1)
list_search_by_name.put_name(b2)
list_search_by_name.put_name(b3)
list_search_by_name.put_name(b4)
list_search_by_name.put_name(b5)

name = "Lập trình 2"
result = list_search_by_name. get_name(name)

if len(result) == 0:
    print(f"Khong tim thay sach nao co ten: {name}")
else:
    print(f"Tim thấy {len(result)} sách có tên: {name}")