laptop_quantity = 0
phone_quantity = 0
tablet_quantity = 0

LOW_STOCK_THRESHOLD = 10

while True:
    print("\n--- MENU ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("-----------")

    menu_choice = int(input("Nhập lựa chọn (1-5): "))

    if menu_choice == 1:
        print("\n--- BÁO CÁO TỒN KHO ---")
        laptop_chart = "*" * laptop_quantity
        print(f"  Laptop        ({laptop_quantity:>3}): {laptop_chart}")

        phone_chart = "*" * phone_quantity
        print(f"  Điện thoại    ({phone_quantity:>3}): {phone_chart}")

        tablet_chart = "*" * tablet_quantity
        print(f"  Máy tính bảng ({tablet_quantity:>3}): {tablet_chart}")

    elif menu_choice == 2:
        print("\n--- NHẬP KHO ---")
        print("Chọn mặt hàng: 1. Laptop | 2. Điện thoại | 3. Máy tính bảng")
        product_choice = int(input("Nhập lựa chọn (1-3): "))

        while True:
            import_quantity = int(input("Nhập số lượng cần thêm: "))
            if import_quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product_choice == 1:
            laptop_quantity += import_quantity
            print(f"Đã nhập {import_quantity} Laptop.")
        elif product_choice == 2:
            phone_quantity += import_quantity
            print(f"Đã nhập {import_quantity} Điện thoại.")
        elif product_choice == 3:
            tablet_quantity += import_quantity
            print(f"Đã nhập {import_quantity} Máy tính bảng.")
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")

    elif menu_choice == 3:
        print("\n--- XUẤT KHO ---")
        print("Chọn mặt hàng: 1. Laptop | 2. Điện thoại | 3. Máy tính bảng")
        product_choice = int(input("Nhập lựa chọn (1-3): "))

        while True:
            export_quantity = int(input("Nhập số lượng cần xuất: "))
            if export_quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product_choice == 1:
            if export_quantity > laptop_quantity:
                print("Không đủ hàng!")
            else:
                laptop_quantity -= export_quantity
        elif product_choice == 2:
            if export_quantity > phone_quantity:
                print("Không đủ hàng!")
            else:
                phone_quantity -= export_quantity
        elif product_choice == 3:
            if export_quantity > tablet_quantity:
                print("Không đủ hàng!")
            else:
                tablet_quantity -= export_quantity
        else:
            print("Lựa chọn mặt hàng không hợp lệ!")

    elif menu_choice == 4:
        print("\n--- CẢNH BÁO TỒN KHO THẤP ---")
        has_warning = False
        if laptop_quantity < LOW_STOCK_THRESHOLD:
            print(f"[CẢNH BÁO] Laptop sắp hết ({laptop_quantity})")
            has_warning = True
        if phone_quantity < LOW_STOCK_THRESHOLD:
            print(f"[CẢNH BÁO] Điện thoại sắp hết ({phone_quantity})")
            has_warning = True
        if tablet_quantity < LOW_STOCK_THRESHOLD:
            print(f"[CẢNH BÁO] Máy tính bảng sắp hết ({tablet_quantity})")
            has_warning = True

        if not has_warning:
            print("Tất cả mặt hàng đều đủ hàng tồn kho.")

    elif menu_choice == 5:
        print("Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")