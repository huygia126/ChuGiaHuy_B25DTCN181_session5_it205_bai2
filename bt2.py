so_chinh_nhanh = int(input('Nhập số lượng chi nhánh: '))
so_lop_hoc     = int(input('Nhập số lớp học của mỗi chi nhánh: '))



for chi_nhanh in range(1,so_chinh_nhanh + 1):  
    tong_hs = 0
    print(f'Chi nhánh {chi_nhanh}')
    
    for lop_hoc in range(1, so_lop_hoc + 1):
        so_luong = int(input(f'Nhập số học viên lớp {lop_hoc}: '))
        tong_hs += so_luong 


    print(f'Chi nhánh {chi_nhanh}: {tong_hs} học viên')