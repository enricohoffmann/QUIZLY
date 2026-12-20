import whisper
from time import perf_counter

audio_file = "audio_test\\Abrupter Abbruch - Freimaurer-Adler macht Abflug bei Bares für Rares vom 18.04.2018 ZDF.mp3"

model = whisper.load_model("turbo")
start_time = perf_counter()
result = model.transcribe(audio_file)
print(perf_counter() - start_time)

with open("transcript.txt", "w", encoding="utf-8") as file:
    file.write(result["text"])

