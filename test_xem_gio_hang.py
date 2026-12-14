import unittest
import app
from unittest.mock import patch


class TestXemGioHang(unittest.TestCase):

    def setUp(self):
        app.gio_hang.clear()

    def test_gio_hang_trong(self):
        self.assertEqual(app.xem_gio_hang(), 0)

    def test_tinh_tong_tien(self):
        app.gio_hang["M01"] = 2
        app.gio_hang["M02"] = 1

        with patch("builtins.print"):
            self.assertEqual(app.xem_gio_hang(), 65000)


if __name__ == "__main__":
    unittest.main()
