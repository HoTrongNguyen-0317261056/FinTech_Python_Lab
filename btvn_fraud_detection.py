# Tên file: btvn_fraud_detection.py

# Dữ liệu đầu vào theo đề bài
logs = [
    ("08:00:00", "Thành công", "192.168.1.1"),
    ("08:05:12", "Thất bại", "113.190.23.5"),
    ("08:05:15", "Thất bại", "113.190.23.5"),
    ("08:05:20", "Thất bại", "113.190.23.5"),
    ("09:15:00", "Thành công", "192.168.1.1")
]

# Yêu cầu 1: Dùng List Comprehension lấy IP của các lần "Thất bại"
# Trong mỗi tuple x: x[0] là thời gian, x[1] là trạng thái, x[2] là IP[cite: 1]
ip_that_bai = [x[2] for x in logs if x[1] == "Thất bại"]

print("Danh sách IP đăng nhập thất bại:", ip_that_bai)

# Yêu cầu 2: Kiểm tra số lần thất bại >= 3 thì in cảnh báo[cite: 1]
if len(ip_that_bai) >= 3:
    print("TÀI KHOẢN BỊ KHÓA TẠM THỜI DO ĐĂNG NHẬP SAI NHIỀU LẦN!")
