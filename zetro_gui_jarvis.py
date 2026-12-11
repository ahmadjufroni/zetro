
import tkinter as tk
from tkinter import PhotoImage
from PIL import Image, ImageTk

# Inisialisasi window utama
root = tk.Tk()
root.title("ZETRO JARVIS GUI")
root.geometry("1280x720")
root.configure(bg="#000000")

# =========================
# Fungsi untuk muat gambar
# =========================
def load_image(path, size):
    img = Image.open(path).resize(size, Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(img)

# =========================
# HEADER
# =========================
header = tk.Label(root, text="KARTIS TECHNOLOGY", fg="white", bg="black", font=("Orbitron", 24, "bold"))
header.pack(pady=10)

# =========================
# FRAME UTAMA (GRID)
# =========================
main_frame = tk.Frame(root, bg="black")
main_frame.pack(expand=True, fill="both", padx=20, pady=10)

main_frame.grid_columnconfigure((0, 1, 2), weight=1)
main_frame.grid_rowconfigure((0, 1), weight=1)

# =========================
# TERMINAL OUTPUT (KIRI ATAS)
# =========================
terminal_output = tk.Text(main_frame, height=10, bg="black", fg="lime", insertbackground="white", font=("Consolas", 10))
terminal_output.insert(tk.END, ">>> ZETRO terminal aktif...\n")
terminal_output.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

# =========================
# AI ORB (KIRI BAWAH)
# =========================
orb_image = load_image("assets/orb.gif", (250, 250))
orb_label = tk.Label(main_frame, image=orb_image, bg="black")
orb_label.grid(row=1, column=0, sticky="n", pady=10)

# =========================
# CORE SCANNER (TENGAH)
# =========================
core_image = load_image("assets/core.png", (300, 300))
core_label = tk.Label(main_frame, image=core_image, bg="black")
core_label.grid(row=0, column=1, rowspan=2, sticky="n", pady=10)

# =========================
# IRON MAN PANEL (KANAN)
# =========================
ironman_image = load_image("assets/eve.png", (250, 500))
ironman_label = tk.Label(main_frame, image=ironman_image, bg="black")
ironman_label.grid(row=0, column=2, rowspan=2, sticky="e", padx=10, pady=10)

# =========================
# TERMINAL COMMAND INPUT
# =========================
bottom_frame = tk.Frame(root, bg="black")
bottom_frame.pack(fill="x", padx=20, pady=10)

entry = tk.Entry(bottom_frame, font=("Consolas", 12), bg="#111", fg="white", insertbackground="white", width=80)
entry.pack(side="left", padx=(10, 5), pady=5)

def on_enter():
    cmd = entry.get()
    if cmd.strip():
        terminal_output.insert(tk.END, f">>> {cmd}\n")
        terminal_output.see(tk.END)
        entry.delete(0, tk.END)

enter_btn = tk.Button(bottom_frame, text="ENTER", command=on_enter, bg="#00ffcc", fg="black")
enter_btn.pack(side="left", padx=5)

exit_btn = tk.Button(bottom_frame, text="EXIT", command=root.quit, bg="red", fg="white")
exit_btn.pack(side="right", padx=10)

# =========================
# RUN
# =========================
root.mainloop()
