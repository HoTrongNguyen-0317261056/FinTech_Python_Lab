# btvn_fraud_detection.py

print("=== HỆ THỐNG CẢNH BÁO GIAO DỊCH BẤT THƯỜNG ===")

# List chua cac tuple (Thoi_gian, Trang_thai, IP)
logs = [
    ("08:00:00", "Thành công", "192.168.1.1"),
    ("08:05:12", "Thất bại", "113.190.23.5"),
    ("08:05:15", "Thất bại", "113.190.23.5"),
    ("08:05:20", "Thất bại", "113.190.23.5"),
    ("09:15:00", "Thành công", "192.168.1.1")
]

print("Danh sách các phiên đăng nhập:")
for tg, tt, ip in logs:
    print("Thời gian:", tg, "- Trạng thái:", tt, "- IP:", ip)

# Yeu cau 1: dung List Comprehension va tach tuple de lay IP
ip_that_bai = [ip for tg, tt, ip in logs if tt == "Thất bại"]
print("\nCác địa chỉ IP đăng nhập thất bại là:", ip_that_bai)

# Yeu cau 2: kiem tra so lan dang nhap that bai
so_lan_sai = len(ip_that_bai)
print("Tổng số lần đăng nhập thất bại:", so_lan_sai)

if so_lan_sai >= 3:
    print("TÀI KHOẢN BỊ KHÓA TẠM THỜI DO ĐĂNG NHẬP SAI NHIỀU LẦN!")
else:
    print("Tài khoản vẫn hoạt động bình thường.")
