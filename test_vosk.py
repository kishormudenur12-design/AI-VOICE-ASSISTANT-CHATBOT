
import wave
import json
from vosk import Model, KaldiRecognizer

MODEL_PATH = r"models\vosk-model-small-en-us-0.15"
AUDIO_PATH = "test_audio.wav"

print("Loading Vosk model...")

model = Model(MODEL_PATH)

print("Model loaded successfully!")
print("Recognizing your voice...")

wf = wave.open(AUDIO_PATH, "rb")

recognizer = KaldiRecognizer(model, wf.getframerate())

while True:
    data = wf.readframes(4000)

    if len(data) == 0:
        break

    recognizer.AcceptWaveform(data)

result = json.loads(recognizer.FinalResult())

print("\nYour recognized speech:")
print(result.get("text", ""))

wf.close()
