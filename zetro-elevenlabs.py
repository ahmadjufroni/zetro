
import pygame
import time
import threading
from elevenlabs.client import ElevenLabs

# Inisialisasi ElevenLabs Client
client = ElevenLabs(
    api_key="sk_.....",  # Ganti dengan API key kamu
)

# Inisialisasi pygame
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
clock = pygame.time.Clock()
pygame.display.set_caption("ZETRO Virtual AI")

# Fungsi untuk memuat dan menyesuaikan ukuran gambar
def load_and_scale_image(path, size=(300, 300)):
    img = pygame.image.load(path)
    return pygame.transform.scale(img, size)

eye = load_and_scale_image("assets/eye.png")
mouths = {
    'a': load_and_scale_image("assets/mouth_a.png"),
    'i': load_and_scale_image("assets/mouth_i.png"),
    'u': load_and_scale_image("assets/mouth_u.png"),
    'e': load_and_scale_image("assets/mouth_e.png"),
    'o': load_and_scale_image("assets/mouth_o.png"),
}

# Fungsi suara ElevenLabs
def speak(text):
    audio = client.generate(
        text=text,
        voice="Rachel",  # Ganti ke suara lain seperti Juniper, Elli, dsb.
        model="eleven_monolingual_v1"
    )
    client.play(audio)

# Fungsi animasi
def animate_speech(text):
    for char in text.lower():
        screen.fill((0, 0, 0))
        eye_x = screen.get_width() // 2 - eye.get_width() // 2
        eye_y = 100
        screen.blit(eye, (eye_x, eye_y))

        if char in mouths:
            mouth = mouths[char]
            mx = screen.get_width() // 2 - mouth.get_width() // 2
            my = eye_y + eye.get_height() + 50
            screen.blit(mouth, (mx, my))

        pygame.display.flip()
        time.sleep(0.15)

# Jalankan suara dan animasi bersamaan
text = "Halo, saya Zetro, asisten virtualmu yang lebih pintar."
voice_thread = threading.Thread(target=speak, args=(text,))
voice_thread.start()
animate_speech(text)
voice_thread.join()

# Loop utama
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or pygame.key.get_pressed()[pygame.K_ESCAPE]:
            running = False

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
