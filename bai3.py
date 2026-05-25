raw_data = (
    " eMP-001; nguyen van a ;0987654321;sale | "
    "Emp-002; Tran Thi B; 0912-345-678 ; mkt | "
    "EMP-003 ; le van C ; 0988abc123 ; IT "
)

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    menu_choice = input("Nhập lựa chọn của bạn: ")

    if menu_choice == "1":
        print("\n===== DỮ LIỆU GỐC =====")
        print(raw_data)

    elif menu_choice == "2":
        employee_records = raw_data.split("|")

        print("\n===== BÁO CÁO NHÂN SỰ =====")

        print(
            f"{'MÃ NV':<12}"
            f"{'HỌ TÊN':<25}"
            f"{'SỐ ĐIỆN THOẠI':<22}"
            f"{'PHÒNG BAN'}"
        )

        print("-" * 75)

        for record in employee_records:
            record_parts = record.split(";")

            if len(record_parts) != 4:
                continue

            employee_id = record_parts[0].strip().upper()

            full_name = record_parts[1].strip().title()

            phone_number = record_parts[2].strip().replace("-", "")

            department_name = record_parts[3].strip().upper()

            if phone_number.isdigit():
                phone_number = "******" + phone_number[-4:]
            else:
                phone_number = "Invalid Format"

            print(
                f"{employee_id:<12}"
                f"{full_name:<25}"
                f"{phone_number:<22}"
                f"{department_name}"
            )

    elif menu_choice == "3":
        search_keyword = input("Nhập mã nhân viên cần tìm: ")

        search_keyword = search_keyword.strip().upper()

        employee_records = raw_data.split("|")

        found_employee = False

        for record in employee_records:
            record_parts = record.split(";")

            if len(record_parts) != 4:
                continue

            employee_id = record_parts[0].strip().upper()

            full_name = record_parts[1].strip().title()

            phone_number = record_parts[2].strip().replace("-", "")

            department_name = record_parts[3].strip().upper()

            if phone_number.isdigit():
                phone_number = "******" + phone_number[-4:]
            else:
                phone_number = "Invalid Format"

            if employee_id == search_keyword:
                print("\n===== THÔNG TIN NHÂN VIÊN =====")

                print(f"Mã nhân viên : {employee_id}")
                print(f"Họ tên       : {full_name}")
                print(f"Số điện thoại: {phone_number}")
                print(f"Phòng ban    : {department_name}")

                found_employee = True
                break

        if found_employee == False:
            print("Không tìm thấy nhân viên")

    elif menu_choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")