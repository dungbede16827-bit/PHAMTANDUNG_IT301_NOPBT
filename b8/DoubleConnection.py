from employee import Employee,DNode
class DoubleList:
    def __int__(self):
        self.head = None

    def add_first(self,value):
        new_node = DNode(value)

        if self.head is None :
            self.head = new_node 
            return

        new_node.next =self.head
        self.head.prev = new_node
        self.head = new_node

        def display(self):
            if self.head is None:
                print("Danh sách rỗng")
                return

            print("Danh sách nhân viên: ")
            current = self.head
            while current is not None:
                print(f"Mã nhân viên: {current.value.id} | Họ tên: {current.value.name} | Quê quán: {current.value.address} | Phòng ban: {current.value.department}")
                current = current.next