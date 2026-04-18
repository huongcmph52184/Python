import requests

response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=21.02&longitude=105.84&current_weather=true")

if response.status_code == 200:
  data = response.json()
  data1 = data["current_weather"]

  print("data1: ",data1["winddirection"])
else:
  print("Lỗi: ", requests.status_codes)