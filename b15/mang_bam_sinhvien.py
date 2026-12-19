class SinhVien:
    def __init__(self, id, name, class_name):
        self._id = id
        self._name = name
        self._class_name = class_name

class HashTable:
    def __init__(self, capacity):
        self._capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        value = 0
        for ch in key:
            value = value*31 + ord(ch)
        return value % self._capacity

    def put_id(self, value: SinhVien):
            id = value._id
            bucket = self.buckets[self._index(value._id)]
            for sv in bucket:
                 if sv._id == value._id:
                      sv = value
                      return
            bucket.append(value)
            self._size += 1

    def get_id(self, id):
         bucket = self.buckets[self._index(id)]
         for sv in bucket:
              if sv._id == id:
                   return sv
         return None



# Test thử
sv1 = SinhVien("sv01","Nguyễn Văn Cường","CNTT1")
sv2 = SinhVien("sv02","Trần Đức Nam","CNTT2")
sv3 = SinhVien("sv03","Đinh Đức Dũng","CNTT2")
sv4 = SinhVien("sv04","Lại Thu Trà","CNTT1")

ds = HashTable(10)
ds.put_id(sv1)
ds.put_id(sv2)
ds.put_id(sv3)
ds.put_id(sv4)

id = "sv03"
result = ds.get_id(id)
if result is not None:
     print(f"Tìm thấy sinh viên: Mã sv: {result._id} - Họ tên: {result._name} - Lớp: {result._class_name}")
else:
     print(f"Không tìm thấy sinh vien có mã: {id}")

    