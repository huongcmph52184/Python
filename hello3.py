#Bài 3.1
gio_hang = [ 'Áo thun', 'Quần jeans', 'Giày sneaker', 'Tất']
del gio_hang[3]
gio_hang.insert(1, 'Mũ lưỡi trai')

print(len(gio_hang))
print('Áo thun' in gio_hang)
print(sorted(gio_hang))

#Bài 3.2
diem_lop = [8.5, 7.0, 9.5, 6.0, 8.0, 7.5, 5.5, 9.0, 6.5, 8.5,7.0, 10.0, 4.5, 8.0, 7.5, 9.0, 6.0, 8.5, 7.0, 8.0]
so_hs_lon_hon_5 = 0
so_hs_lon_hon_8 = 0
phan_tram_dau = 0
print("Số học sinh: ", len(diem_lop))
print("Điểm cao nhất: ", max(diem_lop))
print("Điểm thấp nhất: ", min(diem_lop))
print("Điểm TB: ", round(sum(diem_lop) / len(diem_lop), 2))

for c in diem_lop:
  if c >= 5 :
    so_hs_lon_hon_5 += 1
    
print("Số học sinh >= 5: ", so_hs_lon_hon_5)

for d in diem_lop:
  if d >= 8 :
    so_hs_lon_hon_8 += 1
    
print("Số học sinh giỏi >= 8: ", so_hs_lon_hon_8)

print("Phần trăm đậu: ", (so_hs_lon_hon_5 / len(diem_lop)) * 100,"%")

#Bài 3.3
so_lien_lac = {}
so_lien_lac["An"] = {
  'sdt': '0901234567', 
  'email': 'an@gmail.com', 
  'nhom': 'Công việc'
}
so_lien_lac["Bình"] = {
  'sdt': '0912345678', 
  'email': 'binh@cty.com', 
  'nhom': 'Công việc'
}
so_lien_lac["Chi"] = {
  'sdt': '0923456789', 
  'email': 'chi@gmail.com', 
  'nhom': 'Bạn bè'
}
so_lien_lac["An"].update({
   "email" : 'an.nguyen@gmail.com'
})
del so_lien_lac["Chi"];

for ten, thongtin in so_lien_lac.items():
    print("══════════SỔ LIÊN LẠC══════════")
    print(ten)
    print("SĐT: ", thongtin["sdt"])
    print("Email: ", thongtin["email"])
    print("Nhóm: ", thongtin["nhom"])

if "Bình" in so_lien_lac:
    tt = so_lien_lac["Bình"]
    print("Thông tin tìm thấy:")
    print("SĐT", tt["sdt"])
    print("Email", tt["email"])
    print("Nhóm", tt["nhom"])
else:
   print("Không thấy thông tin")

for ten_ds in sorted(so_lien_lac.keys()):
    print(ten_ds)

print("══════════Nhóm Công Việc══════════")
for ten_ds_nhom, thongtin_ds_nhom in so_lien_lac.items():
    if thongtin_ds_nhom["nhom"] == "Công việc":
      print(ten_ds_nhom)
      print("SĐT: ", thongtin_ds_nhom["sdt"])
      print("Email: ", thongtin_ds_nhom["email"])
      print("Nhóm: ", thongtin_ds_nhom["nhom"])


#Bài 3.4
van_ban = '''python la ngon ngu lap trinh bac cao python rat de hoc va rat manh me frappe duoc viet bang python hoc python de lam lam lam lam lam lam
viec voi frappe'''
tach_van_ban = van_ban.split()
dem_tu = {}

print(tach_van_ban)

for tu in tach_van_ban:
   if tu in dem_tu:
      dem_tu[tu] += 1
   else:
      dem_tu[tu] = 1

print(dem_tu)

tu_xh_hien = sorted(dem_tu, key=lambda t: dem_tu[t], reverse=True)[:5]

print("5 từ xuất hiện nhiều nhất:")
for tu in tu_xh_hien:
    print(tu, ":", dem_tu[tu])  

print("Tổng số từ: ", len(tach_van_ban))

tu_sl_1 = 0
for tu1, sl in dem_tu.items():
   if sl == 1:
      tu_sl_1 += 1
print("Số từ không lập là: ", tu_sl_1)

#bài 3.5
kho = [
    {'ma': 'SP001', 'ten': 'Laptop Dell', 'so_luong': 15, 'gia': 25000000},
    {'ma': 'SP002', 'ten': 'Chuột Logitech', 'so_luong': 50, 'gia': 1450000},
    {'ma': 'SP003', 'ten': 'Bàn phím cơ', 'so_luong': 8, 'gia': 1200000},
    {'ma': 'SP004', 'ten': 'Màn hình 24', 'so_luong': 0, 'gia': 5500000},
    {'ma': 'SP005', 'ten': 'Tai nghe Sony', 'so_luong': 25, 'gia': 2300000},
]
print("Thông tin")
for thongtin in kho:
   print("|", thongtin['ma'], "|" , thongtin['ten'], "|" , thongtin['so_luong'], "|" , thongtin['gia'], "|")

tong_sl = sum(sl['so_luong'] for sl in kho)

tong_gia = sum(gia['gia'] for gia in kho)

print("Tổng giá trị kho là: ", tong_gia * tong_sl)


hethang = [sp['ten'] for sp in kho if sp['so_luong'] == 0]

print("Sản phẩm hết hàng:")
if hethang:
    for ten in hethang:
        print(ten)
else:
    print("Không có sản phẩm nào hết hàng")

#giá cao nhất
sp_gia_cao = max(kho, key=lambda gia: gia['gia'])
print("sp giá cao nhất: ", sp_gia_cao['ten'])


#giam dan
sp_gia_giam = sorted(kho, key=lambda giam: giam['gia'], reverse=True)
for sp in sp_gia_giam:
    print(sp)


#Gía trên 1tr
sp_gia_tren_1tr = [sp_tren_1tr for sp_tren_1tr in kho if sp_tren_1tr['gia'] > 1000000]
print("SP giá trên 1tr:")   
if sp_gia_tren_1tr:
   for sp in sp_gia_tren_1tr:
      print(sp['ten'])
else:
   print("Không có")