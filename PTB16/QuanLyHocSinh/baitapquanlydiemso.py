
n = int(input("Nhập số lượng học sinh trong lớp: "))
diem_so=[]
for i in range (n):
    while True:
        diem = float(input(f"Nhập điểm cho học sinh thứ {i + 1} (từ 0 - 10): "))

        if 0<= diem <= 10:
            diem_so.append(diem)
            break
        else:
            print("diem khong hop le")
#-- Khai bao cac bien --
tong_diem = 0
so_luong_dat = 0
so_luong_chua_dat = 0
danh_sach_xuat_sac = []
#-- Khai bao cac bien --

diem_so.sort()
max_diem = diem_so[n - 1]
min_diem = diem_so[0]
for diem in diem_so:
    tong_diem = tong_diem + diem

   # if diem > max_diem:
       # max_diem = diem 
    #if diem < min_diem:
       # min_diem = diem
    if diem >= 5:
        so_luong_dat = so_luong_dat + 1
    if diem < 5:
        so_luong_chua_dat = so_luong_chua_dat + 1
    if diem >= 8:
        danh_sach_xuat_sac.append(diem)

    

diem_trung_binh = tong_diem/n


#-- output --
print ("Diem trung binh: ", diem_trung_binh)
print ("Diem cao nhat: ", max_diem)
print ("Diem thap nhat: ", min_diem)
print ("Thong Ke:")
print ("+ So hoc sinh Dat:", so_luong_dat)
print ("+ So hoc sinh Chua Dat:", so_luong_chua_dat)
print("Cac diem so xuat sac:", danh_sach_xuat_sac)




