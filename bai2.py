print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 3):
    print(f"\n--- Đang xử lý nhân viên số {employee_number} ---")
    
    ngay_cong = int(input("Nhập số ngày công trong tháng: "))
    
    if ngay_cong == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")

        continue

    tien_thuong = ngay_cong * 200000 
    print(f"-> Đã gửi Email: Chúc mừng nhận được {tien_thuong} VNĐ tiền thưởng!")