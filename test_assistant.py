import sounddevice as sd
import json
import os
import pyttsx3

from vosk import Model, KaldiRecognizer
from dotenv import load_dotenv
from google import genai

# Load Gemini API key
load_dotenv(".env", override=True, encoding="utf-8-sig")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=api_key.strip())

SAMPLE_RATE = 16000
DURATION = 5
MODEL_PATH = r"models\vosk-model-small-en-us-0.15"

# Load speech recognition
print("Loading speech recognition model...")
model = Model(MODEL_PATH)

engine = pyttsx3.init()
engine.setProperty("rate", 150)

print("\nAI Voice Assistant is ready!")
print("Speak after recording starts.")

# Record voice
audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype="int16"
)

sd.wait()

print("\nRecording completed. Recognizing speech...")

# Convert speech to text
recognizer = KaldiRecognizer(model, SAMPLE_RATE)
recognizer.AcceptWaveform(audio.tobytes())

result = json.loads(recognizer.FinalResult())
recognized_text = result.get("text", "")

print("\nYou said:", recognized_text)

# Ask Gemini
if recognized_text:
    try:
        print("\nSending question to Gemini...")

        response = client.models.generate_content(
            model="gemini-4-hydrogen",
            contents=recognized_text
        )

        answer = response.text or "Sorry, I could not generate an answer."

    except Exception as e:
        print("Gemini error:", e)
        answer = "Sorry, I am unable to connect to Gemini right now."

else:
    answer = "Sorry, I could not understand. Please try again."

# Speak answer
print("\nAssistant:", answer)

engine.say(answer)
engine.runAndWait()

print("\nVoice assistant test completed!")