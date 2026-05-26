# HỆ THỐNG XỬ LÝ THÀNH VIÊN
# Phân tích lỗi và cách xử lý được ghi chú ngay trong code

raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        # Chức năng 1: In dữ liệu thô
        print("\n[CHUỖI DỮ LIỆU GỐC]:")
        print(repr(raw_input))

    elif choice == "2":
        # Chức năng 2: Chuẩn hóa tên và tính tuổi
        parts = raw_input.strip().split(";")
        name = parts[0].strip().title()
        birth_year = int(parts[1].strip())
        age = 2026 - birth_year

        print("\n[KẾT QUẢ CHUẨN HÓA]:")
        print(f"- Họ và tên: {name}")
        print(f"- Tuổi hiện tại: {age} tuổi")

    elif choice == "3":
        # Chức năng 3: Tạo ID và Email
        parts = raw_input.strip().split(";")
        name = parts[0].strip().title()
        birth_year = parts[1].strip()

        # Tách họ tên thành danh sách
        name_parts = name.split()
        last_name = name_parts[0]
        middle_name = name_parts[1] if len(name_parts) > 2 else ""
        first_name = name_parts[-1]

        # Email: chữ cái đầu họ + chữ cái đầu tên đệm + tên chính
        email_prefix = (last_name[0] + (middle_name[0] if middle_name else "") + first_name).lower()
        email = f"{email_prefix}@company.com"

        # Mã ID: tên chính viết hoa + 2 số cuối năm sinh
        member_id = f"{first_name.upper()}{birth_year[-2:]}"

        print("\n[THẺ THÀNH VIÊN MỚI]")
        print(f"{'Họ và tên':<12}: {name}")
        print(f"{'Mã ID':<12}: {member_id}")
        print(f"{'Email':<12}: {email}")

    elif choice == "4":
        # Chức năng 4: Thoát
        print("\nChương trình đã dừng. Tạm biệt!")
        break

    else:
        # Xử lý ngoại lệ
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
