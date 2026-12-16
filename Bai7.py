# Danh mục đầu tư và giá thị trường
portfolio = {"FPT": 2000, "MWG": 3500, "HPG": 10000}
market_prices = {"FPT": 135000, "MWG": 52000, "HPG": 28500}

total_value = 0
max_ticker = ""
max_value = 0

# 1 & 2. Duyệt danh mục để tính tổng giá trị và tìm mã lớn nhất
for ticker, quantity in portfolio.items():
    stock_value = quantity * market_prices[ticker]
    total_value += stock_value

    if stock_value > max_value:
        max_value = stock_value
        max_ticker = ticker

# Tính tỷ trọng (%) của mã lớn nhất
max_weight = (max_value / total_value) * 100

print(f"Tổng giá trị danh mục: {total_value:,} VND")
print(f"Mã chiếm tỷ trọng lớn nhất: {max_ticker}")
print(f"Giá trị tương ứng: {max_value:,} VND ({max_weight:.2f}%)")
