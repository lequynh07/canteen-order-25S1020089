def xem_gio_hang():
    if not gio_hang:
        return 0

    bang_mon = {item["ma"]: item for item in mon}
    tong_tien = 0

    for ma_mon, so_luong in gio_hang.items():
        if ma_mon in bang_mon:
            gia = bang_mon[ma_mon]["gia"]
            tong_tien += so_luong * gia

    return tong_tien
    def xem_gio_hang():
    if not gio_hang:
        return 0

    bang_mon = {item["ma"]: item for item in mon}
    tong_tien = 0

    for ma_mon, so_luong in gio_hang.items():
        if ma_mon in bang_mon:
            ten = bang_mon[ma_mon]["ten"]
            gia = bang_mon[ma_mon]["gia"]
            thanh_tien = so_luong * gia
            tong_tien += thanh_tien
            print(f"{ten} | Số lượng: {so_luong} | Thành tiền: {thanh_tien}")

    return tong_tien
    def them_vao_gio(ma_mon, so_luong):
    for m in mon:
        if m["ma"] == ma_mon:
            if so_luong <= 0:
                return False

            tong_sl = gio_hang.get(ma_mon, 0) + so_luong

            if tong_sl > m["con_lai"]:
                return False

            gio_hang[ma_mon] = tong_sl
            return True

    return False