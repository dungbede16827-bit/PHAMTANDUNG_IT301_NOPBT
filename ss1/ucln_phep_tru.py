def ucln_pheptru(a,b):
    while a != b :
        if a > b :
            a = a -b 
        else :
            b = b-a 
    return a 

print ("Uoc chung lon nhat : UCLN(26,4)=", ucln_pheptru(26,4))
print ("Uoc chung lon nhat : UCLN(1000,2)=", ucln_pheptru(1000,2))