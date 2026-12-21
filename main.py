"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    cart = {"SRM0101": 2, "TONER22": 1}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "1":
                items = ", ".join(f"{sku} x{quantity}" for sku, quantity in cart.items())
                print(items or "Giỏ hàng trống.")
            elif choice == "2":
                sku, quantity = add_item(cart, input("Sản phẩm: "))
                print(f"Giỏ có {sku} x{quantity}.")
            elif choice == "3":
                quantity = remove_item(cart, input("Mã sản phẩm: "))
                print(f"Đã bỏ {quantity} sản phẩm.")
            elif choice == "4":
                count = merge_lines(cart, input("Dán các dòng cách nhau bằng dấu chấm phẩy: "))
                print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")
            elif choice == "5":
                print("n | list (byte) | set (byte) | dict (byte)")
                for n, list_bytes, set_bytes, dict_bytes in memory_report(SIZES):
                    print(f"{n} | {list_bytes} | {set_bytes} | {dict_bytes}")
            elif choice == "6":
                print("Đã lưu giỏ hàng. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
