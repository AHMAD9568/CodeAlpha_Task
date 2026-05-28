# Simple AI Voice Assistant

import pyttsx3
import speech_recognition as sr

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Speech recognizer
listener = sr.Recognizer()

speak("Hello! I am your AI voice assistant.")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()

            print("You said:", command)

            if "hello" in command:
                speak("Hello, how can I help you?")

            elif "your name" in command:
                speak("I am a simple AI assistant.")

            elif "time" in command:
                from datetime import datetime
                time = datetime.now().strftime("%I:%M %p")
                speak("Current time is " + time)

            elif "bye" in command:
                speak("Goodbye!")
                break

            else:
                speak("Sorry, I did not understand.")

    except:
        print("Please say that again.")