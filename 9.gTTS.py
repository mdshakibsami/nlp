from gtts import gTTS

text = "Hello! Welcome to the online text to speech experiment."
language = "en"

tts = gTTS(text=text, lang=language, slow=False)


output_file = "online_tts.mp3"
tts.save(output_file)

print("Online TTS audio saved successfully!")
print("Saved file:", output_file)