import pyttsx3

engine = pyttsx3.init()

# Control speed(rate) and volume of the speech 
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

text = "Hello! Welcome to the offline text to speech experiment."
output_file = "offline_tts.wav"

# convert
engine.save_to_file(text, output_file)
engine.say(text)
engine.runAndWait()

print("Offline audio saved successfully!")
print("File:", output_file)