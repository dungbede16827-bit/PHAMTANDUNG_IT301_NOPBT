from Employee import Employee, Node

class SingleList:
    def __init__(self):
        self.head = None


    def add_first(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head = new_node

    def display(self):
        if self.head is None:
            print("Danh sách rỗng")
            return

        print("Danh sách các nhân viên: ")
        current = self.head
        while current is not None:
            print(f"Mã nhân viên: {current.value.id} | Họ tên: {current.value.name} | Quê quán: {current.value.address} | Phòng ban: {current.value.department}")
            current = current.next

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    def remove_employee(self, id):
        current = self.head
        previous = None

        while current is not Node:
            if current.value.id == id:
                if previous is None:  # Trường hợp xóa phần tử đầu tiên
                    self.head = self.head.next
                    return True

                # previous != None: Node cần xóa ở bên trong (cần xóa node current)
                previous.next = current.next
                return True
            previous = current
            current = current.next
        return False
    

#Test
e1 = Employee("e01","Nguyễn Tuấn Anh","Hà Giang","Kế toán")
e2 = Employee("e02","Phạm Đức Bình","Thái Nguyên","Nhân sự")
e3 = Employee("e03","Nguyễn Cao Cường","Ninh Bình","Giám đốc")
e4 = Employee("e04","Trần Thanh Tâm","Hải Phòng","Kế toán")

list = SingleList()

list.add_first(e1)
list.add_first(e2)
list.append(e3)
list.add_first(e4)

list.display()

if list.remove_employee("e04"):
    print("Đã xóa nhân viên có mã: e04")
else:
    print("Không có được nhân viên có mã: e04")

print("Danh sách sau khi xóa: ")
list.display()