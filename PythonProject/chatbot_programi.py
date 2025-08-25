import tkinter as tk
from tkinter import scrolledtext


# ----------------- Chatbot Cevapları -----------------
def get_response(user_input):
    user_input = user_input.lower()
    if "merhaba" in user_input:
        return "Merhaba! Size nasıl yardımcı olabilirim?"
    elif "nasılsın" in user_input:
        return "İyiyim, teşekkürler! Siz nasılsınız?"
    elif "adın ne" in user_input:
        return "Ben basit bir chatbot'um. Siz nasılsınız?"
    elif "teşekkür" in user_input:
        return "Rica ederim!"
    elif "çıkış" in user_input or "bye" in user_input:
        root.destroy()
        return "Görüşmek üzere!"
    else:
        return "Üzgünüm, bunu anlamadım."


# ----------------- Mesaj Gönderme -----------------
def send_message(event=None):
    user_message = user_entry.get()
    if user_message.strip() == "":
        return
    chat_window.config(state='normal')
    chat_window.insert(tk.END, f"Sen: {user_message}\n")
    chat_window.config(state='disabled')
    chat_window.yview(tk.END)
    user_entry.delete(0, tk.END)

    bot_response = get_response(user_message)
    chat_window.config(state='normal')
    chat_window.insert(tk.END, f"Bot: {bot_response}\n")
    chat_window.config(state='disabled')
    chat_window.yview(tk.END)


# ----------------- Pencere -----------------
root = tk.Tk()
root.title("Basit Chatbot")
root.geometry("400x500")

# Chat penceresi
chat_window = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Kullanıcı mesaj girişi
user_entry = tk.Entry(root)
user_entry.pack(padx=10, pady=5, fill=tk.X)
user_entry.bind("<Return>", send_message)

# Gönder butonu
send_button = tk.Button(root, text="Gönder", command=send_message)
send_button.pack(padx=10, pady=5)

# Başlangıç mesajı
chat_window.config(state='normal')
chat_window.insert(tk.END, "Bot: Merhaba! Ben basit bir chatbot'um. Konuşmak için yazın.\n")
chat_window.config(state='disabled')

# ----------------- Döngü -----------------
root.mainloop()