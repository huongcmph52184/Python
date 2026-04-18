class HoaDon:
    def __init__(self, so_hd, khach_hang):
        self.so_hd = so_hd
        self.khach_hang = khach_hang
        self.san_pham = []  
        self.giam_gia = 0    
        self.trang_thai = 'Nháp'

    def them_san_pham(self, ten, don_gia, so_luong):
        sp = {
            'ten' : ten,
            'don_gia' : don_gia,
            'so_luong' : so_luong
          }
        self.san_pham.append(sp)


    def tinh_tong(self):
        tong = 0
        for sp in self.san_pham:
          tong += sp['don_gia'] * sp['so_luong']
          gia_sau_giam = tong * (1 - self.giam_gia / 100)

          return gia_sau_giam
        
    def tinh_vat(self):
        tong = 0
        for sp in self.san_pham:
          tong += sp['don_gia'] * sp['so_luong']

          return tong
        
        
    def xuat_hoa_don(self):
        print(f"\n===== HÓA ĐƠN =====")
        print(f"Số HĐ: {self.so_hd}")
        print(f"Khách hàng: {self.khach_hang}")
        print("-" * 50)

        for sp in self.san_pham:
            thanh_tien = sp['don_gia'] * sp['so_luong']
            print(f"{sp['ten']:<20}{sp['so_luong']:<5}{sp['don_gia']:<12,}{thanh_tien:<15,}")

        print("-" * 50)
        print(f"Giarm giá: {self.giam_gia} %")
        print(f"vat: {int(self.tinh_vat())}")
        print(f"Tổng tiền: {int(self.tinh_tong())}")
        print(f"Trạng thái: {self.trang_thai}")
        print("=" * 50)

class HoaDonVAT(HoaDon):
    def __init__(self, so_hd, khach_hang, thue_suat=0):
        super().__init__(so_hd, khach_hang)
        self.thue_suat = thue_suat

    def tinh_tong(self):
        tong_goc = super().tinh_tong()
        vat = tong_goc * self.thue_suat
        tong_vat = tong_goc * (1 + self.thue_suat)
        return tong_vat
    
    def tinh_vat(self):
        tong_goc = super().tinh_vat()
        vat = tong_goc * self.thue_suat
       
        return vat


hd = HoaDonVAT('HD-001', 'Công ty ABC')
hd.them_san_pham('Laptop Dell', 25000000, 2)
hd.them_san_pham('Chuột Logitech', 500000, 5)
hd.giam_gia = 0
hd.trang_thai = 'ok'

hd.xuat_hoa_don()


