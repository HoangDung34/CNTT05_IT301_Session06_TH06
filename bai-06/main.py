"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            inp = input("Giá đóng cửa (đồng): ")
            try:
                total_sessions = add_price(prices, inp)
                print(f"Đã thêm phiên {total_sessions}.")
            except ValueError as e:
                print(f"Lỗi: {e}")
                
        elif choice == '2':
            k_str = input("Số phiên: ").strip()
            try:
                k = int(k_str)
                if k <= 0:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số phiên phải là số nguyên dương")
                continue
            
            recent, avg = recent_average(prices, k)
            if recent:
                formatted_prices = ", ".join(money(p) for p in recent)
                print(formatted_prices)
                print(f"Trung bình {len(recent)} phiên: {money(avg)}")
            else:
                print("Không có dữ liệu phiên.")
                
        elif choice == '3':
            result = best_trade(prices)
            if result is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy, sell, profit = result
                print(f"Mua phiên {buy}, bán phiên {sell}: lãi {money(profit)} mỗi cổ phiếu.")
                
        elif choice == '4':
            results = benchmark(SIZES, number=1)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            
            base_t = None
            base_b = None
            for idx, (n, t, b) in enumerate(results):
                if idx == 0:
                    base_t = t
                    base_b = b
                    print(f"{n} | {t:.2f} | {b}")
                else:
                    ratio_t = t / base_t if base_t else 0
                    print(f"{n} | {t:.2f} (x{ratio_t:.1f}) | {b}")
                    
        elif choice == '5':
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()