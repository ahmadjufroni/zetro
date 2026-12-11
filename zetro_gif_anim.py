
import tkinter as tk
from PIL import Image, ImageTk

# Inisialisasi window
root = tk.Tk()
root.title("ZETRO Animated Mouth (PNG Frames)")
root.geometry("500x400")
root.configure(bg="#0d1117")

# Muat frame PNG animasi
frame_paths = [
    "assets/mouth_frame1.png",
    "assets/mouth_frame2.png",
    "assets/mouth_frame3.png"
]

frames = []
for path in frame_paths:
    img = Image.open(path).resize((150, 150), Image.Resampling.LANCZOS)
    frames.append(ImageTk.PhotoImage(img))

# Label untuk menampilkan animasi
label = tk.Label(root, bg="#0d1117")
label.pack(pady=50)

# Fungsi loop animasi
def animate(index=0):
    label.config(image=frames[index])
    root.after(120, lambda: animate((index + 1) % len(frames)))

animate()

root.mainloop()
