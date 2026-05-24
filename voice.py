import speech_recognition as sr
import pyttsx3


def speak(text):

    print("moon :", text)

    engine = pyttsx3.init()

    engine.say(text)

    engine.runAndWait()

    engine.stop()

    try:

        engine.endLoop()

    except:

        pass


def take_command():

    r = sr.Recognizer()

    speak("Speak now Srividhya")

    with sr.Microphone() as source:

        print("Listening...")

        audio = r.listen(source)

    try:

        text = r.recognize_google(audio)

        text = text.lower()

        print("You said:", text)

        return text

    except Exception as e:

        print(e)

        speak("Could not understand")

        return ""