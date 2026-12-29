from math import e
from os import name


list_employees = [
    {"id": 1, "full_name": "Lý Chí Thành", "department": "HR"},
    {"id": 2, "full_name": "Bùi Đức Anh", "department": "Engineering"},
    {"id": 3, "full_name": "Vũ Trịnh Tấn", "department": "Marketing"},
    {"id": 4, "full_name": "Lưu Hoàng Quân", "department": "HR"}
     
]
list_employees.sort(key=lambda nv:nv["department"].lower())
def binary_search(a,department,low,high):
    department = department.strip().lower()

    if low <= high:
        mid = (low + high) //2 

        phong_ban = a[mid]["department"].lower()
        if department == phong_ban :
            left = right = mid 

            while left > 0 and a[left - 1 ]["department"].lower() == department:
                left -=1
            while right < len(a) -1 and a[right +1 ]["department"].lower() == department:
                right +=1

            return a[left:right+1]
    elif department > phong_ban :
        return binary_search(a,department, mid + 1 , high)
    else:
        return binary_search(a,department,low,mid-1)

department = input("nhập phong cach can tim :") 

result = binary_search(
    list_employees,department,0,len(list_employees)-1
)

if result :
    print("danh sách nhân viên tìm thấy ")
    for i in result :
        print(f"id {i["id"]}")
        print(f"name :{i["full_name"]}")
        print(f"phòng ban {i["department"]}")
else :
    print("không tìm thấy nv")        