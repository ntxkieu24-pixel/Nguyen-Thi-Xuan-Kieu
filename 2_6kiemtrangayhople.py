from operator import truediv

ngay = int(input("ngay: "))
thang = int(input("thang: "))
nam = int(input("nam: "))
if nam % 400 == 0 or (nam % 4 == 0 and nam % 100 != 0):
    nhuan = True
else:
    nhuan = False
match thang:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        so_ngay = 31
    case  4 | 6 | 9 :
        so_ngay = 30
    case 2 :
        if nhuan:
            so_ngay = 29
        else:
            so_ngay = 28
    case _:
        so_ngay = 0
if nam < 1 or ngay < 1 or thang < 1 or thang > 12 or ngay > so_ngay:
    print("Ngày không hợp lệ")
else:
    print("Ngày hợp lệ")
    print(f"Tháng có {so_ngay} ngày")
    ngay += 1
    if ngay > so_ngay:
        ngay = 1
        thang += 1
    if thang > 12:
        thang = 1
        nam += 1
print(f"Ngày kế tiếp:{ngay:02d}/{thang:02d}/{nam:02d}/{nam}")