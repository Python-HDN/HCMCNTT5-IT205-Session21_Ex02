
import logging
import sys
from exceptions import InvalidQuantityError, ItemNotFoundError

# Cấu hình logging hiển thị trực tiếp ra màn hình Terminal
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

# Dữ liệu cấu hình hệ thống
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000},
}

current_order = []


def view_menu() -> None:
    """In danh sách thực đơn đồ uống hiện tại của cửa hàng."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")


def add_to_order(drink_code: str, quantity_str: str) -> None:
    """Kiểm tra điều kiện nghiệp vụ và thêm món ăn vào giỏ hàng.

    Args:
        drink_code: Mã đồ uống đầu vào.
        quantity_str: Chuỗi ký tự số lượng nhập từ bàn phím.

    Raises:
        ValueError: Nếu số lượng không phải số nguyên.
        ItemNotFoundError: Nếu mã đồ uống không nằm trong thực đơn.
        InvalidQuantityError: Nếu số lượng nhỏ hơn hoặc bằng 0.
    """
    try:
        quantity = int(quantity_str)
    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        raise ValueError("Vui lòng nhập số lượng là một số nguyên!")

    # Chuẩn hóa mã đồ uống: Viết hoa và xóa khoảng trắng thừa
    cleaned_code = drink_code.strip().upper()

    if cleaned_code not in DRINK_MENU:
        logging.warning("ItemNotFoundError - Code: %s", cleaned_code)
        raise ItemNotFoundError(cleaned_code)

    if quantity <= 0:
        logging.warning("InvalidQuantityError - Quantity: %d", quantity)
        raise InvalidQuantityError(quantity)

    # Thêm thông tin sản phẩm vào giỏ hàng dạng Dictionary
    item_info = DRINK_MENU[cleaned_code]
    current_order.append(
        {
            "code": cleaned_code,
            "name": item_info["name"],
            "price": item_info["price"],
            "quantity": quantity,
        }
    )
    logging.info("Added %d of %s to order", quantity, cleaned_code)
    print(f"Đã thêm {quantity} x {item_info['name']} vào giỏ hàng.")


def calculate_total(order_list: list) -> int:
    """Tính tổng tiền của tất cả các mặt hàng hiện có trong giỏ.

    Args:
        order_list: Danh sách chứa các món hàng đã đặt.

    Returns:
        Tổng số tiền thanh toán (int).
    """
    total = 0
    for item in order_list:
        total += item["price"] * item["quantity"]
    return total


def view_order() -> None:
    """Hiển thị bảng chi tiết giỏ hàng hiện tại và tính tổng tiền."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        f"{'Mã SP':<6} | {'Tên đồ uống':<20} | {'Đơn giá':<8} | "
        f"{'Số lượng':<8} | {'Thành tiền'}"
    )
    print("-" * 64)

    for item in current_order:
        subtotal = item["price"] * item["quantity"]
        print(
            f"{item['code']:<6} | {item['name']:<20} | "
            f"{item['price']:,:<8} | {item['quantity']:<8} | "
            f"{subtotal:,} VNĐ"
        )

    print("-" * 64)
    total_amount = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")


def checkout() -> None:
    """Xử lý quy trình xác nhận thanh toán và làm sạch giỏ hàng."""
    global current_order
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total_amount = calculate_total(current_order)
    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")

    confirm = (
        input(f"Xác nhận thanh toán {total_amount:,} VNĐ? (y/n): ")
        .strip()
        .lower()
    )

    if confirm == "y":
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        current_order = []
        print("Giỏ hàng đã được làm trống.")
    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def display_menu() -> None:
    """In giao diện thanh menu tương tác CLI."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def handle_add_to_order_flow() -> None:
    """Hàm trung gian quản lý luồng nhập liệu từ bàn phím cho Chức năng 2."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ")
    quantity_str = input("Nhập số lượng: ")

    try:
        add_to_order(drink_code, quantity_str)
    except ValueError as e:
        print(str(e))
    except ItemNotFoundError:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    except InvalidQuantityError:
        print("Số lượng phải lớn hơn 0!")


def main() -> None:
    """Luồng điều hướng chính cho ca làm việc của Cashier."""
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu()
        elif choice == "2":
            handle_add_to_order_flow()
        elif choice == "3":
            view_order()
        elif choice == "4":
            checkout()
        elif choice == "5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            sys.exit(0)
        else:
            print("Lỗi: Chức năng không hợp lệ, vui lòng nhập từ 1 đến 5.")


if __name__ == "__main__":
    main()