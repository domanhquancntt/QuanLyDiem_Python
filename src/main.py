import csv

# Ham tinh diem trung binh
def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2

# Ham xep loai sinh vien
def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"

# Doc du lieu tu file CSV
with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    danh_sach = []

    for dong in reader:
        ma = dong["ma_sv"]
        ten = dong["ho_ten"]
        diem1 = float(dong["diem_python"])
        diem2 = float(dong["diem_cSDL"])

        diem_tb = tinh_diem_tb(diem1, diem2)
        loai = xep_loai(diem_tb)

        sinh_vien = [ma, ten, diem_tb, loai]
        danh_sach.append(sinh_vien)

# Hien thi danh sach sinh vien
print("DANH SACH DIEM SINH VIEN")
print("---------------------------------------------")
print("Ma SV\tHo ten\t\tDiem TB\tXep loai")
print("---------------------------------------------")

for sv in danh_sach:
    print(sv[0], "\t", sv[1], "\t", round(sv[2], 2), "\t", sv[3])

# Tim sinh vien co diem trung binh cao nhat
diem_cao_nhat = danh_sach[0]

for sv in danh_sach:
    if sv[2] > diem_cao_nhat[2]:
        diem_cao_nhat = sv

print("---------------------------------------------")
print("SINH VIEN CO DIEM CAO NHAT:")
print("Ma SV:", diem_cao_nhat[0])
print("Ho ten:", diem_cao_nhat[1])
print("Diem trung binh:", round(diem_cao_nhat[2], 2))
