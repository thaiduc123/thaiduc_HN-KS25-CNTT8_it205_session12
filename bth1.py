cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print(
    """
    CART MANAGEMENT SYSTEM
    
    1. Xem chi tiết giỏ hàng & Tính tổng tiền
    2. Thêm sản phẩm mới / Cộng dồ số lượng
    3. Cập nhật số lượng của sản phẩm
    4. Xoá sản phẩm khỏi giỏ hàng
    5. thoát
    """
    )
    choice = input("Mời bạn chọn: ")
    if not choice.isnumeric():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    match choice:
        case 1:
            if len(cart_items) == 0:
                print("Giỏ hàng trống")
                continue
            else: 
                count = 0
                total_price = 0
                for i, value in enumerate(cart_items, start=1):
                    print(f"STT: {i} | Mã sp: {value["id"]} | Tên sản phẩm: {value["name"]} | Số lượng: {value["number"]} | Thành tiền: {value["price"] * value["number"]}")
                    count += value["number"]
                    total_price += value["price"] * value["number"]
                print()
                print(f"Tổng số lượng sản phẩm trong giỏ: {count}")
                print(f"Tổng tiền: {total_price}")
        case 2:
            product_id = input("Nhập mã sp: ").strip().upper()
            for i in cart_items:
                if i["id"] == product_id:
                    quantity= input("Nhập số lượng: ").strip()
                    if quantity <= 0 or not quantity.isnumeric():
                        print("Số lượng ko hợp lệ")
                        break
                    quantity = int(quantity)
                    i["number"] += quantity
                    print("Cập nhật số lượng thành công")
                    break
                else:
                    product_name = input("Nhập tên sp: ").strip()
                    quantity = int(input("Nhập số lượng: ").strip())
                    product_price = float(input("Nhập đơn giá: ").strip())
                    quantity = int(quantity)
                    product_price = float(product_price)
                    new_product = {
                        "id": product_id,
                        "name": product_name,
                        "number": quantity,
                        "price": product_price
                    }
                    cart_items.append(new_product)
                    print("Thêm thành công")
                    break
        case 3:
            product_id = input("Nhập mã sp: ").strip().upper()
            found = False
            for i in cart_items:
                if i["id"] == product_id:
                    quantity = int(input("Nhập số lượng cần thay đổi: "))
                    i["number"] = quantity
                    found = True
                    print("Đã thay đổi thành công")
                    break
            if found == False:
                print("Không tìm thấy sản phẩm")
        case 4:
            product_id = input("Nhập mã sp: ").strip().upper()
            found = False
            for i in cart_items:
                if i["id"] == product_id:
                    cart_items.remove(i)
                    found = True
                    print("Đã xoá thành công")
                    break
            if found == False:
                print("Không tìm thấy sản phẩm")
        case 5:
            print("Thoát")
            break
        case _:
            print("Lựa chọn ko hợp lệ")