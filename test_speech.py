import pyttsx3

print("Starting AI voice...")

engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

engine.say("Hello! I am your AI voice assistant. I can hear you and respond to your questions.")

engine.runAndWait()

print("Speech test completed!")