danh_sach_nv = []
 
def them_nhan_vien(ten, phong_ban, luong):
    nhan_vien = {
        'id': len(danh_sach_nv) + 1,
        'ten': ten,
        'phong_ban': phong_ban,
        'luong': luong,
    }
    danh_sach_nv.append(nhan_vien)
    print(f'Đã thêm: {ten}')
 
def xem_danh_sach():
    if not danh_sach_nv:
        print('Danh sách trống')
        return
    print(f'{'ID':<5} {'Tên':<20} {'Phòng':<15} {'Lương':>15}')
    print('-' * 60)
    for nv in danh_sach_nv:
        print(f"{nv['id']:<5} {nv['ten']:<20} {nv['phong_ban']:<15} {nv['luong']:>15,.0f}")


def tim_nhan_vien(ten):
    if not danh_sach_nv:
            print(f"Không có kết quả cho {ten} vì danh sách trống")
            return
    tim_thay = False
    for ten_nv in danh_sach_nv:
        if ten == ten_nv['ten']:
          if not tim_thay:
            print(f"Kết quả tìm kiếm tên: {ten}")
            print(f'{'ID':<5} {'Tên':<20} {'Phòng':<15} {'Lương':>15}')
            print('-' * 60)
            
          print(f"{ten_nv['id']:<5} {ten_nv['ten']:<20} {ten_nv['phong_ban']:<15} {ten_nv['luong']:>15,.0f}")
          tim_thay = True
    if not tim_thay:
        print(f"Không có kết quả nào tên: {ten}")


def tinh_tb_luong():
      if not danh_sach_nv:
          print("Không có dữ liệu nào trong danh sách")
      else:
          tong_luong = sum(nv['luong'] for nv in danh_sach_nv)
          sl_nv = len(danh_sach_nv)
          luong_tb = tong_luong / sl_nv
          print(f"Lương trung bình là: {int(luong_tb)}")    
      return
      

def nv_luong_cao_nhat():
      if not danh_sach_nv:
          print("Không có dữ liệu nào trong danh sách")
          return
      
      luong_cao_nhat = max(nv['luong'] for nv in danh_sach_nv)
      for nv_luong_cao in danh_sach_nv:
          if nv_luong_cao['luong'] == luong_cao_nhat:
                print(f"Nhân viên lương cao nhất là {nv_luong_cao['ten']}: {luong_cao_nhat}")


them_nhan_vien('Nguyễn An', 'IT', 55000000)
them_nhan_vien('Trần Bình', 'Kế toán', 12000000)
them_nhan_vien('Trần Bình', 'Kế toán', 12000000)
them_nhan_vien('Lê Chi', 'IT', 18000000)



xem_danh_sach()

tim_nhan_vien('Trần Bình')

tinh_tb_luong()

nv_luong_cao_nhat()