import unittest
import app


class TestThemVaoGio(unittest.TestCase):

    def setUp(self):
        app.gio_hang.clear()

    def test_them_mon_thanh_cong(self):
        self.assertTrue(app.them_vao_gio("M01", 3))
        self.assertEqual(app.gio_hang["M01"], 3)

    def test_cong_them_so_luong(self):
        app.them_vao_gio("M01", 3)
        app.them_vao_gio("M01", 2)
        self.assertEqual(app.gio_hang["M01"], 5)

    def test_ma_mon_khong_ton_tai(self):
        self.assertFalse(app.them_vao_gio("M99", 1))
        self.assertEqual(app.gio_hang, {})

    def test_so_luong_vuot_ton_kho(self):
        app.them_vao_gio("M01", 5)
        self.assertFalse(app.them_vao_gio("M01", 6))
        self.assertEqual(app.gio_hang["M01"], 5)

    def test_so_luong_khong_hop_le(self):
        self.assertFalse(app.them_vao_gio("M01", 0))
        self.assertFalse(app.them_vao_gio("M01", -1))
        self.assertEqual(app.gio_hang, {})


if __name__ == "__main__":
    unittest.main()
