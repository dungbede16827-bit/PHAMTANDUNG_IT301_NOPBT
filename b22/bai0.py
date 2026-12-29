
list_employees = [
    {"id": 1, "full_name": "Lý Chí Thành", "department": "HR"},
    {"id": 2, "full_name": "Bùi Đức Anh", "department": "Engineering"},
    {"id": 3, "full_name": "Vũ Trịnh Tấn", "department": "Marketing"},
    {"id": 4, "full_name": "Nguyễn Đức Anh", "department": "HR"},
]

# Sap xep theo ho ten day du
list_employees.sort(key=lambda nv: nv["full_name"].lower())


def binary_search_by_name(a, name, low, high):
    name = name.strip().lower()

    if low <= high:
        mid = (low + high) // 2

        ten_giua = a[mid]["full_name"].strip().lower()

        if name == ten_giua:
            left = right = mid

            # Tim cac nhan vien trung ten ben trai
            while left > 0 and a[left - 1]["full_name"].lower() == name:
                left -= 1

            # Tim cac nhan vien trung ten ben phai
            while right < len(a) - 1 and a[right + 1]["full_name"].lower() == name:
                right += 1

            return a[left:right + 1]

        elif name > ten_giua:
            return binary_search_by_name(a, name, mid + 1, high)

        else:
            return binary_search_by_name(a, name, low, mid - 1)

    return []


name = input("Nhap ho ten can tim: ")

result = binary_search_by_name(
    list_employees, name, 0, len(list_employees) - 1
)

if result:
    print("Tim thay nhan vien:")

    for e in result:
        print(f"Ma nhan vien: {e['id']}")
        print(f"Ho ten: {e['full_name']}")
        print(f"Phong ban: {e['department']}")
        print("--------------------")
else:
    print("Khong tim thay nhan vien:", name)
