
import unittest
import app
from unittest.mock import patch


class TestThanhToan(unittest.TestCase):

    def setUp(self):
        app.gio_hang.clear()
        for m in app.mon:
            if m["ma"] == "M01":
                m["con_lai"] = 10

    def test_gio_hang_trong(self):
        self.assertEqual(app.thanh_toan(100000), -1)

    def test_khong_du_tien(self):
        app.gio_hang["M01"] = 2
        self.assertEqual(app.thanh_toan(20000), -1)
        self.assertEqual(app.gio_hang, {"M01": 2})
        self.assertEqual(app.mon[0]["con_lai"], 10)

    def test_thanh_toan_thanh_cong(self):
        app.gio_hang["M01"] = 2

        with patch("builtins.print"):
            ket_qua = app.thanh_toan(40000)

        self.assertEqual(ket_qua, 9000)
        self.assertEqual(app.gio_hang, {})
        self.assertEqual(app.mon[0]["con_lai"], 8)


if __name__ == "__main__":
    unittest.main()
