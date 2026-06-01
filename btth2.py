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
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
""")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit() or int(choice) not in range(1, 8):
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    choice = int(choice)

    if choice == 1:

        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")
            for index, account in enumerate(saving_accounts, start=1):
                print(f"{index}. Mã sổ: {account['account_id']} | Khách hàng: {account['customer_name']} | Số tiền gửi: {account['balance']} | Kỳ hạn: {account['term_months']} tháng | Lãi suất: {account['interest_rate']}%/năm | Trạng thái: {account['status']}")

    elif choice == 2:

        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

        is_duplicate = False
        for account in saving_accounts:
            if account["account_id"] == account_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue

        customer_name = input("Nhập tên khách hàng: ").strip()
        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

 
        balance_input = input("Nhập số tiền gửi: ").strip()
        term_input = input("Nhập kỳ hạn gửi theo tháng: ").strip()

        if not balance_input.isdigit() or not term_input.isdigit() \
                or int(balance_input) <= 0 or int(term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue


        rate_input = input("Nhập lãi suất năm: ").strip()
        rate_cleaned = rate_input.replace(".", "", 1)

        if not rate_cleaned.isdigit() or float(rate_input) <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        new_account = {
            "account_id": account_id,
            "customer_name": customer_name,
            "balance": int(balance_input),
            "term_months": int(term_input),
            "interest_rate": float(rate_input),
            "status": "active"
        }
        saving_accounts.append(new_account)
        print("Mở sổ tiết kiệm thành công!")

    elif choice == 3:

        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm!")
            continue

        if found_account["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            continue

        customer_name = input("Nhập tên khách hàng mới: ").strip()
        if customer_name == "":
            print("Tên khách hàng không được để trống")
            continue

        balance_input = input("Nhập số tiền gửi mới: ").strip()
        term_input = input("Nhập kỳ hạn mới theo tháng: ").strip()

        if not balance_input.isdigit() or not term_input.isdigit() \
                or int(balance_input) <= 0 or int(term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue

        rate_input = input("Nhập lãi suất năm mới: ").strip()
        rate_cleaned = rate_input.replace(".", "", 1)

        if not rate_cleaned.isdigit() or float(rate_input) <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        found_account["customer_name"] = customer_name
        found_account["balance"] = int(balance_input)
        found_account["term_months"] = int(term_input)
        found_account["interest_rate"] = float(rate_input)

        print("Cập nhật sổ tiết kiệm thành công!")


    elif choice == 4:

        account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        found_account["status"] = "closed"
        print("Tất toán sổ tiết kiệm thành công!")

    elif choice == 5:

        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        if found_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue

        interest = (
            found_account["balance"]
            * found_account["interest_rate"] / 100
            * found_account["term_months"] / 12
        )
        total_money = found_account["balance"] + interest

        print(f"Tiền lãi dự kiến: {interest:,.0f} VNĐ")
        print(f"Tổng tiền nhận: {total_money:,.0f} VNĐ")

    elif choice == 6:

        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account is None:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        if found_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue

        months_input = input("Nhập số tháng thực gửi: ").strip()

        if not months_input.isdigit() or int(months_input) <= 0:
            print("Số tháng thực gửi không hợp lệ!")
            continue

        months_sent = int(months_input)

        if months_sent < found_account["term_months"]:
            applied_rate = 0.5  
            print("Khách hàng rút trước hạn.")
        else:
            applied_rate = found_account["interest_rate"]
            print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")

        interest = (found_account["balance"] * applied_rate / 100 * months_sent / 12)
        total_money = found_account["balance"] + interest

        print(f"Lãi suất áp dụng: {applied_rate}%/năm")
        print(f"Tiền lãi thực nhận: {interest:,.0f} VNĐ")
        print(f"Tổng tiền thực nhận: {total_money:,.0f} VNĐ")

    elif choice == 7:
        print("Đã thoát chương trình.")
        break