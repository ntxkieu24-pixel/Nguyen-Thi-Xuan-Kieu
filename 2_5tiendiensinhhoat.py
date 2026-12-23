cu = int(input("Chỉ số cũ: "))
moi = int(input("Chỉ số mới: "))
if moi < cu:
    print("Lỗi: Chỉ số tháng này nhỏ hơn tháng trước")
else:
    kwh = moi - cu
    con_lai = kwh
    tien = 0
    bac = [
        (50, 1984),
        (50, 2050),
        (100, 2380),
        (100, 2998),
        (100, 3350),
        (float('inf'), 3460)
    ]
    for so_kwh, don_gia in bac:
        if con_lai <= 0:
            break
        dung = min(con_lai, so_kwh)
        tien += dung * don_gia
        con_lai -= dung
    thue = round(tien * 0.08)
    tong = tien + thue
    print(f"Điện tiêu thụ: {kwh} kWh")
    print(f"Tiền điện: {tien:,} đ".replace(",", "."))
    print(f"Thuế GTGT (8%): {thue:,} đ".replace(",", "."))
    print(f"Tổng cộng: {tong:,} đ".replace(",", "."))
