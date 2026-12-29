list_players = [
    {"id": 1, "full_name": "Nguyen Quang Hai", "position": "Tien dao"},
    {"id": 2, "full_name": "Do Hung Dung", "position": "Tien ve"},
    {"id": 3, "full_name": "Bui Tien Dung", "position": "Thu mon"},
    {"id": 4, "full_name": "Nguyen Tien Linh", "position": "Tien dao"},
    {"id": 5, "full_name": "Que Ngoc Hai", "position": "Hau ve"},
    {"id": 6, "full_name": "Hoang Duc", "position": "Tien ve"},
    {"id": 7, "full_name": "Dang Van Lam", "position": "Thu mon"}
]

list_players.sort(key=lambda ct:ct["position"].lower())

def binary_search(a,position,low,high):
    position = position.strip().lower()
    if low <= high :
        mid = (low + high) // 2 

        vi_tri = a[mid]["position"].lower()

        if position == vi_tri :
            left = right = mid 

            while left > 0 and a[left -1]["position"].lower() == position :
                left -= 1
            while right > len(a)-1  and a[right +1]["position"].lower() == position :
                right += 1 

            return a[left:right + 1] 
        elif position > vi_tri :
            return binary_search(a,position,mid + 1 ,high )
        else :
            return binary_search(a,position,low,mid -1)

    return []

position = input("chọn vị trí cần kiểm tra ") 

result = binary_search(list_players,position,0,len(list_players))
if result:
    print("Danh sach cau thu tim thay:")

    for ct in result:
        print(f"Ma cau thu: {ct['id']}")
        print(f"Ho ten: {ct['full_name']}")
        print(f"Vi tri thi dau: {ct['position']}")
        print("----------------------")

else:
    print("Khong tim thay cau thu!")


