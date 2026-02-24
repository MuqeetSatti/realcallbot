import speech_recognition as sr
from logger import log

recognizer = sr.Recognizer()
mic = sr.Microphone()


def listen():
    try:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening...")
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=8)

        text = recognizer.recognize_google(audio)
        print(f"USER: {text}")
        log(f"USER: {text}")
        return text.lower()

    except sr.WaitTimeoutError:
        log("User silent (timeout).")
        return None

    except sr.UnknownValueError:
        log("Could not understand audio.")
        return None

    except Exception as e:
        log(f"STT ERROR: {e}")
        return None