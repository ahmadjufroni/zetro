cat > README.md << 'EOF'
# ZETRO - Voice AI Desktop Assistant (Prototype)

Asisten desktop berbasis Python dengan GUI yang menerima perintah suara,
memprosesnya dengan OpenAI API, dan membalas dengan suara ElevenLabs.

## Fitur
- Input perintah suara (speech-to-text)
- Percakapan dengan OpenAI API
- Balasan suara (ElevenLabs text-to-speech)
- Menampilkan informasi kalender dan cuaca

## Instalasi
```bash
git clone https://github.com/ahmadjufroni/zetro.git
cd zetro
python -m venv env
source env/Scripts/activate   # Windows (Git Bash)
pip install -r requirements.txt
```

## Konfigurasi
Salin `.env.example` menjadi `.env`, lalu isi API key:
