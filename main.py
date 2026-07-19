import datetime
import random
import threading
import time
import webbrowser

import pyautogui
import speech_recognition as sr
import pyttsx3
from adodbapi.ado_consts import directions

WAKE_WORDS = ['hey', 'ai', 'wake up']

history = []
scrolling = False
waiting_message_for = None

engine = pyttsx3.init()

def speak(text):
    print("AI", text)
    engine.say(text)
    engine.runAndWait()

def listen(timeout=5):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source, phrase_time_limit=timeout)

        try:
            text = r.recognize_google(audio, language='en-US')
            print("You said:", text)
            return text.lower()
        except:
            return None

def scroll_worker(direction):
    global scrolling
    while scrolling:
        if direction == "down":
            pyautogui.scroll(-400)
        else:
            pyautogui.scroll(400)
        time.sleep(0.5)

def greet():
    return random.choice([
        "Hello",
        "Hello, I'm your ai helper",
        "Yoooooo!oooooo!ooooooooo!ooo",
        "Idk what to say?",
        "Say what you want?",
        "I'm your ai helper, but i don't want to serve!"
    ])

def get_time():
    now = datetime.datetime.now()
    return f"It is {now.hour}:{now.minute}"

def detect_intent(text: int):
    if "hello" in text or "hi" in text:
        return "greet"

    if "youtube" in text:
        return "youtube"

    if "google" in text:
        return "google"

    if "time" in text:
        return "time"

    if "scroll down" in text:
        return "scroll_down"

    if "scroll up" in text:
        return "scroll_up"

    if "stop_scrolling" in text:
        return "scroll_stop"

    if "exit" in text:
        return "exit"

    return "unknown"


def handle_intent(intent):
    global scrolling


    if intent == "greet":
        return greet()

    if intent == "time":
        return get_time()

    if intent == "youtube":
        webbrowser.open("https://www.youtube.com/")
        return "Opening youtube"

    if intent == ("google"):
        webbrowser.open("https://www.google.com")
        return "Opening google"

    if intent == "scroll_down":
        scrolling = True
        threading.Thread(target=scroll_worker, args=("down",), daemon=True).start()
        return "scrolling down"

    if intent == "scroll_up":
        scrolling = True
        threading.Thread(target=scroll_worker, args=("down"), daemon=True).start()
        return "scrolling up"

    if intent == "scroll_stop":
        scrolling = False
        return "Stopped scrolling"

    return "I didn't understand"


def main():
    speak("Assistant started")

    active = False

    while True:
        msg = listen()

        if not msg:
            continue

        if not active:
            if any(w in msg for w in WAKE_WORDS):
                active = True
            continue

        intent = detect_intent(msg)

        if intent == "exit":
            speak("Bye")
            active = False
            continue

        speak(handle_intent(intent))


if __name__ == "__main__":
    main()