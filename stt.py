import whisper

model = whisper.load_model("large-v2")

result = model.transcribe(audio = "audios/3_Basic Structure of an HTML Website.mp3", language = "hi", task = "translate")

print(result["text"])