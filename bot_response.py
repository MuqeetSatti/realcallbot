import speech_recognition as sr
from gtts import gTTS
import pygame
import time

# 1️⃣ Response dictionary
responses = {
    "hello": "Hello, how are you today?",
    "my name is": "Nice to meet you!",
    "how are you": "I'm an AI bot, I am doing great!",
    "default": "Sorry, I didn't understand. Can you repeat?"
}

# 2️⃣ Initialize recognizer and pygame
r = sr.Recognizer()
pygame.mixer.init()

# 3️⃣ Start microphone
with sr.Microphone() as source:
    print("Listening... Please speak")
    r.adjust_for_ambient_noise(source)
    audio = r.listen(source)

# 4️⃣ Convert speech to text
try:
    text = r.recognize_google(audio).lower()
    print("You said:", text)

    # 5️⃣ Find response
    response_text = "default"
    for key in responses:
        if key in text:
            response_text = responses[key]
            break
    if response_text == "default":
        reply = responses["default"]
    else:
        reply = response_text
    print("Bot reply:", reply)

    # 6️⃣ Convert reply to speech
    tts = gTTS(text=reply, lang='en')
    tts.save("bot_reply.mp3")

    # 7️⃣ Play audio
    pygame.mixer.music.load("bot_reply.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(1)

except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError as e:
    print("Error:", e)
