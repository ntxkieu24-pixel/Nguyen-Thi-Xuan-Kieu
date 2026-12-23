cc = float(input("điểm chuyên cần:"))
gk = float(input("Điểm giữ kỳ: "))
thi = float(input("Điểm thi: "))
if not (0 <= cc <= 10 and 0 <= gk <= 10 and 0 <= thi <= 10):
    print("Điểm không hợp lệ")
else:
    dtb = round(cc * 0.1 + gk * 0.3 + thi * 0.6,1)
    if dtb >= 8.5:
        chu = "A"
        he4 = 4
    elif dtb >= 7.0:
        chu = "B"
        he4 = 3
    elif dtb >= 5.5:
        chu = "C"
        he4 = 2
    elif dtb >= 4.0:
        chu = "D"
        he4 = 1
    else:
        chu = "E"
        he4 = 0
    if he4 >= 1:
        ketluan = "Đạt"
    else:
        ketluan = "Không đạt"
    print(f"Điểm học phần:{dtb:.1f} - {chu} - {he4} - {ketluan}")
