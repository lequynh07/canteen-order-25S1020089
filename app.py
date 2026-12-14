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