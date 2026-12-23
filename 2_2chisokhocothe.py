can_nang, chieu_cao = map(float,input().split())
if chieu_cao > 3:
    chieu_cao = chieu_cao / 100
bmi = can_nang / (chieu_cao ** 2)
if bmi <18.5:
    loai = "thieu can"
elif bmi < 23:
    loai = "binh thuong"
elif bmi < 25:
    loai = "thua can"
else:
    loai = "beo phi"
print(f"BMI = {bmi:.2f}")
print(loai)
