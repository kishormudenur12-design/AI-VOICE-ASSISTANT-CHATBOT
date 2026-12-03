
import sounddevice as sd
import numpy as np
import wave

SAMPLE_RATE = 16000
DURATION = 5

print("Microphone test starting...")
print("Speak something after recording starts!")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="int16",
    device=None
)

sd.wait()

with wave.open("test_audio.wav", "wb") as file:
    file.setnchannels(1)
    file.setsampwidth(2)
    file.setframerate(SAMPLE_RATE)
    file.writeframes(audio.tobytes())

print("Recording saved as test_audio.wav")
