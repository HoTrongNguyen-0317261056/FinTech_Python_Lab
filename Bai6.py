# Cơ sở dữ liệu khách hàng (Nested Dictionary)
atm_db = {
    "112233": {"pin": "1234", "balance": 5000000},
    "998877": {"pin": "0000", "balance": 150000}
}

# 1. Yêu cầu nhập Số tài khoản và mã PIN
stk = input("Nhập số tài khoản: ").strip()
pin = input("Nhập mã PIN: ").strip()

# 2. Kiểm tra STK và mã PIN
if stk not in atm_db or atm_db[stk]["pin"] != pin:
    print("Lỗi: Số tài khoản không tồn tại hoặc mã PIN không đúng!")
else:
    print("Đăng nhập thành công!")
    current_balance = atm_db[stk]["balance"]
    print(f"Số dư hiện tại: {current_balance:,} VND")

    # 3. Nhập số tiền cần rút
    amount = int(input("Nhập số tiền muốn rút (VND): "))

    # 4. Kiểm tra các điều kiện rút tiền
    if amount <= 0:
        print("Lỗi: Số tiền rút phải lớn hơn 0.")
    elif amount % 50000 != 0:
        print("Lỗi: Số tiền rút phải là bội số của 50,000 VND.")
    elif amount > current_balance:
        print("Lỗi: Số dư không đủ để thực hiện giao dịch.")
    else:
        # 5. Trừ tiền trong atm_db và in biên lai
        atm_db[stk]["balance"] -= amount
        print("\n--- BIÊN LAI GIAO DỊCH ---")
        print(f"Số tài khoản : {stk}")
        print(f"Số tiền rút  : {amount:,} VND")
        print(f"Số dư mới    : {atm_db[stk]['balance']:,} VND")
        print("--------------------------")
