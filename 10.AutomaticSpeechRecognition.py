import speech_recognition as sr

recognizer = sr.Recognizer()
audio_file = "offline_tts.wav"  # Path to your .wav audio file

try:
  # Load audio data from the WAV file
  with sr.AudioFile(audio_file) as source:
    audio_data = recognizer.record(source)

  # Convert speech in the audio to text using Google Web Speech API
  text = recognizer.recognize_google(audio_data, language="en-US")
  print("Recognized Text:")
  print(text)

except FileNotFoundError:
  print("Error: Audio file not found ->", audio_file)
except sr.UnknownValueError:
  print("Error: Could not understand the speech in the audio.")
except sr.RequestError as e:
  print("Error: Speech recognition service failed;", e)