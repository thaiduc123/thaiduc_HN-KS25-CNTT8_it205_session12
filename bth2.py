saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("""
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
""")
    choice = input("Mời bạn chọn: ")
    if not choice.isnumeric():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    match choice:
        case 1:
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("Danh sách sổ tiết kiệm:")
                for i, account in enumerate(saving_accounts, start=1):
                    print(f"{i}. Mã sổ: {account['account_id']} | Khách hàng: {account['customer_name']} | Số tiền gửi: {account['balance']} | Kỳ hạn: {account['term_months']} tháng | Lãi suất: {account['interest_rate']}%/năm | Trạng thái: {account['status']}")
        case 2:
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    break
            if found:
                print("Mã đã tồn tại")
                continue
            customer_name = input("Nhập tên khách hàng: ").strip()
            if customer_name == "":
                print("Tên không được để trống")
                continue
            balance = int(input("Nhập số tiền gửi: ").strip())
            term_months = int(input("Nhập kỳ hạn gửi theo tháng: ").strip())
            interest_rate = float(input("Nhập lãi suất năm: ").strip())
            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": interest_rate,
                "status": "active"
            }
            saving_accounts.append(new_account)
            print("Mở sổ tiết kiệm thành công")
        case 3:
            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    if account["status"] == "closed":
                        print("Không thể cập nhật")
                        break
                    customer_name = input("Nhập tên khách hàng mới: ").strip()
                    if customer_name == "":
                        print("Tên không được để trống")
                        break
                    balance = int(input("Nhập số tiền gửi: ").strip())
                    term_months = int(input("Nhập kỳ hạn gửi theo tháng: ").strip())
                    interest_rate = float(input("Nhập lãi suất năm: ").strip())
                    account["customer_name"] = customer_name
                    account["balance"] = balance
                    account["term_months"] = term_months
                    account["interest_rate"] = interest_rate
                    print("Cập nhật thành công")
                    break
            if not found:
                print("Không tìm thấy mã")
        case 4:
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    account["status"] = "closed"
                    found = True
                    print("thành công")
                    break
            if not found:
                print("Không tìm thấy ")
        case 5:
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    if account["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm")
                        break
                    interest = (account["balance"]* account["interest_rate"]/ 100* account["term_months"]/ 12)
                    total = account["balance"] + interest
                    print(f"Tiền lãi dự kiến: {interest}")
                    print(f"Tổng tiền nhận khi đến hạn: {total}")
                    break
            if not found:
                print("Không tìm thấy mã")
        case 6:
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            found = False
            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    if account["status"] == "closed":
                        print("Không thể thao tác")
                        break
                    actual_months = input("Nhập số tháng thực gửi: ").strip()
                    if (not actual_months.isnumeric() or int(actual_months) <= 0):
                        print("Số tháng thực gửi không hợp lệ")
                        break
                    actual_months = int(actual_months)
                    if actual_months < account["term_months"]:
                        applied_rate = 0.5
                        print("Khách hàng rút trước hạn")
                    else:
                        applied_rate = account["interest_rate"]
                        print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")
                    interest = (account["balance"]* applied_rate/ 100* actual_months/ 12)
                    total = account["balance"] + interest
                    print(f"Tiền lãi thực nhận: {interest}")
                    print(f"Tổng tiền thực nhận: {total}")
                    break
            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")
        case 7:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")