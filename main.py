import tkinter as tk
from tkinter import font as tkFont
from PIL import Image, ImageTk

# Global variables
current_gif_frame_index = 0
gif_frames = []
gif_animation_id = None
log_output = None

def create_main_window():
    window = tk.Tk()
    window.title("ZETRO AI V1.0")
    window.configure(bg="black")
    window.geometry("1024x768")

    # --- Font Definitions ---
    terminal_font = tkFont.Font(family="Consolas", size=10)
    entry_font = tkFont.Font(family="Consolas", size=12)

    # --- Bagian GIF (Jarvis.gif) ---
    gif_path = "assets/Jarvis.gif"

    try:
        gif_image = Image.open(gif_path)
        global gif_frames
        gif_frames = []
        for frame_num in range(0, gif_image.n_frames):
            gif_image.seek(frame_num)
            tk_frame = ImageTk.PhotoImage(gif_image.resize((600, 342), Image.Resampling.LANCZOS))
            gif_frames.append(tk_frame)

        gif_label = tk.Label(window, bg="black")
        gif_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        def update_gif_frame():
            global current_gif_frame_index, gif_animation_id
            frame = gif_frames[current_gif_frame_index]
            gif_label.config(image=frame)
            current_gif_frame_index = (current_gif_frame_index + 1) % len(gif_frames)
            gif_animation_id = window.after(50, update_gif_frame)

        update_gif_frame()

    except FileNotFoundError:
        print(f"Error: File GIF '{gif_path}' tidak ditemukan. Pastikan file ada di direktori yang benar.")
        gif_label = tk.Label(window, text="JARVIS GIF NOT FOUND", fg="red", bg="black", font=("Consolas", 20))
        gif_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    except Exception as e:
        print(f"Terjadi error saat memuat GIF: {e}")
        gif_label = tk.Label(window, text=f"ERROR LOADING GIF: {e}", fg="red", bg="black", font=("Consolas", 12))
        gif_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    # --- Bagian Terminal Log (di atas GIF) ---
    # Sesuaikan lebar jika perlu, misal jadi 400 atau 450
    top_terminal_frame = tk.Frame(window, bg="black", width=450, height=200) # Lebar disesuaikan
    # >>>>>> PERUBAHAN DI SINI UNTUK MEMINDAHKAN KE PALING KIRI <<<<<<
    top_terminal_frame.place(x=0, rely=0.2, anchor=tk.NW) # x=0 (paling kiri)

    global log_output
    log_output = tk.Text(
        top_terminal_frame,
        height=10,
        bg="#111",
        fg="lime",
        font=terminal_font,
        wrap="word",
        bd=0,
        highlightbackground="#333",
        highlightthickness=1
    )
    # >>>>>> PERUBAHAN DI SINI UNTUK MENGURANGI PADDING HORIZONTAL <<<<<<
    log_output.pack(side="top", fill="both", expand=True, padx=5, pady=10) # padx dikurangi menjadi 5
    log_output.insert(tk.END, ">>> ZETRO siap menerima perintah...\n")
    log_output.config(state="disabled")


    # --- Bagian Input Entry (di bawah GIF) ---
    input_bottom_frame = tk.Frame(window, bg="black")
    input_bottom_frame.place(relx=0.5, rely=0.85, anchor=tk.S)

    entry = tk.Entry(
        input_bottom_frame,
        font=entry_font,
        bg="#111",
        fg="white",
        insertbackground="white",
        width=60,
        bd=0,
        highlightbackground="#333",
        highlightthickness=1,
        highlightcolor="#00FF7F"
    )
    entry.pack(side="left", padx=(0, 5), pady=5, expand=True, fill="x")

    def on_enter(event=None):
        cmd = entry.get()
        if cmd.strip():
            log_output.config(state="normal")
            log_output.insert(tk.END, f">>> {cmd}\n")
            log_output.see(tk.END)
            log_output.config(state="disabled")
            entry.delete(0, tk.END)

    enter_btn = tk.Button(
        input_bottom_frame,
        text="ENTER",
        command=lambda: on_enter(),
        bg="#00ffcc",
        fg="black",
        font=("Consolas", 12, "bold"),
        activebackground="#00cc99",
        activeforeground="white",
        relief="flat",
        bd=0,
        padx=10,
        pady=5
    )
    enter_btn.pack(side="left")

    window.bind('<Return>', on_enter)
    entry.focus_set()

    window.mainloop()

if __name__ == "__main__":
    create_main_window()