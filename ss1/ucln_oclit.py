def ucln_oclit(a,b):
    r = a % b
    while r != 0:
        a = b
        b= r

        r = a % b
    

    return b

m = int (input("nhap so nguyen duong m : "))
n = int (input("nhap so nguyen duong n : "))
print ("Uoc chung lon nhat : UCLN(",m",",n") = " , ucln_oclit(m,n))