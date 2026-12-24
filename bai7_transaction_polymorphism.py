class Transaction:
    def __init__(self, amount: float, date: str):
        self.amount = amount
        self.date = date

    def process(self) -> None:
        print("Đang xử lý giao dịch cơ bản...")


class Transfer(Transaction):
    def process(self) -> None:
        print(f"Đang xử lý chuyển khoản liên ngân hàng: {self.amount:,.0f} VNĐ")


class BillPayment(Transaction):
    def process(self) -> None:
        print(f"Đang xử lý thanh toán hóa đơn dịch vụ: {self.amount:,.0f} VNĐ")


def run_transactions(transactions: list[Transaction]) -> None:
    for tx in transactions:
        tx.process()


if __name__ == "__main__":
    transfer_tx = Transfer(1_500_000, "2026-12-24")
    bill_tx = BillPayment(420_000, "2026-12-24")

    # Minh họa tính đa hình qua cùng một lời gọi process()
    run_transactions([transfer_tx, bill_tx])
