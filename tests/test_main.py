import sys
sys.path.insert(0, "src")

from main import tinh_diem_tb, xep_loai

# Kiem tra ham tinh diem trung binh
assert tinh_diem_tb(8, 7) == 7.5
assert tinh_diem_tb(9, 9) == 9.0

# Kiem tra ham xep loai
assert xep_loai(8.5) == "Gioi"
assert xep_loai(7.0) == "Kha"
assert xep_loai(5.5) == "Trung binh"
assert xep_loai(4.0) == "Yeu"

print("Tat ca cac phep kiem tra deu thanh cong!")
