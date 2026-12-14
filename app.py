PHI_DONG_GOI = 1000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    if not isinstance(so_luong, int) or isinstance(so_luong, bool) or so_luong <= 0:
        return False

    for m in mon:
        if m["ma"] == ma_mon:
            so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong

            if so_luong_moi > m["con_lai"]:
                return False

            gio_hang[ma_mon] = so_luong_moi
            return True

    return False


def xem_gio_hang():
    tong_tien = 0

    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                thanh_tien = m["gia"] * so_luong
                print(
                    f"{m['ten']} - Số lượng: {so_luong} - "
                    f"Thành tiền: {thanh_tien} đồng"
                )
                tong_tien += thanh_tien
                break

    return tong_tien


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien = xem_gio_hang()
    tien_phai_tra = tong_tien + PHI_DONG_GOI

    if tien_khach_dua < tien_phai_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                if so_luong > m["con_lai"]:
                    return -1

    tien_thua = tien_khach_dua - tien_phai_tra

    for ma_mon, so_luong in gio_hang.items():
        for m in mon:
            if m["ma"] == ma_mon:
                m["con_lai"] -= so_luong
                break

    gio_hang.clear()

    return tien_thua


if __name__ == "__main__":
    print("Đặt món căng tin")
