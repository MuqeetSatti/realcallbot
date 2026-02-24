import pyttsx3
from logger import log

engine = pyttsx3.init()
engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)


def speak(text):
    try:
        print(f"BOT: {text}")
        log(f"BOT: {text}")
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        log(f"TTS ERROR: {e}")