# Danh sách sản phẩm ban đầu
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


def find_product(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


while True:
    print("""
    ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật thông tin sản phẩm
    4. Xóa sản phẩm theo mã
    5. Thoát chương trình
          """)

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        if find_product(product_id):
            print("Mã sản phẩm bị trùng")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        price = input("Nhập giá sản phẩm: ")
        quantity = input("Nhập số lượng sản phẩm: ")

        if not price.isdigit() or int(price) <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": int(price),
            "quantity": int(quantity)
        }

        product_list.append(new_product)

        print("Thêm sản phẩm thành công")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

        product = find_product(product_id)

        if product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            product_name = input("Nhập tên mới: ").strip()

            price = input("Nhập giá mới: ")
            quantity = input("Nhập số lượng mới: ")

            if not price.isdigit() or int(price) <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue

            if not quantity.isdigit() or int(quantity) <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue

            product["product_name"] = product_name
            product["price"] = int(price)
            product["quantity"] = int(quantity)

            print("Cập nhật sản phẩm thành công")

    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        product = find_product(product_id)

        if product is None:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.remove(product)
            print("Xóa sản phẩm thành công")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")