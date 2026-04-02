import speech_recognition as sr
from pydub import AudioSegment

# 🔧 ajuste o caminho do ffmpeg (IMPORTANTE)
AudioSegment.converter = r"C:\ffmpeg\ffmpeg\bin\ffmpeg.exe"


def reconhecer_audio(caminho_ogg):
    print("🎤 Convertendo áudio...")

    caminho_wav = caminho_ogg.replace(".ogg", ".wav")

    # converter para wav
    audio = AudioSegment.from_ogg(caminho_ogg)
    audio.export(caminho_wav, format="wav")

    recognizer = sr.Recognizer()

    with sr.AudioFile(caminho_wav) as source:
        audio_data = recognizer.record(source)

    try:
        texto = recognizer.recognize_google(audio_data, language="pt-BR")
        print("Texto reconhecido:", texto)
        return texto
    except Exception as e:
        print("Erro:", e)
        return "Não consegui entender o áudio"