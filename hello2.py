from datetime import date
#CHƯƠNG 2
#Bài 2.1
ten_congty = 'CÔNG TY MBWNEXT'
ho_ten    = 'Trần Thị Bình'
ma_nv     = 'NV-0042'
chuc_vu   = 'Kế toán viên'
phong_ban = 'Phòng Tài chính'
ngay_vao  = '15/06/2023'


print("╔══════════════════════════════╗")
print(f"║        {ten_congty}      ║")
print("╠══════════════════════════════╣")
print(f"║ Họ tên : {ho_ten}║")
print(f"║ Mã NV  : {ma_nv}║")
print(f"║ Chức vụ: {chuc_vu}║")
print(f"║ Phòng  : {phong_ban}║")
print(f"║ Vào làm: {ngay_vao}║")
print("╚══════════════════════════════╝")

#Bài 2.2
ten_nhap = input('Nhập tên bạn muốn: ')
xoa_khoang_trang = ten_nhap.strip()
ten_chuan_hoa = xoa_khoang_trang.title()
ten_tach_khong_trang = ten_chuan_hoa.split()

print(f"Tên gốc: {ten_nhap}")
print(f"Tên chuẩn hóa: {ten_chuan_hoa}")
print("Số kí tự", len(ten_chuan_hoa))
print("Họ đệm: ", " ".join(ten_tach_khong_trang[:-1]))

#bài 2.3
danh_sach_email = [
    'user@example.com',
    'invalid-email',
    '@nodomain.com',
    'noatsign.com',
    'user@domain.',
    'good.email@company.vn',
]

for c in danh_sach_email:
    
    if c.count("@") > 1:
        print(f"{c} :Email không hợp lệ (Qúa 1 @)")
        continue
    if c.count("@") == 0:
        print(f"{c} :Email không hợp lệ (Không có @)")
        continue
    truoc, sau = c.split("@")
    if truoc.strip() == "":
        print(f"{c} :Không hợp lệ (phần trước @ trống)")
        continue
    if "." not in sau:
        print(f"{c} :Email không hợp lệ (Sau @ không có dấu .)")
        continue
    if sau.endswith("."):
        print(f"{c} :Email không hợp lệ (kết thúc bằng dấu .)")
    else:
        print("Hợp lệ")

#Bìa 2.4
can_nang = 68.0
chieu_cao = 1.72
BMI = round(can_nang / (chieu_cao * chieu_cao), 1)

print(f"Cân nặng: {can_nang}")
print(f"Chiều cao: {chieu_cao}")
print(f"BMI: {BMI}")

if BMI < 18.5:
    print("Phân loại: Thiếu cân")
    print("Tư vấn: Ăn nhiều lên")
elif 18.5 > BMI < 25.0:
    print("Phân loại: Bình thường")
    print("Tư vấn: Duy trì cân nặng và lối sống lành mạnh.")
elif 25.0 > BMI < 30.0:
    print("Phân loại: Thừa cân")
    print("Tư vấn: Ăn ít thôi.")
elif BMI > 30.0:
    print("Phân loại: Béo phì")
    print("Tư vấn: Gặp bác sĩ.")

#Bài 2.5
hom_nay   = date.today()
su_kien   = date(2025, 12, 31)
ten_su_kien = 'Tất niên 2026'

so_ngay_con_lai = (su_kien - hom_nay).days
so_tuan = so_ngay_con_lai // 7
so_ngay_le = so_ngay_con_lai % 7

if so_ngay_con_lai < 0:
    print(f"Sự kiện đã qua {abs(so_ngay_con_lai)} ngày")
else:
    print(f"Hôm nay: {hom_nay}")
    print(f"Sự kiện: {ten_su_kien}({su_kien})")
    print(f"Còn {so_ngay_con_lai} là đến {ten_su_kien} ({so_tuan} tuần {so_ngay_le} ngày)")






