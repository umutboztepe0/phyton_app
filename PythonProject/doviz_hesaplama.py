import tkinter as tk
from tkinter import messagebox

# ----------------- Döviz Kurları (örnek sabit değerler) -----------------
exchange_rates = {
    "USD": 1.0,  # ABD Doları
    "EUR": 0.92,  # Euro
    "GBP": 0.81,  # İngiliz Sterlini
    "TRY": 28.5  # Türk Lirası
}


# ----------------- Hesaplama Fonksiyonu -----------------
def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_currency = from_var.get()
        to_currency = to_var.get()
        if from_currency not in exchange_rates or to_currency not in exchange_rates:
            messagebox.showerror("Hata", "Geçersiz para birimi seçimi!")
            return

        # Dönüşüm
        usd_amount = amount / exchange_rates[from_currency]  # önce USD'ye çevir
        result = usd_amount * exchange_rates[to_currency]
        result = round(result, 2)
        result_label.config(text=f"{amount} {from_currency} = {result} {to_currency}")
    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli bir miktar girin!")


# ----------------- Pencere -----------------
root = tk.Tk()
root.title("Döviz/Kur Hesaplama")
root.geometry("400x250")

# Başlık
title_label = tk.Label(root, text="Basit Döviz/Kur Hesaplama", font=("Arial", 14))
title_label.pack(pady=10)

# Miktar girişi
amount_label = tk.Label(root, text="Miktar:")
amount_label.pack()
amount_entry = tk.Entry(root)
amount_entry.pack(pady=5)

# Başlangıç para birimi
from_label = tk.Label(root, text="Hangi para birimi:")
from_label.pack()
from_var = tk.StringVar(root)
from_var.set("USD")
from_menu = tk.OptionMenu(root, from_var, *exchange_rates.keys())
from_menu.pack(pady=5)

# Hedef para birimi
to_label = tk.Label(root, text="Hangi para birimine çevrilsin:")
to_label.pack()
to_var = tk.StringVar(root)
to_var.set("TRY")
to_menu = tk.OptionMenu(root, to_var, *exchange_rates.keys())
to_menu.pack(pady=5)

# Hesapla butonu
convert_button = tk.Button(root, text="Hesapla", command=convert_currency)
convert_button.pack(pady=10)

# Sonuç etiketi
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# ----------------- Döngü -----------------
root.mainloop()