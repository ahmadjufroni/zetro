
import tkinter as tk
from PIL import Image, ImageTk, ImageSequence

# Inisialisasi window utama
root = tk.Tk()
root.title("ZETRO v1.0.")
root.geometry("1280x720")
root.configure(bg="#000000")

# =========================
# Fungsi untuk muat animasi GIF
# =========================
def load_gif_frames(path, size):
    gif = Image.open(path)
    frames = []
    try:
        while True:
            frame = gif.copy().resize(size, Image.Resampling.LANCZOS)
            frames.append(ImageTk.PhotoImage(frame))
            gif.seek(len(frames))
    except EOFError:
        pass
    return frames

# =========================
# HEADER
# =========================
header = tk.Label(root, text="ZETRO AI Asisten", fg="white", bg="black", font=("Orbitron", 24, "bold"))
header.pack(pady=10)

# =========================
# FRAME UTAMA (GRID)
# =========================
main_frame = tk.Frame(root, bg="black")
main_frame.pack(expand=True, fill="both", padx=20, pady=10)

main_frame.grid_columnconfigure((0, 1, 2), weight=1)
main_frame.grid_rowconfigure((0, 1), weight=1)

# =========================
# AI ORB ANIMASI (TENGAH)
# =========================
orb_frames = load_gif_frames("assets/Jarvis.gif", (300, 300))
orb_label = tk.Label(main_frame, bg="black")
orb_label.grid(row=0, column=1, rowspan=2, sticky="n", pady=10)

def animate(index=0):
    orb_label.configure(image=orb_frames[index])
    root.after(120, lambda: animate((index + 1) % len(orb_frames)))

animate()

# =========================
# IRON MAN PANEL (KANAN)
# =========================
ironman_img = Image.open("assets/eve.png").resize((250, 500), Image.Resampling.LANCZOS)
ironman_photo = ImageTk.PhotoImage(ironman_img)
ironman_label = tk.Label(main_frame, image=ironman_photo, bg="black")
ironman_label.grid(row=0, column=2, rowspan=2, sticky="e", padx=10, pady=10)

# =========================
# TERMINAL COMMAND INPUT
# =========================
bottom_frame = tk.Frame(root, bg="black")
bottom_frame.pack(fill="x", padx=20, pady=10)

entry = tk.Entry(bottom_frame, font=("Consolas", 12), bg="#111", fg="white", insertbackground="white", width=80)
entry.pack(side="left", padx=(10, 5), pady=5)

log_output = tk.Text(root, height=5, bg="#111", fg="lime", font=("Consolas", 10))
log_output.pack(fill="x", padx=20, pady=(0, 5))
log_output.insert(tk.END, ">>> ZETRO siap menerima perintah...")
log_output.config(state="disabled")

def on_enter():
    cmd = entry.get()
    if cmd.strip():
        log_output.config(state="normal")
        log_output.insert(tk.END, f">>> {cmd}\n")
        log_output.see(tk.END)
        log_output.config(state="disabled")
        entry.delete(0, tk.END)

enter_btn = tk.Button(bottom_frame, text="ENTER", command=on_enter, bg="#00ffcc", fg="black")
enter_btn.pack(side="left", padx=5)

exit_btn = tk.Button(bottom_frame, text="EXIT", command=root.quit, bg="red", fg="white")
exit_btn.pack(side="right", padx=10)

# =========================
# RUN
# =========================
root.mainloop()
