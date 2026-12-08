"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    # Ép kiểu dữ liệu chuỗi nhập vào thành số nguyên
    try:
        val = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    
    # Kiểm tra khoảng hợp lệ của giá đóng cửa
    if not (1000 <= val <= 10000000):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    
    prices.append(val)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if not prices:
        return ([], None)
    
    # Nếu k lớn hơn độ dài của mảng thì lấy tất cả
    k_actual = min(k, len(prices))
    if k_actual <= 0:
        return ([], None)
    
    # Lấy k phần tử gần nhất (ở cuối danh sách)
    recent = prices[-k_actual:]
    avg = sum(recent) // len(recent)  # Làm tròn xuống bằng phép chia nguyên //
    return (recent, avg)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None
    
    min_idx = 0          # Chỉ số phiên giá thấp nhất tính đến hiện tại
    best_buy = -1        # Chỉ số phiên mua tốt nhất (0-based)
    best_sell = -1       # Chỉ số phiên bán tốt nhất (0-based)
    max_profit = 0       # Lãi lớn nhất (> 0)

    # Duyệt một lượt qua danh sách phiên
    for s in range(len(prices)):
        current_profit = prices[s] - prices[min_idx]
        # Nếu lãi hiện tại lớn hơn max_profit thì cập nhật phiên mua/bán
        # Lưu ý: dùng dấu '>' đảm bảo ưu tiên phiên bán sớm nhất, rồi đến phiên mua sớm nhất khi bằng lãi
        if current_profit > max_profit:
            max_profit = current_profit
            best_buy = min_idx
            best_sell = s
        
        # Cập nhật phiên giá thấp nhất cho các lượt sau
        if prices[s] < prices[min_idx]:
            min_idx = s
            
    if max_profit > 0:
        return (best_buy + 1, best_sell + 1, max_profit)
    return None


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        p_list = make_big_prices(n)
        # Đo thời gian chạy hàm best_trade (đơn vị giây -> nhân 1000 để ra ms)
        t = timeit.timeit(lambda: best_trade(p_list), number=number) / number * 1000
        b = sys.getsizeof(p_list)
        results.append((n, t, b))
    return results