import tkinter as tk
from tkinter import messagebox


# ----------------- Fonksiyon -----------------
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get()) / 100  # cm -> metre
        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        # BMI kategorisi
        if bmi < 18.5:
            category = "Zayıf"
        elif 18.5 <= bmi < 24.9:
            category = "Normal"
        elif 25 <= bmi < 29.9:
            category = "Fazla Kilolu"
        else:
            category = "Obez"

        result_label.config(text=f"BMI: {bmi} ({category})")
    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli sayılar girin!")


# ----------------- Pencere -----------------
root = tk.Tk()
root.title("Vücut Kitle Endeksi Hesaplama")
root.geometry("400x250")

# Başlık
title_label = tk.Label(root, text="Vücut Kitle Endeksi Hesaplama", font=("Arial", 14))
title_label.pack(pady=10)

# Kilo girişi
weight_label = tk.Label(root, text="Kilonuz (kg):")
weight_label.pack()
weight_entry = tk.Entry(root)
weight_entry.pack(pady=5)

# Boy girişi
height_label = tk.Label(root, text="Boyunuz (cm):")
height_label.pack()
height_entry = tk.Entry(root)
height_entry.pack(pady=5)

# Hesaplama butonu
calculate_button = tk.Button(root, text="Hesapla", command=calculate_bmi)
calculate_button.pack(pady=10)

# Sonuç etiketi
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

# ----------------- Döngü -----------------
root.mainloop()