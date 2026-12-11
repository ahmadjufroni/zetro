
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import time
import threading
import os

# Inisialisasi window
root = tk.Tk()
root.title("ZETRO Virtual AI")
root.configure(bg="#0d1117")  # JARVIS dark mode
root.geometry("900x600")
root.resizable(True, True)

# =========================
# LOAD GRAFIS
# =========================
def load_image(path, size=(150, 150)):
    if os.path.exists(path):
        img = Image.open(path).resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    else:
        return None

eye_img = load_image("assets/eye.png", (200, 200))
mouth_img = load_image("assets/mouth_a.png", (100, 100))  # default

# =========================
# FRAME UTAMA
# =========================
top_frame = tk.Frame(root, bg="#0d1117")
top_frame.pack(pady=20)

if eye_img:
    eye_label = tk.Label(top_frame, image=eye_img, bg="#0d1117")
    eye_label.pack()

if mouth_img:
    mouth_label = tk.Label(top_frame, image=mouth_img, bg="#0d1117")
    mouth_label.pack(pady=10)

status_label = tk.Label(root, text="ZETRO AKTIF ✅", fg="lime", bg="#0d1117", font=("Consolas", 14))
status_label.pack(pady=5)

# =========================
# LOG PERCAPAKAN
# =========================
chat_log = tk.Text(root, height=15, bg="#161b22", fg="white", font=("Consolas", 11))
chat_log.pack(padx=20, pady=10, fill="both", expand=True)
chat_log.insert(tk.END, "💬 ZETRO: Halo! Ada yang bisa saya bantu?")
chat_log.config(state="disabled")

# =========================
# INPUT & TOMBOL
# =========================
input_frame = tk.Frame(root, bg="#0d1117")
input_frame.pack(pady=10)

user_input = tk.Entry(input_frame, width=60, font=("Consolas", 12))
user_input.pack(side="left", padx=(10, 5))

def send_message():
    text = user_input.get()
    if text.strip():
        chat_log.config(state="normal")
        chat_log.insert(tk.END, f"🧑 Kamu: {text}")
        chat_log.insert(tk.END, f"💬 ZETRO: {simulate_response(text)}")
        chat_log.config(state="disabled")
        chat_log.see(tk.END)
        user_input.delete(0, tk.END)

def simulate_response(user_text):
    # Simulasi respon dummy
    if "halo" in user_text.lower():
        return "Hai juga!"
    elif "nama" in user_text.lower():
        return "Saya ZETRO, asisten virtualmu."
    else:
        return "Saya belum bisa menjawab itu, tapi saya sedang belajar!"

send_button = tk.Button(input_frame, text="Kirim", command=send_message, bg="#238636", fg="white", font=("Consolas", 11))
send_button.pack(side="left", padx=5)

# =========================
# JALANKAN GUI
# =========================
root.mainloop()
