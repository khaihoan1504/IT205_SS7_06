raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print('''===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================''')
    
    choice = int(input('Nhập lựa chọn của bạn (1-4): '))
    print()
    
    match choice:
        case 1:
            print(raw_input)
        case 2:
            inp = raw_input.strip().split(';')
            name = inp[0].title()
            age = 2026 - int(inp[1])
            print('[Kết quả chuẩn hóa dữ liệu]:')
            print(f'Họ và tên: {name}')
            print(f'Tuổi hiện tại: {age}')
            print()
        case 3:
            
            inp = raw_input.strip().split(';')
            name = inp[0].strip().title() 
            year = inp[1].strip()        
            
            parts = name.split()
            ho = parts[0]
            ten_chinh = parts[-1]
            
            email_parts = [p[0].lower() for p in parts[:-1]]
            email = "".join(email_parts) + ten_chinh.lower() + "@company.com"
        
            ma_id = ten_chinh.upper() + year[-2:]
            
            print("="*20)
            print("   THẺ THÀNH VIÊN")
            print(f"Họ tên: {name}")
            print(f"Email : {email}")
            print(f"ID    : {ma_id}")
            print("="*20)
            print()
        case 4:
            print("Chương trình đã dừng!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            
           


