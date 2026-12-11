import pygame
import time
import threading
from elevenlabs.client import ElevenLabs

# Inisialisasi ElevenLabs Client (ganti API key di bawah)
client = ElevenLabs(
    api_key="sk_....."
)

# Inisialisasi pygame untuk tampilan dan suara
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
clock = pygame.time.Clock()
pygame.display.set_caption("ZETRO Virtual AI")

# Fungsi load & scale gambar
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

# Fungsi untuk generate & putar suara
def speak(text):
    audio = client.generate(
        text=text,
        voice="Rachel",  # Tanpa ambil daftar voice (hindari voices_read)
        model="eleven_monolingual_v1"
    )
    with open("voice.mp3", "wb") as f:
        f.write(audio)

    pygame.mixer.music.load("voice.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

# Fungsi animasi mulut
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

# Jalankan suara & animasi paralel
text = "Halo, saya Zetro. Saya siap membantu Anda hari ini."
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