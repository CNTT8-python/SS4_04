s = "c" 
tong_hd = 0
tong_tien = 0
t_l = 0

while s != "k" and s != "K":
    stt = tong_hd + 1 
    gia_tri = int(input(f"Khách hàng {stt} - Nhập giá trị hóa đơn: "))
    
    tong_hd += 1 
    tong_tien += gia_tri
    
    if gia_tri >= 1000000:  
        t_l += 1
        
    s = input("Có muốn nhập tiếp không? (C/K): ")

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {tong_hd} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {tong_tien} VND")  
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {t_l} hóa đơn.")

# Quy tắc 4: Xử lý an toàn hệ thống khi tổng số hóa đơn bằng 0
if tong_hd > 0:
    ty_le_phan_tram = round((t_l / tong_hd) * 100, 1)
    print(f"Tỷ lệ hóa đơn lớn đạt: {ty_le_phan_tram}% trên tổng số đơn hàng.")
else:
    print("Tỷ lệ hóa đơn lớn đạt: 0.0% trên tổng số đơn hàng.")