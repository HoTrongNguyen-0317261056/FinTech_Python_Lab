class Item:
    def __init__(self, ten_sp: str, gia_tien: float):
        self.ten_sp = ten_sp
        self.gia_tien = gia_tien


class Cart:
    def __init__(self, chu_gio_hang: str):
        self.chu_gio_hang = chu_gio_hang
        self.danh_sach_sp: list[Item] = []

    def them_sp(self, item: Item) -> None:
        self.danh_sach_sp.append(item)

    def tinh_tong_tien(self) -> float:
        tong_tien = 0.0
        print(f"=== HÓA ĐƠN GIỎ HÀNG - {self.chu_gio_hang} ===")
        for idx, item in enumerate(self.danh_sach_sp, start=1):
            print(f"{idx}. {item.ten_sp}: {item.gia_tien:,.0f} VNĐ")
            tong_tien += item.gia_tien
        print("-" * 40)
        print(f"Tổng cộng: {tong_tien:,.0f} VNĐ")
        return tong_tien


if __name__ == "__main__":
    cart = Cart("Hồ Trọng Nguyên")
    cart.them_sp(Item("Bàn phím cơ", 850_000))
    cart.them_sp(Item("Chuột không dây", 320_000))
    cart.them_sp(Item("Lót chuột", 90_000))
    cart.tinh_tong_tien()
