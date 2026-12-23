P = int(input("Số tiền gửi: "))
r = float(input("Lãi suất (%/năm): "))
n = int(input("Số năm: "))
A = int(P * (1 + r / 100) ** n)
lai = A - P
print(f"Sau {n} năm nhận được: {A:,} đ".replace(",", "."))
print(f"Tiền lãi: {lai:,} đ".replace(",", "."))
