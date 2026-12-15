
class CongViec :
    def __init__(self,ma,ten,ngay,status):
        self.ma = ma
        self.ten = ten 
        self.ngay = ngay 
        self.status = status

    def hien_thi(self):
        print("mã công việc : ",self.ma)
        print("Tên công việc :", self.ten)
        print("Ngày thực hiện :",self.ngay)
        print("Trạng thái :", self.status)


class Stack :
    def __init__(self):
        self.ds = []

    # thêm công việc 
    def push(self,cv):
        self.ds.append(cv)
        print("thêm công việc thành công !")

    # Lấy và xóa công việc trên đỉnh 
    def pop(self):
        if len(self.ds) == 0 :
            print("Stack rỗng ! ")
            return None
        

        return self.ds.pop()

    # Xem công việc trên đỉnh 
    def peek(self):
        if len(self.ds) == 0:
            print("stack rỗng!")
            return None  

        return self.ds[-1]

    # Hiển thị tất cả công việc 
    def hien_thi(self):
        if len(self.ds) == 0 :
            print("chưa có công việc !")
            return
        for cv in reversed(self.ds): #là hàm dùng để đảo ngược thứ tự các phần tử của một chuỗi hoặc danh sách
            cv.hien_thi()

    # tìm kiếm theo mã 
    def tim_theo_ma(self,ma):
        for i in self.ds:
            if i.ma == ma :
                i.hien_thi()
                return
            print("không tìm thấy công việc !")
                


           
    # tìm kiếm theo tên 
    def tim_theo_ten(self,ten):
        tim_thay = False

        for cv in self.ds :
            if ten.lower() in cv.ten.lower():
                cv.hien_thi()
                tim_thay = True

            if not tim_thay :
                print("không tìm thấy công việc !")

    # cập nhật công việc 
    def cap_nhat(self , ma ):
        for cv in self.ds :
            if cv.ma == ma :
                print("nhập thông tin mới :")
                cv.ten = input("tên công việc mới :")
                cv.ngay = input("ngày thực hiện mưới :")
                cv.status = input("Trạng thái mới :")

                print("cập nhật thành công")
                return
            print("không tìm thấy công việc !")


    # CHương trình chính 

stack = Stack()

while True :
    print("\n--------------- QUẢN LÝ CÔNG VIỆC -----------------")
    print("1. Thêm mới 1 công việc")
    print("2. Hiển thị tất cả công việc")
    print("3. Tìm kiếm công việc theo mã công việc")
    print("4. Tìm kiếm công việc theo tên công việc")
    print("5. Cập nhật thông tin công việc")
    print("6. Thoát")

    chon = input("nhập lựa chọn : ")

    if chon == "1":
        ma = input("Nhập mã công việc: ")
        ten = input("Nhập tên công việc: ")
        ngay = input("Nhập ngày thực hiện: ")
        status = input("Nhập trạng thái: ")

        cv = CongViec(ma,ten,ngay,status)
        stack.push(cv)

    elif chon == "2" :
        stack.hien_thi()

    elif chon == "3" :
        ma = input("nhập mã cần tìm : ") 
        stack.tim_theo_ma(ma)

    elif chon == "4" :
        ten = input("nhập tên cần tìm :")
        stack.tim_theo_ten(ten)

    elif chon == "5" :
        ma = input("nhập mã cần cập nhật :")
        stack.cap_nhat(ma)

    elif chon == "6" :
        print("đã thoát chương trình!")
        break

    else :
        print("lựa chọn không hợp lệ!")

