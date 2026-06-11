def show_orders(orders):
    if len(orders) == 0:
        print("Danh sách đơn hàng trống!")
        return

    print("\n---------------- DANH SÁCH ĐƠN HÀNG ----------------")
    print(f"{'Mã HD':<10}{'Tên đại lý':<25}{'Giá trị':>15}{'Trạng thái':>15}")

    for order in orders:
        print(f"{order['id']:<10}{order['name']:<25}{order['price']:>15,}{order['status']:>15}")


def add_order(orders):
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if order_id == "":
            print("Mã đơn hàng không được để trống!")
        else:
            break

    for order in orders:
        if order["id"] == order_id:
            print("ERR-01: Mã đơn hàng đã tồn tại!")
            return

    while True:
        name = input("Nhập tên đại lý: ").strip()
        if name == "":
            print("Tên đại lý không được để trống!")
        else:
            break

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng: "))
            if price > 0:
                break
            else:
                print("Giá trị phải lớn hơn 0!")
        except:
            print("Vui lòng nhập số nguyên!")

    orders.append({
        "id": order_id,
        "name": name,
        "price": price,
        "status": "Unpaid"
    })

    print("Thêm đơn hàng thành công!")


def update_order(orders):
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders:
        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("ERR-04: Đơn hàng đã thanh toán trước đó!")
                return

            order["status"] = "Paid"
            print("Cập nhật trạng thái thành công!")
            return

    print("ERR-03: Không tìm thấy mã đơn hàng!")


def calculate_revenue(orders):
    total = 0

    for order in orders:
        if order["status"] == "Paid":
            total += order["price"]

    if total >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_money = total * discount_percent / 100

    return total, discount_percent, discount_money


def main():

    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:

        print("\n========== QUẢN LÝ ĐƠN HÀNG ==========")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Nhập lựa chọn: "))
        except:
            print("Vui lòng nhập đúng số!")
            continue

        match choice:

            case 1:
                show_orders(orders)

            case 2:
                add_order(orders)

            case 3:
                update_order(orders)

            case 4:
                total, percent, discount = calculate_revenue(orders)

                print("\n========== THỐNG KÊ ==========")
                print(f"Tổng doanh thu : {total:,} VND")
                print(f"Chiết khấu     : {percent}%")
                print(f"Tiền chiết khấu: {discount:,.0f} VND")

            case 5:
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()

