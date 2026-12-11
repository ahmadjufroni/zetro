import os
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"

from elevenlabs.client import ElevenLabs
from elevenlabs import play

client = ElevenLabs(api_key="sk_f22de0d98729a35ff3a2bcb94f56a38bbe2abb60f49c81bb")

audio = client.text_to_speech.convert(
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    model_id="eleven_multilingual_v2",
    text="Halo, saya ZETRO, asisten Robot AI karya Ahmad Jufroni Alfarabi, ayo kita kerjakan tugas bersama, jangan lupa ngopi!"
)

play(audio)
