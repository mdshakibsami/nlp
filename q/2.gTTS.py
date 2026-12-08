# pip install gTTS openai-whisper

from gtts import gTTS
import whisper

sample_sentence = "I am a student of Computer Science and Engineering. My session is 2021-22."

audio_file = "sample_session.mp3"

# 1
tts_engine = gTTS(text=sample_sentence, lang="en", slow=False)
tts_engine.save(audio_file)
print("Sample audio generated:", audio_file)

# 2
asr_model = whisper.load_model("base")
transcription_result = asr_model.transcribe(audio_file)

print("\nTranscribed Text:")
print(transcription_result["text"].strip())