
import tkinter as tk
from tkinter import messagebox
import requests

# ---------------------------
# 1. API KEY ve URL
# ---------------------------
API_KEY = "https://api.openweathermap.org/data/3.0/onecall?lat={lat}&lon={lon}&exclude={part}&appid={API key}"  # OpenWeatherMap'ten aldığın key'i buraya yaz
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


# ---------------------------
# 2. Hava durumu çekme fonksiyonu
# ---------------------------
def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Uyarı", "Lütfen bir şehir adı girin!")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "tr"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']

            result_text = (
                f"{city} için hava durumu:\n"
                f"Sıcaklık: {temp}°C\n"
                f"Durum: {desc}\n"
                f"Nem: {humidity}%\n"
                f"Rüzgar Hızı: {wind_speed} m/s"
            )
            result_label.config(text=result_text)
        else:
            result_label.config(text="Şehir bulunamadı veya API hatası!")
    except Exception as e:
        result_label.config(text=f"Hata oluştu: {e}")



# 3. Tkinter GUI

root = tk.Tk()
root.title("Hava Durumu Uygulaması")
root.geometry("400x250")
root.resizable(False, False)

# Şehir giriş
tk.Label(root, text="Şehir Adı:", font=("Arial", 12)).pack(pady=10)
city_entry = tk.Entry(root, font=("Arial", 12))
city_entry.pack(pady=5)

# Getir butonu
tk.Button(root, text="Hava Durumunu Getir", font=("Arial", 12), command=get_weather).pack(pady=10)

# Sonuç etiketi
result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=10)

# Uygulamayı başlat
root.mainloop()
