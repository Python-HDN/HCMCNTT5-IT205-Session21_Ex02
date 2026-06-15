"""Module thực hiện kiểm thử đơn vị cho các hàm logic trong highlands_pos.py."""

import unittest
from exceptions import InvalidQuantityError
import highlands_pos


class TestHighlandsPOS(unittest.TestCase):

    def setUp(self):
        highlands_pos.current_order = []

    def test_calculate_total(self):
        mock_order = [
            {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2},
            {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1},
        ]
        result = highlands_pos.calculate_total(mock_order)
        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        """Kiểm tra hàm add_to_order có chặn và bắn lỗi số lượng âm hay không."""
        with self.assertRaises(InvalidQuantityError):
            highlands_pos.add_to_order("T1", "-1")

        with self.assertRaises(InvalidQuantityError):
            highlands_pos.add_to_order("T1", "0")


if __name__ == "__main__":
    unittest.main()