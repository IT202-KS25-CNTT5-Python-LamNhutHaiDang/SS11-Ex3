product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

# VÒNG LẶP MENU CHÍNH

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # CHỨC NĂNG 1: HIỂN THỊ
    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            i = 1
            for product in product_list:
                print(
                    f"{i}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )
                i += 1

    # CHỨC NĂNG 2: THÊM SẢN PHẨM
    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        # kiểm tra trùng mã
        existed = False
        for product in product_list:
            if product["product_id"] == product_id:
                existed = True
                break

        if existed:
            print("Mã sản phẩm bị trùng")
        else:
            product_name = input("Nhập tên sản phẩm: ").strip()

            # kiểm tra giá
            try:
                price = int(input("Nhập giá sản phẩm: ").strip())
                quantity = int(input("Nhập số lượng sản phẩm: ").strip())

                if price <= 0 or quantity <= 0:
                    print("Giá/Số lượng không hợp lệ")
                else:
                    new_product = {
                        "product_id": product_id,
                        "product_name": product_name,
                        "price": price,
                        "quantity": quantity
                    }

                    product_list.append(new_product)
                    print("Thêm sản phẩm thành công")

            except ValueError:
                print("Giá/Số lượng không hợp lệ")

    # CHỨC NĂNG 3: CẬP NHẬT
    elif choice == "3":

        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

        found_index = -1

        for i in range(len(product_list)):
            if product_list[i]["product_id"] == product_id:
                found_index = i
                break

        if found_index == -1:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            product_name = input("Nhập tên sản phẩm mới: ").strip()

            try:
                price = int(input("Nhập giá sản phẩm mới: ").strip())
                quantity = int(input("Nhập số lượng mới: ").strip())

                if price <= 0 or quantity <= 0:
                    print("Giá/Số lượng không hợp lệ")
                else:
                    product_list[found_index]["product_name"] = product_name
                    product_list[found_index]["price"] = price
                    product_list[found_index]["quantity"] = quantity

                    print("Cập nhật sản phẩm thành công")

            except ValueError:
                print("Giá/Số lượng không hợp lệ")

    # CHỨC NĂNG 4: XÓA SẢN PHẨM
    elif choice == "4":

        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        found_index = -1

        for i in range(len(product_list)):
            if product_list[i]["product_id"] == product_id:
                found_index = i
                break

        if found_index == -1:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.pop(found_index)
            print("Xóa sản phẩm thành công")

    # CHỨC NĂNG 5: THOÁT
    elif choice == "5":
        print("Thoát chương trình.")
        break

    # LỖI MENU
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")