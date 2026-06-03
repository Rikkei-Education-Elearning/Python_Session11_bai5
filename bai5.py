# Input:
# - Lựa chọn menu (1-6): str
# - Mã sản phẩm: str
# - Số lượng mua: str
# - Số lượng đổi trả: str
# - Số lượng nhập kho: str
# - Phần trăm giảm giá: str
#
# Output:
# - Danh sách sản phẩm hiện tại.
# - Thông báo bán hàng, đổi trả, nhập kho.
# - Tổng tiền thanh toán hoặc hoàn tiền.
# - Thông báo lỗi khi dữ liệu không hợp lệ.
#
#
# 1. Giải pháp:
#
#    - Dùng list chứa dictionary để quản lý sản phẩm.
#    - Dùng while True tạo menu.
#    - Dùng strip() và upper() để chuẩn hóa mã sản phẩm.
#    - Dùng vòng lặp for tìm sản phẩm theo mã.
#    - Khi bán hàng:
#      + Trừ tồn kho.
#      + Tăng số lượng đã bán.
#      + Tính tiền sau giảm giá.
#
#    - Khi đổi trả:
#      + Giảm số lượng đã bán.
#      + Tăng tồn kho.
#      + Tăng số lượng đổi trả.
#      + Tính tiền hoàn lại.
#
#    - Khi áp dụng giảm giá:
#      + Cập nhật discount.
#
#    - Khi nhập kho:
#      + Tăng quantity.
#
#
# 2. Edge Cases:
#
#    - Mã sản phẩm viết thường hoặc có khoảng trắng:
#      dùng strip().upper().
#
#    - Không tìm thấy sản phẩm:
#      hiển thị thông báo tương ứng.
#
#    - Số lượng mua, đổi trả, nhập kho:
#      phải là số nguyên dương.
#
#    - Bán vượt tồn kho:
#      hiển thị:
#      "Số lượng trong kho không đủ để bán"
#
#    - Đổi trả vượt số lượng đã bán:
#      hiển thị:
#      "Số lượng đổi/trả không được vượt quá số lượng đã bán"
#
#    - Giảm giá phải từ 0 đến 70.
#
#    - Menu sai:
#      hiển thị:
#      "Lựa chọn không hợp lệ, vui lòng nhập lại!"
#
#
# 3. Thuật toán:
#
#    B1. Khởi tạo danh sách sản phẩm.
#
#    B2. Hiển thị menu.
#
#    B3. Nếu chọn 1:
#        Hiển thị danh sách sản phẩm.
#
#    B4. Nếu chọn 2:
#        Bán sản phẩm.
#
#    B5. Nếu chọn 3:
#        Xử lý đổi trả.
#
#    B6. Nếu chọn 4:
#        Cập nhật giảm giá.
#
#    B7. Nếu chọn 5:
#        Nhập kho.
#
#    B8. Nếu chọn 6:
#        Thoát chương trình.

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")

                for index, product in enumerate(product_list, start=1):

                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"{index}. "
                        f"Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Đổi trả: {product['returned']} | "
                        f"Giảm giá: {product['discount']}% | "
                        f"Trạng thái: {status}"
                    )

        case "2":
            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper()

            found_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue

            quantity_buy = input(
                "Nhập số lượng khách mua: "
            )

            if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                print("Số lượng mua không hợp lệ")
                continue

            quantity_buy = int(quantity_buy)

            if quantity_buy > found_product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue

            discount_price = (
                found_product["price"]
                * (100 - found_product["discount"])
                / 100
            )

            total_price = discount_price * quantity_buy

            found_product["quantity"] -= quantity_buy
            found_product["sold"] += quantity_buy

            print(f"Tổng tiền khách cần thanh toán: {int(total_price)}")

        case "3":
            product_id = input(
                "Nhập mã sản phẩm khách muốn đổi/trả: "
            ).strip().upper()

            found_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                print("Không tìm thấy sản phẩm cần đổi trả")
                continue

            quantity_return = input(
                "Nhập số lượng đổi/trả: "
            )

            if not quantity_return.isdigit() or int(quantity_return) <= 0:
                print("Số lượng đổi/trả không hợp lệ")
                continue

            quantity_return = int(quantity_return)

            if quantity_return > found_product["sold"]:
                print(
                    "Số lượng đổi/trả không được vượt quá số lượng đã bán"
                )
                continue

            discount_price = (
                found_product["price"]
                * (100 - found_product["discount"])
                / 100
            )

            refund_money = discount_price * quantity_return

            found_product["sold"] -= quantity_return
            found_product["quantity"] += quantity_return
            found_product["returned"] += quantity_return

            print(f"Số tiền hoàn lại: {int(refund_money)}")

        case "4":
            product_id = input(
                "Nhập mã sản phẩm cần áp dụng giảm giá: "
            ).strip().upper()

            found_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                print("Không tìm thấy sản phẩm")
                continue

            discount = input(
                "Nhập phần trăm giảm giá: "
            )

            if not discount.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue

            discount = int(discount)

            if discount < 0 or discount > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue

            found_product["discount"] = discount

            print("Cập nhật giảm giá thành công")

        case "5":
            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()

            found_product = None

            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
                continue

            quantity_import = input(
                "Nhập số lượng nhập thêm: "
            )

            if not quantity_import.isdigit() or int(quantity_import) <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue

            found_product["quantity"] += int(quantity_import)

            print("Nhập kho thành công")

        case "6":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")