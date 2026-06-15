

class ItemNotFoundError(Exception):
    """Ngoại lệ xảy ra khi mã đồ uống không tồn tại trong thực đơn."""

    def __init__(self, drink_code: str):
        self.drink_code = drink_code
        super().__init__(f"ItemNotFoundError - Code: {drink_code}")


class InvalidQuantityError(Exception):
    """Ngoại lệ xảy ra khi số lượng nhập vào nhỏ hơn hoặc bằng 0."""

    def __init__(self, quantity: int):
        self.quantity = quantity
        super().__init__(f"InvalidQuantityError - Quantity: {quantity}")