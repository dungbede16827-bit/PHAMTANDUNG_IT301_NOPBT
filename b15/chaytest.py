
class SanPham:
    def __init__(self, id, name, nha_san_xuat):
        self._id = id
        self._name = name
        self._nha_san_xuat = nha_san_xuat


class HashTable:
    def __init__(self, capacity):
        self._capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key):
        value = 0
        for ch in key:
            value = value * 31 + ord(ch)
        return value % self._capacity

    # Them san pham theo ma
    def put_id(self, value: SanPham):
        bucket = self.buckets[self._index(value._id)]

        for i in range(len(bucket)):
            if bucket[i]._id == value._id:
                bucket[i] = value
                return

        bucket.append(value)
        self._size += 1

    # Tim san pham theo ma
    def get_id(self, id):
        bucket = self.buckets[self._index(id)]

        for sp in bucket:
            if sp._id == id:
                return sp
        return None

    # Tim san pham theo ten
    def get_name(self, name):
        for bucket in self.buckets:
            for sp in bucket:
                if sp._name.lower() == name.lower():
                    return sp
        return None

    # Tim san pham theo nha san xuat
    def get_nha_san_xuat(self, nha_sx):
        ket_qua = []

        for bucket in self.buckets:
            for sp in bucket:
                if sp._nha_san_xuat.lower() == nha_sx.lower():
                    ket_qua.append(sp)

        return ket_qua


# Test thu

# Khoi tao 5 san pham
sp1 = SanPham("SP01", "iPhone 17", "Apple")
sp2 = SanPham("SP02", "Galaxy S25", "Samsung")
sp3 = SanPham("SP03", "Redmi Note 14", "Xiaomi")
sp4 = SanPham("SP04", "MacBook Air", "Apple")
sp5 = SanPham("SP05", "ThinkPad X1", "Lenovo")

ds = HashTable(10)

ds.put_id(sp1)
ds.put_id(sp2)
ds.put_id(sp3)
ds.put_id(sp4)
ds.put_id(sp5)


# 1. Tim kiem theo ma san pham
id = input("Nhap ma san pham can tim: ")
result = ds.get_id(id)

if result is not None:
    print("Tim thay san pham:")
    print(result._id, result._name, result._nha_san_xuat)
else:
    print("Khong tim thay san pham co ma:", id)


# 2. Tim kiem theo ten san pham
name = input("\nNhap ten san pham can tim: ")
result = ds.get_name(name)

if result is not None:
    print("Tim thay san pham:")
    print(result._id, result._name, result._nha_san_xuat)
else:
    print("Khong tim thay san pham co ten:", name)


# 3. Tim kiem theo nha san xuat
nha_sx = input("\nNhap nha san xuat can tim: ")
result = ds.get_nha_san_xuat(nha_sx)

if len(result) > 0:
    print("Cac san pham cua nha san xuat", nha_sx, "la:")
    for sp in result:
        print(sp._id, sp._name, sp._nha_san_xuat)
else:
    print("Khong tim thay nha san xuat:", nha_sx)
