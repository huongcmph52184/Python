# Bài 4.1
import random


for i in range(2, 10):
  print(f"Bảng cửu trương {i}")
  for j in range(1,10):
    print(f"{i} * {j} = {i*j}")


#Bài 4.2
for i in range(1, 50):
  if i % 3 ==0 and i % 5 == 0:
    print("FizzBuzz")
  elif i % 3 == 0:
    print("Fizz")
  elif i % 5 == 0:
    print("Buzz")
  else:
    print(i)

#Bài 4.3

so_hang = 5
print("Tam giác thường")
for i in range(1, so_hang+ 1):
    print("*" * i)


print("Tam giác Ngược")
for i in range(so_hang, 0, -1):
    print("*" * i)


print("Tam giác Cân")
for a in range(1, so_hang+ 1):
    print(("*" * (2*a - 1)).center(2*so_hang - 1))

#Bài 4.4
a, b = 0, 1

for i in range(15):
    print(a)
    a, b = b, a + b

while True:
   so_moi = a + b
   if so_moi > 1000:
      print("Số là:", so_moi)
      break
      
   a, b = b, so_moi


def so_chinh_phuong(x):
   if x < 0:
      return False
   i = 0
   while i * i <= x:
      if i * i == x:
        return True
      i += 1
   return False

def so_fibonacci(n):
   return so_chinh_phuong(5*n*n+4) or so_chinh_phuong(5*n*n-4)

n = 13

if so_fibonacci(n):
   print(n, "Là số F")
else:
   print(n, "Không là số F")


#Bài  4.5
so_bi_an = random.randint(1, 100)
so_lan_doan = 0
toi_da = 7
print(so_bi_an)
print('🎮 GAME ĐOÁN SỐ')
print(f'Tôi đang nghĩ một số từ 1 đến 100. Bạn có {toi_da} lần đoán.')



while so_lan_doan < toi_da:
   n = int(input("Mời bạn nhập số bạn nghĩ: "))
   so_lan_doan += 1
   con_lai = toi_da - so_lan_doan
   if n == so_bi_an:
      print(f"🎉 Chúc mừng! Đúng rồi! Bạn đoán đúng sau {con_lai} lần")
      break
   elif n > so_bi_an:
      print(f"📉 Nhỏ hơn! Còn {con_lai} lần.")
   elif n < so_bi_an:
      print(f"📈 Lớn hơn! Còn {con_lai} lần.")

   
if so_lan_doan == toi_da and n != so_bi_an:
   print("Bạn thua rồi, số bí ẩn là: ", so_bi_an)  


  
  
    