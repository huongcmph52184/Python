#Bài 1.1
print('Xin chào, Hướng!')
print('Hôm nay tôi bắt đầu học Python.')
print('Python rất thú vị!')

#Bài 1.2
chieu_dai = 15
chieu_rong = 8

chu_vi  = (chieu_dai + chieu_rong)*2
dien_tich = chieu_rong * chieu_dai

print('Hình chưc nhật 15x8')
print('Chu vi: ',chu_vi)
print('Diện tích: ',dien_tich)

#Bài 1.3
nhiet_do_c = [0, 20, 37, 100]

for c in nhiet_do_c:
    f = c * 9/5 + 32
    print(f"{c}°C = {f}°F")


#Bài 1.4
so_kwh = 180
tien_0_toi_50kWh = 50*1.678
tien_51_toi_100kWh = 50*1.734
tien_101_toi_180kWh = 80*2.014
tongtien = tien_0_toi_50kWh + tien_51_toi_100kWh + tien_101_toi_180kWh

print(f"Tiêu thụ {so_kwh}")
print(f"Tổng tiền: {tongtien:,.0f} VNĐ")

#Bài 1.5
so_1  = float(input('Nhập số thứ nhất: '))
phep  = input('Nhập phép toán (+, -, *, /): ')
so_2  = float(input('Nhập số thứ hai : '))

if phep == '+':
    ket_qua = so_1 + so_2
elif phep == '-':
    ket_qua = so_1 - so_2
elif phep == '*':
    ket_qua = so_1 * so_2
elif phep == '/':
    if so_2 == 0 :
        ket_qua = "Không thể chia cho không"
    else:
        ket_qua = so_1 / so_2
        
else:
    ket_qua = "Phép toán không hợp lệ"

print(f"{so_1} {phep} {so_2} = {ket_qua}")

